<h1>Saat Resonansi Menyapa: Getaran Paksa Harmonik dan Transmissibilitas</h1>

<h2>Daftar Bab Buku 27</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas eksitasi gaya harmonik F_0 sin(ωt) dan eksitasi gerak tumpuan y(t), faktor magnifikasi dinamik M(r), sudut fasa respon φ(r), ketidakseimbangan massa berputar (rotating unbalance) sebagai sumber gaya 1x RPM, transmissibilitas gaya T_F dan gerak T_d dengan syarat isolasi r lebih besar dari √2, perancangan isolator 1-DOF, serta pengaruh redaman terhadap puncak resonansi secara kualitatif. Buku ini TIDAK membahas jenis-jenis redaman dan metode half-power bandwidth secara mendalam (Buku 28), analisis Fourier lengkap dan respon acak (Buku 34), maupun pola spektrum dan diagnosis lapangan (Buku 35).</p>

<details>
<summary><h2>Bab 1: Persamaan Gerak Getaran Paksa Harmonik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi bahasan pada penyusunan persamaan diferensial tak homogen 1-DOF akibat gaya harmonik luar F(t) = F_0 sin(ωt).</p>
  <details>
  <summary><h3>A. Gaya Eksitasi Harmonik Eksternal F₀ sin(ωt)</h3></summary>
  <p><strong>Catatan:</strong> Pada dudukan kompresor, gaya periodik dari ketidakseimbangan mekanisme dapat dimodelkan sebagai gaya luar yang bekerja langsung pada massa mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi amplitudo gaya dan frekuensi sudut eksitasi dalam model getaran paksa.</p>
  <h4>Poin bahasan</h4><p>['F₀ menyatakan amplitudo gaya dalam newton.', 'ω menyatakan frekuensi sudut gaya dalam rad/s, sedangkan t adalah waktu dalam sekon.', 'Persamaan ini mengasumsikan amplitudo dan frekuensi eksitasi tetap.']</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya eksitasi harmonik eksternal adalah masukan mekanis periodik yang berubah secara sinusoidal terhadap waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>F(t) = F₀ sin(ωt)</p>
  <h4>Contoh &amp; latihan</h4><p>Gaya dari mekanisme kompresor memiliki amplitudo 300 N dan frekuensi sudut 25 rad/s. Gaya masukan modelnya adalah F(t) = 300 sin(25t) N. Pada t = π/50 s, sudut fasenya 25t = π/2 sehingga F(t) = 300 N.</p>
  <h4>Batas Cakupan</h4><p>Model ini tidak mewakili gaya impuls, amplitudo yang berubah terhadap waktu, atau eksitasi dengan beberapa frekuensi sekaligus.</p>
  <h4>Keterkaitan</h4><p>Gaya ini menjadi ruas kanan persamaan gerak tak homogen pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan ω dalam rad/s dengan frekuensi siklus dalam hertz; hubungan keduanya adalah ω = 2πf.</p>
  <p><strong>Sumber:</strong> Rao (2018)</p>
  </details>
  <details>
  <summary><h3>B. Konversi Bentuk Eksitasi Kosinus vs Sinus</h3></summary>
  <p><strong>Catatan:</strong> Pada kipas ventilasi, pengukuran gaya dapat dilaporkan sebagai kosinus meskipun analisis respons memakai bentuk sinus, sehingga acuan fasenya harus diselaraskan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah bentuk sinusoidal tanpa mengubah amplitudo fisik atau riwayat gaya.</p>
  <h4>Poin bahasan</h4><p>['Kosinus dapat ditulis sebagai sinus yang bergeser fase sebesar π/2.', 'Pemilihan bentuk sinus atau kosinus adalah pilihan acuan fase.', 'Fase perlu dipertahankan saat membandingkan gaya dengan respons.']</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi sinus dan kosinus adalah penulisan ulang fungsi harmonik dengan pergeseran fase yang ekuivalen.</p>
  <h4>Rumus &amp; prosedur</h4><p>F₀ cos(ωt + θ) = F₀ sin(ωt + θ + π/2)</p>
  <h4>Contoh &amp; latihan</h4><p>Gaya pada kipas dinyatakan F(t) = 120 cos(10t) N. Bentuk sinus yang ekuivalen adalah F(t) = 120 sin(10t + π/2) N. Pada t = 0, kedua bentuk bernilai 120 N.</p>
  <h4>Batas Cakupan</h4><p>Kesetaraan ini berlaku jika amplitudo, frekuensi sudut, dan pergeseran fase ditulis dengan konsisten.</p>
  <h4>Keterkaitan</h4><p>Bentuk sinus atau kosinus yang dipilih dapat dimasukkan ke ODE tak homogen pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengganti kosinus menjadi sinus tanpa menambahkan pergeseran fase akan mengubah nilai gaya pada waktu tertentu.</p>
  <p><strong>Sumber:</strong> Inman (2014)</p>
  </details>
  <details>
  <summary><h3>C. Bentuk Standar ODE Tak Homogen</h3></summary>
  <p><strong>Catatan:</strong> Rangka pompa industri yang dimodelkan sebagai sistem satu derajat kebebasan memiliki gaya pemulih pegas, gaya redaman, dan masukan periodik dari penggerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun keseimbangan gaya menjadi persamaan diferensial gerak.</p>
  <h4>Poin bahasan</h4><p>['Massa menghasilkan suku inersia mẍ.', 'Peredam viskos menghasilkan suku cẋ.', 'Pegas linear menghasilkan suku kx.']</p>
  <h4>Definisi &amp; notasi</h4><p>ODE tak homogen adalah persamaan diferensial yang memiliki masukan gaya bukan nol pada ruas kanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>mẍ + cẋ + kx = F₀ sin(ωt)</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk rangka pompa dengan m = 10 kg, c = 80 N·s/m, k = 4.000 N/m, dan gaya F(t) = 200 sin(15t) N, persamaan geraknya adalah 10ẍ + 80ẋ + 4.000x = 200 sin(15t).</p>
  <h4>Batas Cakupan</h4><p>Bentuk standar ini mengasumsikan massa, redaman, dan kekakuan konstan serta gerak translasi satu derajat kebebasan.</p>
  <h4>Keterkaitan</h4><p>Persamaan ini menerima gaya yang didefinisikan pada subbab A dan menjadi dasar pemisahan solusi pada subbab F.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghilangkan suku cẋ jika redaman sistem memang diperhitungkan.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998)</p>
  </details>
  <details>
  <summary><h3>D. Defleksi Statik Referensi F₀/k</h3></summary>
  <p><strong>Catatan:</strong> Pegas penyangga meja uji menerima gaya puncak dari aktuator, dan lendutan statiknya dapat dipakai sebagai skala pembanding bagi respons dinamis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan lendutan pegas akibat gaya konstan sebesar amplitudo eksitasi.</p>
  <h4>Poin bahasan</h4><p>['Defleksi statik referensi bergantung pada gaya F₀ dan kekakuan k.', 'Besaran ini memiliki satuan panjang.', 'Defleksi statik bukan amplitudo getaran paksa secara otomatis.']</p>
  <h4>Definisi &amp; notasi</h4><p>Defleksi statik referensi, δ_st, adalah perpindahan setimbang akibat gaya konstan F₀ pada pegas linear.</p>
  <h4>Rumus &amp; prosedur</h4><p>δ_st = F₀/k</p>
  <h4>Contoh &amp; latihan</h4><p>Aktuator meja uji memberikan amplitudo gaya F₀ = 500 N pada pegas dengan k = 250.000 N/m. Maka δ_st = 500/250.000 = 0,002 m atau 2 mm.</p>
  <h4>Batas Cakupan</h4><p>Hubungan ini mengasumsikan pegas linear dan mengabaikan perubahan gaya selama pengukuran defleksi statik.</p>
  <h4>Keterkaitan</h4><p>δ_st menjadi referensi untuk menyatakan amplitudo dinamis sebagai faktor pengali tak berdimensi.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut δ_st sebagai amplitudo respons harmonik tanpa memperhitungkan frekuensi dan redaman.</p>
  <p><strong>Sumber:</strong> Kelly (2012)</p>
  </details>
  <details>
  <summary><h3>E. Rasio Frekuensi r = ω/ωₙ</h3></summary>
  <p><strong>Catatan:</strong> Pada mesin bubut, frekuensi putar penggerak dibandingkan dengan frekuensi alami struktur dudukan untuk menilai kedekatan kondisi operasi terhadap resonansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perbandingan frekuensi eksitasi terhadap frekuensi alami tak teredam.</p>
  <h4>Poin bahasan</h4><p>['Frekuensi alami tak teredam sistem massa-pegas adalah ωₙ = √(k/m).', 'Rasio frekuensi r tidak memiliki satuan.', 'Nilai r mendekati satu menunjukkan frekuensi eksitasi mendekati frekuensi alami.']</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio frekuensi adalah perbandingan frekuensi sudut gaya eksitasi dengan frekuensi sudut alami sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>ωₙ = √(k/m); r = ω/ωₙ</p>
  <h4>Contoh &amp; latihan</h4><p>Dudukan mesin bubut memiliki m = 25 kg dan k = 100.000 N/m. Frekuensi alaminya ωₙ = √(100.000/25) = √4.000 ≈ 63,25 rad/s. Jika eksitasi ω = 50 rad/s, maka r = 50/63,25 ≈ 0,791.</p>
  <h4>Batas Cakupan</h4><p>Rumus ωₙ ini berlaku untuk model massa-pegas satu derajat kebebasan tanpa redaman.</p>
  <h4>Keterkaitan</h4><p>Rasio r digunakan untuk membaca faktor pembesaran respons dinamis pada analisis getaran paksa.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghitung r dengan membagi frekuensi dalam hertz dengan frekuensi dalam rad/s.</p>
  <p><strong>Sumber:</strong> Rao (2018)</p>
  </details>
  <details>
  <summary><h3>F. Prinsip Superposisi Solusi Homogen dan Partikular</h3></summary>
  <p><strong>Catatan:</strong> Pada rumah bantalan mesin pengemas, gerak awal akibat pemasangan dapat mereda sementara respons periodik akibat putaran motor tetap berlangsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan respons transien dari respons tunak dalam solusi persamaan gerak linear.</p>
  <h4>Poin bahasan</h4><p>['Solusi homogen menggambarkan respons transien yang ditentukan kondisi awal.', 'Solusi partikular menggambarkan respons tunak akibat gaya harmonik.', 'Jumlah keduanya memenuhi ODE linear yang sama.']</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip superposisi menyatakan bahwa solusi total sistem linear adalah jumlah solusi homogen dan solusi partikular.</p>
  <h4>Rumus &amp; prosedur</h4><p>x(t) = x_h(t) + x_p(t); untuk redaman kurang dari kritis, x_h(t) = e^(−ζωₙt)[C cos(ω_dt) + D sin(ω_dt)], dengan ω_d = ωₙ√(1 − ζ²)</p>
  <h4>Contoh &amp; latihan</h4><p>Rumah bantalan dimodelkan dengan m = 2 kg, c = 8 N·s/m, k = 200 N/m, dan F(t) = 20 sin(6t) N. Diperoleh ωₙ = √(200/2) = 10 rad/s, ζ = 8/(2·2·10) = 0,2, r = 6/10 = 0,6, dan δ_st = 20/200 = 0,1 m. Faktor pembesaran M = 1/√[(1 − r²)² + (2ζr)²] = 1/√0,4672 ≈ 1,463, sehingga X = δ_st M ≈ 0,146 m. Sudut fase φ = tan⁻¹[2ζr/(1 − r²)] ≈ 0,359 rad atau 20,6°. Maka x_p(t) ≈ 0,146 sin(6t − 0,359) m, sedangkan x_h(t) = e^(−2t)[C cos(9,798t) + D sin(9,798t)]. Solusi totalnya adalah x(t) = x_h(t) + x_p(t).</p>
  <h4>Batas Cakupan</h4><p>Superposisi berlaku untuk model linear; konstanta C dan D harus ditentukan dari kondisi awal.</p>
  <h4>Keterkaitan</h4><p>Solusi partikular menggunakan frekuensi, rasio frekuensi, dan defleksi statik yang diperkenalkan pada subbab sebelumnya.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap solusi homogen selalu nol sejak awal; transien baru meluruh seiring waktu pada sistem teredam.</p>
  <p><strong>Sumber:</strong> Inman (2014)</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Respon Tunak Sistem Tak Teredam dan Resonansi Ideal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas solusi partikular sistem tanpa redaman serta perilaku amplitudo tak hingga dan loncatan fasa 180 derajat saat r = 1.</p>
  <details>
  <summary><h3>A. Solusi Partikular x_p(t) untuk Sistem Tak Teredam</h3></summary>
  <p><strong>Catatan:</strong> Pada mesin pemotong dengan dudukan elastis, model tak teredam ideal memenuhi m ẍ + kx = F₀ cos(ωt). Solusi partikular menggambarkan komponen gerak yang mengikuti gaya periodik, terpisah dari gerak bebas akibat kondisi awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan solusi partikular untuk gaya harmonik ketika frekuensi pemaksa tidak sama dengan frekuensi alami.</p>
  <h4>Poin bahasan</h4><p>['Untuk ω ≠ ωₙ, bentuk tebakan xₚ(t) = X cos(ωt) sesuai dengan bentuk gaya masukan.', 'Substitusi ke persamaan gerak menghasilkan X = F₀/(k − mω²).', 'Solusi total merupakan penjumlahan solusi partikular dan solusi homogen.']</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi partikular xₚ(t) adalah satu solusi persamaan gerak yang khusus mengikuti gaya luar. Frekuensi alami sistem adalah ωₙ = √(k/m), sedangkan rasio frekuensi adalah r = ω/ωₙ.</p>
  <h4>Rumus &amp; prosedur</h4><p>['m ẍ + kx = F₀ cos(ωt)', 'xₚ(t) = [F₀/(k − mω²)] cos(ωt)', 'δ_st = F₀/k', 'xₚ(t) = [δ_st/(1 − r²)] cos(ωt), untuk r ≠ 1']</p>
  <h4>Contoh &amp; latihan</h4><p>Dudukan pemotong dimodelkan dengan m = 10 kg dan k = 40.000 N/m, lalu menerima gaya F₀ = 100 N pada ω = 20 rad/s. Frekuensi alaminya ωₙ = √(40.000/10) = √4.000 ≈ 63,246 rad/s dan r ≈ 0,3162. Koefisien solusi partikular adalah 100/(40.000 − 10 × 20²) = 100/36.000 ≈ 0,002778 m. Jadi xₚ(t) ≈ 0,002778 cos(20t) m.</p>
  <h4>Batas Cakupan</h4><p>Bentuk ini berlaku untuk sistem linear tak teredam dengan parameter konstan dan ω ≠ ωₙ. Pada ω = ωₙ, penyebut menjadi nol dan bentuk solusi partikular tersebut tidak berlaku.</p>
  <h4>Keterkaitan</h4><p>Koefisien solusi partikular menjadi dasar untuk memahami faktor magnifikasi pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menganggap solusi partikular sebagai seluruh gerak sistem dapat mengabaikan komponen bebas yang ditentukan oleh kondisi awal.</p>
  <p><strong>Sumber:</strong> Rao (2018)</p>
  </details>
  <details>
  <summary><h3>B. Faktor Magnifikasi Tak Teredam 1/(1 − r²)</h3></summary>
  <p><strong>Catatan:</strong> Pada mesin pompa yang dipasang di atas pegas, perbandingan antara amplitudo respons paksa dan defleksi statis menunjukkan seberapa besar penguatan gerak akibat frekuensi pemaksa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung faktor magnifikasi respons harmonik pada sistem tak teredam di luar resonansi.</p>
  <h4>Poin bahasan</h4><p>['Defleksi statis δ_st diperoleh dari gaya amplitudo dibagi kekakuan.', 'Magnitudo faktor magnifikasi ditulis M(r) = 1/|1 − r²|.', 'Amplitudo respons adalah X = δ_st M(r).']</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor magnifikasi tak teredam adalah rasio amplitudo respons tunak terhadap defleksi statis yang akan timbul jika gaya amplitudo bekerja secara statis.</p>
  <h4>Rumus &amp; prosedur</h4><p>['δ_st = F₀/k', 'M(r) = 1/|1 − r²|', 'X = δ_st M(r) = F₀/|k − mω²|', 'r = ω/ωₙ, dengan ωₙ = √(k/m)']</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa dengan kekakuan dudukan k = 20.000 N/m menerima gaya amplitudo F₀ = 80 N. Defleksi statisnya δ_st = 80/20.000 = 0,004 m. Jika r = 0,6, maka M(r) = 1/|1 − 0,6²| = 1/0,64 = 1,5625. Amplitudo respons tunaknya X = 0,004 × 1,5625 = 0,00625 m.</p>
  <h4>Batas Cakupan</h4><p>Faktor magnifikasi tak teredam meningkat tanpa batas ketika r mendekati 1 dalam model ideal. Untuk r = 1, rumus amplitudo tunak ini tidak terdefinisi.</p>
  <h4>Keterkaitan</h4><p>Nilai magnifikasi memberi besaran amplitudo; tanda koefisien respons atau sudut fasanya dibahas melalui hubungan fase pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan nilai mutlak pada M(r) dapat menghasilkan faktor bertanda negatif, padahal magnitudo amplitudo harus bernilai tidak negatif.</p>
  <p><strong>Sumber:</strong> Inman (2014)</p>
  </details>
  <details>
  <summary><h3>C. Respon Sepasa (r lebih kecil dari 1) vs Berlawanan Fasa (r lebih besar dari 1)</h3></summary>
  <p><strong>Catatan:</strong> Pada mesin uji getaran, perubahan kecepatan penggerak dari daerah di bawah frekuensi alami ke daerah di atasnya membalik arah tanda respons terhadap gaya harmonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan hubungan fase respons tunak dengan gaya pemaksa pada kedua sisi frekuensi alami.</p>
  <h4>Poin bahasan</h4><p>['Untuk r kurang dari 1, k − mω² bernilai positif sehingga respons tak teredam sepasa dengan gaya.', 'Untuk r lebih dari 1, k − mω² bernilai negatif sehingga respons berlawanan fasa dengan gaya.', 'Berlawanan fasa berarti beda fase π rad atau 180°.']</p>
  <h4>Definisi &amp; notasi</h4><p>Respons sepasa memiliki sudut fase relatif φ = 0, sedangkan respons berlawanan fasa memiliki φ = π rad. Perbedaan ini berasal dari tanda koefisien solusi partikular.</p>
  <h4>Rumus &amp; prosedur</h4><p>['xₚ(t) = [F₀/(k − mω²)] cos(ωt)', 'φ = 0 untuk r kurang dari 1', 'φ = π rad untuk r lebih dari 1', 'X = δ_st/|1 − r²|']</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin uji dengan m = 5 kg dan k = 20.000 N/m memiliki ωₙ = √(20.000/5) = √4.000 ≈ 63,246 rad/s. Untuk F₀ = 50 N, δ_st = 50/20.000 = 0,0025 m. Pada ω = 31,623 rad/s, r = 0,5, M = 1/0,75 = 1,3333 dan X ≈ 0,003333 m dengan φ = 0. Pada ω = 94,869 rad/s, r = 1,5, M = 1/1,25 = 0,8 dan X = 0,002 m dengan φ = π rad.</p>
  <h4>Batas Cakupan</h4><p>Pembedaan fase ini berlaku untuk respons harmonik tunak sistem ideal tanpa redaman dan tidak mencakup tepat r = 1.</p>
  <h4>Keterkaitan</h4><p>Pembalikan fase saat melewati r = 1 berkaitan langsung dengan perubahan tanda penyebut pada solusi partikular.</p>
  <h4>Kesalahan umum</h4><p>Menyebut respons pada r lebih dari 1 sebagai amplitudo negatif mencampuradukkan tanda koefisien dengan magnitudo amplitudo; amplitudo X tetap positif dan pembalikan dinyatakan melalui fase.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998)</p>
  </details>
  <details>
  <summary><h3>D. Resonansi Ideal saat r = 1</h3></summary>
  <p><strong>Catatan:</strong> Pada rotor penggerak yang kecepatannya tepat menyamai frekuensi alami dudukan, gaya harmonik menambahkan energi secara selaras dengan gerak sehingga amplitudo ideal tumbuh terhadap waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa bentuk solusi tunak biasa gagal pada resonansi ideal dan menurunkan respons yang tumbuh secara linear terhadap waktu.</p>
  <h4>Poin bahasan</h4><p>['Pada resonansi, ω = ωₙ dan r = 1.', 'Penyebut k − mω² pada solusi nonresonan menjadi nol.', 'Untuk gaya F₀ cos(ωₙt) dengan kondisi awal nol, solusi resonan adalah x(t) = [F₀/(2mωₙ)] t sin(ωₙt).']</p>
  <h4>Definisi &amp; notasi</h4><p>Resonansi ideal adalah keadaan sistem tak teredam ketika frekuensi pemaksa sama dengan frekuensi alami, sehingga solusi partikular memiliki selubung amplitudo yang bertambah sebanding dengan waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>['ω = ωₙ = √(k/m), dengan r = 1', 'x(t) = C₁ cos(ωₙt) + C₂ sin(ωₙt) + [F₀/(2mωₙ)] t sin(ωₙt)', 'Untuk kondisi awal nol: x(t) = [F₀/(2mωₙ)] t sin(ωₙt)']</p>
  <h4>Contoh &amp; latihan</h4><p>Dudukan rotor memiliki m = 4 kg dan k = 16.000 N/m, sehingga ωₙ = √(16.000/4) = √4.000 ≈ 63,246 rad/s. Jika gaya F₀ = 40 N bekerja pada ω = ωₙ dan kondisi awal nol, koefisien pertumbuhan adalah 40/[2 × 4 × 63,246] ≈ 0,07906 m/s. Maka x(t) ≈ 0,07906t sin(63,246t) m, dengan t dalam sekon.</p>
  <h4>Batas Cakupan</h4><p>Pertumbuhan tanpa batas merupakan prediksi model linear tak teredam. Mesin nyata memiliki redaman, batas elastis, dan kemungkinan perubahan sifat material sehingga responsnya tidak terus meningkat tanpa batas.</p>
  <h4>Keterkaitan</h4><p>Kasus resonansi memisahkan kondisi r = 1 dari rumus magnifikasi tunak yang berlaku untuk r ≠ 1.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan X = δ_st/|1 − r²| pada r = 1 menghasilkan pembagian dengan nol, bukan amplitudo tunak yang bermakna.</p>
  <p><strong>Sumber:</strong> Kelly (2012)</p>
  </details>
  <details>
  <summary><h3>E. Pendekatan Frekuensi Tinggi r jauh lebih besar dari 1</h3></summary>
  <p><strong>Catatan:</strong> Pada mesin pengepres yang frekuensi langkahnya jauh melampaui frekuensi alami rangka, respons massa didominasi inersia dan bergerak hampir berlawanan fasa dengan gaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan pendekatan asimtotik untuk memperkirakan amplitudo respons ketika rasio frekuensi sangat besar.</p>
  <h4>Poin bahasan</h4><p>['Untuk r jauh lebih besar dari 1, suku mω² jauh lebih besar daripada k.', 'Penyebut k − mω² dapat didekati dengan −mω².', 'Amplitudo berkurang kira-kira sebanding dengan 1/ω² dan fasanya mendekati π rad terhadap gaya.']</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan frekuensi tinggi adalah penyederhanaan solusi respons ketika ω jauh melampaui ωₙ, sehingga kontribusi kekakuan pada penyebut jauh lebih kecil daripada kontribusi inersia.</p>
  <h4>Rumus &amp; prosedur</h4><p>['xₚ(t) = [F₀/(k − mω²)] cos(ωt)', 'Untuk r jauh lebih besar dari 1: xₚ(t) ≈ −[F₀/(mω²)] cos(ωt)', 'X ≈ F₀/(mω²)', 'M(r) ≈ 1/r²']</p>
  <h4>Contoh &amp; latihan</h4><p>Rangka pengepres dimodelkan dengan m = 2 kg dan k = 8.000 N/m, menerima F₀ = 20 N pada ω = 632,456 rad/s. Frekuensi alaminya ωₙ = √(8.000/2) = √4.000 ≈ 63,246 rad/s, sehingga r = 10. Amplitudo eksaknya X = 20/|8.000 − 2 × 632,456²| ≈ 0,00002525 m. Pendekatan frekuensi tinggi memberi X ≈ 20/(2 × 632,456²) = 0,000025 m dan fase mendekati π rad.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan ini semakin akurat ketika r makin besar, tetapi tidak tepat untuk frekuensi yang hanya sedikit di atas ωₙ.</p>
  <h4>Keterkaitan</h4><p>Hasil frekuensi tinggi merupakan bentuk limit faktor magnifikasi saat rasio frekuensi meningkat jauh di atas satu.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda negatif pada pendekatan respons dapat menyamarkan bahwa gerak massa hampir berlawanan fasa dengan gaya pemaksa.</p>
  <p><strong>Sumber:</strong> Rao (2018)</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Pelayangan (Beating) dan Pertumbuhan Resonansi Tak Teredam</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji fenomena pelayangan ketika ω mendekati ω_n serta pertumbuhan amplitudo linear terhadap waktu tepat di ω = ω_n.</p>
  <details>
  <summary><h3>A. Superposisi Dua Frekuensi Dekat (ω ≈ ω_n)</h3></summary>
  <p><strong>Catatan:</strong> Pada spindle mesin bubut, gerak bebas setelah gangguan dapat bertumpuk dengan respons gaya periodik yang frekuensinya hampir sama dengan frekuensi alami.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana penjumlahan dua osilasi berfrekuensi dekat menghasilkan amplitudo yang berubah perlahan.</p>
  <h4>Poin bahasan</h4><p>['Osilasi cepat terjadi pada frekuensi rata-rata kedua komponen.', 'Selubung amplitudo berubah pada laju yang ditentukan oleh selisih frekuensinya.', 'Superposisi ini dapat memperbesar simpangan sesaat tanpa mengubah frekuensi masing-masing komponen.']</p>
  <h4>Definisi &amp; notasi</h4><p>Pelayangan adalah perubahan periodik pada amplitudo resultan akibat superposisi dua gerak harmonik dengan frekuensi yang berdekatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>A cos(ω₁t) + A cos(ω₂t) = 2A cos[(ω₁ − ω₂)t/2] cos[(ω₁ + ω₂)t/2]</p>
  <h4>Contoh &amp; latihan</h4><p>Jika komponen getaran spindle masing-masing bernilai 2 mm cos(20t) dan 2 mm cos(19,8t), resultannya adalah 4 mm cos(0,1t) cos(19,9t). Frekuensi sudut osilasi cepatnya 19,9 rad/s, sedangkan faktor amplitudonya berubah perlahan dengan frekuensi sudut 0,1 rad/s.</p>
  <h4>Batas Cakupan</h4><p>Bentuk selubung bertanda cos dapat berganti tanda; amplitudo fisik dibaca sebagai nilai mutlak selubung tersebut.</p>
  <h4>Keterkaitan</h4><p>Selisih frekuensi pada persamaan superposisi menentukan periode pelayangan yang dibahas pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menganggap frekuensi osilasi cepat sama dengan frekuensi pelayangan akan menghasilkan interpretasi waktu yang keliru.</p>
  <p><strong>Sumber:</strong> Rao (2018)</p>
  </details>
  <details>
  <summary><h3>B. Periode Pelayangan T_beat = 2π/|ω - ω_n|</h3></summary>
  <p><strong>Catatan:</strong> Pada meja uji motor listrik, pengamat dapat melihat amplitudo naik dan turun ketika putaran eksitasi mendekati frekuensi alami dudukan motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung waktu antara dua puncak selubung amplitudo yang berurutan.</p>
  <h4>Poin bahasan</h4><p>['Periode pelayangan membesar ketika selisih frekuensi sudut mengecil.', 'Nilai tersebut bukan periode osilasi cepat.', 'Untuk frekuensi sudut yang sama persis, periode pelayangan menuju tak terhingga.']</p>
  <h4>Definisi &amp; notasi</h4><p>Periode pelayangan T_beat adalah waktu yang diperlukan selubung amplitudo untuk mengulang satu siklus.</p>
  <h4>Rumus &amp; prosedur</h4><p>T_beat = 2π/|ω − ω_n|</p>
  <h4>Contoh &amp; latihan</h4><p>Dudukan motor memiliki ω_n = 20 rad/s dan menerima eksitasi dengan ω = 19,5 rad/s. Selisihnya 0,5 rad/s, sehingga T_beat = 2π/0,5 = 4π s ≈ 12,57 s.</p>
  <h4>Batas Cakupan</h4><p>Rumus ini menganggap dua komponen harmonik dengan frekuensi tetap dan tidak memasukkan perubahan amplitudo akibat redaman.</p>
  <h4>Keterkaitan</h4><p>Ketika |ω − ω_n| semakin kecil, pelayangan semakin lambat dan kasus batasnya mengarah pada resonansi tepat.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan 1/|ω − ω_n| tanpa faktor 2π menghasilkan waktu yang bukan periode pelayangan.</p>
  <p><strong>Sumber:</strong> Inman (2014)</p>
  </details>
  <details>
  <summary><h3>C. Solusi Limit L'Hopital pada Resonansi Tepat (ω = ω_n)</h3></summary>
  <p><strong>Catatan:</strong> Pada bangku kalibrasi aktuator, bentuk solusi respons paksa tanpa redaman tampak tak tentu ketika frekuensi gaya tepat sama dengan frekuensi alami.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa limit solusi untuk frekuensi yang mendekati resonansi tetap menghasilkan respons yang terdefinisi.</p>
  <h4>Poin bahasan</h4><p>['Substitusi langsung ω = ω_n pada bentuk pecahan memberi bentuk 0/0.', "Turunan pembilang dan penyebut terhadap ω dapat digunakan dalam aturan L'Hopital.", 'Hasil limit memuat faktor waktu yang tidak muncul pada respons harmonik biasa.']</p>
  <h4>Definisi &amp; notasi</h4><p>Limit L'Hopital pada resonansi tepat adalah evaluasi limit solusi respons ketika frekuensi eksitasi mendekati frekuensi alami dari kondisi tak tentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>lim saat ω→ω_n dari [cos(ωt) − cos(ω_n t)]/[ω_n² − ω²] = t sin(ω_n t)/(2ω_n)</p>
  <h4>Contoh &amp; latihan</h4><p>Aktuator bermassa 10 kg menerima gaya harmonik beramplitudo 100 N dengan ω_n = ω = 10 rad/s dan kondisi awal nol. Dari rumus limit, x(t) = [100/(10)] × [t sin(10t)/(2 × 10)] = 0,5t sin(10t) m.</p>
  <h4>Batas Cakupan</h4><p>Solusi ini berlaku untuk model linear tak teredam dengan gaya harmonik yang terus bekerja dan kondisi awal yang sesuai.</p>
  <h4>Keterkaitan</h4><p>Faktor t pada hasil limit menjadi dasar pertumbuhan amplitudo linear pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa respons tak terhingga terjadi pada setiap waktu hanya dari penyebut yang menjadi nol mengabaikan evaluasi limit.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998)</p>
  </details>
  <details>
  <summary><h3>D. Laju Pertumbuhan Amplitudo Linear x(t) ∝ t</h3></summary>
  <p><strong>Catatan:</strong> Pada pompa resiprokal ideal tanpa redaman, gaya periodik yang sefase dengan frekuensi alami dapat menambah energi getaran pada setiap siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan laju pertumbuhan amplitudo dengan massa, gaya pemaksa, dan frekuensi alami.</p>
  <h4>Poin bahasan</h4><p>['Amplitudo selubung bertambah sebanding dengan waktu pada model resonansi tepat.', 'Laju pertumbuhan meningkat jika gaya pemaksa membesar.', 'Massa dan frekuensi alami yang lebih besar menurunkan laju pertumbuhan untuk gaya yang sama.']</p>
  <h4>Definisi &amp; notasi</h4><p>Pertumbuhan amplitudo linear adalah kenaikan selubung simpangan yang sebanding dengan waktu pada respons resonansi tepat tanpa redaman.</p>
  <h4>Rumus &amp; prosedur</h4><p>x(t) = [F₀/(2mω_n)] t sin(ω_n t); selubung amplitudo = [F₀/(2mω_n)]t</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa bermassa 5 kg dan kekakuan 5000 N/m memiliki ω_n = √(5000/5) = √1000 ≈ 31,623 rad/s. Jika F₀ = 20 N dan ω = ω_n, laju selubungnya 20/(2 × 5 × 31,623) ≈ 0,06325 m/s. Pada t = 2 s, amplitudo selubungnya sekitar 0,1265 m.</p>
  <h4>Batas Cakupan</h4><p>Pertumbuhan linear ini adalah prediksi model ideal; pada mesin nyata, redaman, kelonggaran, atau batas langkah mengubah respons sebelum amplitudo terus membesar.</p>
  <h4>Keterkaitan</h4><p>Penyimpangan mesin nyata dari pertumbuhan tak terbatas dijelaskan melalui redaman dan durasi eksitasi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap amplitudo bertambah dengan laju yang sama untuk semua nilai massa dan gaya mengabaikan faktor F₀/(2mω_n).</p>
  <p><strong>Sumber:</strong> Kelly (2012)</p>
  </details>
  <details>
  <summary><h3>E. Mengapa Resonansi Nyata Terbatas oleh Redaman dan Waktu</h3></summary>
  <p><strong>Catatan:</strong> Pada dudukan kompresor industri, redaman material dan sambungan mengurangi energi getaran, sementara operasi pada putaran kritis biasanya berlangsung hanya dalam selang waktu tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerangkan alasan amplitudo resonansi pada mesin nyata tidak tumbuh tanpa batas.</p>
  <h4>Poin bahasan</h4><p>['Redaman membatasi amplitudo tunak meskipun frekuensi eksitasi sama dengan frekuensi alami.', 'Respons transien mereda seiring waktu pada sistem dengan redaman positif.', 'Waktu tinggal yang singkat di sekitar resonansi membatasi akumulasi respons.']</p>
  <h4>Definisi &amp; notasi</h4><p>Resonansi nyata adalah respons besar di sekitar frekuensi alami yang nilainya dibatasi oleh disipasi energi dan kondisi operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>M(r) = 1/√[(1 − r²)² + (2ζr)²]; pada r = 1, M = 1/(2ζ); selubung transien ∝ e^(−ζω_n t)</p>
  <h4>Contoh &amp; latihan</h4><p>Dudukan kompresor memiliki m = 2 kg, k = 800 N/m, dan ζ = 0,02. Maka ω_n = √(800/2) = 20 rad/s dan c = 2ζmω_n = 1,6 N·s/m. Untuk F₀ = 8 N pada r = 1, δ_st = F₀/k = 0,01 m dan M = 1/(2 × 0,02) = 25, sehingga amplitudo tunaknya X = 0,25 m. Konstanta waktu selubung transien adalah 1/(ζω_n) = 2,5 s.</p>
  <h4>Batas Cakupan</h4><p>Model linier dengan redaman viskos tidak menggambarkan seluruh pengaruh seperti gesekan kering, kelonggaran, dan perubahan kekakuan pada amplitudo besar.</p>
  <h4>Keterkaitan</h4><p>Redaman dan waktu operasi menjelaskan mengapa pertumbuhan linear ideal pada subbab sebelumnya tidak berlangsung tanpa batas pada mesin nyata.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan amplitudo resonansi teredam dengan tak terhingga mengabaikan bahwa M pada r = 1 bernilai hingga untuk ζ lebih dari nol.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Respon Tunak Sistem Teredam Viskos terhadap Gaya Harmonik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penurunan solusi tunak sistem teredam viskos m·x'' + c·x' + k·x = F_0 sin(ωt) beserta amplitudo X dan fasa φ.</p>
  <details>
  <summary><h3>A. Ansatz Solusi Tunak x_p(t) = X sin(ωt − φ)</h3></summary>
  <p><strong>Catatan:</strong> Pada blower sentrifugal, komponen transien akibat kondisi awal dianggap telah mereda sehingga perhatian diarahkan pada gerak periodik yang mengikuti frekuensi gaya penggerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bentuk solusi tunak dan arti fisik amplitudo X serta keterlambatan fase φ.</p>
  <h4>Poin bahasan</h4><p>['Untuk gaya F(t) = F₀ sin(ωt), respons tunak sistem linear teredam viskos ditulis x_p(t) = X sin(ωt − φ).', 'X menyatakan simpangan puncak dalam keadaan tunak, sedangkan φ menyatakan selisih fase antara gaya dan simpangan.', 'Frekuensi respons tunak sama dengan frekuensi gaya, yaitu ω, bukan frekuensi alami sistem.']</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi tunak adalah bagian respons yang tetap berosilasi pada frekuensi gaya setelah pengaruh kondisi awal memudar.</p>
  <h4>Rumus &amp; prosedur</h4><p>['x_p(t) = X sin(ωt − φ)', 'ω_n = √(k/m)', 'ζ = c/(2√(km))', 'φ = atan2(2ζr, 1 − r²), dengan r = ω/ω_n']</p>
  <h4>Contoh &amp; latihan</h4><p>Blower dengan m = 10 kg, k = 40.000 N/m, c = 200 N·s/m, F₀ = 100 N, dan ω = 30 rad/s memiliki ω_n = √(40.000/10) = 63,25 rad/s dan r ≈ 0,474. Dari k − mω² = 31.000 N/m dan cω = 6.000 N/m, diperoleh X = 100/√(31.000² + 6.000²) ≈ 0,00317 m serta φ = atan2(6.000, 31.000) ≈ 10,95°. Jadi, x_p(t) ≈ 0,00317 sin(30t − 10,95°) m.</p>
  <h4>Batas Cakupan</h4><p>Bentuk ini berlaku untuk sistem linear dengan parameter m, c, dan k konstan serta gaya harmonik tunggal; respons total juga dapat memuat komponen transien.</p>
  <h4>Keterkaitan</h4><p>Bentuk solusi ini menjadi dasar untuk menentukan amplitudo pada subbab B dan membandingkan fase gaya dengan simpangan pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan φ dengan sudut antara kecepatan dan gaya; φ pada bentuk solusi tersebut adalah keterlambatan fase simpangan terhadap gaya.</p>
  <p><strong>Sumber:</strong> Rao (2018)</p>
  </details>
  <details>
  <summary><h3>B. Penurunan Amplitudo Tunak X dari Keseimbangan Koefisien</h3></summary>
  <p><strong>Catatan:</strong> Pada kompresor bolak-balik, substitusi bentuk respons tunak ke persamaan gerak menghasilkan dua komponen yang masing-masing sebanding dengan sin ωt dan cos ωt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan amplitudo tunak dengan menyamakan koefisien harmonik pada kedua sisi persamaan gerak.</p>
  <h4>Poin bahasan</h4><p>['Persamaan gerak paksa adalah mẍ + cẋ + kx = F₀ sin(ωt).', 'Substitusi x_p(t) = X sin(ωt − φ) menghasilkan komponen sinus dan kosinus.', 'Pengkuadratan lalu penjumlahan persamaan koefisien menghilangkan φ dan memberikan persamaan amplitudo.']</p>
  <h4>Definisi &amp; notasi</h4><p>Keseimbangan koefisien adalah pencocokan koefisien fungsi sinus dan kosinus yang frekuensinya sama pada kedua sisi persamaan gerak.</p>
  <h4>Rumus &amp; prosedur</h4><p>['X(k − mω²) cos φ − Xcω sin φ = F₀', 'X(k − mω²) sin φ + Xcω cos φ = 0', 'X = F₀/√((k − mω²)² + (cω)²)', 'X = (F₀/k)/√((1 − r²)² + (2ζr)²)']</p>
  <h4>Contoh &amp; latihan</h4><p>Kompresor dengan m = 5 kg, k = 20.000 N/m, c = 100 N·s/m, F₀ = 50 N, dan ω = 40 rad/s memiliki k − mω² = 12.000 N/m serta cω = 4.000 N/m. Maka X = 50/√(12.000² + 4.000²) ≈ 0,00395 m dan φ = atan2(4.000, 12.000) ≈ 18,43°.</p>
  <h4>Batas Cakupan</h4><p>Penurunan menggunakan asumsi bahwa gaya masukan hanya memiliki satu frekuensi dan respons tunak dapat direpresentasikan oleh sinusoid pada frekuensi tersebut.</p>
  <h4>Keterkaitan</h4><p>Hasil amplitudo yang sama dapat ditafsirkan secara geometris melalui diagram vektor pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Hindari menghilangkan suku cω ketika merumuskan penyebut amplitudo; suku redaman itu menentukan besar respons dan sudut fase.</p>
  <p><strong>Sumber:</strong> Inman (2014)</p>
  </details>
  <details>
  <summary><h3>C. Keseimbangan Gaya Harmonik secara Diagram Vektor</h3></summary>
  <p><strong>Catatan:</strong> Pada pompa proses, gaya pegas dan gaya inersia berada pada arah fase yang sama atau berlawanan, sementara gaya redaman berada dalam kuadratur terhadap simpangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan amplitudo respons dengan penjumlahan vektor komponen gaya dinamis.</p>
  <h4>Poin bahasan</h4><p>['Komponen gaya dinamis searah fase simpangan memiliki besar (k − mω²)X.', 'Komponen akibat redaman memiliki besar cωX dan berbeda fase 90° dari simpangan.', 'Resultan kedua komponen harus sama besar dengan amplitudo gaya pemaksa F₀.']</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram vektor harmonik menggambarkan komponen gaya sebagai vektor fasor, sehingga besar resultan diperoleh dari penjumlahan komponen yang saling tegak lurus.</p>
  <h4>Rumus &amp; prosedur</h4><p>['F₀² = [(k − mω²)X]² + (cωX)²', 'F₀ = X√((k − mω²)² + (cω)²)', 'φ = atan2(cω, k − mω²)']</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa dengan m = 2 kg, k = 8.000 N/m, c = 80 N·s/m, ω = 50 rad/s, dan F₀ = 100 N memiliki k − mω² = 3.000 N/m serta cω = 4.000 N/m. Resultan koefisien gaya adalah √(3.000² + 4.000²) = 5.000 N/m, sehingga X = 100/5.000 = 0,020 m dan φ = atan2(4.000, 3.000) ≈ 53,13°.</p>
  <h4>Batas Cakupan</h4><p>Representasi fasor berlaku untuk respons harmonik tunak; arah komponen sinus dan kosinus bergantung pada pilihan acuan fase.</p>
  <h4>Keterkaitan</h4><p>Perubahan tanda k − mω² mengubah orientasi komponen sefase dan membantu menjelaskan pergantian dominasi pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Jangan menjumlahkan besar komponen kekakuan dinamis dan redaman secara aritmetis; keduanya tegak lurus dalam diagram fasor.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998)</p>
  </details>
  <details>
  <summary><h3>D. Wilayah Dominasi Kekakuan, Redaman, dan Inersia</h3></summary>
  <p><strong>Catatan:</strong> Pada meja isolasi mesin perkakas, rasio frekuensi membantu memperkirakan apakah gaya pemulih, redaman, atau inersia paling menentukan respons.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan perubahan komponen dominan ketika frekuensi pemaksa dibandingkan dengan frekuensi alami.</p>
  <h4>Poin bahasan</h4><p>['Untuk r jauh di bawah satu, suku k umumnya lebih menentukan daripada mω² sehingga respons didominasi kekakuan.', 'Di sekitar r = 1, komponen k dan mω² hampir saling meniadakan; redaman berperan penting dalam membatasi amplitudo.', 'Untuk r jauh di atas satu, suku mω² umumnya lebih besar daripada k sehingga respons didominasi inersia.']</p>
  <h4>Definisi &amp; notasi</h4><p>Wilayah dominasi adalah rentang rasio frekuensi tempat salah satu kontribusi dinamis relatif lebih menentukan daripada kontribusi lainnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>['r = ω/ω_n', 'M(r) = X/(F₀/k) = 1/√((1 − r²)² + (2ζr)²)', 'Komponen kekakuan dinamis: kX', 'Komponen inersia: mω²X', 'Komponen redaman: cωX']</p>
  <h4>Contoh &amp; latihan</h4><p>Meja isolasi dengan ω_n = 100 rad/s yang menerima eksitasi 20 rad/s memiliki r = 0,20, sehingga berada pada wilayah frekuensi rendah dan kontribusi kekakuan cenderung dominan. Jika eksitasi berubah menjadi 100 rad/s, r = 1 dan komponen kekakuan dinamis k − mω² menjadi nol, sehingga kontribusi redaman menentukan besar penyebut respons.</p>
  <h4>Batas Cakupan</h4><p>Pernyataan dominasi bersifat perbandingan kontribusi dan tidak berarti komponen lain lenyap; nilai redaman dan rasio frekuensi tetap memengaruhi respons.</p>
  <h4>Keterkaitan</h4><p>Penyebut amplitudo pada subbab B menunjukkan secara kuantitatif bagaimana kontribusi kekakuan, inersia, dan redaman berubah terhadap r.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut redaman sebagai satu-satunya gaya pada r = 1; gaya pegas dan inersia tetap ada, tetapi komponen dinamisnya saling meniadakan pada frekuensi tersebut.</p>
  <p><strong>Sumber:</strong> Kelly (2012)</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Amplitudo Gaya F₀ terhadap Respon Tunak</h3></summary>
  <p><strong>Catatan:</strong> Pada kipas ventilasi yang beroperasi dalam rentang linear, kenaikan gaya harmonik akibat ketakseimbangan rotor menaikkan amplitudo simpangan secara sebanding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan antara amplitudo gaya pemaksa dan amplitudo respons ketika parameter sistem serta frekuensi tetap.</p>
  <h4>Poin bahasan</h4><p>['Untuk sistem linear, X berbanding lurus dengan F₀ jika m, c, k, dan ω tidak berubah.', 'Penggandaan F₀ menggandakan X, tetapi tidak mengubah frekuensi respons maupun sudut fase.', 'Rasio amplitudo X/F₀ ditentukan oleh sifat sistem dan frekuensi pemaksa.']</p>
  <h4>Definisi &amp; notasi</h4><p>Respons tunak terhadap perubahan F₀ adalah perubahan amplitudo simpangan yang mengikuti faktor skala gaya pada sistem linear dengan kondisi operasi tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>['X = F₀/√((k − mω²)² + (cω)²)', 'X₂/X₁ = F₀₂/F₀₁', 'φ = atan2(cω, k − mω²)', 'T_F = √(1 + (2ζr)²)/√((1 − r²)² + (2ζr)²)']</p>
  <h4>Contoh &amp; latihan</h4><p>Kipas dengan m = 4 kg, k = 16.000 N/m, c = 160 N·s/m, dan ω = 30 rad/s memiliki k − mω² = 12.400 N/m serta cω = 4.800 N/m. Untuk F₀ = 30 N, X = 30/√(12.400² + 4.800²) ≈ 0,00226 m dan φ ≈ 21,18°. Jika F₀ dinaikkan menjadi 60 N sementara parameter lain tetap, X menjadi sekitar 0,00451 m dan φ tetap sekitar 21,18°.</p>
  <h4>Batas Cakupan</h4><p>Kesebandingan berlaku selama sistem berperilaku linear dan parameter dinamis tidak berubah akibat amplitudo, kelonggaran, kontak, atau perubahan kondisi operasi.</p>
  <h4>Keterkaitan</h4><p>Rasio amplitudo yang diturunkan dari persamaan pada subbab B menjelaskan mengapa perubahan F₀ saja tidak mengubah φ pada sistem linear.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa kenaikan gaya selalu mengubah frekuensi respons; pada model linear ini frekuensi tetap sama dengan ω.</p>
  <p><strong>Sumber:</strong> Rao (2018)</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Faktor Magnifikasi Dinamik M(r) dan Kurva Resonansi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas sifat kurva faktor magnifikasi tak berdimensi M(r) sebagai fungsi rasio frekuensi r dan rasio redaman ζ.</p>
  <details>
  <summary><h3>A. Definisi Faktor Magnifikasi M(r) = X/(F₀/k)</h3></summary>
  <p><strong>Catatan:</strong> Pada penyangga motor pompa, faktor magnifikasi membandingkan simpangan tunak akibat gaya harmonik dengan simpangan statik yang akan timbul jika gaya puncak yang sama bekerja perlahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan M(r) sebagai ukuran penguatan respons simpangan terhadap simpangan statik.</p>
  <h4>Poin bahasan</h4><p>['X adalah amplitudo simpangan tunak, sedangkan F₀/k adalah simpangan statik untuk gaya harmonik berpuncak F₀.', 'Rasio frekuensi r = ω/ωₙ menentukan posisi operasi terhadap frekuensi alami.', 'Untuk sistem satu derajat kebebasan dengan redaman viskos, M(r) bergantung pada r dan rasio redaman ζ.']</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor magnifikasi dinamik adalah rasio tak berdimensi M(r) = X/(F₀/k) untuk respons harmonik tunak.</p>
  <h4>Rumus &amp; prosedur</h4><p>M(r) = 1/√[(1 − r²)² + (2ζr)²]; ωₙ = √(k/m); r = ω/ωₙ; X = M(r)F₀/k.</p>
  <h4>Contoh &amp; latihan</h4><p>Dudukan motor pompa memiliki m = 10 kg, k = 10 000 N/m, c = 200 N·s/m, F₀ = 100 N, dan ω = 40 rad/s. Maka ωₙ = √(10 000/10) = 31,623 rad/s, ζ = 200/[2√(10 000 × 10)] = 0,3162, dan r = 40/31,623 = 1,2649. Dengan r² = 1,6 serta 2ζr = 0,8, diperoleh M(r) = 1/√[(-0,6)² + 0,8²] = 1. Simpangan statik F₀/k = 0,01 m, sehingga X = 0,01 m.</p>
  <h4>Batas Cakupan</h4><p>Hubungan ini mengasumsikan sistem linear, redaman viskos, gaya sinusoidal, dan respons tunak; respons transien tidak tercakup.</p>
  <h4>Keterkaitan</h4><p>Besaran M(r) menjadi dasar untuk menilai amplitudo kurva resonansi dan membandingkan kondisi operasi mesin.</p>
  <h4>Kesalahan umum</h4><p>M(r) bukan simpangan dalam satuan panjang; simpangan aktual diperoleh dengan mengalikan M(r) dengan F₀/k.</p>
  <p><strong>Sumber:</strong> Rao (2018)</p>
  </details>
  <details>
  <summary><h3>B. Nilai M(r) tepat pada r = 1 (M_res = 1/(2ζ))</h3></summary>
  <p><strong>Catatan:</strong> Pada kipas menara pendingin yang beroperasi tepat pada frekuensi alami, nilai faktor magnifikasi ditentukan langsung oleh redaman sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung magnifikasi tepat saat rasio frekuensi sama dengan satu.</p>
  <h4>Poin bahasan</h4><p>['Substitusi r = 1 ke penyebut M(r) menghasilkan √[(1 − 1)² + (2ζ)²].', 'Untuk ζ positif, magnifikasi pada r = 1 adalah M_res = 1/(2ζ).', 'Redaman yang lebih kecil menghasilkan amplitudo lebih besar pada frekuensi alami.']</p>
  <h4>Definisi &amp; notasi</h4><p>M_res adalah nilai faktor magnifikasi pada kondisi r = 1, bukan selalu nilai maksimum kurva jika redamannya cukup besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>M(1) = 1/√[(1 − 1²)² + (2ζ)²] = 1/(2ζ).</p>
  <h4>Contoh &amp; latihan</h4><p>Kipas menara pendingin memiliki rasio redaman ζ = 0,05 dan bekerja pada r = 1. Maka M_res = 1/(2 × 0,05) = 10. Jika F₀ = 120 N dan k = 30 000 N/m, simpangan statiknya 120/30 000 = 0,004 m, sehingga amplitudo tunaknya X = 10 × 0,004 = 0,04 m.</p>
  <h4>Batas Cakupan</h4><p>Rumus ini berlaku untuk respons tunak pada r tepat satu dengan ζ positif; nilai resonansi ideal tanpa redaman tidak terbatas dalam model linear.</p>
  <h4>Keterkaitan</h4><p>Nilai ini memudahkan pemeriksaan cepat apakah redaman kipas cukup untuk membatasi respons saat melewati frekuensi alami.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan M_res dengan puncak kurva untuk semua nilai ζ; lokasi dan tinggi puncak bergantung pada redaman.</p>
  <p><strong>Sumber:</strong> Inman (2014)</p>
  </details>
  <details>
  <summary><h3>C. Frekuensi Puncak Resonansi r_peak = √(1 − 2ζ²)</h3></summary>
  <p><strong>Catatan:</strong> Pada meja uji kompresor, puncak simpangan dapat muncul sedikit di bawah frekuensi alami karena pengaruh redaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan rasio frekuensi saat magnifikasi simpangan mencapai puncaknya untuk redaman di bawah ambang tertentu.</p>
  <h4>Poin bahasan</h4><p>['Puncak magnifikasi simpangan terjadi pada r_peak = √(1 − 2ζ²) jika ζ < 1/√2.', 'Nilai r_peak berada di bawah satu untuk ζ positif dalam rentang tersebut.', 'Rumus lokasi puncak berbeda dari kondisi r = 1 yang hanya menyatakan operasi tepat pada frekuensi alami.']</p>
  <h4>Definisi &amp; notasi</h4><p>r_peak adalah rasio frekuensi yang memaksimumkan M(r) pada kurva magnifikasi simpangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>r_peak = √(1 − 2ζ²), berlaku untuk 0 ≤ ζ < 1/√2; ω_peak = r_peakωₙ.</p>
  <h4>Contoh &amp; latihan</h4><p>Meja uji kompresor memiliki ζ = 0,2. Maka r_peak = √(1 − 2 × 0,2²) = √0,92 = 0,9592. Tinggi puncaknya M_peak = 1/[2ζ√(1 − ζ²)] = 1/[0,4√0,96] ≈ 2,5516. Jika ωₙ = 50 rad/s, maka ω_peak ≈ 47,96 rad/s.</p>
  <h4>Batas Cakupan</h4><p>Rumus lokasi puncak berlaku hanya ketika ζ < 1/√2; untuk nilai ζ yang lebih besar atau sama, tidak ada puncak resonansi pada frekuensi positif.</p>
  <h4>Keterkaitan</h4><p>Mengetahui r_peak membantu menetapkan rentang sapuan frekuensi saat pengujian getaran kompresor.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan r_peak = 1 untuk redaman kecil mengabaikan pergeseran puncak yang diprediksi oleh model.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998)</p>
  </details>
  <details>
  <summary><h3>D. Kondisi Hilangnya Puncak Resonansi untuk ζ ≥ 1/√2</h3></summary>
  <p><strong>Catatan:</strong> Pada dudukan mesin cuci industri dengan redaman tinggi, kurva magnifikasi dapat menurun sejak frekuensi nol tanpa membentuk puncak resonansi pada frekuensi positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan ambang redaman yang memisahkan kurva berpuncak dari kurva tanpa puncak resonansi.</p>
  <h4>Poin bahasan</h4><p>['Jika ζ ≥ 1/√2, nilai r_peak dari rumus puncak tidak menghasilkan frekuensi positif.', 'Magnifikasi terbesar berada pada batas r = 0, dengan M(0) = 1.', 'Pada r positif, magnifikasi menurun dari nilai batas tersebut.']</p>
  <h4>Definisi &amp; notasi</h4><p>Hilangnya puncak resonansi berarti kurva M(r) tidak memiliki maksimum lokal pada frekuensi positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>ζ ≥ 1/√2 ≈ 0,7071; M(0) = 1; untuk ζ > 0, M(1) = 1/(2ζ).</p>
  <h4>Contoh &amp; latihan</h4><p>Dudukan mesin cuci industri memiliki ζ = 0,8. Karena 0,8 ≥ 1/√2, tidak ada puncak resonansi pada r positif. Pada r = 0, M(0) = 1, sedangkan pada r = 1, M(1) = 1/(2 × 0,8) = 0,625.</p>
  <h4>Batas Cakupan</h4><p>Pernyataan ini merujuk pada kurva magnifikasi simpangan sistem linear satu derajat kebebasan dengan redaman viskos.</p>
  <h4>Keterkaitan</h4><p>Ambang ini membantu membedakan pengurangan amplitudo melalui redaman dari pergeseran lokasi puncak resonansi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap sistem teredam pasti memiliki puncak magnifikasi pada frekuensi positif tidak sesuai untuk ζ ≥ 1/√2.</p>
  <p><strong>Sumber:</strong> Kelly (2012)</p>
  </details>
  <details>
  <summary><h3>E. Pembacaan Kurva M(r) untuk Menghindari Zona Bahaya</h3></summary>
  <p><strong>Catatan:</strong> Saat rotor generator melewati rentang putaran operasi, kurva M(r) menunjukkan daerah yang perlu dihindari karena penguatan simpangan dapat membebani bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan kurva magnifikasi untuk mengenali rentang frekuensi dengan respons tinggi.</p>
  <h4>Poin bahasan</h4><p>['Tandai rasio frekuensi operasi pada sumbu r dan baca nilai M(r) pada kurva dengan redaman yang sesuai.', 'Respons tinggi di sekitar puncak menunjukkan perlunya pemeriksaan batas simpangan dan strategi melewati rentang tersebut.', 'Nilai magnifikasi harus diterjemahkan menjadi simpangan aktual melalui X = M(r)F₀/k.']</p>
  <h4>Definisi &amp; notasi</h4><p>Zona bahaya pada pembacaan kurva adalah rentang operasi yang menghasilkan amplitudo simpangan tidak dapat diterima menurut batas desain mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>M(r) = 1/√[(1 − r²)² + (2ζr)²]; X = M(r)F₀/k.</p>
  <h4>Contoh &amp; latihan</h4><p>Rotor generator memiliki ζ = 0,1, F₀ = 200 N, dan k = 50 000 N/m. Pada r = 0,5, M = 1/√(0,75² + 0,1²) ≈ 1,3216 dan X ≈ 0,00529 m. Pada r = 1, M = 5 dan X = 0,02 m. Pada r = 2, M = 1/√(3² + 0,4²) ≈ 0,3304 dan X ≈ 0,00132 m. Perbandingan ini menandai sekitar r = 1 sebagai kondisi dengan respons terbesar di antara tiga titik yang diperiksa.</p>
  <h4>Batas Cakupan</h4><p>Pembacaan kurva saja tidak menetapkan keselamatan; keputusan harus dibandingkan dengan batas simpangan, beban bantalan, dan persyaratan operasi yang berlaku.</p>
  <h4>Keterkaitan</h4><p>Kurva M(r) menghubungkan rasio frekuensi dengan simpangan dan melengkapi evaluasi getaran paksa sebelum penetapan rentang putaran.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan seluruh rentang di sekitar puncak berbahaya tanpa membandingkan amplitudo aktual dengan batas desain dapat menghasilkan penilaian yang keliru.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Sudut Fasa Respon φ(r) dan Pergeseran Fasa di Sekitar Resonansi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas sudut fasa tertinggal φ antara respon perpindahan x(t) dan gaya eksitasi F(t) pada seluruh rentang r.</p>
  <details>
  <summary><h3>A. Rumus Sudut Fasa φ = atan2(2ζr, 1 − r²)</h3></summary>
  <p><strong>Catatan:</strong> Pada kipas industri yang dipasang pada penyangga lentur, sudut fasa menyatakan keterlambatan perpindahan terhadap gaya harmonik penggerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan sudut fasa dengan mempertahankan kuadran yang benar untuk setiap nilai rasio frekuensi.</p>
  <h4>Poin bahasan</h4><p>['Rasio frekuensi didefinisikan sebagai r = ω/ω_n, dengan ω sebagai frekuensi sudut gaya dan ω_n sebagai frekuensi alami tak teredam.', 'Untuk sistem dengan redaman ζ, sudut fasa lag adalah φ = atan2(2ζr, 1 − r²).', 'Fungsi atan2 menggunakan kedua argumennya untuk memilih kuadran, sehingga hasilnya tetap tepat ketika 1 − r² bernilai negatif.']</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut fasa φ adalah sudut keterlambatan respons perpindahan harmonik terhadap gaya eksitasi. Untuk ζ positif dan r positif, nilainya berada di antara 0° dan 180°.</p>
  <h4>Rumus &amp; prosedur</h4><p>['ω_n = √(k/m)', 'r = ω/ω_n', 'φ = atan2(2ζr, 1 − r²)']</p>
  <h4>Contoh &amp; latihan</h4><p>Kipas bermassa 10 kg ditopang kekakuan k = 40.000 N/m dan memiliki ζ = 0,10. Frekuensi alaminya ω_n = √(40.000/10) = 63,246 rad/s. Pada ω = 50 rad/s, r = 50/63,246 = 0,791. Maka φ = atan2(0,158; 0,375) ≈ 22,9°.</p>
  <h4>Batas Cakupan</h4><p>Rumus ini mengasumsikan sistem satu derajat kebebasan linear dengan redaman viskos dan eksitasi harmonik tunak. Fasa yang terukur dapat berbeda apabila terdapat kelambatan sensor atau sistem kendali.</p>
  <h4>Keterkaitan</h4><p>Nilai fasa yang dihitung menjadi dasar untuk memahami perubahan respons ketika frekuensi eksitasi mendekati frekuensi alami.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan atan dari rasio biasa tanpa memeriksa tanda kedua komponen dapat menghasilkan sudut pada kuadran yang keliru, terutama ketika r lebih dari 1.</p>
  <p><strong>Sumber:</strong> Rao (2018)</p>
  </details>
  <details>
  <summary><h3>B. Sudut Fasa Tepat 90 Derajat pada r = 1</h3></summary>
  <p><strong>Catatan:</strong> Pada meja uji kompresor, kondisi r = 1 membuat komponen kekakuan dinamis saling meniadakan, sehingga respons perpindahan tertinggal 90° dari gaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alasan sudut fasa mencapai 90° tepat pada rasio frekuensi satu untuk sistem dengan redaman positif.</p>
  <h4>Poin bahasan</h4><p>['Saat r = 1, komponen 1 − r² pada argumen kedua atan2 menjadi nol.', 'Jika ζ positif, komponen 2ζr tetap positif pada r = 1.', 'Karena itu, φ = atan2(2ζ, 0) = 90°.']</p>
  <h4>Definisi &amp; notasi</h4><p>Resonansi dalam konteks ini adalah kondisi frekuensi eksitasi sama dengan frekuensi alami tak teredam, yaitu ω = ω_n. Pada kondisi tersebut, respons perpindahan tertinggal seperempat siklus dari gaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>['r = 1', 'φ = atan2(2ζ, 0) = 90°']</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kompresor dengan m = 5 kg dan k = 50.000 N/m, ω_n = √(50.000/5) = 100 rad/s. Jika ζ = 0,08 dan gaya bekerja pada ω = 100 rad/s, maka r = 1 dan φ = atan2(0,16; 0) = 90°.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan tepat 90° berlaku pada model linear ideal ketika frekuensi eksitasi sama dengan ω_n dan redaman positif. Pada pengukuran, ketidakpastian frekuensi dan fasa dapat menyebabkan nilai yang tercatat menyimpang.</p>
  <h4>Keterkaitan</h4><p>Titik fasa 90° dapat dipakai sebagai penanda frekuensi alami, tetapi perlu dibaca bersama kondisi pengujian dan karakteristik sistem.</p>
  <h4>Kesalahan umum</h4><p>Menganggap amplitudo harus tak terhingga pada r = 1. Redaman positif membatasi amplitudo, meskipun sudut fasa tetap 90° dalam model ideal.</p>
  <p><strong>Sumber:</strong> Inman (2014)</p>
  </details>
  <details>
  <summary><h3>C. Kemiringan Kurva Fasa di Sekitar Resonansi</h3></summary>
  <p><strong>Catatan:</strong> Pada pompa sentrifugal dengan redaman rendah, perubahan kecil frekuensi putar di sekitar resonansi dapat menggeser fasa secara tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan tingkat redaman dengan laju perubahan sudut fasa terhadap rasio frekuensi.</p>
  <h4>Poin bahasan</h4><p>['Turunan fasa terhadap r menunjukkan kemiringan kurva fasa.', 'Pada r = 1, kemiringan berbanding terbalik dengan ζ.', 'Redaman yang lebih kecil menghasilkan transisi fasa yang lebih curam di sekitar resonansi.']</p>
  <h4>Definisi &amp; notasi</h4><p>Kemiringan kurva fasa adalah perubahan φ per perubahan r. Turunan dinyatakan dalam radian per satuan rasio frekuensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>['dφ/dr = 2ζ(1 + r²) / [(1 − r²)² + (2ζr)²]', 'Pada r = 1: dφ/dr = 1/ζ rad per satuan r']</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa dengan ζ = 0,05 memiliki kemiringan fasa pada r = 1 sebesar 1/0,05 = 20 rad per satuan r. Dalam derajat, nilainya 20 × 180/π ≈ 1.146° per satuan r. Angka ini adalah kemiringan lokal, bukan perubahan fasa untuk seluruh rentang frekuensi.</p>
  <h4>Batas Cakupan</h4><p>Turunan tersebut berlaku untuk model satu derajat kebebasan linear dengan ζ konstan. Nilai kemiringan lokal tidak dapat langsung dianggap sebagai perubahan fasa pada rentang r yang lebar.</p>
  <h4>Keterkaitan</h4><p>Kemiringan yang curam membantu menjelaskan mengapa resolusi pengukuran frekuensi dan fasa penting saat menguji mesin dengan redaman rendah.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kemiringan besar dengan amplitudo besar. Kemiringan fasa dan magnifikasi amplitudo merupakan besaran berbeda, walaupun keduanya berubah di sekitar resonansi.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998)</p>
  </details>
  <details>
  <summary><h3>D. Perilaku Asimtotik Fasa pada r jauh kurang dari 1 dan r jauh lebih dari 1</h3></summary>
  <p><strong>Catatan:</strong> Pada alat ukur berpegas, respons frekuensi rendah hampir sefasa dengan gaya, sedangkan respons jauh di atas frekuensi alami mendekati keterlambatan setengah siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan pendekatan sudut fasa pada kedua ujung rentang rasio frekuensi.</p>
  <h4>Poin bahasan</h4><p>['Untuk r jauh kurang dari 1, sudut fasa kecil dan mendekati 2ζr rad.', 'Untuk r jauh lebih dari 1, sudut fasa mendekati π rad, dengan pendekatan π − 2ζ/r.', 'Kedua pendekatan merupakan hasil limit dan bukan pengganti rumus atan2 pada daerah transisi.']</p>
  <h4>Definisi &amp; notasi</h4><p>Perilaku asimtotik adalah pendekatan respons ketika r mendekati nilai yang sangat kecil atau sangat besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>['r jauh kurang dari 1: φ ≈ 2ζr rad', 'r jauh lebih dari 1: φ ≈ π − 2ζ/r rad']</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk alat ukur dengan ζ = 0,20 pada r = 0,10, pendekatan frekuensi rendah memberi φ ≈ 2(0,20)(0,10) = 0,040 rad ≈ 2,29°. Rumus atan2 memberi atan2(0,040; 0,990) ≈ 2,31°. Pada r = 10 dengan ζ = 0,10, pendekatan frekuensi tinggi memberi φ ≈ π − 0,020 = 3,122 rad ≈ 178,85°; rumus atan2 memberi atan2(2; −99) ≈ 178,84°.</p>
  <h4>Batas Cakupan</h4><p>Akurasi pendekatan menurun ketika r tidak cukup jauh dari 0 atau 1, dan rumus frekuensi tinggi juga mengandaikan r jauh lebih besar dari 1.</p>
  <h4>Keterkaitan</h4><p>Dua limit ini menyediakan pemeriksaan kewajaran terhadap hasil perhitungan atau pengukuran fasa pada rentang frekuensi ekstrem.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pendekatan 2ζr untuk r di atas resonansi atau pendekatan π − 2ζ/r ketika r masih dekat satu.</p>
  <p><strong>Sumber:</strong> Kelly (2012)</p>
  </details>
  <details>
  <summary><h3>E. Pemanfaatan Fasa 90° untuk Identifikasi Frekuensi Alami</h3></summary>
  <p><strong>Catatan:</strong> Dalam pengujian motor listrik, pencatatan gaya eksitasi dan perpindahan rangka dapat mengungkap frekuensi alami melalui perpotongan fasa 90°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prosedur menggunakan perubahan fasa untuk memperkirakan frekuensi alami sistem.</p>
  <h4>Poin bahasan</h4><p>['Ukur fasa antara gaya harmonik dan perpindahan ketika frekuensi eksitasi dinaikkan atau diturunkan secara bertahap.', 'Frekuensi ketika fasa mencapai 90° menjadi perkiraan ω_n untuk model satu derajat kebebasan linear.', 'Bandingkan hasil fasa dengan estimasi dari massa dan kekakuan atau dengan kurva respons amplitudo.']</p>
  <h4>Definisi &amp; notasi</h4><p>Identifikasi frekuensi alami berbasis fasa adalah penentuan ω_n dari frekuensi eksitasi saat respons perpindahan tertinggal 90° terhadap gaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>['Pada φ = 90°: r = 1', 'ω_n ≈ ω pada titik fasa 90°', 'f_n = ω_n/(2π)']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada uji rangka motor dengan m = 2 kg dan k = 20.000 N/m, perhitungan memberi ω_n = √(20.000/2) = 100 rad/s. Frekuensi ekuivalennya f_n = 100/(2π) ≈ 15,92 Hz. Jika pengukuran fasa mencapai 90° pada sekitar 15,92 Hz, hasil itu konsisten dengan estimasi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Metode memerlukan acuan fasa yang andal, eksitasi harmonik yang diketahui, dan respons yang cukup dekat dengan model linear. Kelambatan instrumen, redaman nonviskos, atau banyak mode dapat menggeser atau mengaburkan titik 90°.</p>
  <h4>Keterkaitan</h4><p>Identifikasi melalui fasa melengkapi pengamatan amplitudo karena perubahan fasa tetap informatif meskipun puncak amplitudo melebar akibat redaman.</p>
  <h4>Kesalahan umum</h4><p>Mengambil fasa perpindahan terhadap sinyal sensor tanpa mengoreksi keterlambatan sensor dan pengolah data, lalu menyebut titiknya sebagai frekuensi alami.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Respon Transien Plus Tunak dan Peluruhan Solusi Homogen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas solusi total x(t) = x_h(t) + x_p(t) serta penentuan konstanta homogen dari syarat awal pada sistem teredam yang digerakkan.</p>
  <details>
  <summary><h3>A. Superposisi Solusi Homogen dan Partikular</h3></summary>
  <p><strong>Catatan:</strong> Pada pompa sentrifugal yang baru dinyalakan, perpindahan total merupakan penjumlahan respon akibat kondisi awal dan respon akibat gaya periodik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa gerak sistem teredam dengan gaya harmonik terdiri atas komponen homogen dan komponen partikular.</p>
  <h4>Poin bahasan</h4><p>['Untuk sistem m ẍ + c ẋ + kx = F₀ cos(ωt), solusi umum ditulis x(t) = x_h(t) + x_p(t).', 'Komponen homogen x_h memenuhi persamaan tanpa gaya luar dan meluruh karena redaman.', 'Komponen partikular x_p adalah respon terhadap gaya harmonik yang tetap berlangsung selama eksitasi diberikan.']</p>
  <h4>Definisi &amp; notasi</h4><p>Respon total adalah perpindahan fisik sistem yang diperoleh dengan menjumlahkan respon bebas akibat kondisi awal dan respon paksa akibat gaya luar.</p>
  <h4>Rumus &amp; prosedur</h4><p>x(t) = e^(−ζω_n t)[C cos(ω_d t) + D sin(ω_d t)] + X cos(ωt − φ); ω_n = √(k/m); ω_d = ω_n√(1 − ζ²); ζ = c/(2mω_n); X = (F₀/k)/√[(1 − r²)² + (2ζr)²]; r = ω/ω_n; φ = atan2(2ζr, 1 − r²)</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa memiliki m = 20 kg, k = 200.000 N/m, c = 800 N·s/m, F₀ = 1.000 N, dan ω = 80 rad/s. Diperoleh ω_n = 100 rad/s, ζ = 0,2, r = 0,8, M(r) = 1/√0,232 ≈ 2,076, φ ≈ 41,6°, dan X = (1.000/200.000) × 2,076 ≈ 0,01038 m. Jadi x_p(t) ≈ 0,01038 cos(80t − 41,6°) m, sedangkan x_h(t) ditentukan oleh kondisi awal.</p>
  <h4>Batas Cakupan</h4><p>Bentuk solusi ini mengasumsikan sistem linier dengan parameter konstan, redaman viskos, dan gaya harmonik tunggal.</p>
  <h4>Keterkaitan</h4><p>Setelah x_p diketahui, konstanta C dan D harus ditentukan agar jumlah kedua komponen memenuhi perpindahan dan kecepatan awal.</p>
  <h4>Kesalahan umum</h4><p>Menganggap x_p sebagai satu-satunya gerak sejak t = 0 mengabaikan pengaruh kondisi awal pompa.</p>
  <p><strong>Sumber:</strong> Rao (2018)</p>
  </details>
  <details>
  <summary><h3>B. Penentuan Konstanta Syarat Awal Setelah Memasukkan x_p(t)</h3></summary>
  <p><strong>Catatan:</strong> Pada kipas ventilasi yang mulai berputar, konstanta bagian homogen harus dihitung setelah kontribusi perpindahan dan kecepatan dari respon partikular dikurangkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan cara menerapkan syarat awal pada solusi total, bukan hanya pada bagian homogen.</p>
  <h4>Poin bahasan</h4><p>['Gunakan bentuk x_p(t) = X cos(ωt − φ) dan x_h(t) = e^(−at)[C cos(ω_d t) + D sin(ω_d t)], dengan a = ζω_n.', 'Substitusi t = 0 ke x(0) menghasilkan C = x₀ − X cos φ.', 'Turunkan solusi total terhadap waktu sebelum menerapkan v(0) = v₀ untuk menentukan D.']</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta C dan D adalah koefisien respon homogen yang nilainya menyesuaikan kondisi awal setelah respon partikular ikut diperhitungkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>C = x₀ − X cos φ; D = [v₀ − Xω sin φ + ζω_n C]/ω_d</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kipas, misalkan x_p(t) = 0,010 cos(10t − 30°) m, ζω_n = 2 s⁻¹, ω_d = 20 rad/s, x₀ = 0,004 m, dan v₀ = 0. Maka C = 0,004 − 0,010 cos 30° ≈ −0,004660 m. Karena Xω sin φ = 0,010 × 10 × 0,5 = 0,050 m, diperoleh D = [0 − 0,050 + 2(−0,004660)]/20 ≈ −0,002966 m.</p>
  <h4>Batas Cakupan</h4><p>Contoh memakai frekuensi teredam ω_d yang diberikan langsung; untuk model fisik tertentu nilainya harus konsisten dengan ω_n dan ζ.</p>
  <h4>Keterkaitan</h4><p>Nilai C dan D menentukan besar awal selubung transien yang kemudian meluruh selama operasi.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan C = x₀ tanpa mengurangkan X cos φ membuat perpindahan total pada t = 0 tidak sama dengan syarat awal.</p>
  <p><strong>Sumber:</strong> Inman (2014)</p>
  </details>
  <details>
  <summary><h3>C. Durasi Fase Transien Sebelum Respon Tunak Murni</h3></summary>
  <p><strong>Catatan:</strong> Pada poros mesin bubut yang mengalami perubahan kecepatan, transien berlangsung selama komponen akibat kondisi awal masih cukup besar untuk memengaruhi gerak terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan waktu yang diperlukan agar kontribusi homogen turun di bawah ambang praktis.</p>
  <h4>Poin bahasan</h4><p>['Selubung amplitudo respon homogen teredam berkurang menurut e^(−ζω_n t).', 'Durasi transien praktis ditentukan dengan memilih batas toleransi, misalnya 2% dari selubung awal.', 'Respon tunak murni hanya tercapai secara matematis pada waktu tak berhingga; dalam praktik digunakan ambang yang dapat diterima.']</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi transien adalah waktu sampai amplitudo komponen homogen mencapai batas kecil yang ditetapkan untuk keperluan pengukuran atau operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>A_h(t)/A_h(0) = e^(−ζω_n t); untuk rasio ε, t_ε = −ln(ε)/(ζω_n)</p>
  <h4>Contoh &amp; latihan</h4><p>Poros bubut memiliki ζ = 0,05 dan ω_n = 100 rad/s. Untuk ambang 2%, t_ε = −ln(0,02)/(0,05 × 100) = 3,912/5 ≈ 0,782 s.</p>
  <h4>Batas Cakupan</h4><p>Perkiraan ini berlaku untuk sistem underdamped dengan parameter tetap dan memakai selubung eksponensial, bukan nilai puncak sesaat.</p>
  <h4>Keterkaitan</h4><p>Sesudah transien cukup kecil, pengukuran amplitudo dan fase dapat dibandingkan langsung dengan solusi partikular.</p>
  <h4>Kesalahan umum</h4><p>Menyebut satu siklus sebagai durasi transien tanpa mempertimbangkan laju peluruhan ζ ω_n dapat menghasilkan estimasi waktu yang keliru.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998)</p>
  </details>
  <details>
  <summary><h3>D. Lonjakan Amplitudo Sesaat Selama Fase Transien</h3></summary>
  <p><strong>Catatan:</strong> Pada mesin pres hidraulik, komponen transien dapat searah dengan respon tunak pada saat tertentu sehingga perpindahan total sesaat melampaui amplitudo tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerangkan bagaimana penjumlahan dua komponen yang berbeda fase dapat menghasilkan puncak sesaat yang besar.</p>
  <h4>Poin bahasan</h4><p>['Puncak total bergantung pada amplitudo dan fase x_h serta x_p pada waktu yang sama.', 'Batas atas sederhana untuk perpindahan sesaat adalah jumlah magnitudo kedua komponen pada waktu tersebut.', 'Lonjakan transien tidak dengan sendirinya berarti amplitudo tunak telah berubah.']</p>
  <h4>Definisi &amp; notasi</h4><p>Lonjakan amplitudo sesaat adalah puncak respon total selama komponen homogen belum meluruh, yang dapat lebih besar daripada amplitudo respon partikular.</p>
  <h4>Rumus &amp; prosedur</h4><p>|x(t)| ≤ |x_h(t)| + |x_p(t)|; |x_h(t)| ≤ A_h(0)e^(−ζω_n t)</p>
  <h4>Contoh &amp; latihan</h4><p>Pada awal siklus mesin pres, misalkan besar komponen homogen 0,006 m dan komponen partikular 0,002 m, dengan fase keduanya searah pada t = 0. Maka perpindahan total saat itu adalah 0,006 + 0,002 = 0,008 m, empat kali amplitudo tunak 0,002 m. Nilai ini merupakan puncak awal untuk kondisi fase yang disebutkan, bukan prediksi puncak bagi semua kondisi awal.</p>
  <h4>Batas Cakupan</h4><p>Penjumlahan magnitudo memberi batas atas; puncak aktual bergantung pada fase relatif dan waktu pengamatan.</p>
  <h4>Keterkaitan</h4><p>Penilaian lonjakan perlu memakai konstanta kondisi awal dan laju peluruhan yang telah dibahas pada subbab sebelumnya.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa lonjakan awal adalah amplitudo tunak dapat menyebabkan evaluasi beban periodik yang berlebihan.</p>
  <p><strong>Sumber:</strong> Kelly (2012)</p>
  </details>
  <details>
  <summary><h3>E. Mengapa Analisa Tunak Cukup untuk Operasi Kontinu</h3></summary>
  <p><strong>Catatan:</strong> Pada turbin yang beroperasi lama pada putaran konstan, komponen akibat kondisi awal biasanya telah meluruh sehingga respon periodik menjadi dasar evaluasi operasi berkelanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alasan analisis tunak digunakan untuk menilai amplitudo dan fase selama operasi kontinu setelah masa transien.</p>
  <h4>Poin bahasan</h4><p>['Untuk ζ positif, komponen homogen berkurang eksponensial seiring waktu.', 'Pada kondisi operasi tetap, solusi partikular menggambarkan amplitudo dan keterlambatan fase terhadap gaya harmonik.', 'Analisis tunak tidak menggantikan pemeriksaan transien saat start-up, perubahan putaran, atau perubahan beban.']</p>
  <h4>Definisi &amp; notasi</h4><p>Respon tunak adalah bagian respon yang tersisa setelah kontribusi homogen menjadi dapat diabaikan menurut kriteria operasi atau pengukuran.</p>
  <h4>Rumus &amp; prosedur</h4><p>x_ss(t) = X cos(ωt − φ); X = (F₀/k)/√[(1 − r²)² + (2ζr)²]; φ = atan2(2ζr, 1 − r²)</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk turbin dengan parameter tetap dan redaman positif, rasio selubung transien terhadap nilai awal menjadi 0,02 setelah waktu t₂% = 3,912/(ζω_n). Setelah melewati waktu tersebut, jika toleransi 2% memadai dan putaran serta beban tidak berubah, X dan φ dari solusi tunak dapat digunakan untuk menilai getaran operasi kontinu.</p>
  <h4>Batas Cakupan</h4><p>Analisis tunak saja tidak memadai dekat perubahan kondisi operasi atau ketika komponen transien masih melampaui toleransi yang ditetapkan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menyatukan peluruhan solusi homogen dan penggunaan respon partikular untuk evaluasi mesin yang telah mencapai operasi berulang.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan analisis tunak untuk menilai puncak saat start-up mengabaikan kontribusi kondisi awal yang masih ada.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Eksponensial Kompleks dan Impedansi Mekanik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode aljabar kompleks F(t) = F_0 e^(iωt) dan konsep fungsi respon frekuensi H(iω) serta impedansi mekanik Z(iω).</p>
  <details>
  <summary><h3>A. Representasi Gaya Kompleks F₀ e^(iωt)</h3></summary>
  <p><strong>Catatan:</strong> Pada motor listrik dengan gaya periodik, notasi kompleks merangkum amplitudo dan fase dalam satu besaran fasor. Besaran fisik yang terukur tetap bagian real dari bentuk kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara merepresentasikan gaya harmonik dengan eksponensial kompleks dan menghubungkannya dengan gaya nyata.</p>
  <h4>Poin bahasan</h4><p>['Identitas e^(iθ) = cos θ + i sin θ menghubungkan eksponensial kompleks dengan fungsi sinus dan kosinus.', 'Untuk gaya F(t) = F₀ cos(ωt + φ), representasi kompleksnya adalah F₀ e^(iφ)e^(iωt), sedangkan gaya fisiknya merupakan bagian real.', 'F₀ menyatakan amplitudo, ω frekuensi sudut dalam rad/s, dan φ fase awal.']</p>
  <h4>Definisi &amp; notasi</h4><p>Fasor gaya adalah bilangan kompleks yang memuat amplitudo dan fase gaya harmonik tanpa menuliskan perubahan waktunya secara terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>['F(t) = Re{F₀ e^(iφ)e^(iωt)}', 'e^(iθ) = cos θ + i sin θ']</p>
  <h4>Contoh &amp; latihan</h4><p>Gaya pada dudukan motor dinyatakan sebagai F(t) = 120 cos(40t + 30°) N. Fasornya adalah 120e^(i30°) N, setara dengan 103,92 + i60 N. Dengan demikian, bentuk kompleks sepanjang waktu ialah (103,92 + i60)e^(i40t) N, dan bagian realnya kembali menjadi 120 cos(40t + 30°) N.</p>
  <h4>Batas Cakupan</h4><p>Eksponensial kompleks merupakan alat hitung; gaya yang diberikan pada struktur tetap besaran nyata. Konvensi tanda fase harus konsisten dalam seluruh analisis.</p>
  <h4>Keterkaitan</h4><p>Representasi fasor menjadi masukan untuk menghitung fungsi respons frekuensi pada sistem linear dengan parameter tetap.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bagian imajiner gaya sebagai gaya fisik tambahan, atau menghilangkan fase φ saat mengubah gaya sinusoidal menjadi fasor.</p>
  <p><strong>Sumber:</strong> Rao (2018)</p>
  </details>
  <details>
  <summary><h3>B. Fungsi Respon Frekuensi (Receptance) H(iω)</h3></summary>
  <p><strong>Catatan:</strong> Untuk meja uji bermassa dan berpegas yang menerima gaya harmonik, receptance menunjukkan perpindahan kompleks per satuan gaya pada frekuensi tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan makna receptance sebagai hubungan antara gaya harmonik dan respons perpindahan sistem.</p>
  <h4>Poin bahasan</h4><p>['Receptance bergantung pada massa, kekakuan, redaman, dan frekuensi pemaksaan.', 'Nilai mutlak H(iω) menyatakan amplitudo perpindahan per satuan gaya.', 'Sudut H(iω) menyatakan pergeseran fase perpindahan relatif terhadap gaya.']</p>
  <h4>Definisi &amp; notasi</h4><p>Receptance H(iω) adalah rasio fasor perpindahan terhadap fasor gaya pada frekuensi sudut ω.</p>
  <h4>Rumus &amp; prosedur</h4><p>['H(iω) = X/F = 1/(k − mω² + i cω)', '|H(iω)| = 1/√((k − mω²)² + (cω)²)', 'φₓ − φ_F = −atan2(cω, k − mω²)']</p>
  <h4>Contoh &amp; latihan</h4><p>Meja uji dimodelkan dengan m = 10 kg, k = 40.000 N/m, c = 200 N·s/m, dan ω = 50 rad/s. Penyebut receptance adalah 40.000 − 10(50²) + i(200)(50) = 15.000 + i10.000 N/m. Jadi |H| = 1/√(15.000² + 10.000²) ≈ 0,00005547 m/N dan sudutnya ≈ −33,69°. Untuk gaya beramplitudo 100 N, amplitudo perpindahan ≈ 0,005547 m.</p>
  <h4>Batas Cakupan</h4><p>Model ini mengasumsikan respons linear dan parameter sistem tidak berubah selama pengujian. Receptance tidak dengan sendirinya menunjukkan tegangan atau gaya internal.</p>
  <h4>Keterkaitan</h4><p>Receptance dapat dibalik atau dikalikan dengan iω untuk memperoleh besaran dinamik lain, termasuk kekakuan dinamik dan impedansi mekanik.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan receptance dengan perpindahan tanpa memperhitungkan besar gaya, atau mengabaikan fase ketika respons dibandingkan dengan masukan.</p>
  <p><strong>Sumber:</strong> Inman (2014)</p>
  </details>
  <details>
  <summary><h3>C. Impedansi Mekanik Z(iω) dan Kekakuan Dinamik</h3></summary>
  <p><strong>Catatan:</strong> Pada pompa yang dipasang di atas isolator, impedansi mekanik menghubungkan gaya dengan kecepatan, sedangkan kekakuan dinamik menghubungkan gaya dengan perpindahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan impedansi mekanik dari kekakuan dinamik serta menafsirkan bagian real dan imajinernya.</p>
  <h4>Poin bahasan</h4><p>['Dengan konvensi waktu e^(iωt), kecepatan fasor adalah iω kali fasor perpindahan.', 'Impedansi mekanik didefinisikan sebagai rasio fasor gaya terhadap fasor kecepatan.', 'Kekakuan dinamik adalah rasio fasor gaya terhadap fasor perpindahan dan sama dengan kebalikan receptance.']</p>
  <h4>Definisi &amp; notasi</h4><p>Impedansi mekanik Z(iω) adalah F/V, sedangkan kekakuan dinamik D(iω) adalah F/X untuk sistem harmonik.</p>
  <h4>Rumus &amp; prosedur</h4><p>['D(iω) = k − mω² + i cω', 'Z(iω) = F/V = D(iω)/(iω) = c + i(ωm − k/ω)', 'D(iω) = 1/H(iω)']</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa dengan m = 8 kg, k = 32.000 N/m, c = 160 N·s/m beroperasi pada ω = 40 rad/s. Kekakuan dinamiknya D = 32.000 − 8(40²) + i(160)(40) = 19.200 + i6.400 N/m. Impedansinya Z = 160 + i(40·8 − 32.000/40) = 160 − i480 N·s/m.</p>
  <h4>Batas Cakupan</h4><p>Bentuk rumus mengasumsikan sistem satu derajat kebebasan dengan parameter linear. Impedansi bergantung pada pilihan variabel kecepatan, sedangkan kekakuan dinamik menggunakan perpindahan.</p>
  <h4>Keterkaitan</h4><p>Kebalikan kekakuan dinamik adalah receptance. Impedansi juga membantu membandingkan respons sistem yang memiliki massa dan redaman berbeda.</p>
  <h4>Kesalahan umum</h4><p>Menyebut D(iω) sebagai impedansi tanpa menjelaskan bahwa besaran tersebut adalah gaya per perpindahan, atau salah menukar tanda suku reaktif akibat konvensi e^(iωt).</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998)</p>
  </details>
  <details>
  <summary><h3>D. Plot Nyquist (Bagian Real vs Imajiner H(iω))</h3></summary>
  <p><strong>Catatan:</strong> Pada pengujian dudukan kompresor, plot Nyquist receptance menggambarkan lintasan respons ketika frekuensi gaya disapu dari rendah ke tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara membaca plot Nyquist receptance melalui koordinat bagian real dan imajiner.</p>
  <h4>Poin bahasan</h4><p>['Setiap frekuensi menghasilkan satu titik dengan koordinat Re{H(iω)} dan Im{H(iω)}.', 'Urutan titik mengikuti arah kenaikan frekuensi dan membentuk lintasan kompleks.', 'Di sekitar resonansi, perubahan fase dan amplitudo tercermin dalam bentuk lintasan.']</p>
  <h4>Definisi &amp; notasi</h4><p>Plot Nyquist H(iω) adalah representasi grafis receptance kompleks dengan bagian real sebagai sumbu horizontal dan bagian imajiner sebagai sumbu vertikal.</p>
  <h4>Rumus &amp; prosedur</h4><p>['H(iω) = (k − mω² − i cω)/((k − mω²)² + (cω)²)', 'Sumbu horizontal = Re{H(iω)}', 'Sumbu vertikal = Im{H(iω)}']</p>
  <h4>Contoh &amp; latihan</h4><p>Dudukan kompresor dimodelkan dengan m = 2 kg, k = 2.000 N/m, dan c = 20 N·s/m. Frekuensi alaminya ωₙ = √(k/m) = √1.000 ≈ 31,62 rad/s. Pada ω = ωₙ, bagian real penyebut receptance bernilai nol dan cω ≈ 632,46 N/m. Karena itu H(iωₙ) = 1/(i632,46) ≈ −i0,001581 m/N. Titik Nyquist tersebut memiliki koordinat (0, −0,001581) m/N.</p>
  <h4>Batas Cakupan</h4><p>Lintasan yang dihitung dari model ideal tidak otomatis mencakup pengaruh kelonggaran, kekakuan nonlinier, atau derau pengukuran pada mesin nyata.</p>
  <h4>Keterkaitan</h4><p>Plot Nyquist melengkapi kurva amplitudo dan fase dengan menampilkan keduanya dalam satu bidang kompleks.</p>
  <h4>Kesalahan umum</h4><p>Membalik posisi sumbu real dan imajiner, atau mengabaikan arah perubahan frekuensi ketika menafsirkan lintasan.</p>
  <p><strong>Sumber:</strong> Kelly (2012)</p>
  </details>
  <details>
  <summary><h3>E. Keunggulan Metode Kompleks pada Gaya Bergeser Fasa</h3></summary>
  <p><strong>Catatan:</strong> Pada kompresor dengan dua gaya harmonik yang berbeda fase, metode kompleks memungkinkan penjumlahan gaya dan perhitungan respons dilakukan langsung pada fasor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan manfaat fasor untuk menangani gaya harmonik dengan fase berbeda pada frekuensi yang sama.</p>
  <h4>Poin bahasan</h4><p>['Fasor mempertahankan informasi amplitudo dan fase ketika beberapa gaya dijumlahkan.', 'Superposisi fasor lebih ringkas daripada mengembangkan setiap fungsi trigonometri secara terpisah.', 'Respons sistem diperoleh dengan mengalikan fasor gaya total dengan receptance.']</p>
  <h4>Definisi &amp; notasi</h4><p>Metode kompleks adalah analisis harmonik yang menggunakan fasor untuk melakukan operasi aljabar pada amplitudo dan fase, lalu mengambil bagian real untuk memperoleh respons fisik.</p>
  <h4>Rumus &amp; prosedur</h4><p>['F_total = ΣFⱼ', 'X = H(iω)F_total', 'x(t) = Re{X e^(iωt)}']</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kompresor memiliki m = 5 kg, k = 5.000 N/m, dan c = 50 N·s/m. Pada ω = 20 rad/s, dua gaya sefrekunsi memiliki fasor F₁ = 100∠0° N dan F₂ = 60∠90° N. Gaya totalnya 100 + i60 N, dengan amplitudo √(100² + 60²) ≈ 116,62 N dan fase ≈ 30,96°. Receptance memiliki penyebut 5.000 − 5(20²) + i(50)(20) = 3.000 + i1.000 N/m, sehingga |H| = 1/√10.000.000 ≈ 0,0003162 m/N dan sudutnya ≈ −18,43°. Amplitudo perpindahan ≈ 0,03688 m dengan fase ≈ 12,53° terhadap acuan gaya berfase nol.</p>
  <h4>Batas Cakupan</h4><p>Penjumlahan fasor langsung berlaku untuk komponen harmonik pada frekuensi yang sama. Komponen dengan frekuensi berbeda perlu dianalisis sebagai respons pada frekuensi masing-masing.</p>
  <h4>Keterkaitan</h4><p>Representasi gaya kompleks menjadi dasar superposisi, sedangkan receptance mengubah gaya total menjadi respons perpindahan.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan amplitudo 100 N dan 60 N secara langsung tanpa memperhitungkan selisih fase 90°.</p>
  <p><strong>Sumber:</strong> Rao (2018)</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Ketidakseimbangan Massa Berputar (Rotating Unbalance)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas mekanisme fisik gaya sentrifugal 1x RPM akibat massa eksentrik berputar dan persamaan geraknya.</p>
  <details>
  <summary><h3>A. Asal Gaya Eksitasi F_0 = m_e e ω²</h3></summary>
  <p><strong>Catatan:</strong> Pada kipas industri dengan massa kecil yang terpasang tidak tepat di sumbu, pusat massa rotor berputar mengikuti lintasan melingkar dan memerlukan percepatan sentripetal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana massa eksentrik menghasilkan gaya harmonik yang diteruskan ke rangka mesin.</p>
  <h4>Poin bahasan</h4><p>['m_e adalah massa eksentrik dalam kilogram.', 'e adalah jarak antara pusat massa massa eksentrik dan sumbu putar dalam meter.', 'ω adalah kecepatan sudut dalam radian per detik.', 'Gaya radial berputar bersama rotor; proyeksinya pada satu arah tetap berbentuk harmonik.']</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya eksitasi akibat ketidakseimbangan putar adalah gaya dinamis yang timbul karena pusat massa bagian berputar tidak berimpit dengan sumbu rotasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>F_0 = m_e e ω²</p>
  <h4>Contoh &amp; latihan</h4><p>Kipas memiliki massa eksentrik m_e = 0,020 kg dan eksentrisitas e = 0,003 m. Pada ω = 100 rad/s, amplitudo gaya adalah F_0 = 0,020 × 0,003 × 100² = 0,60 N.</p>
  <h4>Batas Cakupan</h4><p>Rumus ini menganggap m_e dan e tetap serta putaran konstan. Rumus tersebut menyatakan amplitudo gaya, bukan amplitudo getaran rangka.</p>
  <h4>Keterkaitan</h4><p>Nilai F_0 menjadi masukan gaya pada model gerak mesin dan menjadi dasar untuk menghitung respons getaran.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan RPM langsung sebagai ω tanpa konversi akan menghasilkan gaya yang keliru karena rumus memakai kecepatan sudut dalam radian per detik.</p>
  <p><strong>Sumber:</strong> Rao (2018)</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Gerak Mesin Bermassa Total m dengan Eksentrisitas</h3></summary>
  <p><strong>Catatan:</strong> Pada unit kompresor yang dipasang di atas isolator, massa rotor dan bagian mesin yang bergerak dapat direpresentasikan dalam model satu derajat kebebasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun persamaan gerak mesin dengan massa total m yang menerima eksitasi dari massa rotor eksentrik.</p>
  <h4>Poin bahasan</h4><p>['m menyatakan massa efektif sistem yang bergerak.', 'k dan c masing-masing menyatakan kekakuan dan redaman ekuivalen.', 'Gaya ketidakseimbangan pada arah ukur dapat ditulis sebagai gaya harmonik.', 'Massa eksentrik m_e merupakan sumber gaya dan tidak harus sama dengan massa total m.']</p>
  <h4>Definisi &amp; notasi</h4><p>Model satu derajat kebebasan menggambarkan perpindahan mesin x terhadap posisi setimbang melalui keseimbangan gaya inersia, redaman, kekakuan, dan eksitasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>m ẍ + c ẋ + kx = m_e e ω² cos(ωt)</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mesin dengan m = 10 kg, k = 40.000 N/m, c = 200 N·s/m, m_e = 0,10 kg, e = 0,010 m, dan ω = 20 rad/s, persamaannya adalah 10ẍ + 200ẋ + 40.000x = 0,40 cos(20t) N. Frekuensi alaminya ω_n = √(40.000/10) = 63,25 rad/s.</p>
  <h4>Batas Cakupan</h4><p>Model ini mengabaikan gerak translasi lain, kelenturan lokal, dan kopling antarsumbu. Untuk mesin dengan beberapa mode dominan, model satu derajat kebebasan mungkin tidak memadai.</p>
  <h4>Keterkaitan</h4><p>Persamaan gerak ini digunakan untuk memperoleh amplitudo tunak dan sudut fasa pada putaran tertentu.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan m dengan m_e dapat mengubah frekuensi alami dan prediksi respons karena keduanya mewakili besaran fisik yang berbeda.</p>
  <p><strong>Sumber:</strong> Inman (2014)</p>
  </details>
  <details>
  <summary><h3>C. Ketergantungan Kuadratik Gaya Eksitasi terhadap Putaran RPM</h3></summary>
  <p><strong>Catatan:</strong> Pada poros pompa sentrifugal, gaya ketidakseimbangan meningkat cepat ketika kecepatan operasi dinaikkan, walaupun massa dan eksentrisitas tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan perubahan RPM dengan perubahan amplitudo gaya eksitasi.</p>
  <h4>Poin bahasan</h4><p>['Kecepatan sudut berkaitan dengan putaran melalui ω = 2πN/60, dengan N dalam RPM.', 'Karena gaya sebanding dengan ω², penggandaan putaran membuat gaya menjadi empat kali lipat.', 'Perbandingan gaya pada dua putaran dapat dilakukan tanpa mengetahui nilai m_e dan e jika keduanya tetap.']</p>
  <h4>Definisi &amp; notasi</h4><p>Ketergantungan kuadratik berarti gaya berubah sebanding dengan kuadrat kecepatan sudut, bukan sebanding secara linear dengan RPM.</p>
  <h4>Rumus &amp; prosedur</h4><p>F_0 = m_e e (2πN/60)²; jika m_e dan e tetap, F_0 ∝ N²</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa memiliki m_e = 0,050 kg dan e = 0,002 m. Pada 900 RPM, ω = 2π × 900/60 = 30π ≈ 94,25 rad/s dan F_0 ≈ 0,887 N. Pada 1.800 RPM, ω = 60π ≈ 188,50 rad/s dan F_0 ≈ 3,55 N, yaitu sekitar empat kali gaya pada 900 RPM.</p>
  <h4>Batas Cakupan</h4><p>Hubungan kuadratik berlaku jika massa eksentrik dan eksentrisitas tidak berubah serta tidak ada perubahan signifikan pada kondisi rotor selama kenaikan putaran.</p>
  <h4>Keterkaitan</h4><p>Peningkatan gaya kuadratik dapat memperbesar risiko respons tinggi ketika putaran mendekati frekuensi alami sistem.</p>
  <h4>Kesalahan umum</h4><p>Menganggap gaya hanya naik dua kali saat RPM digandakan mengabaikan pangkat dua pada kecepatan sudut.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998)</p>
  </details>
  <details>
  <summary><h3>D. Respon Amplitudo Tunak Ketidakseimbangan Putar</h3></summary>
  <p><strong>Catatan:</strong> Pada motor listrik yang duduk di atas dudukan elastis, amplitudo getaran tunak ditentukan oleh besar gaya rotor, massa sistem, redaman, kekakuan, dan rasio putaran terhadap frekuensi alami.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung amplitudo perpindahan tunak yang dihasilkan gaya ketidakseimbangan putar.</p>
  <h4>Poin bahasan</h4><p>['Rasio frekuensi didefinisikan sebagai r = ω/ω_n.', 'Faktor pembesaran dinamis memperhitungkan pengaruh rasio frekuensi dan redaman.', 'Amplitudo perpindahan tunak diperoleh dari amplitudo gaya dikalikan faktor respons dinamis dan dibagi kekakuan.']</p>
  <h4>Definisi &amp; notasi</h4><p>Respon amplitudo tunak adalah amplitudo perpindahan setelah transien awal mereda dan sistem bergetar pada frekuensi eksitasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_n = √(k/m); ζ = c/(2mω_n); r = ω/ω_n; M(r) = 1/√((1 − r²)² + (2ζr)²); X = (F_0/k)M(r)</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem dengan m = 20 kg, k = 80.000 N/m, ζ = 0,05, m_e = 0,10 kg, e = 0,005 m, dan ω = 60 rad/s memiliki ω_n = √(80.000/20) = 63,25 rad/s dan r ≈ 0,9487. Gaya F_0 = 0,10 × 0,005 × 60² = 1,80 N. Faktor M ≈ 7,26, sehingga X = (1,80/80.000) × 7,26 ≈ 0,000163 m atau 0,163 mm.</p>
  <h4>Batas Cakupan</h4><p>Rumus amplitudo ini berlaku untuk model linier satu derajat kebebasan pada keadaan tunak. Nilai dekat resonansi sangat peka terhadap redaman dan perubahan parameter.</p>
  <h4>Keterkaitan</h4><p>Amplitudo yang dihitung dapat dipakai untuk memperkirakan perpindahan dudukan dan menilai kebutuhan isolasi atau penyeimbangan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan F_0/k saja sebagai amplitudo pada semua putaran mengabaikan faktor pembesaran dinamis M(r).</p>
  <p><strong>Sumber:</strong> Rao (2018)</p>
  </details>
  <details>
  <summary><h3>E. Sudut Fasa Ketidakseimbangan antara Titik Berat dan Simpangan</h3></summary>
  <p><strong>Catatan:</strong> Pada rotor blower yang beroperasi di bawah frekuensi alaminya, simpangan rangka tidak selalu searah dengan posisi sudut titik berat rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan sudut antara gaya dari massa eksentrik dan simpangan tunak mesin.</p>
  <h4>Poin bahasan</h4><p>['Gaya ketidakseimbangan memiliki arah yang mengikuti posisi sudut massa eksentrik.', 'Simpangan tunak tertinggal terhadap gaya sebesar sudut fasa φ pada konvensi respons harmonik yang digunakan.', 'Sudut fasa berubah terhadap rasio frekuensi dan redaman.']</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut fasa φ adalah keterlambatan sudut simpangan terhadap gaya harmonik eksitasi dalam respons tunak.</p>
  <h4>Rumus &amp; prosedur</h4><p>φ = atan2(2ζr, 1 − r²); jika θ adalah sudut posisi massa eksentrik, sudut simpangan adalah θ − φ</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk blower dengan ω_n = 50 rad/s, ω = 40 rad/s, dan ζ = 0,10, diperoleh r = 0,80. Sudut fasanya φ = atan2(0,16; 0,36) ≈ 23,96°. Jika massa eksentrik berada pada θ = 60°, arah simpangan tunak adalah sekitar 36,04° menurut konvensi sudut tersebut.</p>
  <h4>Batas Cakupan</h4><p>Hubungan sudut ini berlaku untuk respons linier harmonik satu derajat kebebasan. Pengukuran lapangan dapat memakai referensi sudut dan tanda fasa yang berbeda.</p>
  <h4>Keterkaitan</h4><p>Fasa membantu membedakan respons di bawah dan di atas resonansi serta membandingkan posisi sudut rotor dengan gerak rangka.</p>
  <h4>Kesalahan umum</h4><p>Menganggap simpangan selalu segaris dengan titik berat mengabaikan keterlambatan fasa akibat redaman dan dinamika sistem.</p>
  <p><strong>Sumber:</strong> Kelly (2012)</p>
  </details>
  <details>
  <summary><h3>F. Batas Cakupan Mekanisme 1x RPM vs Spektrum Lapangan Buku 35</h3></summary>
  <p><strong>Catatan:</strong> Pada inspeksi gearbox konveyor, komponen 1x RPM dapat muncul akibat ketidakseimbangan, tetapi spektrum lapangan juga dapat memuat komponen dari sumber mekanis lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas penggunaan model ketidakseimbangan putar saat menafsirkan spektrum getaran lapangan.</p>
  <h4>Poin bahasan</h4><p>['Mekanisme ketidakseimbangan sederhana umumnya menghasilkan gaya utama pada frekuensi putar 1x RPM.', 'Spektrum mesin nyata dapat memuat harmonik, frekuensi mesh, frekuensi bantalan, modulasi, dan komponen dari kelonggaran atau ketidakselarasan.', 'Satu puncak 1x RPM tidak cukup untuk memastikan akar penyebab tanpa konteks operasi dan pemeriksaan lain.']</p>
  <h4>Definisi &amp; notasi</h4><p>Komponen 1x RPM adalah komponen getaran yang frekuensinya sama dengan frekuensi putar poros. Model massa eksentrik menjelaskan mekanisme gaya pada frekuensi tersebut, bukan seluruh isi spektrum mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>f_1x = N/60; ω = 2πf_1x</p>
  <h4>Contoh &amp; latihan</h4><p>Poros konveyor berputar pada 1.200 RPM memiliki f_1x = 1.200/60 = 20 Hz dan ω = 2π × 20 ≈ 125,66 rad/s. Puncak pada 20 Hz konsisten dengan frekuensi putar, tetapi identifikasi ketidakseimbangan tetap perlu dibandingkan dengan fasa, arah ukur, kondisi beban, dan komponen spektrum lain.</p>
  <h4>Batas Cakupan</h4><p>Uraian ini membatasi pembahasan pada gaya harmonik akibat massa eksentrik. Interpretasi spektrum lapangan yang lebih luas memerlukan data mesin dan metode diagnostik tambahan sebagaimana cakupan Buku 35.</p>
  <h4>Keterkaitan</h4><p>Model pada subbab sebelumnya memprediksi respons terhadap gaya 1x RPM; subbab ini mencegah hasil model dianggap sebagai penjelasan tunggal bagi seluruh spektrum.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa setiap puncak 1x RPM pasti disebabkan ketidakseimbangan dapat mengabaikan mekanisme lain yang menghasilkan energi pada frekuensi yang sama.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Amplitudo Tak Berdimensi (m·X)/(m_e·e) dan Kecepatan Kritis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kurva tak berdimensi (m·X)/(m_e·e), perilaku pada r >> 1 menuju nilai 1, serta kecepatan kritis poros.</p>
  <details>
  <summary><h3>A. Rasio Tak Berdimensi (m X)/(m_e e) = r²/√((1-r²)² + (2ζr)²)</h3></summary>
  <p><strong>Catatan:</strong> Pada rotor kipas industri dengan massa tak seimbang, rasio tersebut membandingkan amplitudo getaran poros dengan skala eksentrisitas yang dibobotkan oleh rasio massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pengaruh rasio frekuensi dan redaman terhadap amplitudo respons akibat ketidakseimbangan berputar.</p>
  <h4>Poin bahasan</h4><p>['Rasio frekuensi didefinisikan sebagai r = ω/ω_n.', 'Besaran tak berdimensi M(r) = mX/(m_e e) menggambarkan amplifikasi relatif respons.', 'Redaman ζ mengatur besar penyebut dan memengaruhi amplitudo di sekitar resonansi.']</p>
  <h4>Definisi &amp; notasi</h4><p>m adalah massa total yang bergetar dalam kg, X adalah amplitudo perpindahan dalam m, m_e adalah massa tak seimbang dalam kg, e adalah eksentrisitas dalam m, ω adalah frekuensi putar dalam rad/s, dan ω_n adalah frekuensi alami tak teredam dalam rad/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>M(r) = mX/(m_e e) = r²/√((1-r²)² + (2ζr)²); ω_n = √(k/m); ζ = c/(2mω_n).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kipas dengan m = 20 kg, m_e = 0,2 kg, e = 0,005 m, k = 200.000 N/m, dan c = 200 N·s/m, diperoleh ω_n = √(200.000/20) = 100 rad/s dan ζ = 200/(2·20·100) = 0,05. Pada ω = 80 rad/s, r = 0,8. Maka M = 0,64/√(0,36² + 0,08²) = 0,64/√0,136 ≈ 1,735. Amplitudo poros X = M·m_e·e/m ≈ 1,735·0,2·0,005/20 = 0,00008675 m.</p>
  <h4>Batas Cakupan</h4><p>Model mengasumsikan getaran satu derajat kebebasan, respons harmonik keadaan tunak, dan sifat linier pada pegas serta peredam.</p>
  <h4>Keterkaitan</h4><p>Rasio ini menjadi dasar untuk menafsirkan perubahan amplitudo saat kecepatan putar bergerak melintasi frekuensi alami.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan M dengan X; M adalah rasio tak berdimensi, sedangkan X memiliki satuan panjang.</p>
  <p><strong>Sumber:</strong> Rao (2018)</p>
  </details>
  <details>
  <summary><h3>B. Asimtot (m X)/(m_e e) → 1 pada Kecepatan Tinggi r jauh lebih besar dari 1</h3></summary>
  <p><strong>Catatan:</strong> Pada penggerak pompa sentrifugal yang beroperasi jauh di atas frekuensi alaminya, rasio amplitudo mendekati satu karena suku r² mendominasi penyebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan makna batas kecepatan tinggi bagi amplitudo getaran akibat ketidakseimbangan.</p>
  <h4>Poin bahasan</h4><p>['Untuk r yang sangat besar, (1-r²)² mendekati r⁴.', 'Suku redaman tidak mengubah nilai limit rasio, meskipun dapat memengaruhi respons pada kecepatan terbatas.', 'Limit satu menunjukkan bahwa mX mendekati m_e e.']</p>
  <h4>Definisi &amp; notasi</h4><p>Asimtot kecepatan tinggi adalah nilai pendekatan respons saat rasio frekuensi meningkat tanpa batas dalam model linier.</p>
  <h4>Rumus &amp; prosedur</h4><p>lim saat r → ∞ dari M(r) = lim r²/√((1-r²)² + (2ζr)²) = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pompa dengan ζ = 0,05 pada r = 5, M = 25/√((1-25)² + (2·0,05·5)²) = 25/√(576 + 0,25) ≈ 1,0414. Nilai ini sudah dekat dengan limit satu, tetapi belum tepat sama.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan asimtotik tidak berarti semua mesin aman pada kecepatan tinggi; kekuatan poros, bantalan, dan batas operasi tetap harus diperiksa.</p>
  <h4>Keterkaitan</h4><p>Limit ini membantu memperkirakan skala gerak poros setelah mesin melewati daerah resonansi.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyatakan rasio tepat satu pada kecepatan terbatas; nilai satu hanya merupakan limit ideal saat r menuju tak hingga.</p>
  <p><strong>Sumber:</strong> Inman (2014)</p>
  </details>
  <details>
  <summary><h3>C. Lokasi Puncak Amplitudo r_peak = 1/√(1 - 2ζ²) (lebih dari 1)</h3></summary>
  <p><strong>Catatan:</strong> Pada rotor ventilator dengan redaman ringan, puncak amplitudo perpindahan akibat ketidakseimbangan muncul sedikit di atas rasio frekuensi satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan lokasi puncak kurva amplitudo dan menjelaskan syarat berlakunya persamaan.</p>
  <h4>Poin bahasan</h4><p>['Rasio lokasi puncak meningkat ketika redaman bertambah selama syarat keberlakuan masih terpenuhi.', 'Persamaan puncak memerlukan ζ² kurang dari 1/2.', 'Untuk redaman positif yang memenuhi syarat tersebut, r_peak lebih dari 1.']</p>
  <h4>Definisi &amp; notasi</h4><p>r_peak adalah rasio frekuensi ketika amplitudo perpindahan akibat ketidakseimbangan mencapai maksimum pada model satu derajat kebebasan.</p>
  <h4>Rumus &amp; prosedur</h4><p>r_peak = 1/√(1 - 2ζ²), berlaku untuk 0 ≤ ζ² kurang dari 1/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ventilator dengan ζ = 0,2, r_peak = 1/√(1 - 2·0,2²) = 1/√0,92 ≈ 1,0426. Jadi puncak perpindahan terjadi sekitar 4,26 persen di atas frekuensi alami.</p>
  <h4>Batas Cakupan</h4><p>Persamaan ini menentukan lokasi puncak amplitudo perpindahan, bukan lokasi puncak semua jenis respons atau gaya transmisi.</p>
  <h4>Keterkaitan</h4><p>Lokasi puncak memberi petunjuk bahwa kecepatan resonansi maksimum perpindahan tidak selalu tepat sama dengan ω_n.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggunakan rumus ini tanpa memeriksa syarat ζ² kurang dari 1/2; di luar syarat itu, puncak yang dinyatakan rumus tidak berlaku.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998)</p>
  </details>
  <details>
  <summary><h3>D. Kecepatan Kritis Pertama Poros Berputar (ω_cr = ω_n)</h3></summary>
  <p><strong>Catatan:</strong> Pada poros mesin tekstil, kecepatan kritis pertama mengacu pada kondisi ketika frekuensi putar bertemu frekuensi alami lentur yang relevan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan frekuensi alami poros dengan kecepatan putar kritis pertama.</p>
  <h4>Poin bahasan</h4><p>['Dalam model sederhana, kondisi kritis pertama dinyatakan ω_cr = ω_n.', 'Frekuensi alami ditentukan oleh kekakuan efektif dan massa efektif sistem.', 'Kecepatan sudut dapat dikonversi ke putaran per menit untuk kebutuhan operasi.']</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan kritis pertama adalah kecepatan putar saat eksitasi sinkron satu kali per putaran berimpit dengan frekuensi alami pertama yang ditinjau.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_cr = ω_n = √(k/m); n_cr = 60ω_cr/(2π) dalam putaran per menit.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk poros tekstil dengan massa efektif m = 12 kg dan kekakuan efektif k = 120.000 N/m, ω_n = √(120.000/12) = 100 rad/s. Maka ω_cr = 100 rad/s dan n_cr = 60·100/(2π) ≈ 954,93 putaran per menit.</p>
  <h4>Batas Cakupan</h4><p>Kesetaraan ini berlaku pada pendekatan model linier sederhana; sistem poros nyata dapat memiliki beberapa mode, kondisi tumpuan, dan efek giroskopik.</p>
  <h4>Keterkaitan</h4><p>Kecepatan kritis menandai wilayah yang perlu dianalisis cermat terhadap amplitudo dan batas operasi mesin.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap kecepatan kritis sebagai satu-satunya frekuensi alami pada poros yang memiliki banyak mode lentur.</p>
  <p><strong>Sumber:</strong> Kelly (2012)</p>
  </details>
  <details>
  <summary><h3>E. Inversi Pusat Massa di Atas Kecepatan Kritis (Self-Centering)</h3></summary>
  <p><strong>Catatan:</strong> Pada rotor generator yang berputar jauh di atas kecepatan kritis, respons poros berlawanan fase dengan gaya ketidakseimbangan sehingga pusat massa rotor mendekati sumbu putar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perubahan fase respons dan makna fisik pemusatan diri pada kecepatan superkritis.</p>
  <h4>Poin bahasan</h4><p>['Di atas kecepatan kritis, respons perpindahan mendekati beda fase π terhadap gaya eksitasi harmonik.', 'Dalam pendekatan kecepatan tinggi, simpangan pusat geometris rotor mendekati arah yang mengurangi eksentrisitas pusat massa terhadap sumbu putar.', 'Pemusatan diri adalah gambaran dinamis, bukan jaminan bahwa getaran atau beban bantalan menjadi nol.']</p>
  <h4>Definisi &amp; notasi</h4><p>Self-centering adalah kecenderungan pusat massa rotor mendekati sumbu putar pada operasi superkritis akibat hubungan fase antara gerak poros dan ketidakseimbangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>φ = atan2(2ζr, 1-r²); untuk r jauh lebih besar dari 1, φ mendekati π dan M(r) mendekati 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk rotor generator dengan m = 10 kg, m_e = 0,1 kg, e = 0,002 m, ω_n = 100 rad/s, ζ = 0,03, dan ω = 400 rad/s, diperoleh r = 4. Rasio M = 16/√((-15)² + 0,24²) = 16/√225,0576 ≈ 1,0665. Amplitudo X = M·m_e·e/m ≈ 0,00002133 m. Fase φ = atan2(0,24, -15) ≈ 3,1256 rad atau 179,08°, mendekati π.</p>
  <h4>Batas Cakupan</h4><p>Pemusatan diri tidak menghilangkan risiko akibat fleksibilitas poros, ketidakseimbangan tersisa, ketidaklinieran, atau batas kekuatan komponen.</p>
  <h4>Keterkaitan</h4><p>Fenomena ini melengkapi pemahaman tentang asimtot amplitudo dan perubahan fase setelah rotor melewati kecepatan kritis.</p>
  <h4>Kesalahan umum</h4><p>Jangan menafsirkan self-centering sebagai kondisi rotor bebas getaran; amplitudo tetap dapat terukur dan sistem tetap memerlukan pemantauan.</p>
  <p><strong>Sumber:</strong> Rao (2018)</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Eksitasi Gerak Tumpuan (Base Excitation) dan Rasio X/Y</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas sistem 1-DOF yang digerakkan oleh getaran lantai atau jalan y(t) = Y sin(ωt) serta rasio perpindahan mutlak X/Y.</p>
  <details>
  <summary><h3>A. Persamaan Gerak Sistem dengan Tumpuan Bergerak y(t)</h3></summary>
  <p><strong>Catatan:</strong> Pada dudukan kompresor yang bergetar, perpindahan massa perlu dibedakan dari perpindahan relatif terhadap rangka mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun persamaan gerak ketika tumpuan bergerak sebagai fungsi waktu y(t).</p>
  <h4>Poin bahasan</h4><p>['Misalkan x(t) adalah perpindahan mutlak massa terhadap acuan diam, sedangkan z(t) = x(t) − y(t) adalah perpindahan massa relatif terhadap tumpuan.', 'Pegas dan peredam merespons gerak relatif, sehingga gaya pemulihnya masing-masing adalah −kz dan −cż.', 'Persamaan gerak dalam koordinat relatif adalah mz̈ + cż + kz = −mÿ.', 'Untuk tumpuan harmonik y(t) = Y cos(ωt), gaya inersia ekuivalen pada koordinat relatif memiliki amplitudo mω²Y.']</p>
  <h4>Definisi &amp; notasi</h4><p>Base excitation adalah eksitasi yang diberikan melalui gerak tumpuan, bukan melalui gaya luar langsung pada massa.</p>
  <h4>Rumus &amp; prosedur</h4><p>['z = x − y', 'mz̈ + cż + kz = −mÿ', 'ωₙ = √(k/m)', 'ζ = c/(2mωₙ)']</p>
  <h4>Contoh &amp; latihan</h4><p>Dudukan kompresor memiliki m = 2 kg, k = 200 N/m, dan c = 4 N·s/m. Tumpuan bergerak y(t) = 0,01 cos(8t) m. Diperoleh ωₙ = √(200/2) = 10 rad/s dan ζ = 4/(2·2·10) = 0,1. Persamaan relatifnya adalah 2z̈ + 4ż + 200z = 1,28 cos(8t) N, sebab −mÿ = mω²Y cos(ωt).</p>
  <h4>Batas Cakupan</h4><p>Model satu derajat kebebasan ini mengasumsikan pegas dan peredam linear serta tumpuan bergerak dengan gerak harmonik yang diketahui.</p>
  <h4>Keterkaitan</h4><p>Persamaan koordinat relatif menjadi dasar untuk memperoleh rasio perpindahan mutlak massa terhadap perpindahan tumpuan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan mẍ + cẋ + kx = 0 mengabaikan gerak tumpuan dan tidak mewakili base excitation.</p>
  <p><strong>Sumber:</strong> Rao (2018)</p>
  </details>
  <details>
  <summary><h3>B. Penurunan Rasio Perpindahan Mutlak T_d = X/Y</h3></summary>
  <p><strong>Catatan:</strong> Pada unit pompa yang dipasang di atas fondasi berosilasi, rasio X/Y menunjukkan seberapa besar gerak mesin dibandingkan gerak fondasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rasio amplitudo perpindahan mutlak massa terhadap amplitudo perpindahan tumpuan.</p>
  <h4>Poin bahasan</h4><p>['Untuk masukan harmonik, fungsi transfer kompleks dari gerak tumpuan ke gerak massa mutlak adalah (1 + i2ζr)/(1 − r² + i2ζr).', 'Nilai mutlak fungsi transfer menghasilkan rasio perpindahan T_d.', 'Pada resonansi r = 1, rasio bergantung kuat pada redaman dan tidak tak hingga jika ζ bernilai positif.']</p>
  <h4>Definisi &amp; notasi</h4><p>T_d adalah rasio amplitudo perpindahan mutlak massa X terhadap amplitudo perpindahan tumpuan Y, dengan r = ω/ωₙ.</p>
  <h4>Rumus &amp; prosedur</h4><p>['T_d = X/Y', 'T_d = √[(1 + (2ζr)²)/((1 − r²)² + (2ζr)²)]', 'r = ω/ωₙ']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin yang diuji di meja getar, r = 1 dan ζ = 0,1. Jika Y = 2 mm, maka T_d = √(1 + 0,2²)/0,2 = √1,04/0,2 ≈ 5,099. Dengan demikian X = T_dY ≈ 10,198 mm.</p>
  <h4>Batas Cakupan</h4><p>Rasio ini berlaku untuk respons tunak harmonik sistem linear satu derajat kebebasan; respons transien awal tidak tercakup.</p>
  <h4>Keterkaitan</h4><p>Besaran T_d juga menjadi pengali amplitudo untuk menentukan percepatan mutlak massa pada frekuensi eksitasi yang sama.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rasio base excitation selalu sama dengan rasio gaya harmonik dapat menghasilkan rumus yang keliru karena pembilangnya berbeda.</p>
  <p><strong>Sumber:</strong> Inman (2014)</p>
  </details>
  <details>
  <summary><h3>C. Sudut Fasa Respon Mutlak terhadap Gerak Tumpuan</h3></summary>
  <p><strong>Catatan:</strong> Pada rangka generator yang bergerak periodik, sudut fasa menjelaskan apakah badan generator bergerak searah atau berlawanan dengan rangkanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan sudut fasa perpindahan mutlak massa relatif terhadap perpindahan tumpuan.</p>
  <h4>Poin bahasan</h4><p>['Sudut fasa diperoleh dari argumen fungsi transfer kompleks gerak tumpuan ke gerak massa.', 'Penggunaan fungsi atan2 mempertahankan kuadran yang benar ketika bagian real penyebut bernilai negatif.', 'Fasa respons berubah terhadap rasio frekuensi dan redaman.']</p>
  <h4>Definisi &amp; notasi</h4><p>φ adalah sudut fasa respons mutlak x(t) relatif terhadap tumpuan y(t), dengan konvensi x(t) = X cos(ωt + φ) saat y(t) = Y cos(ωt).</p>
  <h4>Rumus &amp; prosedur</h4><p>['H = (1 + i2ζr)/(1 − r² + i2ζr)', 'φ = atan2(2ζr, 1) − atan2(2ζr, 1 − r²)']</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk rangka generator dengan r = 2 dan ζ = 0,2, sudut pembilang adalah atan2(0,8; 1) ≈ 38,66°. Sudut penyebut adalah atan2(0,8; −3) ≈ 165,07°. Maka φ ≈ −126,41°, sehingga respons massa tertinggal terhadap gerak tumpuan menurut konvensi yang digunakan.</p>
  <h4>Batas Cakupan</h4><p>Sudut fasa bergantung pada definisi tanda dan acuan waktu; hasil harus dilaporkan bersama konvensi respons yang dipakai.</p>
  <h4>Keterkaitan</h4><p>Sudut fasa melengkapi rasio amplitudo T_d untuk membentuk respons harmonik mutlak secara kompleks.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kedua sudut hanya dengan arctan dari rasio bagian imajiner terhadap real dapat salah kuadran.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998)</p>
  </details>
  <details>
  <summary><h3>D. Percepatan Mutlak yang Dirasakan Massa (ω² X)</h3></summary>
  <p><strong>Catatan:</strong> Pada kabin instrumen yang dipasang di atas landasan bergetar, percepatan massa menentukan tingkat gerak dinamis yang dialami komponen sensitif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan amplitudo perpindahan mutlak dengan amplitudo percepatan mutlak pada respons harmonik.</p>
  <h4>Poin bahasan</h4><p>['Untuk x(t) = X cos(ωt + φ), percepatan mutlak adalah ẍ(t) = −ω²X cos(ωt + φ).', 'Amplitudo percepatan mutlak adalah ω²X.', 'Jika amplitudo tumpuan Y diketahui, amplitudo percepatan dapat dihitung menggunakan T_d.']</p>
  <h4>Definisi &amp; notasi</h4><p>Percepatan mutlak adalah turunan kedua perpindahan massa terhadap acuan diam, bukan terhadap tumpuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>['A = ω²X', 'A = ω²T_dY']</p>
  <h4>Contoh &amp; latihan</h4><p>Landasan instrumen bergerak pada ω = 10 rad/s dengan Y = 0,001 m. Untuk r = 0,5 dan ζ = 0,1, T_d = √1,01/√0,5725 ≈ 1,328. Maka X ≈ 0,001328 m dan amplitudo percepatan mutlak A = 10²·0,001328 ≈ 0,1328 m/s².</p>
  <h4>Batas Cakupan</h4><p>Hubungan A = ω²X berlaku untuk komponen harmonik tunak; untuk gerak nonharmonik, percepatan harus dihitung dengan mendiferensialkan x(t).</p>
  <h4>Keterkaitan</h4><p>Nilai percepatan ini merupakan masukan penting saat mengevaluasi beban dinamis pada instrumen dan dudukannya.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan percepatan relatif z̈ sebagai pengganti percepatan mutlak ẍ mengabaikan percepatan tumpuan.</p>
  <p><strong>Sumber:</strong> Kelly (2012)</p>
  </details>
  <details>
  <summary><h3>E. Titik Potong Semua Kurva Redaman tepat di r = √2</h3></summary>
  <p><strong>Catatan:</strong> Pada analisis dudukan kipas industri, titik potong kurva membantu membandingkan pengaruh variasi redaman di atas frekuensi alami.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa semua kurva rasio perpindahan untuk berbagai nilai redaman berpotongan pada r = √2.</p>
  <h4>Poin bahasan</h4><p>['Kuadrat rasio perpindahan memuat suku redaman yang sama pada pembilang dan penyebut.', 'Saat r² = 2, bagian tanpa redaman pada penyebut bernilai (1 − 2)² = 1.', 'Karena pembilang dan penyebut menjadi sama, T_d bernilai satu untuk setiap ζ.']</p>
  <h4>Definisi &amp; notasi</h4><p>Titik potong universal adalah kondisi rasio frekuensi yang menghasilkan nilai T_d sama untuk semua nilai redaman dalam model ini.</p>
  <h4>Rumus &amp; prosedur</h4><p>['T_d² = [1 + 4ζ²r²]/[(1 − r²)² + 4ζ²r²]', 'Jika r = √2, maka T_d² = (1 + 8ζ²)/(1 + 8ζ²) = 1', 'T_d = 1']</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kipas dengan r = √2, ambil dua kurva, ζ = 0,1 dan ζ = 0,5. Pada ζ = 0,1, T_d² = 1,08/1,08 = 1. Pada ζ = 0,5, T_d² = 3/3 = 1. Kedua kurva memberikan T_d = 1.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan titik potong berlaku pada rasio perpindahan sistem linear satu derajat kebebasan dengan redaman viskos.</p>
  <h4>Keterkaitan</h4><p>Titik ini menjadi batas antara kecenderungan redaman mengurangi dan meningkatkan transmisi perpindahan.</p>
  <h4>Kesalahan umum</h4><p>Mengira titik potong terjadi pada r = 1 karena resonansi; nilai universal untuk rasio perpindahan base excitation justru berada pada r = √2.</p>
  <p><strong>Sumber:</strong> Rao (2018)</p>
  </details>
  <details>
  <summary><h3>F. Efek Negatif Redaman Berlebih saat r lebih besar dari √2 pada Base Excitation</h3></summary>
  <p><strong>Catatan:</strong> Pada isolator mesin pendingin yang beroperasi jauh di atas frekuensi alaminya, penambahan redaman dapat meningkatkan gerak yang diteruskan dari fondasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa redaman yang lebih besar dapat menaikkan rasio perpindahan ketika r lebih besar dari √2.</p>
  <h4>Poin bahasan</h4><p>['Untuk r tetap, perubahan T_d² terhadap ζ² memiliki tanda yang ditentukan oleh r²(r² − 2).', 'Jika r lebih besar dari √2, turunan tersebut positif, sehingga kenaikan redaman menaikkan T_d.', 'Efek ini tidak berarti redaman selalu merugikan; redaman tetap membantu membatasi respons di sekitar resonansi.']</p>
  <h4>Definisi &amp; notasi</h4><p>Efek negatif redaman berlebih adalah kenaikan transmisi perpindahan akibat peningkatan ζ pada wilayah r lebih besar dari √2.</p>
  <h4>Rumus &amp; prosedur</h4><p>['∂(T_d²)/∂(ζ²) = 4r²[(1 − r²)² − 1]/[(1 − r²)² + 4ζ²r²]²', '(1 − r²)² − 1 = r²(r² − 2)', 'Jika r lebih besar dari √2, maka ∂(T_d²)/∂(ζ²) lebih besar dari 0']</p>
  <h4>Contoh &amp; latihan</h4><p>Isolator mesin pendingin beroperasi pada r = 2. Untuk ζ = 0,1, T_d = √1,16/√10,6 ≈ 0,331. Untuk ζ = 0,5, T_d = √5/√13 ≈ 0,620. Pada rasio frekuensi yang sama, redaman lebih tinggi menaikkan rasio perpindahan.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini mengasumsikan r tetap dan sistem linear; perubahan karakteristik isolator atau frekuensi operasi dapat mengubah hasil praktis.</p>
  <h4>Keterkaitan</h4><p>Efek ini mengikuti sifat kurva setelah titik potong universal pada r = √2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penambahan redaman selalu memperbaiki isolasi getaran mengabaikan wilayah frekuensi operasi di atas r = √2.</p>
  <p><strong>Sumber:</strong> Inman (2014)</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Perpindahan Relatif Z = X - Y dan Instrumen Ukur Getaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas koordinat relatif z = x - y pada eksitasi tumpuan dan penerapannya pada prinsip kerja seismometer serta akselerometer.</p>
  <details>
  <summary><h3>A. Transformasi ODE ke Koordinat Relatif z = x - y</h3></summary>
  <p><strong>Catatan:</strong> Pada dudukan motor yang bergerak akibat gelombang lantai, koordinat relatif memisahkan gerak massa dari gerak alas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan gerak massa dalam koordinat relatif terhadap alas.</p>
  <h4>Poin bahasan</h4><p>['Misalkan x adalah perpindahan absolut massa dan y adalah perpindahan alas.', 'Perpindahan relatif didefinisikan sebagai z = x - y, sehingga x = z + y.', 'Gaya pegas dan peredam bergantung pada gerak relatif, yaitu z dan ż.']</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sistem satu derajat kebebasan dengan massa m, kekakuan k, dan redaman viskos c, persamaan gerak akibat eksitasi alas adalah mẍ + c(ẋ - ẏ) + k(x - y) = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>['Dengan x = z + y, maka ẍ = z̈ + ÿ.', 'Persamaan koordinat relatif: mz̈ + cż + kz = -mÿ.', 'Untuk y = Y cos(ωt), amplitudo gaya inersia ekuivalen adalah mω²Y.']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dudukan motor, m = 10 kg, k = 40.000 N/m, dan c = 400 N·s/m. Jika alas bergerak harmonik dengan ω = 20 rad/s, persamaan relatifnya menjadi 10z̈ + 400ż + 40.000z = -10ÿ. Frekuensi alami adalah ωₙ = √(k/m) = √4.000 = 63,25 rad/s.</p>
  <h4>Batas Cakupan</h4><p>Model ini mengasumsikan pegas linear, redaman viskos, dan gerak hanya pada satu arah.</p>
  <h4>Keterkaitan</h4><p>Persamaan relatif menjadi dasar untuk memperoleh amplitudo perpindahan relatif dan memahami sinyal instrumen yang dipasang pada alas bergerak.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengganti ẍ dengan z̈ saja; percepatan absolut massa tetap memuat percepatan alas ÿ.</p>
  <p><strong>Sumber:</strong> Rao (2018)</p>
  </details>
  <details>
  <summary><h3>B. Rasio Amplitudo Relatif Z/Y = r²/√((1-r²)² + (2ζr)²)</h3></summary>
  <p><strong>Catatan:</strong> Pada rangka mesin pengemas yang menerima getaran lantai, rasio Z/Y menunjukkan seberapa besar gerak internal sensor dibanding gerak rangka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan rasio amplitudo relatif untuk menilai respons sistem terhadap eksitasi alas harmonik.</p>
  <h4>Poin bahasan</h4><p>['Rasio frekuensi adalah r = ω/ωₙ.', 'Rasio redaman adalah ζ = c/(2mωₙ).', 'Amplitudo relatif dipengaruhi oleh frekuensi eksitasi dan redaman.']</p>
  <h4>Definisi &amp; notasi</h4><p>Z adalah amplitudo perpindahan relatif massa terhadap alas, sedangkan Y adalah amplitudo perpindahan alas.</p>
  <h4>Rumus &amp; prosedur</h4><p>['Z/Y = r²/√((1-r²)² + (2ζr)²).', 'Bentuk dimensionalnya adalah Z/Y = mω²/√((k-mω²)² + (cω)²).']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sensor di rangka mesin pengemas dengan r = 1 dan ζ = 0,2, diperoleh Z/Y = 1/√(0² + 0,4²) = 2,5. Artinya, amplitudo gerak relatif mencapai 2,5 kali amplitudo gerak alas pada kondisi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Rasio ini berlaku untuk respons tunak harmonik sistem linear; transien awal tidak tercakup.</p>
  <h4>Keterkaitan</h4><p>Nilai rasio membantu membedakan daerah operasi instrumen yang berfungsi sebagai pengukur perpindahan atau percepatan.</p>
  <h4>Kesalahan umum</h4><p>Jangan menafsirkan Z/Y sebagai rasio perpindahan absolut X/Y; keduanya merupakan besaran yang berbeda.</p>
  <p><strong>Sumber:</strong> Inman (2014)</p>
  </details>
  <details>
  <summary><h3>C. Prinsip Seismometer (Pengukur Perpindahan pada r jauh lebih besar dari 1)</h3></summary>
  <p><strong>Catatan:</strong> Seismometer pada fondasi terowongan memanfaatkan massa internal yang relatif tidak mengikuti gerak alas pada frekuensi eksitasi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kondisi ketika perpindahan relatif dapat mewakili perpindahan alas.</p>
  <h4>Poin bahasan</h4><p>['Pada r jauh lebih besar dari 1, suku r² mendominasi penyebut rasio amplitudo.', 'Rasio Z/Y mendekati satu.', 'Gerak relatif massa terhadap rumah instrumen berlawanan arah dengan gerak alas.']</p>
  <h4>Definisi &amp; notasi</h4><p>Seismometer adalah instrumen yang mengukur gerak relatif massa inersia terhadap rumah instrumen untuk memperkirakan perpindahan alas.</p>
  <h4>Rumus &amp; prosedur</h4><p>['Z/Y = r²/√((1-r²)² + (2ζr)²).', 'Untuk r jauh lebih besar dari 1, Z/Y ≈ 1.']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada seismometer di fondasi terowongan, ambil r = 5 dan ζ = 0,7. Maka Z/Y = 25/√((-24)² + 7²) = 25/√625 = 1. Dalam kondisi ideal tersebut, amplitudo relatif sama dengan amplitudo perpindahan alas.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan Z/Y ≈ 1 memerlukan frekuensi operasi yang jauh lebih tinggi daripada frekuensi alami; pada frekuensi mendekati ωₙ, koreksi redaman dan frekuensi menjadi penting.</p>
  <h4>Keterkaitan</h4><p>Prinsip ini menjadi pasangan dari akselerometer, yang bekerja pada daerah frekuensi jauh di bawah frekuensi alami.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa massa internal diam mutlak; yang mendekati adalah gerak massa terhadap kerangka inersial, sedangkan sinyal relatif berlawanan fase dengan gerak alas.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998)</p>
  </details>
  <details>
  <summary><h3>D. Prinsip Akselerometer (Pengukur Percepatan pada r jauh lebih kecil dari 1)</h3></summary>
  <p><strong>Catatan:</strong> Akselerometer pada rumah kompresor menggunakan defleksi kecil massa internal untuk merepresentasikan percepatan rangka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan hubungan antara perpindahan relatif massa dan percepatan alas pada frekuensi rendah.</p>
  <h4>Poin bahasan</h4><p>['Pada r jauh lebih kecil dari 1, penyebut rasio amplitudo mendekati satu.', 'Perpindahan relatif mendekati Y r².', 'Karena amplitudo percepatan alas adalah ω²Y, maka Z mendekati amplitudo percepatan dibagi ωₙ².']</p>
  <h4>Definisi &amp; notasi</h4><p>Akselerometer mekanis mengubah percepatan alas menjadi defleksi relatif massa yang ditahan oleh pegas dan peredam.</p>
  <h4>Rumus &amp; prosedur</h4><p>['Untuk r jauh lebih kecil dari 1, Z/Y ≈ r².', 'Z ≈ Yω²/ωₙ² = ÿ_amp/ωₙ².', 'Faktor koreksi amplitudo terhadap pendekatan ideal adalah 1/√((1-r²)² + (2ζr)²).']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada akselerometer rumah kompresor dengan r = 0,1 dan ζ = 0,7, Z/Y = 0,01/√(0,99² + 0,14²) = 0,01/√0,9997 ≈ 0,010002. Rasio ini mendekati r² = 0,01, sehingga defleksi relatif mengikuti percepatan alas setelah dikalibrasi dengan ωₙ².</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi memerlukan r jauh lebih kecil dari 1; pada frekuensi yang mendekati frekuensi alami, keluaran tidak lagi sebanding sederhana dengan percepatan.</p>
  <h4>Keterkaitan</h4><p>Kualitas pengukuran pada rentang frekuensi rendah dipengaruhi oleh pemilihan rasio redaman.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut Z sebagai percepatan; Z adalah perpindahan dan perlu dikalikan ωₙ² untuk menghubungkannya dengan amplitudo percepatan.</p>
  <p><strong>Sumber:</strong> Kelly (2012)</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan ζ ≈ 0,7 untuk Memperluas Pita Datar Akselerometer</h3></summary>
  <p><strong>Catatan:</strong> Pada akselerometer yang dipasang di bantalan turbin, redaman dipilih agar sensitivitas tetap relatif seragam sepanjang pita ukur yang diinginkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alasan rasio redaman sekitar 0,7 dapat memperluas daerah respons akselerometer yang mendekati datar.</p>
  <h4>Poin bahasan</h4><p>['Sensitivitas relatif terhadap percepatan ideal berbanding terbalik dengan √((1-r²)² + (2ζr)²).', 'Untuk ζ = 1/√2, suku orde r² pada kuadrat penyebut saling meniadakan.', 'Pembatalan tersebut mengurangi perubahan sensitivitas pada frekuensi rendah hingga menengah.']</p>
  <h4>Definisi &amp; notasi</h4><p>Pita datar adalah rentang frekuensi saat sensitivitas keluaran instrumen berubah sedikit terhadap nilai kalibrasinya.</p>
  <h4>Rumus &amp; prosedur</h4><p>['Sensitivitas ternormalisasi terhadap percepatan ideal: Hₐ = 1/√((1-r²)² + (2ζr)²).', 'Kuadrat penyebut adalah 1 + (4ζ² - 2)r² + r⁴.', 'Jika ζ = 1/√2 ≈ 0,707, maka 4ζ² - 2 = 0.']</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk akselerometer bantalan turbin dengan r = 0,5 dan ζ = 0,7, Hₐ = 1/√(0,75² + 0,70²) = 1/√1,0525 ≈ 0,975. Sensitivitasnya sekitar 97,5 persen dari nilai ideal frekuensi rendah pada titik tersebut.</p>
  <h4>Batas Cakupan</h4><p>Redaman sekitar 0,7 tidak membuat respons benar-benar datar pada semua frekuensi; efek r⁴ dan batas frekuensi instrumen tetap menentukan pita kalibrasi.</p>
  <h4>Keterkaitan</h4><p>Pemilihan redaman melengkapi prinsip akselerometer dengan mengendalikan perubahan respons di dalam pita operasi.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap ζ ≈ 0,7 menghilangkan resonansi atau menjamin akurasi tanpa batas; pemilihan ini hanya meratakan respons pada rentang yang sesuai.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Transmissibilitas Gaya T_F dan Syarat Isolasi Getaran (r lebih besar dari √2)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas rasio gaya yang diteruskan ke pondasi F_T/F_0 serta kondisi wajib r > √2 agar isolator efektif meredam gaya.</p>
  <details>
  <summary><h3>A. Definisi Gaya Diteruskan ke Pondasi F_T = √((kX)² + (cωX)²)</h3></summary>
  <p><strong>Catatan:</strong> Pada dudukan pompa sentrifugal, pegas dan peredam menyalurkan gaya ke pondasi secara bersamaan, tetapi komponen gaya keduanya berbeda fase.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan amplitudo gaya harmonik yang diteruskan ke pondasi dari amplitudo gerak mesin.</p>
  <h4>Poin bahasan</h4><p>['Komponen elastis memiliki amplitudo kX dan sefase dengan perpindahan.', 'Komponen viskos memiliki amplitudo cωX dan berbeda fase 90° dari perpindahan.', 'Penjumlahan fasor kedua komponen menghasilkan besar gaya diteruskan F_T.']</p>
  <h4>Definisi &amp; notasi</h4><p>F_T adalah amplitudo resultan gaya dinamis yang diterima pondasi. X adalah amplitudo perpindahan mesin, k kekakuan isolator, c koefisien redaman, dan ω frekuensi sudut eksitasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>F_T = √((kX)² + (cωX)²); T_F = F_T/F₀ = √(1 + (2ζr)²) / √((1 − r²)² + (2ζr)²), dengan r = ω/ω_n dan ω_n = √(k/m).</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa bermassa m = 20 kg ditopang isolator dengan k = 80.000 N/m dan c = 400 N·s/m. Untuk ω = 100 rad/s dan F₀ = 1.000 N, ω_n = √(80.000/20) = 63,246 rad/s, r = 1,581, dan ζ = 400/(2 × 20 × 63,246) = 0,1581. Maka X = (F₀/k)/√((1 − r²)² + (2ζr)²) = 0,007906 m. Gaya diteruskan F_T = √((80.000 × 0,007906)² + (400 × 100 × 0,007906)²) ≈ 707,1 N, sehingga T_F ≈ 0,7071.</p>
  <h4>Batas Cakupan</h4><p>Rumus amplitudo ini berlaku untuk sistem linear satu derajat kebebasan dalam keadaan tunak dengan eksitasi harmonik.</p>
  <h4>Keterkaitan</h4><p>Definisi F_T menjadi dasar untuk menilai rasio gaya diteruskan terhadap gaya eksitasi pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan kX dan cωX secara aritmetis mengabaikan beda fase dan menghasilkan amplitudo resultan yang keliru.</p>
  <p><strong>Sumber:</strong> Rao (2018)</p>
  </details>
  <details>
  <summary><h3>B. Kesamaan Rumus Transmissibilitas Gaya T_F dan Gerak X/Y</h3></summary>
  <p><strong>Catatan:</strong> Pada meja uji yang digerakkan oleh landasan bergetar, rasio perpindahan meja terhadap landasan memiliki bentuk matematis yang sama dengan rasio gaya pondasi terhadap gaya eksitasi pada sistem gaya harmonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kesamaan bentuk persamaan tanpa menyamakan jenis masukan maupun besaran keluarannya.</p>
  <h4>Poin bahasan</h4><p>['Transmissibilitas gaya membandingkan F_T dengan F₀ pada eksitasi gaya.', 'Transmissibilitas gerak membandingkan X dengan Y pada eksitasi gerak landasan.', 'Kesamaan bentuk terjadi karena respons kedua model ditentukan oleh rasio frekuensi dan rasio redaman.']</p>
  <h4>Definisi &amp; notasi</h4><p>T_F adalah rasio amplitudo gaya diteruskan terhadap gaya harmonik masukan, sedangkan X/Y adalah rasio amplitudo gerak massa terhadap gerak landasan.</p>
  <h4>Rumus &amp; prosedur</h4><p>T_F = √(1 + (2ζr)²) / √((1 − r²)² + (2ζr)²); X/Y = √(1 + (2ζr)²) / √((1 − r²)² + (2ζr)²).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada meja uji bermassa m = 50 kg dengan k = 200.000 N/m dan c = 1.000 N·s/m, ω_n = √(200.000/50) = 63,246 rad/s dan ζ = 1.000/(2 × 50 × 63,246) = 0,1581. Untuk ω = 126,491 rad/s, r = 2 dan 2ζr = 0,6325. Kedua rasio bernilai √(1 + 0,6325²)/√((1 − 2²)² + 0,6325²) = √1,4/√9,4 ≈ 0,3859. Nilai sama ini tidak berarti gaya dan gerak merupakan besaran fisik yang sama.</p>
  <h4>Batas Cakupan</h4><p>Kesamaan persamaan berlaku pada model linear ideal dengan redaman viskos dan satu derajat kebebasan; kondisi masukan dan interpretasi hasil tetap harus dibedakan.</p>
  <h4>Keterkaitan</h4><p>Bentuk rasio ini memudahkan penggunaan kurva transmissibilitas yang sama untuk memahami isolasi gaya maupun isolasi gerak.</p>
  <h4>Kesalahan umum</h4><p>Menganggap X/Y sebagai gaya diteruskan dapat menyebabkan satuan dan kondisi batas sistem tertukar.</p>
  <p><strong>Sumber:</strong> Inman (2014)</p>
  </details>
  <details>
  <summary><h3>C. Zona Amplifikasi r kurang dari √2 vs Zona Isolasi r lebih dari √2</h3></summary>
  <p><strong>Catatan:</strong> Pada dudukan kompresor, perpindahan frekuensi operasi dari dekat resonansi menuju frekuensi tinggi mengubah transmisi gaya dari penguatan menjadi pengurangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi batas rasio frekuensi yang memisahkan zona amplifikasi dan zona isolasi gaya.</p>
  <h4>Poin bahasan</h4><p>['Untuk redaman viskos positif, batas T_F = 1 berada pada r = √2.', 'Pada 0 ≤ r kurang dari √2, transmissibilitas gaya lebih besar dari satu.', 'Pada r lebih dari √2, transmissibilitas gaya kurang dari satu.']</p>
  <h4>Definisi &amp; notasi</h4><p>Zona amplifikasi adalah daerah ketika amplitudo gaya yang sampai ke pondasi melebihi amplitudo gaya eksitasi. Zona isolasi adalah daerah ketika gaya diteruskan lebih kecil daripada gaya eksitasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>T_F = √(1 + (2ζr)²) / √((1 − r²)² + (2ζr)²); T_F = 1 pada r = √2 untuk ζ positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Kompresor dengan rasio redaman ζ = 0,10 diuji pada dua rasio frekuensi. Pada r = 1, T_F = √1,04/√0,04 ≈ 5,099, sehingga terjadi amplifikasi. Pada r = 2,5, T_F = √1,25/√27,8125 ≈ 0,2120, sehingga terjadi isolasi. Perhitungan memakai rumus yang sama dan memperlihatkan peralihan terhadap batas √2.</p>
  <h4>Batas Cakupan</h4><p>Batas √2 menyatakan ambang transmissibilitas gaya pada model linear ideal, bukan jaminan bahwa seluruh getaran mesin atau respons lokal komponen juga terisolasi.</p>
  <h4>Keterkaitan</h4><p>Penentuan zona menjadi prasyarat untuk menghitung persentase efisiensi isolasi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan r = 1 sebagai batas isolasi keliru karena itu adalah rasio resonansi, bukan ambang T_F = 1.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998)</p>
  </details>
  <details>
  <summary><h3>D. Efisiensi Isolasi I = (1 − T_F) × 100%</h3></summary>
  <p><strong>Catatan:</strong> Pada genset cadangan rumah sakit, nilai efisiensi isolasi merangkum bagian gaya eksitasi yang tidak diteruskan ke struktur penyangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah transmissibilitas gaya menjadi persentase pengurangan gaya yang diterima pondasi.</p>
  <h4>Poin bahasan</h4><p>['I positif menunjukkan pengurangan gaya dibandingkan gaya eksitasi.', 'I sama dengan nol terjadi ketika T_F sama dengan satu.', 'I negatif menandakan amplifikasi, bukan isolasi.']</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi isolasi I adalah persentase pengurangan amplitudo gaya yang diteruskan, dengan acuan amplitudo gaya eksitasi F₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>I = (1 − T_F) × 100%; T_F = F_T/F₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Genset beroperasi pada r = 3 dengan ζ = 0,05. Maka T_F = √(1 + 0,3²)/√((1 − 9)² + 0,3²) = √1,09/√64,09 ≈ 0,1304. Efisiensi isolasinya I = (1 − 0,1304) × 100% ≈ 86,96%.</p>
  <h4>Batas Cakupan</h4><p>Persentase ini hanya membandingkan amplitudo gaya pada kondisi operasi dan model yang digunakan; nilai tersebut bukan persentase penurunan kebisingan atau percepatan di semua titik bangunan.</p>
  <h4>Keterkaitan</h4><p>Efisiensi target dapat dipakai untuk menetapkan kebutuhan rasio frekuensi dan defleksi statik isolator.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan I = T_F × 100% melaporkan persentase gaya yang diteruskan, bukan persentase gaya yang berhasil diisolasi.</p>
  <p><strong>Sumber:</strong> Kelly (2012)</p>
  </details>
  <details>
  <summary><h3>E. Menghitung Defleksi Statik Minimum untuk Target Isolasi</h3></summary>
  <p><strong>Catatan:</strong> Untuk dudukan kipas ventilasi berkecepatan tetap, defleksi statik membantu menghubungkan target transmissibilitas dengan kelenturan pegas yang dibutuhkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung defleksi statik minimum yang memenuhi batas transmissibilitas gaya yang ditentukan.</p>
  <h4>Poin bahasan</h4><p>['Tentukan target T_F dan rasio redaman isolator terlebih dahulu.', 'Cari rasio frekuensi minimum yang membuat T_F tidak melampaui target.', 'Hubungkan rasio frekuensi dengan defleksi statik melalui frekuensi eksitasi.']</p>
  <h4>Definisi &amp; notasi</h4><p>Defleksi statik δ_st adalah lendutan akibat berat mesin pada kekakuan penyangga, yaitu mg/k. Untuk sistem vertikal ideal, δ_st = g/ω_n².</p>
  <h4>Rumus &amp; prosedur</h4><p>T_F = √(1 + (2ζr)²) / √((1 − r²)² + (2ζr)²); δ_st = g/ω_n² = g r²/ω². Untuk nilai target T_F tertentu, r_min diperoleh dari persamaan transmissibilitas, lalu δ_st,min = g r_min²/ω².</p>
  <h4>Contoh &amp; latihan</h4><p>Kipas berputar pada 20 Hz, sehingga ω = 2π × 20 = 125,664 rad/s. Untuk ζ = 0,05 dan target T_F = 0,20, substitusi s = r² memberi 0,04s² − 0,0796s − 0,96 = 0. Akar positifnya s ≈ 5,995, sehingga r_min ≈ 2,448. Defleksi minimum δ_st = 9,81 × 5,995/(125,664²) ≈ 0,003723 m atau 3,72 mm. Pada nilai ini T_F ≈ 0,20.</p>
  <h4>Batas Cakupan</h4><p>Hasil mengasumsikan isolator linear, beban terdistribusi sesuai model satu derajat kebebasan, dan frekuensi putar tetap; batas langkah, kestabilan, serta beban kejut perlu diperiksa terpisah.</p>
  <h4>Keterkaitan</h4><p>Defleksi statik yang diperoleh menjadi spesifikasi awal untuk memilih kekakuan dan geometri isolator.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan frekuensi dalam hertz langsung sebagai ω tanpa faktor 2π menyebabkan defleksi hasil perhitungan terlalu besar.</p>
  <p><strong>Sumber:</strong> Rao (2018)</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan Kinerja Isolator Karet vs Pegas Baja pada r lebih dari 3</h3></summary>
  <p><strong>Catatan:</strong> Pada unit pendingin industri, perbandingan isolator karet dan pegas baja pada rasio frekuensi tinggi perlu mempertimbangkan redaman, kekakuan, batas langkah, serta kondisi pemasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan pengaruh rasio redaman terhadap transmissibilitas gaya pada r yang sama dan lebih dari tiga.</p>
  <h4>Poin bahasan</h4><p>['Karet umumnya menyediakan redaman material lebih besar, tetapi sifat dinamisnya dapat berubah terhadap suhu dan frekuensi.', 'Pegas baja dapat memiliki redaman intrinsik rendah dan memerlukan peredam tambahan bila respons resonansi perlu dikendalikan.', 'Pada r tinggi, redaman yang lebih besar tidak otomatis menghasilkan T_F lebih kecil.']</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan kinerja di sini memakai T_F sebagai ukuran gaya yang diteruskan, dengan r dan kondisi model dibuat sama agar pengaruh ζ dapat terlihat.</p>
  <h4>Rumus &amp; prosedur</h4><p>T_F = √(1 + (2ζr)²) / √((1 − r²)² + (2ζr)²).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada r = 4, model isolator karet dengan ζ = 0,15 menghasilkan T_F = √2,44/√226,44 ≈ 0,1038. Model pegas baja dengan ζ = 0,02 menghasilkan T_F = √1,0256/√225,0256 ≈ 0,0675. Dalam perbandingan ideal ini, pegas baja meneruskan gaya lebih kecil pada r tersebut; angka itu bukan jaminan bahwa sistem baja selalu lebih baik karena nilai aktual bergantung pada desain, redaman tambahan, beban, dan kondisi kerja.</p>
  <h4>Batas Cakupan</h4><p>Nilai redaman contoh adalah asumsi model untuk perbandingan, bukan nilai baku semua isolator karet atau pegas baja. Pemilihan akhir memerlukan data dinamis produk dan pemeriksaan resonansi saat start-up maupun shutdown.</p>
  <h4>Keterkaitan</h4><p>Hasil perbandingan melengkapi pemilihan isolator setelah target transmissibilitas dan defleksi statik ditentukan.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan isolator berkinerja terbaik hanya dari jenis material tanpa menyamakan r, beban, kekakuan, dan kondisi operasi dapat menyesatkan.</p>
  <p><strong>Sumber:</strong> Inman (2014)</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Gaya yang Diteruskan Melalui Pegas vs Peredam Secara Terpisah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan komponen gaya elastis k·X dan gaya redam c·ω·X yang berbeda fasa 90° saat diteruskan ke pondasi.</p>
  <details>
  <summary><h3>A. Komponen Gaya Pegas F_k = k·X dan Gaya Peredam F_c = c·ω·X</h3></summary>
  <p><strong>Catatan:</strong> Pada dudukan elastis pompa sentrifugal, gaya pegas dan gaya peredam dihitung dari amplitudo perpindahan relatif X antara mesin dan fondasi. Besaran k·X dan c·ω·X adalah amplitudo masing-masing komponen, bukan nilai sesaat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan kontribusi kekakuan dan redaman sebelum menentukan besar gaya dinamik yang diteruskan ke struktur.</p>
  <h4>Poin bahasan</h4><p>['Gaya pegas sebanding dengan kekakuan k dan amplitudo perpindahan relatif X.', 'Gaya peredam sebanding dengan koefisien redaman c, frekuensi sudut ω, dan X.', 'Satuan F_k dan F_c adalah newton jika k dinyatakan dalam N/m, c dalam N·s/m, ω dalam rad/s, dan X dalam m.']</p>
  <h4>Definisi &amp; notasi</h4><p>F_k adalah amplitudo gaya elastis, sedangkan F_c adalah amplitudo gaya redaman viskos. Dalam getaran harmonik, kecepatan relatif memiliki amplitudo ωX.</p>
  <h4>Rumus &amp; prosedur</h4><p>['F_k = k·X', 'F_c = c·ω·X', 'ω_n = √(k/m)', 'r = ω/ω_n']</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa bermassa 50 kg ditumpu pegas dengan k = 200.000 N/m dan peredam c = 1.000 N·s/m. Pada ω = 40 rad/s dan X = 0,002 m, diperoleh F_k = 200.000·0,002 = 400 N dan F_c = 1.000·40·0,002 = 80 N. Frekuensi alami ω_n = √(200.000/50) = √4.000 ≈ 63,25 rad/s, sehingga r ≈ 0,632.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ini menganggap pegas linear dan peredam viskos linear, serta menggunakan amplitudo gerak harmonik keadaan tunak. Untuk karet atau sambungan yang nonlinier, gaya dapat berubah terhadap amplitudo dan frekuensi.</p>
  <h4>Keterkaitan</h4><p>Kedua komponen menjadi masukan untuk perhitungan resultan gaya yang ditransmisikan pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghitung F_c sebagai c·X saja karena faktor ω diperlukan untuk mengubah amplitudo perpindahan menjadi amplitudo kecepatan.</p>
  <p><strong>Sumber:</strong> Rao (2018)</p>
  </details>
  <details>
  <summary><h3>B. Penjumlahan Ortogonal F_T = √(F_k² + F_c²) akibat Beda Fasa 90°</h3></summary>
  <p><strong>Catatan:</strong> Pada dudukan kipas ventilasi, komponen gaya pegas sefasa dengan perpindahan, sedangkan komponen redaman sefasa dengan kecepatan. Untuk gerak harmonik, kedua komponen itu berbeda fasa 90°, sehingga amplitudonya tidak dijumlahkan secara aritmetika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan amplitudo resultan gaya yang diteruskan dengan memperhitungkan beda fasa antara kontribusi pegas dan peredam.</p>
  <h4>Poin bahasan</h4><p>['Gaya pegas mencapai puncaknya ketika perpindahan mencapai puncak.', 'Gaya peredam mencapai puncaknya ketika kecepatan mencapai puncak.', 'Resultan amplitudo diperoleh melalui penjumlahan vektor ortogonal.']</p>
  <h4>Definisi &amp; notasi</h4><p>F_T adalah amplitudo resultan gaya yang diteruskan melalui elemen pegas dan peredam. Untuk gerak harmonik ideal, F_k dan F_c saling tegak lurus dalam representasi fasor.</p>
  <h4>Rumus &amp; prosedur</h4><p>['F_T = √(F_k² + F_c²)', 'F_T = X·√(k² + (c·ω)²)']</p>
  <h4>Contoh &amp; latihan</h4><p>Kipas ventilasi memiliki dudukan dengan k = 120.000 N/m dan c = 600 N·s/m. Pada ω = 50 rad/s dengan amplitudo perpindahan relatif X = 0,0015 m, F_k = 120.000·0,0015 = 180 N dan F_c = 600·50·0,0015 = 45 N. Karena beda fasanya 90°, F_T = √(180² + 45²) = √34.425 ≈ 185,54 N.</p>
  <h4>Batas Cakupan</h4><p>Hubungan ini berlaku untuk komponen harmonik pada frekuensi yang sama dan model linear. Jika gaya memiliki harmonik lain, setiap frekuensi perlu dianalisis terpisah.</p>
  <h4>Keterkaitan</h4><p>Besarnya F_T dapat digunakan untuk membandingkan kontribusi relatif pegas dan peredam, yang menjadi pokok bahasan subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan 180 N dan 45 N secara langsung menghasilkan 225 N, bukan amplitudo resultan yang benar untuk komponen dengan beda fasa 90°.</p>
  <p><strong>Sumber:</strong> Inman (2014)</p>
  </details>
  <details>
  <summary><h3>C. Dominasi Gaya Peredam pada Frekuensi Sangat Tinggi dengan r jauh lebih besar dari 1</h3></summary>
  <p><strong>Catatan:</strong> Pada isolator mesin pencetak berkecepatan tinggi, komponen redaman dapat melampaui komponen pegas karena amplitudo gaya peredam meningkat sebanding dengan ω untuk X yang sama. Dominasi tersebut ditentukan oleh rasio 2ζr, bukan hanya oleh pernyataan bahwa r jauh lebih besar dari 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kapan gaya peredam menjadi kontribusi utama terhadap gaya yang diteruskan pada frekuensi operasi tinggi.</p>
  <h4>Poin bahasan</h4><p>['Perbandingan komponen gaya adalah F_c/F_k = c·ω/k.', 'Dengan rasio redaman ζ dan rasio frekuensi r, perbandingan itu sama dengan 2ζr.', 'Gaya peredam dominan jika 2ζr jauh lebih besar dari 1, dengan asumsi X yang digunakan sama.']</p>
  <h4>Definisi &amp; notasi</h4><p>r adalah rasio frekuensi operasi terhadap frekuensi alami, sedangkan ζ adalah rasio redaman. Dominasi redaman mengacu pada perbandingan amplitudo komponen gaya, bukan otomatis pada penurunan atau kenaikan gaya total sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>['F_c/F_k = c·ω/k', 'F_c/F_k = 2ζr', 'ζ = c/(2mω_n)', 'ω_n = √(k/m)']</p>
  <h4>Contoh &amp; latihan</h4><p>Isolator pencetak bermassa 20 kg memiliki k = 80.000 N/m dan c = 400 N·s/m. Pada ω = 2.000 rad/s dan X = 0,0001 m, ω_n = √(80.000/20) = √4.000 ≈ 63,25 rad/s dan r ≈ 31,62. Diperoleh F_k = 80.000·0,0001 = 8 N serta F_c = 400·2.000·0,0001 = 80 N. Rasio 2ζr ≈ F_c/F_k = 10, sehingga komponen peredam sepuluh kali komponen pegas.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan dominasi berlaku untuk nilai X yang diberikan dan model peredam viskos. Dalam respons aktual, X juga berubah terhadap frekuensi; karena itu gaya total tidak dapat diperkirakan hanya dengan menaikkan ω sambil menganggap X selalu tetap.</p>
  <h4>Keterkaitan</h4><p>Perbedaan arah fasor komponen gaya pada kondisi ini juga memengaruhi sudut fasa gaya yang diteruskan, seperti dibahas pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap r jauh lebih besar dari 1 selalu menjamin redaman dominan adalah keliru jika ζ sangat kecil; periksa nilai 2ζr.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998)</p>
  </details>
  <details>
  <summary><h3>D. Sudut Fasa Gaya Teruskan terhadap Gaya Eksitasi</h3></summary>
  <p><strong>Catatan:</strong> Untuk meja uji motor yang menerima gaya harmonik, sudut fasa gaya pada fondasi tidak selalu sama dengan sudut fasa gaya eksitasi. Fasa tersebut ditentukan oleh respons massa serta gabungan gaya pegas dan redaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung beda fasa antara gaya yang diteruskan dan gaya eksitasi pada sistem satu derajat kebebasan.</p>
  <h4>Poin bahasan</h4><p>['Fasa respons perpindahan terhadap gaya eksitasi bergantung pada penyebut dinamik sistem.', 'Gaya yang diteruskan memiliki fasa fasor k + i·c·ω relatif terhadap perpindahan.', 'Sudut resultan diperoleh dari selisih fasa pembilang dan penyebut fungsi respons gaya.']</p>
  <h4>Definisi &amp; notasi</h4><p>θ_T adalah sudut fasa gaya yang diteruskan terhadap gaya eksitasi. Konvensi tanda di sini menyatakan sudut fasor gaya diteruskan dikurangi sudut fasor gaya eksitasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>['θ_T = atan2(c·ω, k) − atan2(c·ω, k − m·ω²)', '|F_T/F_0| = √(k² + (c·ω)²)/√((k − m·ω²)² + (c·ω)²)']</p>
  <h4>Contoh &amp; latihan</h4><p>Meja uji bermassa 10 kg memiliki k = 10.000 N/m dan c = 200 N·s/m. Pada ω = 20 rad/s, k − m·ω² = 10.000 − 10·20² = 6.000 N/m dan c·ω = 4.000 N/m. Maka θ_T = atan2(4.000, 10.000) − atan2(4.000, 6.000) ≈ 21,80° − 33,69° = −11,89°. Jika amplitudo gaya eksitasi F_0 = 100 N, rasio amplitudo gaya adalah √(10.000² + 4.000²)/√(6.000² + 4.000²) ≈ 1,493, sehingga amplitudo gaya diteruskan sekitar 149,3 N.</p>
  <h4>Batas Cakupan</h4><p>Persamaan mengasumsikan eksitasi gaya harmonik pada sistem linear dengan satu derajat kebebasan. Fungsi atan2 menjaga penentuan kuadran sudut saat k − m·ω² bernilai negatif.</p>
  <h4>Keterkaitan</h4><p>Sudut fasa dan amplitudo gaya yang diteruskan membantu menentukan bagaimana beban dinamik diterima oleh fondasi dan baut jangkar.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan arctan biasa tanpa memeriksa kuadran dapat memberikan sudut yang salah, khususnya ketika frekuensi operasi melampaui frekuensi alami.</p>
  <p><strong>Sumber:</strong> Kelly (2012)</p>
  </details>
  <details>
  <summary><h3>E. Implikasi Rancangan Bantalan terhadap Beban Dinamik Baut Jangkar</h3></summary>
  <p><strong>Catatan:</strong> Pada bantalan elastomer mesin kompresor, perubahan kekakuan dan redaman mengubah amplitudo serta fasa gaya yang sampai ke rangka. Beban pada baut jangkar karenanya perlu dinilai dari gaya resultan dan tata letak sambungan, bukan dari gaya pegas saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan karakteristik bantalan dengan estimasi beban harmonik yang diterima baut jangkar.</p>
  <h4>Poin bahasan</h4><p>['Gaya dinamik pada tumpuan berasal dari resultan kontribusi pegas dan peredam.', 'Pembagian beban ke baut bergantung pada kekakuan rangka, posisi baut, eksentrisitas gaya, dan kemungkinan momen.', 'Pemeriksaan rancangan perlu membedakan amplitudo dinamik dari prategang baut dan beban statik.']</p>
  <h4>Definisi &amp; notasi</h4><p>Beban dinamik baut jangkar adalah komponen gaya berubah-waktu yang diteruskan ke sambungan jangkar. Pembagian sama rata hanya merupakan pendekatan untuk susunan simetris dan pembebanan sentris.</p>
  <h4>Rumus &amp; prosedur</h4><p>['F_T = X·√(k² + (c·ω)²)', 'F_b ≈ F_T/n untuk pembagian ideal yang merata', 'F_b adalah amplitudo gaya dinamik per baut dan n adalah jumlah baut']</p>
  <h4>Contoh &amp; latihan</h4><p>Kompresor pada bantalan elastomer meneruskan amplitudo gaya resultan 1.200 N ke pelat dasar. Jika pelat ditahan oleh empat baut yang tersusun simetris, gaya bekerja sentris, dan pelat cukup kaku untuk membagi beban secara merata, estimasi amplitudo dinamik tiap baut adalah F_b ≈ 1.200/4 = 300 N. Nilai ini belum mencakup prategang, beban statik, momen, atau faktor keselamatan.</p>
  <h4>Batas Cakupan</h4><p>Pembagian merata tidak berlaku otomatis jika gaya eksentrik, pelat lentur, kekakuan baut berbeda, atau kontak pada bantalan tidak seragam. Rancangan akhir perlu memeriksa kombinasi gaya, momen, kelelahan, dan kondisi pemasangan.</p>
  <h4>Keterkaitan</h4><p>Estimasi beban jangkar menggunakan amplitudo gaya dan sudut fasanya; keduanya diperoleh dari analisis komponen gaya dan respons sistem pada subbab sebelumnya.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap baut selalu menerima seperempat gaya total dapat meremehkan beban baut yang berada dekat sisi dengan momen atau kekakuan lokal lebih besar.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Perancangan Isolator Getaran dan Kompromi Redaman pada r lebih besar dari √2</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi merancang sistem isolasi getaran mesin nyata dengan menyeimbangkan kebutuhan start-up dan operasi tunak.</p>
  <details>
  <summary><h3>A. Pemilihan Frekuensi Alami Target dari RPM Operasi Minimum</h3></summary>
  <p><strong>Catatan:</strong> Pada kompresor industri yang beroperasi paling lambat pada 900 rpm, frekuensi eksitasi minimum adalah 15 Hz. Agar isolasi mulai berlaku pada titik operasi minimum, frekuensi alami dudukan dipilih cukup rendah sehingga rasio frekuensi melampaui √2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan frekuensi alami target isolator berdasarkan batas putaran operasi terendah, lalu mengubah target tersebut menjadi kekakuan pegas.</p>
  <h4>Poin bahasan</h4><p>['Konversikan putaran minimum menjadi frekuensi dengan f = RPM/60.', 'Untuk awal wilayah isolasi, gunakan syarat f_n kurang dari f_min/√2.', 'Pilih frekuensi alami lebih rendah dari batas tersebut jika ruang dan defleksi yang tersedia memungkinkan.', 'Hitung kekakuan total dari k = mω_n², dengan ω_n = 2πf_n.']</p>
  <h4>Definisi &amp; notasi</h4><p>{'f_min': 'Frekuensi eksitasi terendah yang terjadi pada putaran operasi minimum.', 'f_n': 'Frekuensi alami sistem massa dan pegas.', 'r': 'Rasio frekuensi, yaitu ω/ω_n.'}</p>
  <h4>Rumus &amp; prosedur</h4><p>['f_min = RPM_min/60', 'ω_n = 2πf_n', 'f_n kurang dari f_min/√2', 'k = mω_n²', 'c = 2ζmω_n']</p>
  <h4>Contoh &amp; latihan</h4><p>Kompresor bermassa efektif 120 kg memiliki RPM_min = 900 rpm, sehingga f_min = 900/60 = 15 Hz. Dipilih f_n = 8 Hz, yang memenuhi 8 kurang dari 15/√2 ≈ 10,61 Hz. Maka ω_n = 2π(8) ≈ 50,265 rad/s, k = 120(50,265)² ≈ 303.200 N/m, dan untuk ζ = 0,08 diperoleh c = 2(0,08)(120)(50,265) ≈ 965 N·s/m. Pada putaran minimum, r = 15/8 = 1,875, lebih besar dari √2.</p>
  <h4>Batas Cakupan</h4><p>Penurunan f_n meningkatkan defleksi statik dan kebutuhan ruang. Perhitungan ini juga menganggap massa dan kekakuan isolator terdistribusi merata serta mengabaikan mode lokal rangka.</p>
  <h4>Keterkaitan</h4><p>Pemilihan f_n menentukan kekakuan yang digunakan dalam analisis kompromi redaman dan harus dilanjutkan dengan pemeriksaan defleksi statik.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan RPM sebagai frekuensi dalam hertz tanpa membaginya dengan 60 akan menghasilkan frekuensi alami target dan kekakuan yang keliru.</p>
  <p><strong>Sumber:</strong> Rao (2018)</p>
  </details>
  <details>
  <summary><h3>B. Dilema Redaman: Membantu Saat Resonansi (r=1), Merugikan Saat Isolasi (r lebih besar dari √2)</h3></summary>
  <p><strong>Catatan:</strong> Pada mesin uji getaran yang melewati resonansi ketika kecepatan dinaikkan, redaman membatasi respons di sekitar r = 1. Namun, setelah mesin bekerja jauh di atas frekuensi alami, penambahan redaman dapat meningkatkan gaya yang diteruskan ke fondasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan fungsi redaman dalam membatasi resonansi dengan pengaruhnya terhadap transmissibilitas di wilayah isolasi.</p>
  <h4>Poin bahasan</h4><p>['Pada r = 1, pembesaran respons perpindahan untuk model harmonik adalah M = 1/(2ζ).', 'Untuk gaya harmonik, transmissibilitas gaya dapat dihitung dengan T_F.', 'Di wilayah isolasi, peningkatan ζ cenderung menaikkan T_F dibandingkan sistem dengan redaman lebih kecil.', 'Nilai redaman harus dipilih berdasarkan kebutuhan melewati resonansi dan batas gaya yang diteruskan.']</p>
  <h4>Definisi &amp; notasi</h4><p>{'M': 'Rasio amplitudo perpindahan tunak terhadap perpindahan statik akibat amplitudo gaya yang sama.', 'T_F': 'Rasio amplitudo gaya yang diteruskan ke tumpuan terhadap amplitudo gaya eksitasi.', 'ζ': 'Rasio redaman terhadap redaman kritis.'}</p>
  <h4>Rumus &amp; prosedur</h4><p>['M(r) = 1/√((1 − r²)² + (2ζr)²)', 'T_F = √(1 + (2ζr)²)/√((1 − r²)² + (2ζr)²)', 'M(1) = 1/(2ζ)']</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk meja uji dengan r = 3, bandingkan ζ = 0,05 dan ζ = 0,20. Pada ζ = 0,05, T_F = √1,09/√64,09 ≈ 0,130. Pada ζ = 0,20, T_F = √2,44/√65,44 ≈ 0,193. Jadi redaman lebih besar meningkatkan gaya yang diteruskan pada kondisi ini. Tepat pada resonansi, M untuk ζ = 0,05 adalah 10, sedangkan untuk ζ = 0,20 adalah 2,5.</p>
  <h4>Batas Cakupan</h4><p>Rumus mengasumsikan sistem linear 1-DOF dengan eksitasi harmonik tunak. Nilai pada transien saat mesin melewati resonansi dapat berbeda dari respons tunak.</p>
  <h4>Keterkaitan</h4><p>Perbandingan ini menjadi dasar memilih redaman kecil pada isolator pasif, selama respons saat start dan stop tetap aman.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penambahan redaman selalu memperbaiki isolasi mengabaikan kenaikan T_F yang dapat terjadi pada r lebih besar dari √2.</p>
  <p><strong>Sumber:</strong> Inman (2014)</p>
  </details>
  <details>
  <summary><h3>C. Kombinasi Pegas Baja Lunak dengan Redaman Kecil (ζ = 0,05-0,10)</h3></summary>
  <p><strong>Catatan:</strong> Dudukan unit ventilasi bermassa 80 kg dapat memakai pegas baja lunak untuk menghasilkan frekuensi alami rendah, sementara elemen redaman kecil mengurangi respons ketika unit dinyalakan dan dimatikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kekakuan pegas serta rentang koefisien redaman yang sesuai bagi isolator pasif berfrekuensi alami rendah.</p>
  <h4>Poin bahasan</h4><p>['Tetapkan f_n dari frekuensi operasi dan ruang defleksi yang tersedia.', 'Hitung kekakuan total pegas dari massa efektif dan ω_n.', 'Gunakan rentang ζ yang ditetapkan untuk memperoleh rentang c.', 'Periksa transmissibilitas pada frekuensi kerja, bukan hanya di sekitar resonansi.']</p>
  <h4>Definisi &amp; notasi</h4><p>{'Pegas baja lunak': 'Pegas baja yang dirancang dengan kekakuan relatif rendah untuk menurunkan frekuensi alami sistem.', 'c': 'Koefisien redaman viskos ekuivalen, dalam N·s/m.', 'ζ': 'Rasio redaman yang menyatakan redaman aktual sebagai fraksi redaman kritis.'}</p>
  <h4>Rumus &amp; prosedur</h4><p>['ω_n = 2πf_n', 'k = mω_n²', 'c = 2ζmω_n', 'T_F = √(1 + (2ζr)²)/√((1 − r²)² + (2ζr)²)']</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk unit ventilasi bermassa 80 kg dengan target f_n = 6 Hz, ω_n = 2π(6) ≈ 37,699 rad/s dan k = 80(37,699)² ≈ 113.700 N/m. Pada ζ = 0,05, c ≈ 302 N·s/m; pada ζ = 0,10, c ≈ 603 N·s/m. Jika frekuensi kerja 18 Hz, r = 18/6 = 3. Pada nilai tengah ζ = 0,075, T_F = √1,2025/√64,2025 ≈ 0,137.</p>
  <h4>Batas Cakupan</h4><p>Pegas baja nyata dapat memiliki redaman internal, kelonggaran, dan perubahan kekakuan akibat beban. Nilai c hasil model adalah redaman ekuivalen dan perlu dicocokkan dengan karakteristik komponen aktual.</p>
  <h4>Keterkaitan</h4><p>Rentang c yang dihitung mewujudkan kompromi pada subbab redaman: cukup untuk mengendalikan respons, tetapi tidak berlebihan pada wilayah isolasi.</p>
  <h4>Kesalahan umum</h4><p>Memilih pegas hanya berdasarkan kekakuan nominal tanpa memeriksa beban pada tiap pegas dapat menyebabkan pembagian beban tidak merata.</p>
  <p><strong>Sumber:</strong> Kelly (2012)</p>
  </details>
  <details>
  <summary><h3>D. Isolasi Aktif vs Pasif dalam Batas Pegas-Peredam 1-DOF</h3></summary>
  <p><strong>Catatan:</strong> Kipas HVAC pada ruang bersih beroperasi pada 50 Hz dan dipasang di atas rangka. Isolator pasif dapat dimodelkan sebagai pegas dan peredam, sedangkan aktuator aktif menambahkan gaya kendali yang tidak tercakup dalam model pasif 1-DOF sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kemampuan dan batas perbandingan isolasi pasif dengan isolasi aktif pada model massa, pegas, dan peredam.</p>
  <h4>Poin bahasan</h4><p>['Model pasif memakai k dan c tetap, tanpa sumber energi kendali.', 'Sistem aktif menambahkan aktuator dan pengendali yang menghasilkan gaya berdasarkan pengukuran.', 'Isolasi pasif relatif sederhana, tetapi responsnya dibatasi oleh kompromi antara resonansi dan transmissibilitas.', 'Analisis aktif memerlukan model aktuator, sensor, pengendali, batas gaya, serta kestabilan.']</p>
  <h4>Definisi &amp; notasi</h4><p>{'Isolasi pasif': 'Pengurangan getaran melalui elemen mekanis tanpa masukan energi kendali.', 'Isolasi aktif': 'Pengurangan getaran dengan gaya tambahan dari aktuator yang dikendalikan.', '1-DOF': 'Model dengan satu koordinat gerak bebas.'}</p>
  <h4>Rumus &amp; prosedur</h4><p>['mẍ + cẋ + kx = F₀ cos(ωt)', 'r = ω/ω_n', 'T_F = √(1 + (2ζr)²)/√((1 − r²)² + (2ζr)²)']</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kipas dengan f = 50 Hz, dipilih f_n = 10 Hz dan ζ = 0,10. Rasio frekuensinya r = 50/10 = 5. Transmissibilitas gaya pasif adalah T_F = √2/√577 ≈ 0,0589. Aktuator aktif dapat menambahkan gaya untuk mengurangi respons pada pita tertentu, tetapi hasilnya tidak dapat dihitung dari rumus T_F pasif saja tanpa fungsi kendali dan karakteristik aktuator.</p>
  <h4>Batas Cakupan</h4><p>Model 1-DOF tidak menggambarkan mode lentur rangka, keterlambatan kendali, saturasi aktuator, atau kopling antararah. Sistem aktif juga bergantung pada pasokan daya dan kestabilan pengendali.</p>
  <h4>Keterkaitan</h4><p>Model pasif memberi acuan dasar untuk menilai apakah kebutuhan isolasi dapat dicapai tanpa kompleksitas tambahan dari kendali aktif.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan isolasi aktif dan pasif hanya dengan satu angka T_F tanpa menyamakan frekuensi, massa, kondisi batas, dan rentang operasi dapat menyesatkan.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998)</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan Keamanan Defleksi Statik dan Stabilitas Pegas</h3></summary>
  <p><strong>Catatan:</strong> Pompa proses bermassa 200 kg ditopang oleh pegas vertikal. Sebelum menerima rancangan isolator, teknisi perlu memeriksa lendutan akibat berat, jarak menuju tinggi padat pegas, dan kestabilan terhadap beban serta kemungkinan tekuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan defleksi statik, frekuensi alami, dan kondisi mekanis pegas berada dalam batas rancangan yang aman.</p>
  <h4>Poin bahasan</h4><p>['Hitung defleksi statik dari berat beban dan kekakuan total.', 'Gunakan defleksi statik untuk memeriksa kewajaran frekuensi alami vertikal.', 'Pastikan langkah dinamis tidak membuat pegas mencapai tinggi padat atau membentur pembatas.', 'Periksa kapasitas beban, panduan lateral, dan risiko tekuk sesuai konfigurasi pemasangan.']</p>
  <h4>Definisi &amp; notasi</h4><p>{'δ_st': 'Defleksi pegas akibat beban statik.', 'Tinggi padat': 'Panjang pegas saat lilitan telah saling bersentuhan pada pemampatan maksimum.', 'Stabilitas pegas': 'Kemampuan pegas mempertahankan bentuk dan fungsi tanpa tekuk atau kehilangan kestabilan.'}</p>
  <h4>Rumus &amp; prosedur</h4><p>['δ_st = mg/k', 'ω_n = √(k/m)', 'f_n = ω_n/(2π)', 'ω_n = √(g/δ_st)']</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pompa bermassa 200 kg dengan kekakuan total k = 200.000 N/m, δ_st = (200)(9,81)/200.000 = 0,00981 m atau 9,81 mm. Frekuensi alami vertikalnya ω_n = √(200.000/200) = √1.000 ≈ 31,62 rad/s, sehingga f_n ≈ 31,62/(2π) ≈ 5,03 Hz. Nilai ini konsisten dengan ω_n = √(9,81/0,00981) ≈ 31,62 rad/s.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan angka ini belum menggantikan pemeriksaan tegangan material, panjang bebas, rasio kelangsingan, batas langkah, faktor keselamatan, maupun ketentuan pemasok pegas.</p>
  <h4>Keterkaitan</h4><p>Defleksi statik membatasi seberapa rendah frekuensi alami dapat dipilih dalam perancangan isolator berdasarkan RPM operasi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap defleksi statik sebagai satu-satunya ukuran keamanan mengabaikan tekuk, beban kejut, dan kemungkinan pegas kehilangan kontak saat beban berubah.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pengaruh Redaman terhadap Puncak Resonansi Secara Kualitatif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada perilaku kualitatif dan kurva perbandingan redaman di sekitar resonansi sebelum analisis redaman mendalam di Buku 28.</p>
  <details>
  <summary><h3>A. Pemangkasan Tinggi Puncak M(r) Saat ζ Meningkat</h3></summary>
  <p><strong>Catatan:</strong> Pada model satu derajat kebebasan dengan eksitasi gaya harmonik, kenaikan ζ mengurangi puncak rasio amplitudo M(r), sehingga respons kipas industri di dekat resonansi tidak membesar sebesar respons dengan redaman rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara kualitatif bagaimana redaman menekan amplitudo maksimum respons.</p>
  <h4>Poin bahasan</h4><p>['Rasio amplitudo untuk respons perpindahan akibat gaya harmonik adalah M(r) = 1/√((1 − r²)² + (2ζr)²).', 'Pada r = 1, M(1) = 1/(2ζ), sehingga kenaikan ζ langsung menurunkan nilai puncak pada frekuensi alami tak teredam.', 'Redaman mengurangi pembesaran respons, tetapi tidak mengubah fakta bahwa daerah dekat resonansi tetap perlu diperhatikan.']</p>
  <h4>Definisi &amp; notasi</h4><p>M(r) adalah rasio amplitudo tunak terhadap defleksi statik δ_st yang dihasilkan oleh amplitudo gaya harmonik yang sama; r = ω/ω_n dan ζ adalah rasio redaman.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_n = √(k/m), ζ = c/(2mω_n), r = ω/ω_n, M(r) = 1/√((1 − r²)² + (2ζr)²).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kipas bermassa m = 10 kg pada kekakuan k = 10 000 N/m, ω_n = √(10 000/10) = 31,62 rad/s. Pada r = 1, ζ = 0,05 memberi M(1) = 10, sedangkan ζ = 0,20 memberi M(1) = 2,5. Nilai redaman viskos yang bersesuaian adalah c = 31,62 N·s/m dan c = 126,49 N·s/m.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini mengasumsikan sistem linear, parameter tetap, dan respons tunak; perubahan kekakuan atau kelonggaran sambungan dapat mengubah bentuk respons.</p>
  <h4>Keterkaitan</h4><p>Penekanan puncak amplitudo menjadi dasar untuk memahami pelebaran pita resonansi pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kenaikan redaman selalu menghilangkan resonansi sepenuhnya, padahal redaman terutama mengurangi amplitudo dan mengubah bentuk kurva respons.</p>
  <p><strong>Sumber:</strong> Rao (2018)</p>
  </details>
  <details>
  <summary><h3>B. Pelebaran Pita Resonansi pada Sistem Beredaman Lebih Besar</h3></summary>
  <p><strong>Catatan:</strong> Pada pompa sentrifugal yang beroperasi dalam rentang putaran berubah, redaman lebih besar membuat respons yang menonjol tersebar pada rentang frekuensi yang lebih lebar, meskipun puncaknya lebih rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan hubungan kualitatif antara tingkat redaman dan lebar daerah respons resonan.</p>
  <h4>Poin bahasan</h4><p>['Untuk redaman ringan, lebar pita setengah daya secara pendekatan adalah Δω ≈ 2ζω_n.', 'Ketika ζ bertambah, respons tidak hanya berubah di satu frekuensi sempit, tetapi tetap terasa pada rentang frekuensi yang lebih luas.', 'Pelebaran pita dan penurunan puncak merupakan dua akibat redaman yang berbeda dan terjadi bersamaan.']</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar pita resonansi adalah rentang frekuensi yang digunakan untuk menggambarkan seberapa tersebar respons di sekitar daerah resonan; pendekatan Δω ≈ 2ζω_n berlaku untuk redaman ringan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δω ≈ 2ζω_n, dengan ω_n = √(k/m).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pompa dengan ω_n = 20 rad/s, pendekatan lebar pita pada ζ = 0,05 adalah Δω ≈ 2(0,05)(20) = 2 rad/s. Pada ζ = 0,15, hasil pendekatannya menjadi Δω ≈ 2(0,15)(20) = 6 rad/s. Perbandingan ini menunjukkan pita yang lebih lebar pada redaman lebih besar.</p>
  <h4>Batas Cakupan</h4><p>Rumus lebar pita tersebut merupakan pendekatan redaman ringan, bukan pengganti penentuan frekuensi batas secara terukur pada sistem nyata.</p>
  <h4>Keterkaitan</h4><p>Pelebaran kurva respons perlu dibedakan dari pergeseran lokasi puncak, yang bergantung pada jenis eksitasi.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa pita lebih lebar berarti amplitudo puncaknya juga lebih tinggi; pada respons gaya harmonik, peningkatan redaman justru menekan puncak.</p>
  <p><strong>Sumber:</strong> Inman (2014)</p>
  </details>
  <details>
  <summary><h3>C. Pergeseran Puncak M(r) ke Kiri vs Puncak Rotating Unbalance ke Kanan</h3></summary>
  <p><strong>Catatan:</strong> Pada dudukan mesin rotor, lokasi puncak respons gaya harmonik dapat bergeser ke frekuensi lebih rendah saat redaman bertambah, sedangkan puncak perpindahan akibat rotating unbalance dapat berada di sisi frekuensi lebih tinggi dari ω_n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pergeseran puncak respons gaya harmonik dari pergeseran puncak respons akibat ketidakseimbangan berputar.</p>
  <h4>Poin bahasan</h4><p>['Untuk M(r) akibat gaya harmonik, rasio frekuensi puncak adalah r_p = √(1 − 2ζ²), jika ζ kurang dari 1/√2.', 'Untuk perpindahan akibat rotating unbalance, rasio frekuensi puncak adalah r_p = 1/√(1 − 2ζ²), dengan syarat yang sama.', 'Karena kedua respons memiliki pembilang yang berbeda, arah pergeseran puncaknya tidak boleh disamakan.']</p>
  <h4>Definisi &amp; notasi</h4><p>Rotating unbalance adalah eksitasi dari massa tak seimbang yang berputar; gaya eksitasinya meningkat sebanding dengan kuadrat kecepatan putar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Puncak M(r): r_p = √(1 − 2ζ²). Puncak perpindahan rotating unbalance yang dinormalisasi terhadap me/k: r_p = 1/√(1 − 2ζ²).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk rotor dengan ζ = 0,20, puncak M(r) berada pada r_p = √(1 − 2(0,20)²) = √0,92 ≈ 0,959. Puncak perpindahan rotating unbalance berada pada r_p = 1/√0,92 ≈ 1,043. Jadi, yang pertama berada di bawah ω_n dan yang kedua di atas ω_n.</p>
  <h4>Batas Cakupan</h4><p>Rumus lokasi puncak berlaku pada model linear satu derajat kebebasan dan ζ kurang dari 1/√2; kondisi operasi rotor nyata dapat dipengaruhi beberapa mode dan perubahan kecepatan.</p>
  <h4>Keterkaitan</h4><p>Perbedaan sumber eksitasi ini juga penting saat membandingkan kurva amplitudo dan fasa.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus puncak M(r) untuk ketidakseimbangan berputar tanpa memperhitungkan pembilang yang bergantung pada r.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998)</p>
  </details>
  <details>
  <summary><h3>D. Sensitivitas Fasa yang Melandai Saat Redaman Dinaikkan</h3></summary>
  <p><strong>Catatan:</strong> Pada kompresor dengan kecepatan yang melintasi ω_n, redaman lebih besar membuat perubahan sudut fasa di sekitar resonansi berlangsung lebih bertahap dibandingkan transisi tajam pada redaman kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pengaruh redaman terhadap perubahan fasa respons ketika rasio frekuensi berubah.</p>
  <h4>Poin bahasan</h4><p>['Fasa respons perpindahan terhadap gaya dapat ditulis φ = atan2(2ζr, 1 − r²).', 'Di sekitar r = 1, redaman kecil menghasilkan transisi fasa yang tajam, sedangkan redaman lebih besar menyebarkan transisi itu ke rentang r yang lebih luas.', 'Pada r = 1, fasa tetap 90° untuk nilai ζ positif dalam model ini.']</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas fasa menggambarkan seberapa cepat sudut fasa φ berubah ketika rasio frekuensi r berubah.</p>
  <h4>Rumus &amp; prosedur</h4><p>φ = atan2(2ζr, 1 − r²).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kompresor pada r = 0,9 dan r = 1,1, ζ = 0,10 menghasilkan fasa sekitar 43,45° dan 133,60°. Dengan ζ = 0,30, fasa pada titik yang sama sekitar 70,61° dan 107,65°. Perubahan di antara kedua titik tersebut turun dari sekitar 90,15° menjadi 37,04°.</p>
  <h4>Batas Cakupan</h4><p>Contoh menggunakan respons tunak linear dengan fasa dinyatakan relatif terhadap gaya masukan; kelambatan sensor dan fasa sistem kendali tidak dicakup.</p>
  <h4>Keterkaitan</h4><p>Kurva fasa melengkapi pembacaan kurva amplitudo, tetapi tidak menggantikan pengukuran pita frekuensi.</p>
  <h4>Kesalahan umum</h4><p>Mengartikan fasa 90° pada r = 1 sebagai bukti bahwa kemiringan kurva fasa juga sama untuk semua nilai redaman.</p>
  <p><strong>Sumber:</strong> Kelly (2012)</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan Redaman di Buku 27 vs Pengukuran Half-Power di Buku 28</h3></summary>
  <p><strong>Catatan:</strong> Pada gearbox uji, pembahasan kualitatif di buku ini membantu pembaca mengenali perubahan bentuk kurva akibat redaman, sedangkan penentuan redaman dari data half-power memerlukan pembacaan frekuensi batas dan prosedur pengukuran tersendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas antara penjelasan konseptual tentang redaman dan pembahasan kuantitatif metode half-power.</p>
  <h4>Poin bahasan</h4><p>['Buku 27 membahas arah perubahan puncak, lebar respons, dan fasa saat ζ berubah.', 'Metode half-power menggunakan frekuensi pada tingkat amplitudo 1/√2 dari amplitudo puncak untuk memperkirakan lebar pita dan redaman pada kondisi yang sesuai.', 'Hasil pengukuran perlu ditafsirkan dengan mempertimbangkan resolusi frekuensi, derau, dan kesesuaian model.']</p>
  <h4>Definisi &amp; notasi</h4><p>Half-power adalah metode estimasi berbasis dua frekuensi batas pada tingkat amplitudo 1/√2 dari amplitudo puncak untuk respons yang memenuhi asumsi metode.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk redaman ringan, ζ ≈ (ω₂ − ω₁)/(2ω_n), dengan ω₁ dan ω₂ sebagai frekuensi batas half-power dan ω_n sebagai frekuensi alami.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk gearbox dengan ω_n = 100 rad/s dan frekuensi batas terukur ω₁ = 95 rad/s serta ω₂ = 105 rad/s, estimasi redaman ringan adalah ζ ≈ (105 − 95)/(2·100) = 0,05. Contoh ini menunjukkan penggunaan data batas, bukan sekadar pengamatan kualitatif terhadap tinggi puncak.</p>
  <h4>Batas Cakupan</h4><p>Estimasi half-power adalah pendekatan dan dapat kurang tepat untuk redaman besar, puncak yang saling tumpang tindih, atau respons yang tidak menyerupai model satu derajat kebebasan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menghubungkan gambaran kualitatif Bab 16 dengan pembahasan pengukuran half-power yang direncanakan pada Buku 28.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan pengamatan bahwa pita respons melebar dengan pengukuran half-power yang benar-benar menentukan frekuensi batas dari data.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Puncak Perpindahan, Kecepatan, dan Percepatan pada Respon Harmonik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perbedaan lokasi frekuensi puncak antara kurva respon perpindahan, kecepatan (mobilitas), dan percepatan (inertansi).</p>
  <details>
  <summary><h3>A. Puncak Perpindahan X pada r = √(1 − 2ζ²) lebih kecil dari 1</h3></summary>
  <p><strong>Catatan:</strong> Pada mesin frais yang menerima gaya harmonik, amplitudo perpindahan terbesar tidak selalu terjadi tepat saat frekuensi gaya sama dengan frekuensi alami. Untuk redaman ringan, puncak perpindahan muncul sedikit di bawah rasio frekuensi satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan letak dan syarat keberadaan puncak perpindahan pada sistem satu derajat kebebasan yang mendapat gaya harmonik.</p>
  <h4>Poin bahasan</h4><p>['Rasio frekuensi pada puncak perpindahan adalah r_p = √(1 − 2ζ²).', 'Puncak tersebut berada di bawah r = 1 apabila 0 < ζ < 1/√2.', 'Ketika redaman bertambah, puncak perpindahan menurun dan lokasinya bergeser menjauh dari r = 1.', 'Amplitudo puncaknya relatif terhadap perpindahan statik adalah M_max = 1/[2ζ√(1 − ζ²)].']</p>
  <h4>Definisi &amp; notasi</h4><p>X adalah amplitudo perpindahan tunak, δ_st = F₀/k adalah perpindahan statik akibat amplitudo gaya F₀, dan M(r) = X/δ_st adalah faktor pembesaran dinamis.</p>
  <h4>Rumus &amp; prosedur</h4><p>['M(r) = 1/√[(1 − r²)² + (2ζr)²]', 'r_p = √(1 − 2ζ²), untuk 0 < ζ < 1/√2', 'X_max = δ_st/[2ζ√(1 − ζ²)]']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dudukan mesin frais, ambil m = 1 kg, k = 100 N/m, ζ = 0,1, dan F₀ = 10 N. Frekuensi alami ω_n = √(k/m) = 10 rad/s, c = 2ζmω_n = 2 N·s/m, dan δ_st = F₀/k = 0,1 m. Puncak terjadi pada r_p = √0,98 ≈ 0,98995, sehingga ω = r_pω_n ≈ 9,8995 rad/s. Faktor puncaknya M_max = 1/[0,2√0,99] ≈ 5,0252 dan X_max ≈ 0,5025 m. Fase pada titik itu φ = atan2(2ζr, 1 − r²) ≈ 84,23°.</p>
  <h4>Batas Cakupan</h4><p>Rumus puncak interior berlaku hanya jika ζ < 1/√2. Pada redaman yang lebih besar, kurva perpindahan tidak memiliki puncak resonansi interior pada r positif.</p>
  <h4>Keterkaitan</h4><p>Puncak perpindahan berada di sisi frekuensi rendah dibanding puncak kecepatan, sehingga pemilihan ukuran celah atau kelonggaran mesin perlu mempertimbangkan respons dekat r_p.</p>
  <h4>Kesalahan umum</h4><p>Menganggap puncak perpindahan selalu tepat pada r = 1 mengabaikan pengaruh redaman terhadap posisi maksimum amplitudo.</p>
  <p><strong>Sumber:</strong> Rao (2018)</p>
  </details>
  <details>
  <summary><h3>B. Puncak Kecepatan V = ω·X tepat pada r = 1</h3></summary>
  <p><strong>Catatan:</strong> Pada pompa sentrifugal dengan gaya periodik, kecepatan getar mencapai maksimum tepat pada rasio frekuensi satu dalam model linier dengan redaman viskos, meskipun puncak perpindahannya sedikit bergeser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan alasan matematis bahwa amplitudo kecepatan tunak maksimum pada r = 1.</p>
  <h4>Poin bahasan</h4><p>['Amplitudo kecepatan adalah V = ωX.', 'Dengan normalisasi terhadap ω_nδ_st, amplitudo kecepatan menjadi rM(r).', 'Maksimum rM(r) terjadi pada r = 1 untuk redaman positif.', 'Pada titik itu, X = δ_st/(2ζ) dan V_max = ω_nδ_st/(2ζ).']</p>
  <h4>Definisi &amp; notasi</h4><p>V adalah amplitudo kecepatan harmonik, sedangkan r = ω/ω_n membandingkan frekuensi eksitasi dengan frekuensi alami tak teredam.</p>
  <h4>Rumus &amp; prosedur</h4><p>['V = ωX', 'V/(ω_nδ_st) = r/√[(1 − r²)² + (2ζr)²]', 'r_V = 1', 'V_max = ω_nδ_st/(2ζ)']</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pompa dengan m = 2 kg, k = 200 N/m, ζ = 0,1, dan F₀ = 20 N, diperoleh ω_n = √(200/2) = 10 rad/s, c = 2ζmω_n = 4 N·s/m, serta δ_st = 20/200 = 0,1 m. Pada r = 1, ω = 10 rad/s dan M = 1/(2ζ) = 5, sehingga X = 0,5 m dan V = ωX = 5 m/s. Fase respons adalah φ = 90°.</p>
  <h4>Batas Cakupan</h4><p>Hasil ini berlaku untuk respons tunak sistem linier dengan redaman viskos dan gaya harmonik. Respons sementara saat awal operasi tidak dijelaskan oleh rumus amplitudo tunak.</p>
  <h4>Keterkaitan</h4><p>Letak puncak kecepatan yang tidak bergeser oleh ζ menjadikannya acuan praktis untuk membandingkan frekuensi operasi dengan frekuensi alami.</p>
  <h4>Kesalahan umum</h4><p>Menentukan puncak kecepatan hanya dari lokasi puncak X dapat menghasilkan frekuensi yang keliru karena kedua puncak tidak berimpit saat redaman positif.</p>
  <p><strong>Sumber:</strong> Inman (2014)</p>
  </details>
  <details>
  <summary><h3>C. Puncak Percepatan A = ω²·X pada r = 1/√(1 − 2ζ²) lebih besar dari 1</h3></summary>
  <p><strong>Catatan:</strong> Pada rumah gearbox yang menerima gaya harmonik, percepatan maksimum dapat muncul di atas frekuensi alami karena faktor ω² memperbesar kontribusi frekuensi tinggi terhadap respons percepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan posisi puncak percepatan dan kondisi redaman yang memungkinkan puncak tersebut berada pada frekuensi hingga.</p>
  <h4>Poin bahasan</h4><p>['Amplitudo percepatan adalah A = ω²X.', 'Untuk 0 < ζ < 1/√2, puncak percepatan terjadi pada r_A = 1/√(1 − 2ζ²).', 'Nilai r_A lebih besar dari satu karena penyebutnya kurang dari satu.', 'Jika ζ ≥ 1/√2, respons percepatan tidak memiliki puncak interior pada frekuensi positif yang hingga.']</p>
  <h4>Definisi &amp; notasi</h4><p>A adalah amplitudo percepatan tunak, dan rasio percepatan ternormalisasi terhadap F₀/m adalah A/(F₀/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>['A = ω²X', 'A/(F₀/m) = r²/√[(1 − r²)² + (2ζr)²]', 'r_A = 1/√(1 − 2ζ²), untuk 0 < ζ < 1/√2']</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk gearbox dengan m = 1 kg, k = 100 N/m, ζ = 0,2, dan F₀ = 10 N, diperoleh ω_n = 10 rad/s, c = 4 N·s/m, dan δ_st = 0,1 m. Rasio puncak percepatan r_A = 1/√0,92 ≈ 1,04257, sehingga ω ≈ 10,4257 rad/s. Pada titik itu M ≈ 2,347, X ≈ 0,2347 m, dan A = ω²X ≈ 25,5 m/s². Fase respons φ = atan2(2ζr, 1 − r²) ≈ 101,8°.</p>
  <h4>Batas Cakupan</h4><p>Lokasi puncak yang dinyatakan hanya berlaku untuk ζ < 1/√2. Percepatan tetap dapat dihitung pada semua frekuensi, tetapi puncak interior tidak selalu ada.</p>
  <h4>Keterkaitan</h4><p>Puncak percepatan yang terletak di atas r = 1 penting saat menilai beban dinamis pada bantalan, sambungan, dan sensor yang sensitif terhadap percepatan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan lokasi puncak perpindahan untuk memperkirakan puncak percepatan mengabaikan faktor pengali ω².</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998)</p>
  </details>
  <details>
  <summary><h3>D. Konversi Amplitudo Tunak antara X, V = ωX, dan A = ω²X</h3></summary>
  <p><strong>Catatan:</strong> Pada meja uji getaran, satu pengukuran perpindahan dapat dikonversi menjadi kecepatan dan percepatan apabila frekuensi harmonik respons diketahui dan ketiga besaran mengacu pada komponen frekuensi yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan hubungan amplitudo perpindahan, kecepatan, dan percepatan untuk respons sinusoidal tunak.</p>
  <h4>Poin bahasan</h4><p>['Kecepatan diperoleh dengan mengalikan amplitudo perpindahan dengan ω.', 'Percepatan diperoleh dengan mengalikan amplitudo perpindahan dengan ω².', 'Jika V diketahui, X = V/ω dan A = ωV.', 'Konversi amplitudo tidak mengubah frekuensi, tetapi hubungan fasenya mengikuti turunan sinyal harmonik.']</p>
  <h4>Definisi &amp; notasi</h4><p>X, V, dan A berturut-turut adalah amplitudo perpindahan, kecepatan, dan percepatan pada frekuensi sudut ω yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>['x(t) = X cos(ωt − φ)', 'V = ωX', 'A = ω²X', 'X = V/ω = A/ω²', 'A = ωV']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada meja uji, respons tunak memiliki X = 0,002 m pada frekuensi 50 Hz. Frekuensi sudutnya ω = 2πf = 100π ≈ 314,159 rad/s. Maka V = ωX ≈ 0,6283 m/s dan A = ω²X ≈ 197,39 m/s². Sebaliknya, dari nilai V tersebut, A = ωV ≈ 197,39 m/s², sehingga konversinya konsisten.</p>
  <h4>Batas Cakupan</h4><p>Hubungan langsung ini berlaku untuk satu komponen sinusoidal pada frekuensi yang diketahui. Untuk sinyal multi-frekuensi, setiap komponen perlu dikonversi secara terpisah.</p>
  <h4>Keterkaitan</h4><p>Konversi ini membantu membandingkan hasil sensor perpindahan, velocimeter, dan akselerometer tanpa mencampur amplitudo pada frekuensi yang berbeda.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan dengan frekuensi dalam hertz alih-alih ω = 2πf menyebabkan nilai kecepatan dan percepatan salah faktor 2π atau kuadrat faktor tersebut.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018</p>
  </details>
  <details>
  <summary><h3>E. Mengapa Puncak Kecepatan Menjadi Penanda Resonansi Eksak (r = 1)</h3></summary>
  <p><strong>Catatan:</strong> Pada kipas industri yang dimodelkan sebagai sistem satu derajat kebebasan, kurva kecepatan menyediakan penanda resonansi yang tepat pada r = 1, berbeda dari puncak perpindahan dan percepatan yang bergeser akibat redaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerangkan mengapa maksimum amplitudo kecepatan dapat dipakai sebagai penanda rasio frekuensi satu dalam model harmonik linier.</p>
  <h4>Poin bahasan</h4><p>['Amplitudo kecepatan ternormalisasi adalah rM(r).', 'Kuadrat penyebut respons kecepatan dapat ditulis sebagai r² + (1 − 2ζ²)²/r² + 4ζ² − 2.', 'Untuk r positif, jumlah r² dan (1 − 2ζ²)²/r² mencapai nilai minimum ketika r² = |1 − 2ζ²|.', 'Dengan mempertimbangkan bentuk lengkap respons kecepatan, kondisi stasioner positif menghasilkan r = 1 sebagai lokasi maksimum untuk redaman positif.']</p>
  <h4>Definisi &amp; notasi</h4><p>Resonansi eksak pada subbab ini berarti frekuensi gaya sama dengan frekuensi alami tak teredam, yakni ω = ω_n atau r = 1; istilah ini tidak berarti amplitudo tak hingga.</p>
  <h4>Rumus &amp; prosedur</h4><p>['V/(ω_nδ_st) = r/√[(1 − r²)² + 4ζ²r²]', 'd[V/(ω_nδ_st)]/dr = 0 menghasilkan r = 1 untuk ζ > 0', 'V_max = ω_nδ_st/(2ζ)']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kipas dengan m = 1 kg, k = 400 N/m, ζ = 0,05, dan F₀ = 8 N, ω_n = √(400/1) = 20 rad/s, c = 2ζmω_n = 2 N·s/m, dan δ_st = 8/400 = 0,02 m. Puncak kecepatan terjadi pada r = 1, sehingga ω = 20 rad/s, X = δ_st/(2ζ) = 0,2 m, dan V_max = 20 × 0,2 = 4 m/s. Fase respons pada titik itu φ = 90°.</p>
  <h4>Batas Cakupan</h4><p>Penanda ini mengasumsikan model linier, redaman viskos, dan eksitasi harmonik tunggal. Kekakuan nonlinier, redaman bergantung frekuensi, atau beberapa mode dapat mengubah kurva terukur.</p>
  <h4>Keterkaitan</h4><p>Dalam pengujian sapuan frekuensi, puncak kecepatan dapat membantu mengidentifikasi frekuensi alami tak teredam, sedangkan puncak X dan A memberi informasi tambahan tentang besarnya respons dan beban.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan resonansi eksak dengan amplitudo tak terbatas adalah keliru; redaman positif membatasi amplitudo meskipun r tepat satu.</p>
  <p><strong>Sumber:</strong> Kelly (2012)</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pengantar Penyeimbangan Satu Bidang (Single-Plane Balancing)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas langkah dasar mengurangi gaya eksitasi ketidakseimbangan 1x RPM melalui penambahan massa penyeimbang pada satu bidang rotor tipis.</p>
  <details>
  <summary><h3>A. Prinsip Meniadakan Gaya m_e·e dengan Massa Koreksi m_c·r_c</h3></summary>
  <p><strong>Catatan:</strong> Pada rotor kipas industri yang berputar kaku, ketidakseimbangan satu bidang dapat dipandang sebagai vektor m_e·e. Massa koreksi menghasilkan vektor m_c·r_c yang besarnya sama dan arahnya berlawanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan antara ketidakseimbangan awal dan massa koreksi yang diperlukan untuk mengurangi gaya sentrifugal periodik.</p>
  <h4>Poin bahasan</h4><p>['m_e adalah massa eksentris ekuivalen dan e adalah jarak pusat massa ekuivalen dari sumbu putar.', 'm_c adalah massa koreksi dan r_c adalah jari-jari pemasangannya.', 'Pembatalan ideal terjadi ketika m_c·r_c = m_e·e dan posisi massa koreksi berlawanan 180° terhadap vektor ketidakseimbangan.', 'Gaya sentrifugal akibat ketidakseimbangan berbanding dengan hasil kali massa, eksentrisitas, dan ω².']</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidakseimbangan adalah ukuran vektor massa kali jari-jari, dinyatakan dalam kg·m atau satuan turunan seperti g·mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>['U_e = m_e·e', 'U_c = m_c·r_c', 'U_c = −U_e untuk pembatalan ideal', 'F_u = U_e·ω²']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kipas, m_e = 0,012 kg dan e = 0,040 m, sehingga U_e = 0,00048 kg·m. Jika massa koreksi dipasang pada r_c = 0,030 m, kebutuhan massanya m_c = 0,00048 ÷ 0,030 = 0,016 kg atau 16 g. Massa itu dipasang 180° dari arah vektor ketidakseimbangan.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan menganggap rotor dapat direpresentasikan oleh satu bidang koreksi dan tidak memasukkan perubahan bentuk akibat lenturan, kelonggaran, atau gaya aerodinamis.</p>
  <h4>Keterkaitan</h4><p>Pembatalan vektor ini menjadi dasar untuk memahami perubahan amplitudo akibat penyeimbangan serta metode penentuan posisi massa koreksi.</p>
  <h4>Kesalahan umum</h4><p>Menentukan massa hanya dari nilainya tanpa memperhitungkan jari-jari pemasangan dan sudut dapat menghasilkan koreksi yang tidak memadai atau justru memperbesar ketidakseimbangan.</p>
  <p><strong>Sumber:</strong> Rao (2018)</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh Penyeimbangan terhadap Amplitudo Getaran di Seluruh RPM</h3></summary>
  <p><strong>Catatan:</strong> Pada poros pompa sentrifugal, pengurangan ketidakseimbangan menurunkan gaya eksitasi pada setiap kecepatan putar, tetapi besar penurunan amplitudo yang terukur bergantung pada jarak mesin dari resonansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan pengurangan vektor ketidakseimbangan dengan respons getaran sistem satu derajat kebebasan pada berbagai RPM.</p>
  <h4>Poin bahasan</h4><p>['Gaya eksitasi akibat ketidakseimbangan meningkat sebanding dengan ω².', 'Di sekitar resonansi, faktor redaman sangat memengaruhi amplitudo.', 'Penyeimbangan menurunkan komponen respons yang berasal dari ketidakseimbangan, tetapi tidak menghilangkan respons dari sumber eksitasi lain.', 'Evaluasi pada beberapa RPM membantu membedakan perubahan akibat penyeimbangan dari perubahan yang hanya terjadi pada satu titik operasi.']</p>
  <h4>Definisi &amp; notasi</h4><p>Transmisibilitas respons terhadap ketidakseimbangan pada sistem linier ditentukan oleh rasio frekuensi r dan rasio redaman ζ.</p>
  <h4>Rumus &amp; prosedur</h4><p>['ω_n = √(k/m)', 'r = ω/ω_n', 'X = (U_e/m)·r² ÷ √((1 − r²)² + (2ζr)²)']</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pompa dengan massa ekuivalen m = 10 kg, ketidakseimbangan U_e = 0,0002 kg·m, dan ζ = 0,05, pada r = 1 diperoleh X = 0,00002 ÷ 0,1 = 0,0002 m atau 0,20 mm. Pada r = 0,5, penyebutnya √(0,5625 + 0,0025) ≈ 0,7517 dan X ≈ 0,000005 ÷ 0,7517 = 0,00000665 m atau 0,00665 mm.</p>
  <h4>Batas Cakupan</h4><p>Model ini mengasumsikan respons harmonik linier dengan parameter massa, kekakuan, dan redaman tetap; respons mesin nyata dapat turut dipengaruhi bantalan, fondasi, dan eksitasi lain.</p>
  <h4>Keterkaitan</h4><p>Setelah pengaruh amplitudo dipahami, fase respons dapat dipakai untuk menentukan arah vektor koreksi pada kondisi operasi tertentu.</p>
  <h4>Kesalahan umum</h4><p>Menganggap amplitudo berkurang dengan persentase yang sama pada semua RPM mengabaikan perubahan respons dinamis saat r berubah.</p>
  <p><strong>Sumber:</strong> Inman (2014)</p>
  </details>
  <details>
  <summary><h3>C. Penentuan Sudut Penempatan Massa Koreksi dari Pergeseran Fasa</h3></summary>
  <p><strong>Catatan:</strong> Pada blower dengan takometer sebagai referensi sudut, fase getaran harus ditafsirkan bersama fase dinamis sistem sebelum sudut pemasangan koreksi ditetapkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara memperhitungkan keterlambatan fase antara gaya ketidakseimbangan dan respons getaran untuk memperkirakan arah koreksi.</p>
  <h4>Poin bahasan</h4><p>['Fase getaran yang dibaca terhadap takometer bukan selalu arah langsung vektor ketidakseimbangan.', 'Untuk model satu derajat kebebasan, respons perpindahan tertinggal dari gaya harmonik sebesar φ.', 'Arah gaya dapat diperkirakan dengan menambahkan φ pada fase respons, kemudian arah koreksi ditempatkan berlawanan 180°.', 'Konvensi sudut, arah putaran, dan lokasi sensor harus dicatat secara konsisten.']</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran fasa φ adalah sudut keterlambatan respons perpindahan terhadap gaya harmonik pada sistem linier.</p>
  <h4>Rumus &amp; prosedur</h4><p>['φ = atan2(2ζr, 1 − r²)', 'θ_gaya ≈ θ_respons + φ', 'θ_koreksi ≈ θ_gaya + 180°']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada blower yang beroperasi pada r = 2 dengan ζ = 0,05, φ = atan2(0,2, −3) ≈ 176,19°. Jika fase perpindahan yang tercatat adalah 210°, perkiraan fase gaya ialah 210° + 176,19° = 386,19°, atau 26,19° setelah dinormalisasi. Arah koreksi awal diperkirakan 206,19°.</p>
  <h4>Batas Cakupan</h4><p>Perkiraan sudut ini berlaku untuk model linier dengan satu mode dominan dan referensi takometer yang benar; mesin bermode banyak atau dengan respons nonlinier memerlukan pengukuran vektor dan prosedur koreksi yang lebih lengkap.</p>
  <h4>Keterkaitan</h4><p>Penentuan fase menyediakan arah awal koreksi, sedangkan uji massa dapat mengukur pengaruh aktual massa pada rotor dan sensor yang digunakan.</p>
  <h4>Kesalahan umum</h4><p>Memasang massa tepat berlawanan dengan fase perpindahan tanpa memperhitungkan φ dapat memberikan sudut koreksi yang keliru.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998)</p>
  </details>
  <details>
  <summary><h3>D. Metode Massa Uji (Trial Weight) Pengantar untuk Satu Bidang</h3></summary>
  <p><strong>Catatan:</strong> Pada rotor generator kecil, perubahan getaran setelah pemasangan massa uji memberi informasi tentang hubungan antara vektor ketidakseimbangan dan respons yang terbaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan penggunaan perubahan respons kompleks untuk memperkirakan vektor massa koreksi pada satu bidang.</p>
  <h4>Poin bahasan</h4><p>['Catat respons awal sebagai vektor amplitudo dan fase pada RPM tetap.', 'Pasang massa uji dengan besar dan sudut yang diketahui, lalu ukur respons baru pada kondisi operasi yang sama.', 'Selisih vektor respons menunjukkan pengaruh massa uji, bukan sekadar selisih aritmetika amplitudo.', 'Hasil perlu diperiksa agar massa koreksi yang diperkirakan berada dalam batas aman rotor.']</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien pengaruh adalah perubahan vektor respons per satuan vektor ketidakseimbangan yang ditambahkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>['ΔV = V₁ − V₀', 'α = ΔV ÷ U_t', 'U_c = −V₀ ÷ α']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada generator, respons awal V₀ = 1,2∠20° mm dan setelah massa uji responsnya V₁ = 2,0∠50° mm. Dalam bentuk komponen, V₀ ≈ (1,128 + 0,410i) mm dan V₁ ≈ (1,286 + 1,532i) mm, sehingga ΔV ≈ (0,158 + 1,122i) mm, dengan besar ≈ 1,133 mm dan fase ≈ 82°. Massa uji 50 g pada radius 0,10 m memberi U_t = 0,005 kg·m. Dengan α = ΔV ÷ U_t, diperoleh besar U_c = 1,2 × 0,005 ÷ 1,133 ≈ 0,00530 kg·m dan fase koreksi 20° − 82° + 180° = 118°. Pada radius 0,10 m, massa koreksi yang diperkirakan ≈ 0,0530 kg atau 53,0 g.</p>
  <h4>Batas Cakupan</h4><p>Contoh menggunakan asumsi respons linier, RPM tetap, dan pengukuran fase yang stabil. Massa uji harus dipasang dengan aman serta dilepas atau diperlakukan sesuai prosedur sebelum koreksi akhir.</p>
  <h4>Keterkaitan</h4><p>Metode vektor ini mengembangkan prinsip massa koreksi menjadi prosedur pengukuran praktis, tetapi kesahihannya tetap bergantung pada kelayakan satu bidang.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan nilai amplitudo saja, tanpa mengurangkan vektor yang mencakup fase, dapat menghasilkan koefisien pengaruh dan sudut koreksi yang salah.</p>
  <p><strong>Sumber:</strong> Kelly (2012)</p>
  </details>
  <details>
  <summary><h3>E. Batas Penyeimbangan Satu Bidang vs Penyeimbangan Dua Bidang</h3></summary>
  <p><strong>Catatan:</strong> Pada rotor panjang mesin penggiling, penyeimbangan satu bidang dapat mengurangi gaya resultan, tetapi belum tentu menghilangkan momen ketidakseimbangan yang menimbulkan getaran pada dua bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kondisi ketika koreksi satu bidang memadai dari kondisi yang memerlukan koreksi dua bidang.</p>
  <h4>Poin bahasan</h4><p>['Satu bidang cocok sebagai pendekatan untuk rotor yang berperilaku kaku dan ketidakseimbangannya dapat direpresentasikan secara memadai pada satu bidang.', 'Dua bidang dapat diperlukan ketika distribusi massa sepanjang rotor menghasilkan gaya dan momen dinamis yang tidak dapat dihilangkan dengan satu koreksi.', 'Getaran yang berbeda nyata pada kedua bantalan atau respons yang berubah menurut mode dapat menjadi alasan untuk evaluasi lebih lanjut.', 'Keputusan akhir perlu mempertimbangkan geometri rotor, kecepatan operasi, dan prosedur standar yang berlaku.']</p>
  <h4>Definisi &amp; notasi</h4><p>Penyeimbangan dua bidang menggunakan koreksi pada dua bidang aksial untuk mengatasi kombinasi gaya resultan dan momen ketidakseimbangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>['U_total = ΣU_i', 'M_U = Σ(U_i·z_i)', 'Keseimbangan satu bidang ideal: U_total ≈ 0 dan M_U ≈ 0']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rotor penggiling, dua ketidakseimbangan masing-masing 0,003 kg·m berada pada sudut berlawanan dan terpisah 0,40 m secara aksial. Vektor gayanya dapat saling meniadakan sehingga U_total = 0, tetapi pasangan tersebut tetap menghasilkan momen ketidakseimbangan dengan besar 0,003 × 0,40 = 0,0012 kg·m². Satu bidang tidak dapat menghilangkan pasangan momen ini; koreksi pada dua bidang perlu dipertimbangkan.</p>
  <h4>Batas Cakupan</h4><p>Keberadaan momen atau respons lentur tidak otomatis menentukan prosedur koreksi; pemilihan metode harus mengikuti karakter rotor dan standar penyeimbangan yang sesuai.</p>
  <h4>Keterkaitan</h4><p>Batas ini membantu menentukan apakah hasil metode massa uji satu bidang dapat digunakan atau perlu dilanjutkan dengan analisis penyeimbangan dua bidang.</p>
  <h4>Kesalahan umum</h4><p>Menganggap gaya resultan nol berarti rotor sudah seimbang sepenuhnya dapat mengabaikan pasangan gaya yang menimbulkan momen.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Getaran Paksa Torsional Akibat Torsi Harmonik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas respons tunak sistem torsional satu cakram yang dikenai torsi harmonik luar M(t) = M_0 sin(ωt).</p>
  <details>
  <summary><h3>A. Persamaan Gerak Torsional Paksa J·θ'' + c_t·θ' + k_t·θ = M_0 sin(ωt)</h3></summary>
  <p><strong>Catatan:</strong> Model ini menggambarkan rotor mesin uji yang menerima torsi sinusoidal, dengan poros dianggap elastis dan redaman torsional dianggap viskos.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan respons sudut puntir dari keseimbangan momen pada sistem satu derajat kebebasan.</p>
  <h4>Poin bahasan</h4><p>['J adalah momen inersia rotor dalam kg·m².', 'c_t adalah koefisien redaman torsional dalam N·m·s/rad.', 'k_t adalah kekakuan torsional poros dalam N·m/rad.', 'M_0 sin(ωt) adalah torsi penggerak harmonik dengan amplitudo M_0 dan frekuensi sudut ω.']</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan gerak diperoleh dari jumlah momen pada rotor: momen inersia dikalikan percepatan sudut, ditambah momen redaman dan momen elastis poros, sama dengan torsi masukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>["J·θ'' + c_t·θ' + k_t·θ = M_0 sin(ωt)", 'ω_n = √(k_t/J)', 'ζ = c_t/(2√(Jk_t))', 'θ(t) = Θ sin(ωt − φ)', 'Θ = M_0/√((k_t − Jω²)² + (c_tω)²)', 'φ = atan2(c_tω, k_t − Jω²)']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rotor mesin uji, J = 0,08 kg·m², k_t = 320 N·m/rad, c_t = 1,6 N·m·s/rad, M_0 = 12 N·m, dan ω = 40 rad/s. Nilai ω_n = √(320/0,08) = 63,25 rad/s. Penyebut amplitudo = √((320 − 0,08·40²)² + (1,6·40)²) = √(192² + 64²) = 202,39 N·m/rad. Jadi Θ = 12/202,39 = 0,0593 rad dan φ = atan2(64,192) = 18,4°.</p>
  <h4>Batas Cakupan</h4><p>Model mengasumsikan sudut kecil, parameter sistem linear, dan torsi masukan harmonik tunggal; kelonggaran sambungan dan kekakuan poros yang berubah terhadap sudut tidak tercakup.</p>
  <h4>Keterkaitan</h4><p>Persamaan ini menjadi landasan untuk menghitung magnifikasi, torsi reaksi, dan pengaruh gerak tumpuan pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan frekuensi sudut eksitasi ω dengan frekuensi alami ω_n, dan jangan menghilangkan tanda kuadrat pada suku Jω².</p>
  <p><strong>Sumber:</strong> Rao (2018)</p>
  </details>
  <details>
  <summary><h3>B. Amplitudo Sudut Puntir Tunak Θ dan Faktor Magnifikasi Torsional</h3></summary>
  <p><strong>Catatan:</strong> Contoh ini berfokus pada rotor pencampur industri yang beroperasi di bawah kecepatan kritis torsionalnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan amplitudo puntir tunak dan mengukur peningkatan respons akibat kedekatan frekuensi pemaksaan dengan frekuensi alami.</p>
  <h4>Poin bahasan</h4><p>['Amplitudo tunak bergantung pada torsi harmonik, inersia rotor, kekakuan poros, redaman, dan frekuensi eksitasi.', 'Faktor magnifikasi membandingkan respons dinamik dengan simpangan puntir statik akibat torsi yang sama.', 'Redaman membatasi puncak magnifikasi di sekitar resonansi.']</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor magnifikasi torsional M(r) adalah rasio amplitudo puntir harmonik terhadap simpangan statik δ_st = M_0/k_t, dengan r = ω/ω_n.</p>
  <h4>Rumus &amp; prosedur</h4><p>['r = ω/ω_n', 'M(r) = 1/√((1 − r²)² + (2ζr)²)', 'δ_st = M_0/k_t', 'Θ = δ_st·M(r)']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rotor pencampur, J = 0,05 kg·m², k_t = 200 N·m/rad, c_t = 1,0 N·m·s/rad, M_0 = 5 N·m, dan r = 0,90. Frekuensi alami ω_n = √(200/0,05) = 63,25 rad/s, sehingga ω = 0,90·63,25 = 56,92 rad/s. Rasio redaman ζ = 1/(2√(0,05·200)) = 0,1581. Maka M(r) = 1/√((1 − 0,90²)² + (2·0,1581·0,90)²) ≈ 2,92. Karena δ_st = 5/200 = 0,025 rad, amplitudo tunak Θ ≈ 2,92·0,025 = 0,0730 rad.</p>
  <h4>Batas Cakupan</h4><p>Magnifikasi tersebut berlaku untuk respons tunak harmonik; respons transien saat motor mulai berputar atau perubahan beban mendadak memerlukan analisis tambahan.</p>
  <h4>Keterkaitan</h4><p>Amplitudo Θ yang diperoleh dapat dipakai untuk menghitung torsi dinamik yang diteruskan poros dan tegangan geser pada komponen.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggunakan δ_st sebagai amplitudo dinamik tanpa mengalikannya dengan M(r), dan pastikan ζ dihitung dengan satuan konsisten.</p>
  <p><strong>Sumber:</strong> Inman (2014)</p>
  </details>
  <details>
  <summary><h3>C. Torsi yang Diteruskan ke Tumpuan dan Tegangan Geser Dinamik</h3></summary>
  <p><strong>Catatan:</strong> Perhitungan berikut mewakili poros penggerak pompa sentrifugal dengan torsi harmonik dari pulsasi beban impeler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan amplitudo sudut rotor dengan torsi reaksi dan tegangan geser pada poros.</p>
  <h4>Poin bahasan</h4><p>['Torsi yang diteruskan melalui elemen elastis dan peredam merupakan jumlah kontribusi pegas torsional dan redaman.', 'Torsi dinamik perlu dibandingkan dengan kapasitas material serta sambungan poros.', 'Untuk poros pejal, tegangan geser maksimum meningkat tajam ketika diameter berkurang.']</p>
  <h4>Definisi &amp; notasi</h4><p>Torsi diteruskan adalah amplitudo momen pada sambungan akibat deformasi relatif dan kecepatan sudut relatif antara rotor dan tumpuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>['T_F = Θ√(k_t² + (c_tω)²)', 'τ_max = 16T_F/(πd³)', 'd adalah diameter poros pejal']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada poros pompa, J = 0,10 kg·m², k_t = 500 N·m/rad, c_t = 2 N·m·s/rad, M_0 = 10 N·m, dan ω = 50 rad/s. Amplitudo sudut Θ = 10/√((500 − 0,10·50²)² + (2·50)²) = 10/√(250² + 100²) = 0,03714 rad. Torsi diteruskan T_F = 0,03714√(500² + 100²) ≈ 18,80 N·m. Untuk poros pejal berdiameter 0,020 m, τ_max = 16·18,80/(π·0,020³) ≈ 11,97 MPa.</p>
  <h4>Batas Cakupan</h4><p>Rumus tegangan berlaku untuk poros pejal bulat dalam kondisi elastis dan tidak mencakup konsentrasi tegangan pada alur pasak, bahu poros, atau sambungan las.</p>
  <h4>Keterkaitan</h4><p>Torsi reaksi dan tegangan yang dihitung membantu mengevaluasi apakah penyangga, kopling, dan poros mampu menahan beban osilasi.</p>
  <h4>Kesalahan umum</h4><p>Jangan memasukkan torsi puncak sebagai torsi rms tanpa menyatakan konversinya, dan jangan menggunakan diameter dalam milimeter langsung pada rumus SI.</p>
  <p><strong>Sumber:</strong> Kelly (2012)</p>
  </details>
  <details>
  <summary><h3>D. Eksitasi Gerak Sudut Tumpuan pada Poros Penggerak</h3></summary>
  <p><strong>Catatan:</strong> Skenario ini membahas unit penggerak kapal yang porosnya terhubung ke dudukan mesin dengan gerak sudut periodik dari rangka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai respons sudut rotor ketika tumpuan ikut berosilasi, bukan ketika torsi harmonik diberikan langsung pada rotor.</p>
  <h4>Poin bahasan</h4><p>['Deformasi poros ditentukan oleh sudut relatif antara rotor dan tumpuan.', 'Gerak tumpuan muncul pada suku redaman dan kekakuan melalui kecepatan serta sudut relatif.', 'Rasio respons dipengaruhi oleh frekuensi eksitasi dan redaman torsional.']</p>
  <h4>Definisi &amp; notasi</h4><p>Eksitasi tumpuan adalah gerak sudut yang dipaksakan pada dasar sistem; respons rotor dinyatakan relatif terhadap gerak sudut dasar tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>["J·θ'' + c_t(θ' − φ') + k_t(θ − φ) = 0", 'H(ω) = θ/φ = (k_t + i c_tω)/(k_t − Jω² + i c_tω)', '|H(ω)| = √(k_t² + (c_tω)²)/√((k_t − Jω²)² + (c_tω)²)']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada poros penggerak kapal, J = 0,04 kg·m², k_t = 160 N·m/rad, c_t = 0,8 N·m·s/rad, dan ω = 40 rad/s. Besar pembilang rasio respons adalah √(160² + 32²) = 163,17, sedangkan besar penyebutnya adalah √((160 − 0,04·40²)² + 32²) = √(96² + 32²) = 101,19. Jadi |H(ω)| = 163,17/101,19 ≈ 1,61. Rotor berosilasi dengan amplitudo sekitar 1,61 kali amplitudo sudut tumpuan pada frekuensi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Formulasi mengasumsikan tumpuan bergerak harmonik dengan amplitudo yang diketahui dan poros memiliki satu kekakuan torsional efektif.</p>
  <h4>Keterkaitan</h4><p>Analisis gerak tumpuan melengkapi respons akibat torsi langsung karena getaran rangka dapat memicu puntiran meskipun tidak ada torsi masukan harmonik pada rotor.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengganti sudut relatif θ − φ dengan sudut rotor θ saja ketika menurunkan momen poros.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998)</p>
  </details>
  <details>
  <summary><h3>E. Pencegahan Resonansi Torsional pada Putaran Operasi Mesin</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan diarahkan pada mesin diesel generator yang beroperasi pada rentang putaran berubah dan memiliki harmonik torsi dari pembakaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun langkah desain dan operasi agar frekuensi pemaksaan torsional tidak berimpit dengan frekuensi alami poros.</p>
  <h4>Poin bahasan</h4><p>['Petakan frekuensi alami torsional seluruh rangkaian rotor, kopling, dan poros.', 'Identifikasi harmonik torsi yang mengikuti putaran mesin, termasuk harmonik orde lebih tinggi.', 'Ubah kekakuan, inersia, atau redaman jika rentang operasi mendekati kondisi resonansi.', 'Tetapkan rentang putaran terlarang bila pemisahan frekuensi tidak dapat dicapai melalui perubahan desain.']</p>
  <h4>Definisi &amp; notasi</h4><p>Pencegahan resonansi torsional adalah upaya menjaga frekuensi eksitasi dan harmoniknya tetap terpisah dari frekuensi alami sistem dengan margin yang memadai.</p>
  <h4>Rumus &amp; prosedur</h4><p>['ω_n = √(k_t/J)', 'f_n = ω_n/(2π)', 'n_kritis = 60f_n', 'f_eksitasi = q·N/60', 'q adalah orde harmonik dan N adalah putaran dalam rpm']</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk generator dengan frekuensi alami torsional f_n = 20 Hz, putaran kritis orde satu adalah 60·20 = 1200 rpm. Dengan margin desain ±20 persen terhadap putaran kritis, rentang yang perlu dihindari berada dari 960 sampai 1440 rpm. Pengaturan operasi dapat memilih rentang di bawah 960 rpm atau di atas 1440 rpm, setelah dipastikan batas mesin dan harmonik lain juga aman.</p>
  <h4>Batas Cakupan</h4><p>Margin putaran merupakan kriteria desain yang harus disesuaikan dengan standar, ketidakpastian model, toleransi manufaktur, dan hasil pengukuran mesin; margin ±20 persen pada contoh bukan aturan universal.</p>
  <h4>Keterkaitan</h4><p>Keputusan pencegahan memakai frekuensi alami, faktor magnifikasi, torsi yang diteruskan, dan respons tumpuan yang telah dibahas pada subbab sebelumnya.</p>
  <h4>Kesalahan umum</h4><p>Jangan hanya memeriksa harmonik orde satu; harmonik pembakaran atau eksitasi kopling dapat menimbulkan resonansi pada orde lain.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Validasi Desain Isolasi Mesin dan Peta Transisi Seri</h2></summary>
<p><strong>Catatan:</strong> Bab ini menutup buku dengan studi kasus desain isolator terpadu dan pemetaan transisi ke Buku 28 (Redaman), Buku 34 (Fourier/Acak), dan Buku 35 (Diagnosis).</p>
  <details>
  <summary><h3>A. Alur Lengkap Desain Isolator dari Spesifikasi Mesin ke Pemilihan Pegas</h3></summary>
  <p><strong>Catatan:</strong> Contoh desain untuk pompa sentrifugal yang dipasang pada empat isolator pegas identik. Gaya dinamis, kapasitas beban tiap isolator, kekakuan alas, dan batas gerak tetap perlu diperiksa pada desain rinci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah data massa dan frekuensi operasi mesin menjadi kekakuan pegas awal yang dapat dievaluasi terhadap kebutuhan isolasi.</p>
  <h4>Poin bahasan</h4><p>['Tentukan massa operasi mesin, termasuk fluida atau komponen yang bergerak bersama mesin.', 'Catat rentang frekuensi putar, gaya pengganggu, batas gerak yang diizinkan, dan kekakuan struktur penyangga.', 'Pilih frekuensi alami sasaran berdasarkan pemisahan dari frekuensi operasi, lalu periksa rasio frekuensi dan transmissibilitas gaya.', 'Bagikan beban ke isolator dengan mempertimbangkan pusat massa, eksentrisitas, dan kemungkinan beban tidak merata.']</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan vertikal total isolator adalah jumlah kekakuan pegas yang bekerja paralel dalam arah vertikal. Untuk pendekatan satu derajat kebebasan, frekuensi alami ditentukan oleh massa efektif dan kekakuan total.</p>
  <h4>Rumus &amp; prosedur</h4><p>['ω_n = √(k/m)', 'δ_st = mg/k', 'r = ω/ω_n', 'T_F = √(1 + (2ζr)²) / √((1 − r²)² + (2ζr)²)']</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa bermassa 120 kg ditopang empat pegas identik. Jika kekakuan total dipilih 480.000 N/m, kekakuan tiap pegas adalah 120.000 N/m. Frekuensi alami pendekatan satu derajat kebebasan adalah ω_n = √(480.000/120) = √4.000 ≈ 63,25 rad/s. Defleksi statisnya δ_st = 120 × 9,81 / 480.000 ≈ 0,00245 m atau 2,45 mm. Nilai ini adalah titik awal pemilihan, bukan bukti bahwa target transmissibilitas sudah terpenuhi.</p>
  <h4>Batas Cakupan</h4><p>Model satu derajat kebebasan tidak menangkap rocking, kelenturan alas, interaksi pipa, atau perubahan kekakuan pegas terhadap beban. Evaluasi tersebut diperlukan sebelum menetapkan perangkat akhir.</p>
  <h4>Keterkaitan</h4><p>Hasil pemilihan pegas menjadi masukan untuk pemeriksaan lintasan start dan stop karena mesin harus melewati daerah dekat resonansi.</p>
  <h4>Kesalahan umum</h4><p>Membagi beban sama rata tanpa memeriksa pusat massa dapat membebani satu pegas melebihi kapasitasnya. Kekakuan nominal juga tidak boleh langsung dianggap sebagai kekakuan terpasang bila alas atau sambungan ikut lentur.</p>
  <p><strong>Sumber:</strong> Rao (2018)</p>
  </details>
  <details>
  <summary><h3>B. Pemeriksaan Keamanan Saat Melewati Resonansi ketika Start dan Stop</h3></summary>
  <p><strong>Catatan:</strong> Skenario ini membahas kompresor refrigerasi yang mengalami kenaikan dan penurunan putaran selama start dan stop, bukan kondisi operasi tunak pada putaran nominal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah respons transien ketika frekuensi eksitasi melintasi frekuensi alami dapat diterima bagi mesin, isolator, dan sambungan di sekitarnya.</p>
  <h4>Poin bahasan</h4><p>['Identifikasi frekuensi alami dominan dan rentang putaran yang membuat rasio frekuensi mendekati satu.', 'Periksa amplitudo respons, gaya pada tumpuan, gerak relatif pipa, serta durasi tinggal di sekitar resonansi.', 'Tinjau laju perubahan putaran dan pola start berulang sebagai bagian dari kondisi operasi.', 'Bandingkan respons yang diperkirakan dengan batas gerak dan batas beban yang ditetapkan untuk peralatan.']</p>
  <h4>Definisi &amp; notasi</h4><p>Melewati resonansi adalah proses transien ketika frekuensi eksitasi berubah melintasi frekuensi alami sistem. Respons selama lintasan dipengaruhi oleh redaman dan laju perubahan frekuensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>['r(t) = ω(t)/ω_n', 'ω_n = √(k/m)', 'δ_st = mg/k']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kompresor refrigerasi, teknisi dapat merekam putaran dan perpindahan rumah kompresor selama start serta stop. Jika rekaman menunjukkan puncak gerak pada rentang putaran tertentu, rentang itu perlu dibandingkan dengan frekuensi alami hasil identifikasi. Tanpa data massa, kekakuan, redaman, dan riwayat putaran, amplitudo lintasan resonansi tidak dapat dihitung secara sahih.</p>
  <h4>Batas Cakupan</h4><p>Rumus respons harmonik tunak tidak menggambarkan sepenuhnya lintasan resonansi yang berubah terhadap waktu. Kecepatan perubahan putaran, kondisi awal, dan dinamika kendali dapat memerlukan analisis transien.</p>
  <h4>Keterkaitan</h4><p>Jika gaya pengganggu selama start atau stop berupa pulsa, ketukan, atau pola periodik yang tidak sinusoidal, representasi harmonik tunggal perlu ditinjau ulang dengan analisis Fourier.</p>
  <h4>Kesalahan umum</h4><p>Menganggap puncak resonansi saat operasi tunak selalu sama dengan puncak saat start dapat menghasilkan perkiraan yang keliru. Mengabaikan kontak mekanis dan gerak pipa juga dapat menyembunyikan sumber risiko.</p>
  <p><strong>Sumber:</strong> Inman (2014)</p>
  </details>
  <details>
  <summary><h3>C. Kapan Gaya Luar Non-Harmonik Memerlukan Analisis Fourier (Buku 34)</h3></summary>
  <p><strong>Catatan:</strong> Skenario ini menggunakan mesin pres eksentrik yang memberi beban berulang berupa pulsa tajam pada setiap siklus kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan pendekatan gaya sinusoidal tunggal tidak cukup untuk memprediksi respons isolasi mesin.</p>
  <h4>Poin bahasan</h4><p>['Kenali bentuk gaya yang memiliki pulsa singkat, ketukan, jeda, atau perubahan tajam dalam satu periode.', 'Uraikan gaya periodik menjadi komponen frekuensi agar kontribusi harmonik dekat resonansi dapat diperiksa.', 'Hitung respons tiap komponen dengan mempertimbangkan frekuensi alami dan redaman sistem.', 'Gabungkan kontribusi respons sesuai fase dan metode analisis yang sesuai dengan kebutuhan desain.']</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis Fourier menyatakan gaya periodik sebagai gabungan komponen sinusoidal pada frekuensi dasar dan harmoniknya. Komponen harmonik dapat memicu respons besar apabila berada dekat frekuensi alami.</p>
  <h4>Rumus &amp; prosedur</h4><p>['F(t) = F₀ + Σ[a_n cos(nω₀t) + b_n sin(nω₀t)]', 'r_n = nω₀/ω_n', 'ω_n = √(k/m)']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pres eksentrik, gaya kontak yang singkat setiap putaran tidak menyerupai sinus murni. Analisis yang hanya memakai frekuensi putar dapat melewatkan harmonik lebih tinggi yang mungkin dekat dengan frekuensi alami rangka atau dudukan. Koefisien harmonik harus diperoleh dari riwayat gaya terukur atau model gaya yang tervalidasi.</p>
  <h4>Batas Cakupan</h4><p>Uraian Fourier untuk sinyal periodik memerlukan data atau model bentuk gaya yang memadai. Untuk gaya tunggal yang tidak berulang atau kondisi dengan parameter berubah terhadap waktu, metode analisis lain mungkin lebih tepat.</p>
  <h4>Keterkaitan</h4><p>Bab ini memakai hasil komponen harmonik untuk menilai respons isolator. Penurunan koefisien dan penggabungan respons gaya non-harmonik dibahas lebih lanjut dalam Buku 34.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan setiap gaya periodik hanya memiliki komponen pada frekuensi putar dapat mengabaikan harmonik penting dari benturan, celah, atau proses pemotongan.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998)</p>
  </details>
  <details>
  <summary><h3>D. Kapan Mekanisme Redaman Kompleks Memerlukan Buku 28</h3></summary>
  <p><strong>Catatan:</strong> Skenario ini membahas dudukan mesin diesel pada kendaraan industri dengan elemen elastomer yang sifatnya berubah terhadap suhu dan frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kondisi ketika model redaman viskos sederhana tidak lagi mewakili perilaku mekanisme isolasi.</p>
  <h4>Poin bahasan</h4><p>['Periksa apakah respons menunjukkan histeresis, kekakuan dinamis bergantung frekuensi, atau perubahan sifat akibat suhu.', 'Bedakan redaman viskos sederhana dari redaman material, gesekan kering, dan mekanisme redaman nonlinier.', 'Uji pengaruh amplitudo, prategang, penuaan, dan kondisi lingkungan pada karakteristik dudukan.', 'Gunakan model lanjutan bila hasil pengukuran tidak cocok dengan prediksi model satu derajat kebebasan linear.']</p>
  <h4>Definisi &amp; notasi</h4><p>Redaman kompleks mencakup mekanisme yang tidak dapat dijelaskan cukup baik dengan gaya redam yang sebanding langsung dengan kecepatan. Sifat efektifnya dapat bergantung pada frekuensi, amplitudo, suhu, atau riwayat pembebanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>['ζ = c/(2√(km))', 'ω_n = √(k/m)', 'r = ω/ω_n']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dudukan elastomer mesin diesel, uji pada kondisi dingin dan panas dapat memperlihatkan kekakuan dinamis serta lebar loop histeresis yang berbeda. Jika satu nilai c tidak mampu merepresentasikan kedua kondisi tersebut, model redaman viskos tunggal tidak layak dipakai tanpa validasi tambahan.</p>
  <h4>Batas Cakupan</h4><p>Parameter redaman hasil satu pengujian tidak otomatis berlaku untuk seluruh rentang frekuensi, suhu, dan amplitudo operasi. Identifikasi model perlu didukung prosedur uji yang sesuai.</p>
  <h4>Keterkaitan</h4><p>Pembahasan lanjutan mengenai model redaman dan respons dengan mekanisme lebih rumit tersedia dalam Buku 28.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan satu nilai rasio redaman untuk seluruh kondisi operasi dapat memberi prediksi yang terlalu optimistis atau terlalu konservatif, tergantung keadaan aktual.</p>
  <p><strong>Sumber:</strong> Kelly (2012)</p>
  </details>
  <details>
  <summary><h3>E. Jembatan Menuju Spektrum dan Diagnosis Lapangan (Buku 35)</h3></summary>
  <p><strong>Catatan:</strong> Skenario ini menggunakan kipas ventilasi gedung yang menunjukkan getaran meningkat setelah penggantian bantalan dan perubahan kekakuan dudukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan perhitungan desain isolasi dengan pengukuran getaran dan diagnosis sumber masalah di lapangan.</p>
  <h4>Poin bahasan</h4><p>['Ukur getaran pada rumah mesin, alas, dan struktur penerima dengan kondisi operasi yang tercatat.', 'Bandingkan amplitudo, frekuensi dominan, dan fase pengukuran dengan prediksi model isolasi.', 'Periksa apakah puncak spektrum terkait putaran, harmonik, kelonggaran, ketakseimbangan, atau resonansi struktur.', 'Catat konfigurasi pemasangan, kondisi beban, dan lokasi sensor agar hasil antar pengujian dapat dibandingkan.']</p>
  <h4>Definisi &amp; notasi</h4><p>Spektrum getaran menggambarkan kandungan frekuensi sinyal terukur. Diagnosis lapangan menggabungkan spektrum dengan kondisi mesin, lokasi pengukuran, fase, dan riwayat operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>['ω_n = √(k/m)', 'r = ω/ω_n', 'T_F = √(1 + (2ζr)²) / √((1 − r²)² + (2ζr)²)']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kipas ventilasi, pengukuran sebelum dan sesudah penggantian bantalan dapat menunjukkan perubahan puncak spektrum atau amplitudo pada dudukan. Temuan tersebut perlu dibandingkan dengan putaran kipas dan karakteristik isolator; puncak spektrum saja belum cukup untuk memastikan penyebabnya.</p>
  <h4>Batas Cakupan</h4><p>Hasil pengukuran dipengaruhi pemasangan sensor, rentang frekuensi, resolusi, kondisi operasi, dan jalur rambat getaran. Diagnosis memerlukan data yang dapat diulang dan konteks mesin yang lengkap.</p>
  <h4>Keterkaitan</h4><p>Buku 35 menjadi lanjutan untuk membaca spektrum dan mengembangkan diagnosis berbasis pengukuran lapangan setelah rancangan isolasi dievaluasi.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan kerusakan hanya dari satu puncak spektrum tanpa memeriksa putaran, lokasi sensor, dan kondisi beban dapat mengarah pada tindakan perawatan yang tidak tepat.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018</p>
  </details>
</details>

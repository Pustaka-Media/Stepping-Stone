<h1>Teori Pertubasi Stasioner: E_n dan Waktu-Independent</h1>

<h2>Daftar Bab Buku 16</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas teori perturbasi tak bergantung waktu: koreksi energi dan keadaan eigen orde pertama/kedua, kasus terdegenerasi, osilator harmonik anharmonik, efek Stark, struktur halus (relativistik dan spin-orbit), efek Zeeman, ukuran inti dan hyperfine, atom helium, orde tinggi, serta perbandingan dengan metode variasi dan WKB. Perturbasi bergantung waktu dibahas pada Buku 17.</p>

<details>
<summary><h2>Bab 1: Fondasi Metode Perturbasi Stasioner</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada koreksi energi dan eigenstate untuk Hamiltonian tak bergantung waktu, dengan asumsi sistem tak-degenerat kecuali dinyatakan lain.</p>
  <details>
  <summary><h3>A. Mengapa sebagian besar Hamiltonian nyata tidak terselesaikan eksak</h3></summary>
  <p><strong>Catatan:</strong> Interaksi antarkomponen dan geometri potensial pada sistem nyata umumnya menghasilkan persamaan eigen yang tidak dapat dipisahkan menjadi bentuk analitik tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan mengapa interaksi elektron dalam helium menyulitkan pemisahan persamaan Schrödinger dan menghitung estimasi energi orde pertama untuk fungsi uji yang ditentukan.</p>
  <h4>Poin bahasan</h4><p>Untuk helium, suku interaksi Coulomb antar-elektron menghubungkan koordinat kedua elektron sehingga Hamiltonian tidak terpisah menjadi dua persamaan hidrogen independen. Dengan fungsi produk orbital 1s hidrogenik bermuatan inti efektif Z=2, energi harapan produk tersebut adalah -2,75 hartree, suatu estimasi variational dan bukan energi eksak. (Griffiths &amp; Schroeter, 2018, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Hamiltonian H adalah operator energi total, dengan satuan joule dalam SI; hartree (Ha) adalah satuan energi atomik, 1 Ha ≈ 4,359744722×10^-18 J; Z adalah nomor atom tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk fungsi produk 1s dengan Z=2, E(Z)=Z^2(-1 Ha)+ (5Z/8) Ha; langkah 1: substitusikan Z=2 sehingga E= -4 Ha+ (10/8) Ha; langkah 2: jumlahkan, E= -2,75 Ha.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus helium dengan produk orbital 1s, Z=2: E= -2,75 Ha; latihan: hitung E untuk Z=1 dengan rumus yang sama (Jawaban: -0,375 Ha).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berhenti pada alasan ketakterpecahan dan contoh estimasi stasioner, tanpa membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membuka fondasi sebelum 1B memperkenalkan pemisahan Hamiltonian.</p>
  <h4>Kesalahan umum</h4><p>Menyebut estimasi -2,75 Ha sebagai energi eksak helium keliru karena nilai itu berasal dari satu fungsi uji produk orbital.</p>
  </details>
  <details>
  <summary><h3>B. Pemisahan Hamiltonian H = H_0 + λH&#x27; dengan parameter kecil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan Hamiltonian tak terganggu H_0, operator perturbasi H&#x27;, serta parameter tak berdimensi λ yang mengatur kekuatan gangguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi H_0, H&#x27;, dan λ dari matriks Hamiltonian dua tingkat serta memeriksa bahwa λH&#x27; memiliki satuan energi.</p>
  <h4>Poin bahasan</h4><p>Pemisahan H=H_0+λH&#x27; berguna bila eigenstate H_0 diketahui dan kontribusi λH&#x27; kecil dibanding skala energi relevan. Dalam contoh dua tingkat, elemen luar diagonal H&#x27; mencampur keadaan dasar dan tereksitasi, sedangkan λ menyatakan besar kopling relatif. (Griffiths &amp; Schroeter, 2018, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>H dan H&#x27; adalah operator energi dalam joule atau eV; λ adalah parameter tanpa satuan; |n^(0) di atas  adalah eigenstate H_0 ternormalisasi; eV adalah satuan energi, dengan 1 eV=1,602176634×10^-19 J.</p>
  <h4>Rumus &amp; prosedur</h4><p>H(λ)=H_0+λH&#x27;; langkah 1: tulis H_0=diag(1,3) eV dan H&#x27;=((0,0,2),(0,2,0)) eV dalam basis dua tingkat; langkah 2: untuk λ=0,1, bentuk H=((1,0,2λ),(2λ,3)) eV = ((1,0,2),(0,2,3)) eV.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan H_0=diag(1,3) eV, H&#x27;=((0,2),(2,0)) eV dan λ=0,1, elemen luar diagonal λH&#x27; bernilai 0,2 eV; latihan: hitung elemen tersebut untuk λ=0,05 (Jawaban: 0,10 eV).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya membangun pemisahan operator stasioner, tanpa membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab 1B mengikuti 1A dan menyiapkan ekspansi pada 1C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap λ selalu berdimensi energi keliru dalam konvensi ini, sebab λ tak berdimensi dan λH&#x27; yang berdimensi energi.</p>
  </details>
  <details>
  <summary><h3>C. Ekspansi deret daya untuk energi E_n dan eigenstate |n⟩ </h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan koefisien koreksi energi dan keadaan eigen untuk tingkat tak-degenerat melalui ekspansi pangkat λ di sekitar λ=0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung koreksi energi orde pertama dan koefisien keadaan orde pertama dari elemen matriks H&#x27; pada basis eigen H_0.</p>
  <h4>Poin bahasan</h4><p>Untuk keadaan tak-degenerat, energi sampai orde pertama adalah E_n^(0)+λ⟨n^(0)|H&#x27;|n^(0)⟩. Koefisien pencampuran keadaan lain pada orde pertama berbanding terbalik dengan selisih energi tak terganggu, sehingga tingkat berdekatan dapat memperbesar koreksi keadaan. (Griffiths &amp; Schroeter, 2018, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>E_n^(k) adalah koefisien energi orde k dalam joule atau eV; |n^(k) di atas  adalah koefisien keadaan orde k; H&#x27;_{mn}=⟨m^(0)|H&#x27;|n^(0)⟩ adalah elemen matriks energi.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_n=E_n^(0)+λE_n^(1)+O(λ^2), dengan E_n^(1)=H&#x27;_{nn}; |n minimal |n^(0) di atas +λΣ_{m≠n}[H&#x27;_{mn}/(E_n^(0)-E_m^(0))]|m^(0) di atas +O(λ^2); langkah 1: hitung E_n^(1)=H&#x27;_{nn}; langkah 2: hitung tiap rasio H&#x27;_{mn}/(E_n^(0)-E_m^(0)) untuk koefisien keadaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil E_1^(0)=1 eV, E_2^(0)=3 eV, H&#x27;_{11}=0,5 eV, H&#x27;_{21}=0,2 eV dan λ=0,1; diperoleh E_1≈1,05 eV dan koefisien |2^(0) di atas  pada |1⟩ sebesar -0,01; latihan: hitung E_1^(1) (Jawaban: 0,5 eV).</p>
  <h4>Batas Cakupan</h4><p>Rumus di sini berlaku untuk koreksi stasioner tak-degenerat pada orde yang dinyatakan, tanpa membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab 1C menerapkan pemisahan 1B dan menjadi dasar pemeriksaan validitas pada 1D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan penyebut E_n^(0)-E_m^(0) tanpa memastikan kedua tingkat tidak degenerat membuat rumus koreksi keadaan tak-degenerat tidak sah.</p>
  </details>
  <details>
  <summary><h3>D. Syarat validitas: pergeseran energi jauh lebih kecil dari celah tingkat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memakai perbandingan koreksi terhadap celah energi untuk menilai apakah ekspansi perturbasi orde rendah dapat dipercaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rasio koreksi terhadap celah dan menyatakan secara kuantitatif apakah contoh memenuhi kriteria kecilnya perturbasi.</p>
  <h4>Poin bahasan</h4><p>Untuk pasangan tingkat yang terhubung, parameter pencampuran orde pertama memiliki besar |λH&#x27;_{mn}/(E_n^(0)-E_m^(0))|. Nilai yang jauh di bawah satu mendukung perlakuan perturbatif, tetapi tidak menjamin konvergensi deret pada semua orde. (Griffiths &amp; Schroeter, 2018, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>ΔE adalah celah energi dalam eV atau joule; δE adalah besar pergeseran energi dalam satuan yang sama; rasio δE/ΔE tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>r=|δE|/ΔE; langkah 1: tentukan celah ΔE=|E_m^(0)-E_n^(0)|; langkah 2: bagi besar pergeseran δE dengan ΔE dan bandingkan r dengan satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika δE=0,02 eV dan ΔE=0,50 eV, maka r=0,02/0,50=0,04; latihan: untuk δE=0,10 eV dengan celah sama, hitung r (Jawaban: 0,20).</p>
  <h4>Batas Cakupan</h4><p>Kriteria ini menilai validitas ekspansi stasioner orde rendah saja, tanpa membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab 1D memeriksa penggunaan rumus 1C sebelum perbandingan metode pada 1E.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan pergeseran dengan energi total, bukan dengan celah tingkat relevan, dapat menyamarkan pencampuran kuat antar-keadaan.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan perturbasi stasioner terhadap metode variasi dan WKB</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan jenis keluaran dan asumsi perturbasi stasioner, metode variasi, serta pendekatan WKB untuk masalah energi kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih metode awal yang sesuai dari informasi apakah H_0 terselesaikan, fungsi coba tersedia, atau potensial berubah perlahan.</p>
  <h4>Poin bahasan</h4><p>Perturbasi stasioner menggunakan solusi H_0 dan mengembangkan koreksi dalam parameter gangguan, sedangkan metode variasi memberi batas atas energi dasar dari nilai harapan fungsi uji ternormalisasi. WKB mengandalkan aksi yang berubah perlahan pada skala panjang gelombang lokal dan umumnya memberi kuantisasi semiklasik, bukan deret dalam λ. (Griffiths &amp; Schroeter, 2018, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>E_var adalah energi harapan fungsi uji dalam joule atau eV; ħ adalah konstanta Planck tereduksi dalam J·s; p(x) adalah momentum lokal dalam kg·m/s; λ tetap merupakan parameter perturbasi tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_var=⟨ψ|H|ψ⟩/⟨ψ|ψ⟩ dan syarat kuantisasi WKB ∫_a^b p(x)dx=(n+1/2)πħ; langkah 1: normalkan ψ dan hitung E_var; langkah 2: untuk WKB, tentukan titik balik a,b lalu evaluasi integral momentum.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk osilator harmonik dengan fungsi keadaan dasar eksak, E_0=ħω/2; pada ω=1,00×10^15 rad/s dan ħ=1,054571817×10^-34 J·s, E_0=5,272859085×10^-20 J; latihan: hitung energi untuk ω setengah nilai itu (Jawaban: 2,6364295425×10^-20 J).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini hanya menyangkut metode untuk energi stasioner, tanpa membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab 1E menggunakan kriteria 1D untuk membandingkan metode sebelum batas cakupan ditegaskan pada 1F.</p>
  <h4>Kesalahan umum</h4><p>Menganggap metode variasi dan WKB sama-sama menghasilkan deret perturbasi dalam λ adalah keliru karena keduanya memakai prinsip pendekatan yang berbeda.</p>
  </details>
  <details>
  <summary><h3>F. Pembagian cakupan Buku 16 terhadap Buku 17 (bergantung waktu)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan batas editorial antara koreksi keadaan stasioner dalam Buku 16 dan evolusi akibat gangguan eksplisit terhadap waktu dalam Buku 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengklasifikasikan satu persoalan berdasarkan ada atau tidaknya ketergantungan waktu eksplisit pada Hamiltonian.</p>
  <h4>Poin bahasan</h4><p>Buku 16 membahas nilai eigen energi dan koreksi eigenstate untuk Hamiltonian yang tidak bergantung waktu secara eksplisit. Gangguan V(t) dan perubahan probabilitas transisi akibat evolusi waktu ditempatkan pada Buku 17. (Griffiths &amp; Schroeter, 2018, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>H adalah Hamiltonian dalam joule atau eV; t adalah waktu dalam sekon; V(t) adalah operator energi yang bergantung eksplisit pada waktu; E_n adalah nilai eigen energi stasioner.</p>
  <h4>Rumus &amp; prosedur</h4><p>H(t)=H_0+V(t); langkah 1: periksa apakah ∂H/∂t=0; langkah 2: jika nol, klasifikasikan sebagai persoalan stasioner, sedangkan jika tidak nol, tempatkan analisis gangguan waktunya pada Buku 17.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk H(t)=H_0+0,10 eV cos(2π·10^12 s^-1 t)A dengan A operator tak berdimensi, ∂H/∂t tidak identik nol sehingga kasus ini masuk cakupan Buku 17; latihan: klasifikasikan H=H_0+0,02 eV B dengan B tetap (Jawaban: stasioner, cakupan Buku 16).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya menetapkan batas cakupan, tanpa mengembangkan perturbasi bergantung waktu maupun menghitung laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab 1F menutup Bab 1 setelah perbandingan metode pada 1E dan merangkum batas bagi seluruh subbab 1A sampai 1F.</p>
  <h4>Kesalahan umum</h4><p>Menggolongkan gangguan sebagai stasioner hanya karena amplitudonya kecil mengabaikan ketergantungan waktu eksplisit pada operator.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Perturbasi Orde Pertama Tak Terdegenerasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada koreksi energi orde pertama untuk keadaan tak terdegenerasi dalam perturbasi stasioner, tanpa membahas koreksi keadaan atau teori orde lebih tinggi.</p>
  <details>
  <summary><h3>A. Penurunan koreksi energi orde pertama E_n^(1) =  di bawah n|H&#x27;|n⟩ </h3></summary>
  <p><strong>Catatan:</strong> Menurunkan koreksi energi dari persamaan nilai eigen dengan mengembangkan Hamiltonian dan energi terhadap parameter kecil tak berdimensi λ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperoleh E_n^(1) dengan menyisipkan deret perturbasi ke persamaan Schrödinger dan mengambil koefisien λ.</p>
  <h4>Poin bahasan</h4><p>Tuliskan H = H_0 + λH&#x27; dan E_n = E_n^(0) + λE_n^(1) + O(λ²), dengan H_0|n⟩ = E_n^(0)|n⟩ . Mengalikan persamaan orde λ dengan  di bawah n| serta memakai normalisasi  di bawah n|n⟩ = 1 menghasilkan E_n^(1) =  di bawah n|H&#x27;|n⟩ (Griffiths &amp; Schroeter, 2018, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>H_0 adalah Hamiltonian tak terganggu (J); H&#x27; adalah operator gangguan (J); λ adalah parameter perturbasi tak berdimensi; E_n^(0) dan E_n^(1) masing-masing adalah energi tak terganggu dan koefisien koreksi (J); |n⟩ adalah keadaan eigen ternormalisasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>(H_0 + λH&#x27;)(|n⟩ + λ|n^(1) di atas ) = (E_n^(0) + λE_n^(1))(|n⟩ + λ|n^(1) di atas ). Ambil koefisien λ: (H_0 − E_n^(0))|n^(1) di atas  + (H&#x27; − E_n^(1))|n⟩ = 0; kalikan dari kiri dengan  di bawah n| dan gunakan  di bawah n|H_0 = E_n^(0) di bawah n| untuk memperoleh E_n^(1) =  di bawah n|H&#x27;|n⟩ .</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk keadaan ternormalisasi |n⟩ = (|a⟩ + |b⟩ )/√2 dan gangguan H&#x27; = diag(2, 4) eV pada basis {|a⟩ , |b⟩ }, E_n^(1) = (2 + 4)/2 = 3 eV. Latihan: jika H&#x27; = diag(1, 5) eV untuk keadaan yang sama, tentukan E_n^(1) (Jawaban: 3 eV).</p>
  <h4>Batas Cakupan</h4><p>Cakupan berhenti pada penurunan koreksi energi orde pertama dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab A membuka rangkaian Bab 2 dan menjadi dasar bagi subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan faktor normalisasi pada keadaan, sehingga nilai harap yang dihitung bukan koreksi energi untuk keadaan ternormalisasi.</p>
  </details>
  <details>
  <summary><h3>B. Interpretasi fisis: nilai harap gangguan pada keadaan tak terganggu</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan koreksi energi sebagai nilai harap operator gangguan dalam keadaan tak terganggu, bukan dalam keadaan yang telah dikoreksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung dan menafsirkan perubahan energi orde pertama dari nilai harap gangguan pada keadaan ternormalisasi.</p>
  <h4>Poin bahasan</h4><p>Untuk keadaan tak terganggu |n⟩ , koreksi orde pertama adalah integral gangguan berbobot rapat peluang keadaan tersebut. Tanda nilai harap menunjukkan arah pergeseran energi pada orde pertama, sedangkan besarannya ditentukan oleh tumpang tindih keadaan dengan wilayah tempat gangguan bekerja (Griffiths &amp; Schroeter, 2018, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai harap  di bawah H&#x27; di atas  =  di bawah n|H&#x27;|n⟩ memiliki satuan joule (J); dalam representasi posisi, ψ_n(x) adalah fungsi gelombang ternormalisasi dengan |ψ_n(x)|² sebagai rapat peluang (m⁻¹ untuk satu dimensi).</p>
  <h4>Rumus &amp; prosedur</h4><p>E_n^(1) = ∫ψ_n*(x)V&#x27;(x)ψ_n(x) dx = ∫|ψ_n(x)|²V&#x27;(x) dx. Langkah 1: kalikan potensial gangguan dengan rapat peluang; langkah 2: integralkan pada seluruh domain untuk memperoleh koreksi energi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada domain 0 ≤ x ≤ L, ambil ψ(x) = √(2/L) sin(πx/L) dan V&#x27;(x) = V_0x/L dengan V_0 = 2,00 eV. Karena keadaan ini memiliki  di bawah x di atas  = L/2, diperoleh E^(1) = V_0/2 = 1,00 eV. Latihan: untuk V_0 = 0,80 eV, hitung E^(1) (Jawaban: 0,40 eV).</p>
  <h4>Batas Cakupan</h4><p>Cakupan berhenti pada interpretasi nilai harap untuk energi stasioner dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab B mengikuti A dan menyiapkan penerapan pada sumur potensial di C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai harap pada keadaan yang telah dikoreksi saat menghitung E_n^(1), padahal rumus orde pertama memakai keadaan tak terganggu.</p>
  </details>
  <details>
  <summary><h3>C. Contoh 1: sumur potensial tak hingga dengan lantai miring</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan rumus orde pertama pada sumur tak hingga satu dimensi dengan gangguan potensial yang meningkat linear dari x = 0 hingga x = L.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperoleh koreksi energi setiap tingkat sumur dari integral fungsi gelombang tak terganggu dan mengevaluasi hasil numeriknya.</p>
  <h4>Poin bahasan</h4><p>Keadaan eigen ternormalisasi dalam sumur 0  di bawah  x  di bawah  L adalah ψ_n(x) = √(2/L) sin(nπx/L), dengan n bilangan bulat positif. Untuk V&#x27;(x) = V_0x/L, simetri rapat peluang terhadap titik tengah memberikan  di bawah x di atas  = L/2 dan E_n^(1) = V_0/2 untuk setiap n (Griffiths &amp; Schroeter, 2018, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>L adalah lebar sumur (m); n adalah indeks tingkat tanpa satuan; V_0 adalah kenaikan potensial dari x = 0 ke x = L (J); energi tak terganggu sumur adalah E_n^(0) = n²π²ħ²/(2mL²) (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>E_n^(1) = ∫₀ᴸ(2/L)sin²(nπx/L)V_0x/L dx = V_0/2. Langkah 1: substitusikan ψ_n dan V&#x27;(x) ke integral nilai harap; langkah 2: evaluasi integral, atau gunakan simetri |ψ_n|² untuk memperoleh  di bawah x di atas  = L/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk V_0 = 0,120 eV, koreksi setiap tingkat adalah E_n^(1) = 0,120/2 = 0,060 eV, sehingga hingga orde pertama E_n ≈ E_n^(0) + 0,060 eV. Latihan: tentukan koreksi jika V_0 = 0,200 eV (Jawaban: 0,100 eV).</p>
  <h4>Batas Cakupan</h4><p>Cakupan hanya lantai miring linear dan koreksi energinya pada orde pertama, bukan perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab C mengikuti B dan menjadi penerapan khusus sebelum contoh osilator harmonik pada D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap koreksi bergantung pada n; untuk gangguan linear ini, simetri rapat peluang setiap keadaan sumur membuat  di bawah x di atas  = L/2.</p>
  </details>
  <details>
  <summary><h3>D. Contoh 2: osilator harmonik dengan gangguan x^4 atau x^3</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan nilai harap gangguan kuartik dan kubik pada keadaan eigen osilator harmonik tak terganggu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menggunakan rumus nilai harap osilator untuk menghitung koreksi kuartik dan mengenali hasil nol untuk gangguan kubik pada keadaan berparitas tertentu.</p>
  <h4>Poin bahasan</h4><p>Untuk osilator harmonik,  di bawah n|x⁴|n⟩ = 3(ħ/(2mω))²(2n² + 2n + 1), sehingga gangguan λx⁴ memberi koreksi energi λ kali nilai tersebut. Pada keadaan berparitas tertentu, integral x³ berbobot |ψ_n|² lenyap karena integrannya ganjil dan domainnya simetris (Griffiths &amp; Schroeter, 2018, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>m adalah massa (kg); ω adalah frekuensi sudut (rad s⁻¹); ħ adalah konstanta Planck tereduksi (J s); x adalah posisi (m); koefisien λ untuk gangguan λx⁴ bersatuan J m⁻⁴.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_n^(1) = λ di bawah n|x⁴|n⟩ = 3λ(ħ/(2mω))²(2n² + 2n + 1). Langkah 1: masukkan n, m, ω, ħ, dan λ; langkah 2: hitung faktor kuartik lalu kalikan λ; untuk gangguan μx³ gunakan E_n^(1) = μ di bawah n|x³|n⟩ .</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan satuan osilator dengan ħ = m = ω = 1 dan energi serta panjang dinyatakan dalam satuan osilator; untuk n = 0 dan λ = 0,010, diperoleh E_0^(1) = 3(0,010)/4 = 0,0075 satuan energi. Latihan: hitung E_1^(1) untuk λ = 0,010 dalam satuan yang sama (Jawaban: 0,0375 satuan energi).</p>
  <h4>Batas Cakupan</h4><p>Cakupan terbatas pada nilai harap x⁴ dan x³ untuk keadaan osilator tak terganggu dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab D mengikuti C dan menyiapkan pembahasan umum paritas pada E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan koefisien λ dengan satuan energi untuk gangguan λx⁴ dalam satuan SI; koefisien itu harus bersatuan J m⁻⁴.</p>
  </details>
  <details>
  <summary><h3>E. Mengapa gangguan ganjil sering memberi E_n^(1) = 0 karena paritas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan syarat paritas yang membuat nilai harap gangguan ganjil lenyap dan membatasi kesimpulan tersebut pada domain serta keadaan yang memiliki simetri sesuai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan apakah koreksi orde pertama akibat gangguan ganjil nol dengan memeriksa paritas keadaan, operator, dan domain integrasi.</p>
  <h4>Poin bahasan</h4><p>Jika |n⟩ memiliki paritas tertentu, maka |ψ_n(x)|² genap; untuk V&#x27;(x) ganjil pada domain simetris, hasil kali |ψ_n(x)|²V&#x27;(x) ganjil dan integralnya nol. Hasil ini menyatakan koreksi energi orde pertama nol, bukan bahwa gangguan tidak memengaruhi energi pada semua orde (Griffiths &amp; Schroeter, 2018, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi genap memenuhi f(−x) = f(x), sedangkan fungsi ganjil memenuhi f(−x) = −f(x); paritas adalah sifat transformasi terhadap x → −x; μ pada gangguan μx³ bersatuan J m⁻³.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_n^(1) = ∫₋∞^∞|ψ_n(x)|²μx³ dx = 0 jika |ψ_n(x)|² genap dan domain simetris. Langkah 1: tentukan paritas |ψ_n|² dan μx³; langkah 2: jika integrannya ganjil pada domain simetris, pasangkan kontribusi x dan −x untuk memperoleh nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Keadaan dasar osilator harmonik memiliki |ψ_0(x)|² genap; untuk gangguan V&#x27;(x) = μx³ pada seluruh garis, integran nilai harap ganjil sehingga E_0^(1) = 0 J untuk setiap μ yang berhingga. Latihan: apakah E_n^(1) dari μx³ nol untuk keadaan osilator berparitas tertentu pada seluruh garis? (Jawaban: Ya, pada orde pertama).</p>
  <h4>Batas Cakupan</h4><p>Cakupan hanya pembatalan nilai harap ganjil pada orde pertama dalam keadaan dan domain simetris, bukan perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab E mengikuti D dan merangkum alasan simetri yang juga mendukung hasil pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan koreksi nol hanya karena operator gangguan ganjil tanpa memeriksa paritas keadaan dan kesimetrian domain integrasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Koreksi Keadaan Eigen Orde Pertama</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan koreksi keadaan eigen stasioner orde pertama untuk tingkat tak degenerat, dengan parameter perturbasi tak berdimensi λ dan tanpa membahas koreksi energi sebagai pokok utama.</p>
  <details>
  <summary><h3>A. Penurunan ekspansi koefisien pencampuran |n^(1) di atas </h3></summary>
  <p><strong>Catatan:</strong> Koefisien keadaan tak terganggu |m^(0) di atas  dalam koreksi |n^(1) di atas  ditentukan oleh elemen matriks perturbasi dan selisih energi tingkat m dan n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menurunkan dan menghitung koefisien c_m^(n) untuk tingkat tak degenerat dari persamaan eigen stasioner.</p>
  <h4>Poin bahasan</h4><p>Tuliskan H=H_0+λV, dengan H_0|k^(0) minimal E_k^(0)|k^(0) di atas , lalu substitusikan |n minimal |n^(0) di atas +λ|n^(1) di atas  ke persamaan eigen dan ambil proyeksi  di bawah m^(0)| untuk m≠n. Hasilnya c_m^(n)= di bawah m^(0)|V|n^(0) di atas /(E_n^(0)-E_m^(0)) dan |n^(1) minimal Σ_{m≠n}c_m^(n)|m^(0) di atas  (Griffiths &amp; Schroeter, 2018, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>λ adalah parameter perturbasi tak berdimensi; V adalah operator perturbasi berenergi joule (J); E_k^(0) adalah energi tak terganggu dalam J; c_m^(n) adalah amplitudo pencampuran tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>c_m^(n)=V_mn/(E_n^(0)-E_m^(0)), dengan V_mn= di bawah m^(0)|V|n^(0) di atas . Langkah 1: hitung V_mn; langkah 2: bagi dengan E_n^(0)-E_m^(0) untuk memperoleh c_m^(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk V_21=1,00×10^−3 eV, E_1^(0)=1,00 eV, dan E_2^(0)=1,20 eV, diperoleh c_2^(1)=0,00100/(1,00−1,20)=−0,00500. Latihan: jika V_21=2,00×10^−3 eV dan selisih energi tetap, tentukan c_2^(1) (Jawaban: −0,0100).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada pencampuran keadaan stasioner tak degenerat orde pertama dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab A menyiapkan dasar aljabar bagi subbab B yang menafsirkan dominasi pencampuran dari selisih energi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan penyebut E_m^(0)-E_n^(0) tanpa membalik tanda koefisien menghasilkan amplitudo dengan tanda yang keliru.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa keadaan tetangga dengan selisih energi kecil paling dominan</h3></summary>
  <p><strong>Catatan:</strong> Besar amplitudo pencampuran meningkat ketika elemen matriks tetap tetapi jarak energi |E_n^(0)-E_m^(0)| mengecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan dua amplitudo pencampuran dengan menghitung rasio yang memasukkan elemen matriks dan jarak energi masing-masing.</p>
  <h4>Poin bahasan</h4><p>Untuk tingkat n, kontribusi tingkat m berbanding lurus dengan |V_mn| dan berbanding terbalik dengan |E_n^(0)-E_m^(0)|, sehingga tingkat terdekat hanya dominan bila elemen matriksnya tidak meniadakan kontribusi itu. Jika selisih energi mendekati nol, rumus tak degenerat tidak lagi dapat diandalkan dan diperlukan perlakuan degenerat (Griffiths &amp; Schroeter, 2018, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak energi Δ_mn=|E_n^(0)-E_m^(0)| diukur dalam joule (J); |c_m^(n)| adalah besar amplitudo tak berdimensi; V_mn adalah elemen matriks perturbasi dalam J.</p>
  <h4>Rumus &amp; prosedur</h4><p>|c_m^(n)|=|V_mn|/Δ_mn. Langkah 1: hitung Δ_mn untuk tiap keadaan; langkah 2: bagi |V_mn| dengan Δ_mn lalu bandingkan hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dua kandidat pencampur dengan |V_2n|=|V_3n|=2,00×10^−3 eV, Δ_2n=0,100 eV, dan Δ_3n=0,500 eV, diperoleh |c_2^(n)|=0,0200 dan |c_3^(n)|=0,00400, sehingga keadaan 2 lima kali lebih dominan. Latihan: jika Δ_2n dinaikkan menjadi 0,200 eV dengan elemen matriks tetap, tentukan |c_2^(n)| (Jawaban: 0,0100).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada penjelasan dominasi pencampuran dalam perturbasi stasioner tak degenerat dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab B memakai koefisien yang diturunkan pada 3A dan mengantar pembahasan ortogonalitas pada 3C.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan keadaan terdekat selalu dominan tanpa membandingkan besar elemen matriks V_mn dapat memberikan urutan kontribusi yang salah.</p>
  </details>
  <details>
  <summary><h3>C. Sifat ortogonalitas antara |n^(0) di atas  dan |n^(1) di atas </h3></summary>
  <p><strong>Catatan:</strong> Pilihan normalisasi antara menetapkan komponen koreksi orde pertama sejajar dengan |n^(0) di atas  sama dengan nol, sehingga koreksinya ortogonal terhadap keadaan tak terganggu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan  di bawah n^(0)|n^(1) minimal 0 dari ekspansi pada basis eigen ortonormal dan menjelaskan pilihan normalisasinya.</p>
  <h4>Poin bahasan</h4><p>Ekspansi |n^(1) minimal Σ_{m≠n}c_m^(n)|m^(0) di atas  tidak memuat komponen |n^(0) di atas , sedangkan  di bawah n^(0)|m^(0) minimal 0 untuk m≠n. Karena itu  di bawah n^(0)|n^(1) minimal 0; ini merupakan pilihan normalisasi antara yang sah, bukan pernyataan bahwa koreksi selalu ortogonal tanpa pilihan tersebut (Griffiths &amp; Schroeter, 2018, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Keadaan |n^(0) di atas  dan |n^(1) di atas  adalah vektor keadaan;  di bawah n^(0)|n^(1) di atas  adalah hasil kali dalam tak berdimensi; ortogonal berarti hasil kali dalamnya nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>|n^(1) minimal Σ_{m≠n}c_m^(n)|m^(0) di atas  memberi  di bawah n^(0)|n^(1) minimal Σ_{m≠n}c_m^(n) di bawah n^(0)|m^(0) minimal 0. Langkah 1: masukkan ekspansi ke hasil kali dalam; langkah 2: gunakan ortonormalitas basis untuk meniadakan setiap suku.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk |n^(1) minimal 0,030|a^(0) di atas −0,040|b^(0) di atas , dengan |a^(0) di atas  dan |b^(0) di atas  ortogonal terhadap |n^(0) di atas , diperoleh  di bawah n^(0)|n^(1) minimal 0,030(0)−0,040(0)=0. Latihan: jika ditambahkan suku 0,010|n^(0) di atas  pada |n^(1) di atas , tentukan hasil kali dalamnya (Jawaban: 0,010).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada ortogonalitas koreksi keadaan stasioner orde pertama dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab C menggunakan ekspansi dari 3A dan menjadi dasar penjelasan normalisasi pada 3D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ortogonalitas berlaku tanpa menetapkan pilihan normalisasi antara mengabaikan kemungkinan adanya komponen sejajar pada |n^(1) di atas .</p>
  </details>
  <details>
  <summary><h3>D. Normalisasi fungsi gelombang terkoreksi hingga orde pertama</h3></summary>
  <p><strong>Catatan:</strong> Dengan pilihan normalisasi antara, keadaan terkoreksi memiliki norma satu hingga orde pertama karena perubahan normanya baru muncul pada orde λ kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menunjukkan bahwa |n^(0) di atas +λ|n^(1) di atas  telah ternormalisasi hingga orde pertama dan mengenali orde koreksi normalisasi berikutnya.</p>
  <h4>Poin bahasan</h4><p>Dari  di bawah n^(0)|n^(0) minimal 1 dan  di bawah n^(0)|n^(1) minimal 0, diperoleh norma kuadrat keadaan tak ternormalisasi sebesar 1+λ² di bawah n^(1)|n^(1) di atas . Maka tidak diperlukan faktor normalisasi tambahan pada orde λ, sedangkan faktor 1−λ² di bawah n^(1)|n^(1) di atas /2 baru memperbaiki norma hingga orde λ² (Griffiths &amp; Schroeter, 2018, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>λ adalah parameter tak berdimensi; norma keadaan adalah hasil kali dalam tak berdimensi; koreksi normalisasi orde λ² tidak mengubah hasil yang dipertahankan hanya sampai orde pertama.</p>
  <h4>Rumus &amp; prosedur</h4><p> di bawah n(λ)|n(λ) minimal 1+λ²Σ_{m≠n}|c_m^(n)|². Langkah 1: kembangkan hasil kali dalam dan gunakan  di bawah n^(0)|n^(1) minimal 0; langkah 2: abaikan suku orde λ² dan lebih tinggi untuk normalisasi orde pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λ=0,100 dan |n^(1) minimal 0,030|a^(0) di atas  dengan |a^(0) di atas  ortogonal terhadap |n^(0) di atas , norma kuadratnya 1+(0,100)²(0,030)²=1,000009; hingga orde pertama nilainya 1. Latihan: jika koefisien koreksi 0,040, berapa norma kuadrat sampai orde λ² untuk λ=0,100? (Jawaban: 1,000016).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada normalisasi keadaan stasioner hingga orde pertama serta catatan faktor orde kedua, tanpa membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab D menerapkan ortogonalitas pada 3C dan menyiapkan penerapan pencampuran keadaan pada 3E.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan faktor normalisasi orde λ² ke hasil yang diminta hanya sampai orde pertama dapat mencampuradukkan ketelitian antarorde.</p>
  </details>
  <details>
  <summary><h3>E. Contoh pencampuran keadaan paritas berlawanan dalam sumur 1D</h3></summary>
  <p><strong>Catatan:</strong> Potensial perturbasi yang ganjil terhadap pusat sumur mencampurkan keadaan dengan paritas berlawanan, sebagaimana dihitung untuk dua tingkat pertama sumur tak hingga satu dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung elemen matriks dan koefisien pencampuran orde pertama untuk perturbasi linear lemah pada sumur tak hingga 1D.</p>
  <h4>Poin bahasan</h4><p>Untuk sumur tak hingga 0 di bawah x di bawah L dengan V(x)=F(x−L/2), operator perturbasi ganjil terhadap pusat sumur memiliki elemen diagonal nol dan elemen luar diagonal antara tingkat berparitas berlawanan dapat tak nol. Fungsi eigen φ_n(x)=√(2/L)sin(nπx/L) memberi  di bawah 2|x−L/2|1 minimal −16L/(9π²), sehingga c_2^(1)= di bawah 2|V|1⟩ /(E_1^(0)−E_2^(0)) (Griffiths &amp; Schroeter, 2018, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>L adalah lebar sumur dalam meter (m); F adalah gaya dalam newton (N); V=F(x−L/2) berenergi joule (J); E_n^(0)=n²π²ℏ²/(2m_eL²) dalam J; paritas merujuk pada refleksi terhadap x=L/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>c_2^(1)=32m_eFL³/(27π⁴ℏ²). Langkah 1: hitung  di bawah 2|V|1 minimal −16FL/(9π²); langkah 2: bagi dengan E_1^(0)−E_2^(0)=−3π²ℏ²/(2m_eL²).</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil L=1,00 nm, F=1,00×10^−12 N, m_e=9,1093837×10^−31 kg, dan ℏ=1,054571817×10^−34 J s; rumus memberi c_2^(1)=0,00997 (tiga angka penting), sehingga |1⟩ ≈|1^(0) di atas +0,00997|2^(0) di atas  untuk λ=1 pada pendekatan orde pertama. Latihan: jika F digandakan dengan parameter perturbasi tetap, tentukan koefisien orde pertama (Jawaban: 0,0199).</p>
  <h4>Batas Cakupan</h4><p>Contoh dibatasi pada pencampuran stasioner orde pertama dalam sumur tak hingga 1D dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab E menerapkan koefisien pada 3A, dominasi jarak energi pada 3B, dan normalisasi pada 3D.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan pengurangan L/2 pada perturbasi mengubah paritas operator yang sedang dianalisis dan dapat membuat elemen matriks diagonal keliru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Perturbasi Orde Kedua Tak Terdegenerasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada koreksi energi orde kedua untuk tingkat tak terdegenerasi dalam Hamiltonian yang tidak bergantung waktu, termasuk perilaku saat jarak antartingkat mengecil.</p>
  <details>
  <summary><h3>A. Penurunan Rumus Koreksi Energi Orde Kedua</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan suku orde kedua dari persamaan eigen keadaan stasioner dengan normalisasi keadaan terkoreksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperoleh dan menggunakan rumus E_n^(2) untuk tingkat tak terdegenerasi dengan menjumlahkan kontribusi semua keadaan antara.</p>
  <h4>Poin bahasan</h4><p>Tuliskan H = H_0 + λH&#x27;, dengan H_0|n⟩ = E_n|n⟩ dan anggap E_n tidak berdegenerasi. Proyeksi persamaan eigen ke keadaan |n⟩ setelah memasukkan koreksi keadaan orde pertama menghasilkan E_n^(2) = Σ_{m≠n}|⟨m|H&#x27;|n⟩|²/(E_n − E_m) (Griffiths &amp; Schroeter, 2018, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>H dan H&#x27; adalah operator Hamiltonian dalam joule (J), λ parameter perturbasi tak berdimensi, |n⟩ keadaan tak terganggu, E_n energi tak terganggu dalam J, dan E_n^(2) koefisien koreksi energi orde kedua dalam J.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_n(λ) = E_n + λ⟨n|H&#x27;|n⟩ + λ²Σ_{m≠n}|⟨m|H&#x27;|n⟩|²/(E_n − E_m) + O(λ³). Langkah 1: hitung setiap elemen matriks ⟨m|H&#x27;|n⟩ dan kuadratkan nilai mutlaknya. Langkah 2: bagi tiap hasil dengan E_n − E_m, jumlahkan untuk semua m ≠ n, lalu kalikan dengan λ² untuk memperoleh kontribusi energi.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil dua tingkat dengan E_n = 3,0 eV, E_m = 1,0 eV, dan ⟨m|H&#x27;|n⟩ = 0,30 eV; untuk λ = 1, E_n^(2) = (0,30 eV)²/(2,0 eV) = 0,045 eV. Latihan: jika penyebutnya −2,0 eV dengan elemen matriks yang sama, hitung E_n^(2). (Jawaban: −0,045 eV.)</p>
  <h4>Batas Cakupan</h4><p>Rumus ini berlaku bagi tingkat tak terdegenerasi dan tidak mencakup perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi 4B dan menggunakan gagasan keadaan tak terganggu yang diperkenalkan pada Bab 3D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memasukkan m = n ke dalam jumlah, padahal suku diagonal sudah menjadi koreksi energi orde pertama.</p>
  </details>
  <details>
  <summary><h3>B. Tanda Negatif Koreksi Orde Kedua Keadaan Dasar</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan tanda koreksi energi orde kedua keadaan dasar dengan menggunakan urutan spektrum dan sifat kuadrat nilai mutlak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menunjukkan bahwa E_0^(2) ≤ 0 dan menyatakan syarat agar nilainya benar-benar negatif.</p>
  <h4>Poin bahasan</h4><p>Untuk keadaan dasar tak terdegenerasi, setiap tingkat lain memenuhi E_m  di atas  E_0 sehingga E_0 − E_m  di bawah  0. Karena |⟨m|H&#x27;|0⟩|² tidak negatif, setiap suku dalam jumlah koreksi berorde kedua tidak positif, dan jumlahnya negatif jika setidaknya satu elemen matriks luar-diagonal tidak nol (Griffiths &amp; Schroeter, 2018, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>E_0 adalah energi keadaan dasar tak terganggu dalam J, E_m adalah energi tingkat tereksitasi ke-m dalam J, dan E_0^(2) adalah koefisien koreksi energi orde kedua dalam J.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_0^(2) = Σ_{m di atas 0}|⟨m|H&#x27;|0⟩|²/(E_0 − E_m) ≤ 0. Langkah 1: pastikan setiap penyebut negatif karena E_m  di atas  E_0. Langkah 2: periksa apakah sedikitnya satu pembilang positif; jika ya, jumlahnya negatif, sedangkan jika semua nol, koreksinya nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: sistem diskret E_0 = 0 eV, E_1 = 1,0 eV, E_2 = 3,0 eV dengan elemen matriks 0,10 eV dan 0,30 eV menghasilkan E_0^(2) = -(0,10)^2/1,0 - (0,30)^2/3,0 = -0,010 - 0,030 = -0,040 eV (selalu negatif). Latihan: hitung E_0^(2) bila elemen matriks ke E_1 berubah menjadi 0,20 eV (Jawaban: -0,070 eV).</p>
  <h4>Batas Cakupan</h4><p>Bukti ini berlaku untuk keadaan dasar tak terdegenerasi dengan spektrum energi yang lebih tinggi dan tidak mencakup perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 4A dan menjadi dasar untuk memahami 4C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap koreksi selalu strictly negatif mengabaikan kasus ketika semua elemen matriks ⟨m|H&#x27;|0⟩ untuk m  di atas  0 bernilai nol, yang menghasilkan koreksi nol.</p>
  </details>
  <details>
  <summary><h3>C. Tolak-Menolak Tingkat Energi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pergeseran berlawanan arah pada dua tingkat yang berkopling dan menghubungkannya dengan koreksi energi orde kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan arah pergeseran kedua tingkat dari tanda penyebut koreksi orde kedua dan memeriksanya dengan model dua tingkat.</p>
  <h4>Poin bahasan</h4><p>Untuk dua tingkat tak terganggu dengan E_1  di bawah  E_2 dan elemen kopling V, tingkat bawah bergeser ke bawah sedangkan tingkat atas bergeser ke atas pada orde kedua. Solusi eksak model dua tingkat menunjukkan bahwa jarak energi meningkat dari E_2 − E_1 menjadi √((E_2 − E_1)² + 4λ²|V|²), yang merupakan efek tolak-menolak tingkat (Griffiths &amp; Schroeter, 2018, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>E_1 dan E_2 adalah energi tak terganggu dalam J dengan E_1  di bawah  E_2, V = ⟨1|H&#x27;|2⟩ adalah elemen kopling dalam J, dan λ tak berdimensi mengatur kekuatan perturbasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_± = (E_1 + E_2)/2 ± √(((E_2 − E_1)/2)² + λ²|V|²). Langkah 1: hitung selisih tak terganggu Δ = E_2 − E_1 dan kopling λV. Langkah 2: substitusikan ke persamaan untuk memperoleh energi baru dan bandingkan selisihnya dengan Δ.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk E_1 = 1,00 eV, E_2 = 1,10 eV, V = 0,020 eV, dan λ = 1, selisih baru adalah √((0,10 eV)² + 4(0,020 eV)²) = √0,0116 eV² ≈ 0,1077 eV. Latihan: hitung selisih baru jika V = 0,030 eV dengan Δ = 0,10 eV. (Jawaban: √0,0136 eV² ≈ 0,1166 eV.)</p>
  <h4>Batas Cakupan</h4><p>Model yang dibahas hanya mencakup dua tingkat stasioner dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 4B dan memberi konteks bagi penerapan osilator harmonik pada 4D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tanda pergeseran yang sama untuk kedua tingkat mengabaikan bahwa penyebut E_1 − E_2 dan E_2 − E_1 bertanda berlawanan.</p>
  </details>
  <details>
  <summary><h3>D. Osilator Harmonik dengan Gangguan Linear qEx</h3></summary>
  <p><strong>Catatan:</strong> Menghitung koreksi energi orde kedua osilator harmonik satu dimensi akibat perturbasi linear terhadap posisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengevaluasi elemen matriks posisi yang relevan dan mendapatkan koreksi energi dasar dalam bentuk simbolik serta numerik.</p>
  <h4>Poin bahasan</h4><p>Untuk H&#x27; = qEx, operator posisi hanya menghubungkan keadaan osilator yang bilangan kuantumnya berbeda satu, sehingga keadaan dasar hanya terhubung ke keadaan pertama. Substitusi ⟨1|x|0⟩ = √(ℏ/(2mω)) ke rumus orde kedua menghasilkan E_0^(2) = −(qE)²/(2mω²) (Griffiths &amp; Schroeter, 2018, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>q adalah muatan dalam coulomb (C), E medan listrik dalam volt per meter (V/m), x posisi dalam meter (m), m massa dalam kilogram (kg), ω frekuensi sudut dalam radian per sekon (rad/s), dan ℏ konstanta Planck tereduksi dalam J·s.</p>
  <h4>Rumus &amp; prosedur</h4><p>⟨1|x|0⟩ = √(ℏ/(2mω)) dan E_0^(2) = |qE|²|⟨1|x|0⟩|²/(−ℏω) = −(qE)²/(2mω²). Langkah 1: hitung elemen matriks posisi dengan m dan ω yang diberikan. Langkah 2: kalikan kuadratnya dengan (qE)² dan bagi dengan −ℏω, atau langsung gunakan bentuk akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk |q| = 1,602176634 × 10⁻¹⁹ C, E = 1,00 × 10⁵ V/m, m = 9,1093837 × 10⁻³¹ kg, dan ω = 1,00 × 10¹⁵ rad/s, diperoleh E_0^(2) = −(qE)²/(2mω²) ≈ −1,409 × 10⁻²⁸ J. Latihan: jika medan listrik menjadi setengahnya sementara parameter lain tetap, berapa koreksi energinya? (Jawaban: −3,523 × 10⁻²⁹ J.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan ini terbatas pada koreksi energi stasioner osilator harmonik dengan gangguan qEx dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 4C dan menyediakan contoh konkret sebelum estimasi pada 4E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan seleksi bilangan kuantum dan menjumlahkan keadaan yang tidak memiliki elemen matriks posisi tidak nol akan menghasilkan kontribusi palsu.</p>
  </details>
  <details>
  <summary><h3>E. Estimasi Batas Konvergensi Saat Dua Tingkat Mendekat</h3></summary>
  <p><strong>Catatan:</strong> Mengestimasi skala kegagalan ekspansi perturbasi ketika kopling tidak lagi kecil dibandingkan jarak energi dua tingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung parameter kecil dan radius konvergensi model dua tingkat untuk menilai kelayakan pendekatan orde kedua.</p>
  <h4>Poin bahasan</h4><p>Untuk dua tingkat dengan jarak energi tak terganggu Δ  di atas  0 dan kopling λV, ekspansi energi memerlukan |λV/Δ| kecil; titik cabang solusi eksak berada pada λ = ±iΔ/(2|V|). Karena itu radius konvergensi deret energi terhadap λ adalah Δ/(2|V|), dan tingkat yang makin dekat memperkecil wilayah konvergensi (Griffiths &amp; Schroeter, 2018, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Δ = E_2 − E_1 adalah jarak energi tak terganggu dalam J, V elemen kopling dalam J, λ parameter perturbasi tak berdimensi, dan R = Δ/(2|V|) radius konvergensi terhadap λ.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_−(λ) = (E_1 + E_2)/2 − (Δ/2)√(1 + 4λ²|V|²/Δ²), dengan R = Δ/(2|V|). Langkah 1: hitung η = |λV|/Δ sebagai ukuran kecilnya kopling relatif terhadap jarak tingkat. Langkah 2: hitung R dan bandingkan |λ| dengan R; pendekatan orde kedua paling dapat diandalkan saat η ≪ 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Δ = 0,10 eV, |V| = 0,010 eV, dan λ = 1, diperoleh R = 0,10/(2 × 0,010) = 5 serta η = 0,10; koreksi orde kedua tingkat bawah adalah −|V|²/Δ = −0,0010 eV, sedangkan pergeseran eksak adalah (0,10 − √0,0104)/2 eV ≈ −0,0009902 eV. Latihan: jika Δ = 0,020 eV dengan V tetap, hitung R. (Jawaban: R = 1.)</p>
  <h4>Batas Cakupan</h4><p>Estimasi ini memakai model dua tingkat tak terdegenerasi dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 4D dan menghubungkan rumus 4A dengan batas penerapannya saat jarak tingkat mengecil.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan deret pasti konvergen untuk λ = 1 hanya dari η yang kurang dari satu mengabaikan syarat radius konvergensi |λ|  di bawah  Δ/(2|V|).</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Teori Perturbasi Terdegenerasi (Degenerate)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada koreksi energi dan keadaan stasioner untuk tingkat energi terdegenerasi dalam teori perturbasi tak bergantung waktu.</p>
  <details>
  <summary><h3>A. Mengapa Rumus Tak Terdegenerasi Meledak saat E_m = E_n</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan kegagalan koreksi keadaan tak terdegenerasi ketika penyebut selisih energi antartingkat menjadi nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menunjukkan dengan substitusi bahwa rumus koreksi keadaan orde pertama tidak terdefinisi pada degenerasi tepat.</p>
  <h4>Poin bahasan</h4><p>Koreksi keadaan orde pertama tak terdegenerasi memuat koefisien c_m^(1) = W_mn/(E_n^(0) − E_m^(0)), dengan W_mn = ⟨m|W|n⟩. Jika E_m^(0) = E_n^(0) dan W_mn ≠ 0, koefisien tersebut tidak terdefinisi sehingga subruang terdegenerasi harus ditangani dengan diagonalisasi, bukan dengan rumus itu (Griffiths &amp; Schroeter, 2018, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>H = H_0 + λW adalah Hamiltonian dengan parameter perturbasi tak berdimensi λ; E_n^(0) dan E_m^(0) bersatuan joule, sedangkan W_mn bersatuan joule.</p>
  <h4>Rumus &amp; prosedur</h4><p>c_m^(1) = λW_mn/(E_n^(0) − E_m^(0)); langkah 1: hitung ΔE = E_n^(0) − E_m^(0); langkah 2: evaluasi λW_mn/ΔE hanya jika ΔE ≠ 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil λ = 0,10, W_mn = 2,0 × 10^−21 J, dan E_n^(0) = E_m^(0) = 1,0 × 10^−19 J; penyebutnya 0 J, sedangkan pembilangnya 2,0 × 10^−22 J, sehingga c_m^(1) tidak terdefinisi. Latihan: jika ΔE = 4,0 × 10^−21 J dengan pembilang sama, tentukan c_m^(1). (Jawaban: 0,050.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya mendiagnosis kegagalan rumus tak terdegenerasi dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menyiapkan subbab B yang mengganti rumus singular dengan diagonalisasi di dalam subruang terdegenerasi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pembilang dan penyebut yang sama-sama kecil membuat rasio tetap terhingga adalah keliru, sebab penyebut tepat nol tetap membuat rumus tidak terdefinisi.</p>
  </details>
  <details>
  <summary><h3>B. Subruang Terdegenerasi Berdimensi g dan Diagonalisasi Matriks W</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan koreksi energi orde pertama sebagai nilai eigen matriks perturbasi yang diproyeksikan ke subruang terdegenerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun matriks g × g dari elemen matriks W dan memperoleh koreksi energi orde pertama melalui nilai eigennya.</p>
  <h4>Poin bahasan</h4><p>Untuk g keadaan ortonormal |n_i⟩ dengan energi tak terganggu E^(0) yang sama, bentuk matriks W_D dengan elemen (W_D)_ij = ⟨n_i|W|n_j⟩. Nilai eigennya w_a memberikan energi E_a = E^(0) + λw_a + O(λ²), dan vektor eigennya menentukan kombinasi keadaan yang sesuai (Griffiths &amp; Schroeter, 2018, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>g adalah dimensi degenerasi, W_D adalah matriks Hermitian berukuran g × g dengan elemen bersatuan joule, dan w_a adalah nilai eigennya yang juga bersatuan joule.</p>
  <h4>Rumus &amp; prosedur</h4><p>det(W_D − wI) = 0; langkah 1: hitung nilai eigen w_a dari persamaan karakteristik; langkah 2: hitung E_a = E^(0) + λw_a sampai orde pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk g = 2, W_D = [[0, 2,0 × 10^−21], [2,0 × 10^−21, 0]] J memiliki nilai eigen ±2,0 × 10^−21 J. Dengan E^(0) = 1,00 × 10^−19 J dan λ = 0,10, energi terkoreksi orde pertama ialah 1,002 × 10^−19 J dan 9,98 × 10^−20 J; latihan: tentukan pemisahan kedua energi. (Jawaban: 4,0 × 10^−22 J.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi hasil pada pemisahan orde pertama di dalam subruang terdegenerasi dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menindaklanjuti A dan menyediakan prosedur matematis bagi pemilihan keadaan pada C.</p>
  <h4>Kesalahan umum</h4><p>Mengambil elemen diagonal W saja tanpa memeriksa elemen luar diagonal dapat menghasilkan koreksi energi yang salah ketika elemen luar diagonal tidak nol.</p>
  </details>
  <details>
  <summary><h3>C. Menemukan Basis Keadaan Baik sebelum Koreksi Lanjut</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa kombinasi linear dari keadaan terdegenerasi perlu dipilih sebagai vektor eigen W_D sebelum koreksi orde lebih tinggi dihitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan kombinasi ternormalisasi keadaan terdegenerasi yang mendiagonalkan perturbasi pada orde pertama.</p>
  <h4>Poin bahasan</h4><p>Jika W_D memiliki vektor eigen v_a, keadaan baiknya ialah |a^(0)⟩ = Σ_i (v_a)_i|n_i⟩, sehingga matriks W tidak menghubungkan keadaan baik yang berbeda pada subruang tersebut. Basis ini menghilangkan ambiguitas pemilihan keadaan awal dalam degenerasi, tetapi degenerasi nilai eigen W_D yang tersisa memerlukan pemeriksaan lebih lanjut (Griffiths &amp; Schroeter, 2018, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Keadaan baik adalah kombinasi ortonormal keadaan dalam subruang terdegenerasi yang merupakan vektor eigen W_D; koefisien (v_a)_i tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>W_Dv_a = w_av_a dan |a^(0)⟩ = Σ_i(v_a)_i|n_i⟩; langkah 1: normalisasi dan diagonal-kan v_a; langkah 2: bentuk kombinasi keadaan dengan koefisien vektor eigen tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk W_D = [[0, 2], [2, 0]] × 10^−21 J dalam basis |1⟩, |2⟩, v_+ = (1,1)/√2 dan v_− = (1,−1)/√2, dengan w_+ = 2,0 × 10^−21 J dan w_− = −2,0 × 10^−21 J. Maka keadaan baiknya |+⟩ = (|1⟩ + |2⟩)/√2 dan |−⟩ = (|1⟩ − |2⟩)/√2; latihan: hitung ⟨+|−⟩. (Jawaban: 0.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya memilih basis untuk menangani degenerasi dalam teori stasioner dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan hasil diagonalisasi B dan menjadi dasar pemanfaatan simetri pada D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan vektor eigen yang belum dinormalisasi sebagai koefisien keadaan dapat membuat probabilitas total tidak sama dengan satu.</p>
  </details>
  <details>
  <summary><h3>D. Aturan Seleksi Operator Simetri [H′, A] = 0 untuk Mempermudah Diagonalisasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan operator simetri yang komutatif dengan perturbasi untuk mengelompokkan keadaan dan menetapkan elemen matriks yang harus nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menerapkan aturan seleksi untuk menyimpulkan bahwa elemen matriks perturbasi antara dua keadaan dengan nilai eigen simetri berbeda bernilai nol.</p>
  <h4>Poin bahasan</h4><p>Jika [W,A] = 0 dan |i⟩ serta |j⟩ merupakan keadaan eigen A dengan nilai eigen a_i dan a_j, maka (a_i − a_j)⟨i|W|j⟩ = 0. Karena itu, untuk a_i ≠ a_j diperoleh ⟨i|W|j⟩ = 0, sehingga matriks W terpisah menjadi blok-blok menurut sektor simetri (Sakurai &amp; Napolitano, 2020, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>A adalah operator simetri yang dapat diamati, a_i adalah nilai eigennya, dan [W,A] = WA − AW = 0 menyatakan bahwa W dan A komutatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>(a_i − a_j)W_ij = 0; langkah 1: tentukan nilai eigen a_i dan a_j; langkah 2: jika nilainya berbeda, tetapkan W_ij = 0 sebelum mendiagonalkan tiap blok.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil A = diag(1, −1) dan W = [[3, 0], [0, 5]] × 10^−21 J; keduanya komutatif dan elemen penghubung antarparitas nol, sehingga nilai eigen W tetap 3,0 × 10^−21 J dan 5,0 × 10^−21 J. Latihan: apakah elemen W_12 boleh tidak nol jika a_1 = a_2? (Jawaban: aturan seleksi ini tidak memaksanya nol.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi aturan seleksi pada operator yang komutatif dengan perturbasi dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mempermudah diagonalisasi yang dibahas pada B dan C, lalu diterapkan dalam contoh matriks pada E.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan W_ij = 0 untuk a_i = a_j adalah keliru, sebab persamaan komutator hanya mewajibkan nol ketika nilai eigen simetri berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Sistem Dua Tingkat dan Tiga Tingkat dengan Gangguan Matriks</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerapkan diagonalisasi perturbasi pada matriks dua tingkat dan tiga tingkat untuk menghitung koreksi energi orde pertama secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung nilai eigen matriks gangguan 2 × 2 dan matriks diagonal 3 × 3, lalu mengubahnya menjadi energi terkoreksi.</p>
  <h4>Poin bahasan</h4><p>Untuk matriks dua tingkat W_D = [[0, v], [v, 0]], nilai eigennya adalah ±|v|, sedangkan untuk matriks diagonal tiga tingkat nilai eigennya adalah elemen diagonalnya. Energi terkoreksi orde pertama diperoleh dengan menambahkan λ kali setiap nilai eigen tersebut pada energi tak terganggu E^(0) yang sama (Griffiths &amp; Schroeter, 2018, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>v adalah elemen matriks gangguan bersatuan joule, E^(0) adalah energi degenerat bersatuan joule, dan λ adalah parameter perturbasi tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_a = E^(0) + λw_a; langkah 1: tentukan semua nilai eigen w_a dari W_D; langkah 2: tambahkan λw_a pada E^(0) untuk setiap cabang energi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sistem dua tingkat, ambil W_D = [[0, 1,0 × 10^−21], [1,0 × 10^−21, 0]] J, E^(0) = 2,00 × 10^−19 J, dan λ = 0,20; nilai eigennya ±1,0 × 10^−21 J sehingga energinya 2,002 × 10^−19 J dan 1,998 × 10^−19 J. Untuk sistem tiga tingkat dengan W_D = diag(1, 0, −1) × 10^−21 J pada E^(0) yang sama, energinya 2,002 × 10^−19 J, 2,00 × 10^−19 J, dan 1,998 × 10^−19 J; latihan: tentukan rentang energi sistem tiga tingkat. (Jawaban: 4,0 × 10^−22 J.)</p>
  <h4>Batas Cakupan</h4><p>Contoh ini hanya menghitung koreksi energi orde pertama untuk matriks gangguan stasioner dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan aturan seleksi D dan merangkum penggunaan diagonalisasi yang diperkenalkan pada B dan C.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan perubahan energi dengan λ dua kali akan memberi koreksi yang terlalu besar, karena nilai eigen W_D sudah memiliki satuan energi dan hanya dikalikan λ satu kali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Aplikasi 1: Osilator Harmonik Anharmonik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada koreksi energi stasioner osilator harmonik akibat gangguan kuartik dan kubik, perubahan jarak tingkat, serta penerapan konsep anharmonisitas pada molekul dan transmon.</p>
  <details>
  <summary><h3>A. Gangguan kuartik λx⁴ dalam basis operator tangga a dan a†</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyatakan operator posisi melalui operator tangga dan membentuk unsur matriks gangguan kuartik yang menghubungkan keadaan osilator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menuliskan x⁴ dalam basis operator tangga dan mengenali aturan seleksi Δn = 0, ±2, ±4.</p>
  <h4>Poin bahasan</h4><p>Untuk massa m dan frekuensi sudut ω, operator posisi adalah x = x₀(a + a†), dengan x₀ = √(ℏ/(2mω)) dan [a,a†] = 1. Operator x⁴ menghubungkan keadaan bilangan yang berbeda paling jauh empat tingkat, sedangkan unsur diagonalnya menghasilkan koreksi energi orde pertama. (Griffiths &amp; Schroeter, 2018, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>H₀ = ℏω(a†a + 1/2) adalah Hamiltonian osilator harmonik; a dan a† adalah operator tangga tanpa satuan; n adalah bilangan kuantum bilangan bulat tak negatif; x dan x₀ bersatuan meter; λ pada V = λx⁴ bersatuan J m⁻⁴.</p>
  <h4>Rumus &amp; prosedur</h4><p>x⁴ = x₀⁴(a + a†)⁴; ⟨n|x⁴|n⟩ = 3x₀⁴(2n² + 2n + 1). Langkah 1: substitusikan x = x₀(a + a†) ke V = λx⁴; langkah 2: gunakan a|n⟩ = √n|n−1⟩ dan a†|n⟩ = √(n+1)|n+1⟩ untuk mengevaluasi unsur matriks.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil n = 0, m = 1,00 kg, ω = 1,00 rad s⁻¹, dan ℏ = 1,054571817 × 10⁻³⁴ J s; maka x₀⁴ = 2,7783 × 10⁻⁶⁹ m⁴ dan ⟨0|x⁴|0⟩ = 3x₀⁴ = 8,3348 × 10⁻⁶⁹ m⁴. Latihan: tentukan ⟨1|x⁴|1⟩ dalam satuan x₀⁴ (Jawaban: 15x₀⁴).</p>
  <h4>Batas Cakupan</h4><p>Cakupan hanya mencakup representasi operator dan unsur matriks gangguan stasioner, tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab A membuka rangkaian aplikasi dan dilanjutkan oleh subbab B yang memakai unsur matriks diagonal untuk menghitung koreksi energi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap (a + a†)⁴ dapat dikembangkan seperti polinomial bilangan komutatif tanpa memperhitungkan [a,a†] = 1 menghasilkan unsur matriks yang keliru.</p>
  </details>
  <details>
  <summary><h3>B. Evaluasi elemen matriks ⟨n|x⁴|n⟩ dan koreksi energi orde pertama</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengevaluasi nilai harapan x⁴ pada keadaan |n⟩ dan mengubahnya menjadi koreksi energi orde pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung Eₙ sampai orde pertama untuk nilai n dan parameter gangguan yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Koreksi energi orde pertama adalah Eₙ⁽¹⁾ = ⟨n|λx⁴|n⟩ = 3λx₀⁴(2n² + 2n + 1). Untuk λ positif, koreksi ini positif bagi setiap n, sesuai dengan kenaikan potensial pada posisi yang jauh dari titik setimbang. (Griffiths &amp; Schroeter, 2018, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>Eₙ⁽⁰⁾ = ℏω(n + 1/2) adalah energi tak terganggu dalam joule; Eₙ⁽¹⁾ adalah koreksi energi orde pertama dalam joule; λ adalah konstanta gangguan kuartik dalam J m⁻⁴; g₄ = λx₀⁴/(ℏω) adalah parameter gangguan tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Eₙ ≈ ℏω(n + 1/2) + 3λx₀⁴(2n² + 2n + 1). Langkah 1: hitung x₀ = √(ℏ/(2mω)) dan Eₙ⁽⁰⁾; langkah 2: hitung Eₙ⁽¹⁾ dari rumus diagonal, lalu jumlahkan kedua suku.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika g₄ = 0,0100 dan n = 1, maka E₁/(ℏω) ≈ 1,5 + 3(0,0100)(5) = 1,65. Latihan: tentukan E₀/(ℏω) sampai orde pertama untuk g₄ = 0,0100 (Jawaban: 0,530).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya menghitung koreksi energi stasioner orde pertama, tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab B meneruskan evaluasi operator dari subbab A dan menjadi pembanding bagi koreksi orde kedua akibat gangguan kubik pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor 2n² + 2n + 1 tanpa faktor pengali 3 pada nilai harapan x⁴ membuat koreksi energi terlalu kecil dengan faktor tiga.</p>
  </details>
  <details>
  <summary><h3>C. Gangguan kubik λx³ dan koreksi orde kedua tak nol</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa koreksi orde pertama gangguan kubik lenyap dan menghitung koreksi energi orde kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung koreksi energi orde kedua untuk keadaan |n⟩ dengan gangguan λx³.</p>
  <h4>Poin bahasan</h4><p>Karena potensial dasar dan keadaan energi memiliki paritas tertentu, ⟨n|x³|n⟩ = 0 sehingga koreksi orde pertama lenyap. Penjumlahan atas keadaan antara yang terhubung oleh x³ memberikan Eₙ⁽²⁾ = −λ²x₀⁶(30n² + 30n + 11)/(ℏω). (Griffiths &amp; Schroeter, 2018, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>λ pada gangguan kubik V = λx³ bersatuan J m⁻³; g₃ = λx₀³/(ℏω) tak berdimensi; Eₙ⁽²⁾ adalah koreksi energi orde kedua dalam joule; paritas adalah sifat keadaan terhadap transformasi x menjadi −x.</p>
  <h4>Rumus &amp; prosedur</h4><p>Eₙ⁽²⁾ = −g₃²ℏω(30n² + 30n + 11). Langkah 1: tetapkan g₃ = λx₀³/(ℏω); langkah 2: substitusikan n dan g₃ ke persamaan untuk memperoleh koreksi energi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 0 dan g₃ = 0,100, diperoleh E₀⁽²⁾ = −11(0,100)²ℏω = −0,110ℏω. Latihan: hitung E₁⁽²⁾/(ℏω) untuk g₃ = 0,100 (Jawaban: −0,710).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas koreksi energi stasioner gangguan kubik hingga orde kedua, tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab C mengikuti hasil orde pertama kuartik pada subbab B dan menyediakan dasar untuk membandingkan jarak tingkat pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan koreksi orde pertama kubik tidak nol mengabaikan bahwa integran nilai harapan memiliki paritas ganjil dan integralnya lenyap.</p>
  </details>
  <details>
  <summary><h3>D. Perubahan jarak antar tingkat energi (non-equidistant spacing)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan koreksi energi yang bergantung pada n dengan perubahan jarak antar tingkat osilator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jarak antara dua tingkat berurutan dan membandingkannya dengan jarak harmonik ℏω.</p>
  <h4>Poin bahasan</h4><p>Untuk gangguan kuartik, pendekatan orde pertama memberi Eₙ ≈ ℏω(n + 1/2) + 3λx₀⁴(2n² + 2n + 1). Karena itu, jarak berurutan Δₙ = Eₙ₊₁ − Eₙ menjadi ℏω + 12λx₀⁴(n + 1), sehingga tidak lagi konstan terhadap n. (Griffiths &amp; Schroeter, 2018, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>Δₙ adalah jarak energi antara tingkat n dan n+1 dalam joule; frekuensi sudut ω bersatuan rad s⁻¹; untuk λ  di atas  0, jarak tingkat bertambah dengan n pada pendekatan orde pertama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δₙ ≈ ℏω + 12λx₀⁴(n + 1). Langkah 1: tuliskan Eₙ₊₁ dan Eₙ dari rumus orde pertama kuartik; langkah 2: kurangkan Eₙ dari Eₙ₊₁ dan sederhanakan suku polinomial n.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk g₄ = 0,0100 dan n = 0, diperoleh Δ₀/(ℏω) = 1 + 12(0,0100)(1) = 1,12. Latihan: tentukan Δ₁/(ℏω) untuk g₄ yang sama (Jawaban: 1,24).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas perubahan jarak tingkat pada spektrum stasioner, tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab D menggunakan koreksi energi yang diperkenalkan pada subbab B dan mengantar penerapan anharmonisitas pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan koreksi energi tingkat berurutan tanpa mempertahankan ketergantungan polinomial pada n dapat keliru menyimpulkan bahwa jaraknya tetap ℏω.</p>
  </details>
  <details>
  <summary><h3>E. Kaitan anharmonisitas dengan fisika molekul dan qubit transmon</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan konsekuensi tingkat energi tak berjarak sama pada vibrasi molekul dan rangkaian transmon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung frekuensi transmon dari parameter EJ dan EC serta menjelaskan peran anharmonisitas dalam pemilihan dua tingkat qubit.</p>
  <h4>Poin bahasan</h4><p>Potensial vibrasi molekul yang tidak tepat kuadratik menghasilkan jarak tingkat vibrasi yang bergantung pada bilangan kuantum, sehingga model harmonik hanya menjadi pendekatan. Pada transmon dengan EJ/EC besar, frekuensi transisi dasar kira-kira (√(8EJEC) − EC)/h dan anharmonisitas frekuensinya kira-kira −EC/h. (Nielsen &amp; Chuang, 2010, Ch. 7)</p>
  <h4>Definisi &amp; notasi</h4><p>EJ adalah energi Josephson dan EC adalah energi pengisian, keduanya dalam joule; h = 2πℏ adalah konstanta Planck dalam J s; frekuensi transisi dinyatakan dalam hertz; anharmonisitas transmon adalah selisih frekuensi dua transisi berurutan.</p>
  <h4>Rumus &amp; prosedur</h4><p>E₁ − E₀ ≈ √(8EJEC) − EC dan (E₂ − E₁) − (E₁ − E₀) ≈ −EC. Langkah 1: hitung rasio EJ/EC dan √(8EJEC); langkah 2: bagi energi transisi dan anharmonisitas dengan h untuk memperoleh frekuensi dalam hertz.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk EJ/EC = 50 dan EC/h = 0,250 GHz, √(8EJEC)/h = √400(0,250 GHz) = 5,00 GHz, sehingga f₀₁ ≈ 5,00 − 0,250 = 4,75 GHz dan anharmonisitas ≈ −0,250 GHz. Latihan: tentukan f₀₁ jika EJ/EC = 50 dan EC/h = 0,200 GHz (Jawaban: 3,80 GHz).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi penerapan pada spektrum vibrasi dan transmon dalam pendekatan stasioner, tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab E menutup Bab 6 dengan menerapkan perubahan jarak tingkat dari subbab D pada sistem molekul dan transmon.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan suku −EC dari frekuensi transisi transmon akan memberikan nilai frekuensi harmonik dan mengabaikan koreksi anharmonik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Aplikasi 2: Efek Stark pada Atom Hidrogen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi analisis pada pergeseran energi atom hidrogen dalam medan listrik seragam statis melalui perturbasi tak bergantung waktu, dengan membedakan respons kuadratik keadaan dasar dan pemisahan linear pada subruang n = 2 yang degenerat.</p>
  <details>
  <summary><h3>A. Hamiltonian interaksi dipol listrik H&#x27; = -eEz</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan operator perturbasi untuk atom hidrogen bermuatan elektron −e dalam medan listrik seragam yang diarahkan sepanjang sumbu z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menuliskan H&#x27; dalam koordinat posisi dan menghitung energi interaksi untuk dipol listrik dengan komponen z yang diketahui.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan dipol listrik, energi interaksi adalah −d·E dan momen dipol elektron terhadap inti ditulis d = −e r, sehingga untuk E = Eẑ diperoleh H&#x27; = −eEz. Tanda energi bergantung pada tanda koordinat z elektron terhadap arah medan, sedangkan e menyatakan nilai positif muatan elementer. (Griffiths &amp; Schroeter, 2018, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>H&#x27; adalah perturbasi Hamiltonian dalam joule, e = 1,602176634 × 10⁻¹⁹ C adalah nilai muatan elementer, E adalah kuat medan listrik dalam V m⁻¹, dan z adalah koordinat elektron dalam meter.</p>
  <h4>Rumus &amp; prosedur</h4><p>H&#x27; = −eEz; untuk E = 2,00 × 10⁴ V m⁻¹ dan z = 1,00 × 10⁻¹⁰ m, langkah 1: H&#x27; = −(1,602176634 × 10⁻¹⁹)(2,00 × 10⁴)(1,00 × 10⁻¹⁰) J; langkah 2: H&#x27; = −3,20 × 10⁻²⁵ J. (Latihan: hitung H&#x27; pada z = −1,00 × 10⁻¹⁰ m untuk medan yang sama; Jawaban: +3,20 × 10⁻²⁵ J.)</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk elektron pada z = 1,00 × 10⁻¹⁰ m dalam medan E = 2,00 × 10⁴ V m⁻¹, energi interaksinya H&#x27; = −3,20 × 10⁻²⁵ J. Latihan: berapa H&#x27; jika z = 2,00 × 10⁻¹⁰ m pada medan yang sama? (Jawaban: −6,41 × 10⁻²⁵ J.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya menetapkan interaksi dipol listrik statis dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar operator untuk 1B dan elemen matriks yang digunakan kembali pada 1D dan 1E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan muatan elektron −e sekaligus memasukkan tanda muatan itu lagi ke rumus H&#x27; dapat membalik tanda interaksi karena bentuk yang benar sudah H&#x27; = −eEz.</p>
  </details>
  <details>
  <summary><h3>B. Efek Stark kuadratik pada keadaan dasar n = 1 (tak terdegenerasi)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa keadaan dasar 1s tidak mengalami pergeseran energi orde pertama, tetapi memperoleh pergeseran negatif orde kedua akibat pencampuran dengan keadaan berparitas berlawanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan mengapa koreksi orde pertama keadaan 1s nol dan menghitung koreksi energi orde kedua untuk medan yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Keadaan 1s memiliki paritas genap, sedangkan operator z ganjil, sehingga ⟨1s|H&#x27;|1s⟩ = 0. Penjumlahan kontribusi keadaan antara pada teori perturbasi orde kedua menghasilkan ΔE₁⁽²⁾ = −(9/4)(4πε₀a₀³)E², yang bernilai negatif untuk medan tak nol. (Griffiths &amp; Schroeter, 2018, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>ΔE₁⁽²⁾ adalah koreksi energi orde kedua dalam joule, ε₀ = 8,8541878128 × 10⁻¹² F m⁻¹ adalah permitivitas vakum, a₀ = 5,29177210903 × 10⁻¹¹ m adalah jari-jari Bohr, dan E dinyatakan dalam V m⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔE₁⁽²⁾ = −(9/4)(4πε₀a₀³)E²; untuk E = 1,00 × 10⁵ V m⁻¹, langkah 1: 4πε₀a₀³ = 1,64878 × 10⁻⁴¹ dalam satuan yang menghasilkan energi setelah dikalikan E²; langkah 2: ΔE₁⁽²⁾ = −3,70976 × 10⁻³¹ J = −2,315 × 10⁻¹² eV. (Latihan: untuk medan dua kali lebih besar, tentukan perbandingan besar pergeseran; Jawaban: 4 kali.)</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk E = 1,00 × 10⁵ V m⁻¹, koreksi keadaan dasar adalah ΔE₁⁽²⁾ = −3,70976 × 10⁻³¹ J atau −2,315 × 10⁻¹² eV. Latihan: tentukan ΔE₁⁽²⁾ pada E = 2,00 × 10⁵ V m⁻¹. (Jawaban: −1,48390 × 10⁻³⁰ J.)</p>
  <h4>Batas Cakupan</h4><p>Analisis dibatasi pada koreksi energi keadaan dasar hingga orde kedua dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Hasil simetri dari 1A digunakan di sini, sedangkan koefisien pergeseran kuadratik menjadi dasar kuantitatif 1C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap koreksi orde pertama keadaan 1s tidak nol mengabaikan paritas ganjil operator z dan paritas genap fungsi gelombang 1s.</p>
  </details>
  <details>
  <summary><h3>C. Estimasi polarisabilitas listrik atom hidrogen dari orde kedua</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan koreksi energi kuadratik keadaan dasar dengan polarisabilitas listrik statis atom hidrogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperoleh polarisabilitas dari koefisien E² dan menyatakan nilainya dalam satuan SI serta volume ekuivalen.</p>
  <h4>Poin bahasan</h4><p>Energi dipol terinduksi dalam medan lemah berbentuk ΔE = −½αE², sehingga pencocokan dengan koreksi orde kedua keadaan dasar memberikan α = (9/2)4πε₀a₀³. Nilai ini setara dengan polarisabilitas volume α/(4πε₀) = 4,5a₀³ dan dalam SI sekitar 7,42 × 10⁻⁴¹ C m² V⁻¹. (Griffiths &amp; Schroeter, 2018, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>α adalah polarisabilitas listrik dalam C m² V⁻¹ atau F m², sedangkan α/(4πε₀) adalah volume ekuivalen dalam m³; E adalah medan listrik dalam V m⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>α = −2ΔE₁⁽²⁾/E² = (9/2)4πε₀a₀³; langkah 1: substitusi ε₀ dan a₀ memberi α = (9/2)(1,64878 × 10⁻⁴¹) = 7,4195 × 10⁻⁴¹ C m² V⁻¹; langkah 2: α/(4πε₀) = 4,5a₀³ = 6,989 × 10⁻³¹ m³. (Latihan: nyatakan α/(4πε₀) dalam satuan a₀³; Jawaban: 4,5a₀³.)</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan α = 7,4195 × 10⁻⁴¹ C m² V⁻¹ dan E = 1,00 × 10⁵ V m⁻¹, energi induksi ΔE = −½αE² = −3,7098 × 10⁻³¹ J. Latihan: hitung ΔE pada medan setengahnya. (Jawaban: −9,2744 × 10⁻³² J.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya menaksir polarisabilitas statis dari respons keadaan dasar orde kedua dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Koefisien pergeseran yang diperoleh pada 1B diubah menjadi polarisabilitas di sini, sebelum bab beralih ke keadaan degenerat pada 1D.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan faktor ½ pada ΔE = −½αE² menghasilkan polarisabilitas yang salah sebesar faktor dua.</p>
  </details>
  <details>
  <summary><h3>D. Efek Stark linear pada kulit n = 2 (degenerasi l = 0, 1)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerangkan bahwa degenerasi energi n = 2 memungkinkan elemen matriks H&#x27; mencampur keadaan 2s dan 2p₀ sehingga muncul pergeseran energi orde pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menggunakan elemen matriks ⟨2s|z|2p₀⟩ untuk menghitung besar pemisahan Stark linear pada medan yang ditentukan.</p>
  <h4>Poin bahasan</h4><p>Dalam subruang n = 2, elemen matriks dipol yang tidak nol antara keadaan relevan adalah ⟨2s|z|2p₀⟩ = −3a₀ dengan konvensi fase fungsi gelombang standar, sehingga elemen H&#x27; bernilai +3ea₀E. Diagonalisisasi pasangan keadaan tersebut menghasilkan pergeseran energi ±3ea₀E, sementara keadaan 2p dengan m = ±1 tidak bergeser pada orde pertama. (Griffiths &amp; Schroeter, 2018, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>n adalah bilangan kuantum utama, l bilangan kuantum orbital, m bilangan kuantum magnetik, a₀ adalah jari-jari Bohr dalam meter, dan 3ea₀E adalah energi dalam joule.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔE = ±3ea₀E; untuk E = 1,00 × 10⁵ V m⁻¹, langkah 1: ea₀E = (1,602176634 × 10⁻¹⁹)(5,29177210903 × 10⁻¹¹)(1,00 × 10⁵) = 8,47835 × 10⁻²⁵ J; langkah 2: ΔE = ±2,54350 × 10⁻²⁴ J = ±1,587 × 10⁻⁵ eV. (Latihan: tentukan pemisahan antara dua tingkat yang bergeser; Jawaban: 6ea₀E = 5,08700 × 10⁻²⁴ J.)</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk E = 1,00 × 10⁵ V m⁻¹, dua kombinasi keadaan 2s dan 2p₀ bergeser sebesar +2,54350 × 10⁻²⁴ J dan −2,54350 × 10⁻²⁴ J, sedangkan 2p dengan m = ±1 tetap tak bergeser pada orde pertama. Latihan: berapa besar pergeseran masing-masing tingkat campuran pada E = 2,00 × 10⁵ V m⁻¹? (Jawaban: ±5,08700 × 10⁻²⁴ J.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pergeseran energi orde pertama di dalam kulit n = 2 dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab 1C menutup respons kuadratik keadaan dasar, sedangkan 1E merumuskan pencampuran keadaan n = 2 sebagai matriks 4 × 4.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan keadaan 2s dan 2p₀ secara terpisah dengan rumus nondegenerat melewatkan pergeseran linear yang timbul dari elemen matriks di antara keduanya.</p>
  </details>
  <details>
  <summary><h3>E. Aturan seleksi paritas dan diagonalisasi matriks 4x4 pada n = 2</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerapkan aturan paritas operator z untuk menyusun dan mendiagonalisasi matriks perturbasi pada basis empat keadaan n = 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membentuk matriks H&#x27; pada basis 2s, 2p₀, 2p₊₁, 2p₋₁ dan mengidentifikasi seluruh koreksi energi orde pertama.</p>
  <h4>Poin bahasan</h4><p>Karena z ganjil terhadap inversi ruang, elemen ⟨i|z|j⟩ hanya dapat tidak nol jika keadaan i dan j memiliki paritas berlawanan; aturan Δl = ±1 juga meniadakan kopling 2s dengan 2p ber-magnetik ±1 untuk medan sepanjang z. Pada urutan basis (2s, 2p₀, 2p₊₁, 2p₋₁), matriks H&#x27; hanya memiliki elemen kopling 2s dengan 2p₀ dan nilai eigennya adalah +3ea₀E, −3ea₀E, 0, 0. (Griffiths &amp; Schroeter, 2018, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>Basis adalah urutan keadaan terdegenerasi yang digunakan untuk merepresentasikan operator, paritas menyatakan perubahan tanda fungsi gelombang terhadap inversi ruang, dan nilai eigen H&#x27; adalah koreksi energi orde pertama dalam joule.</p>
  <h4>Rumus &amp; prosedur</h4><p>H&#x27; = [[0, 3ea₀E, 0, 0], [3ea₀E, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]; langkah 1: diagonalisisasi blok 2 × 2 memberi persamaan λ² − (3ea₀E)² = 0; langkah 2: nilai eigen matriks penuh adalah λ = +3ea₀E, −3ea₀E, 0, 0. (Latihan: berapa nilai eigen tak nol jika E = 1,00 × 10⁵ V m⁻¹? Jawaban: ±2,54350 × 10⁻²⁴ J.)</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk E = 1,00 × 10⁵ V m⁻¹, diagonalisasi matriks memberi nilai eigen +2,54350 × 10⁻²⁴ J, −2,54350 × 10⁻²⁴ J, 0, dan 0. Latihan: tentukan jumlah tingkat yang tidak bergeser pada orde pertama. (Jawaban: 2.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi diagonalisasi pada matriks perturbasi orde pertama untuk n = 2 dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab 1D memberi elemen kopling yang digunakan untuk membangun blok aktif matriks, dan hasil diagonalisasi ini merangkum pemisahan linear pada kulit n = 2.</p>
  <h4>Kesalahan umum</h4><p>Mengisi elemen diagonal ⟨2s|H&#x27;|2s⟩ atau ⟨2p₀|H&#x27;|2p₀⟩ dengan nilai tak nol melanggar paritas karena nilai harapan operator z pada keadaan berparitas tertentu adalah nol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Aplikasi 3: Struktur Halus (Fine Structure) Atom Hidrogen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan koreksi struktur halus hidrogen pada orde terendah yang bergantung pada waktu, dengan membatasi pembahasan pada koreksi relativistik energi kinetik dan kopling spin-orbit serta menunjukkan bahwa jumlahnya bergantung hanya pada n dan j.</p>
  <details>
  <summary><h3>A. Koreksi relativistik energi kinetik H′r = −p⁴/(8m³c²)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghitung nilai harap suku relativistik pertama dari perluasan energi kinetik partikel bebas untuk keadaan hidrogenik |nℓmℓ⟩.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperoleh ⟨H′r⟩ untuk n dan ℓ tertentu dari ⟨r⁻¹⟩ dan ⟨r⁻²⟩ tanpa menganggap p⁴ sebagai p⁴ rata-rata.</p>
  <h4>Poin bahasan</h4><p>Perluasan √(p²c² + m²c⁴) hingga orde p⁴ menghasilkan suku koreksi −p⁴/(8m³c²). Dengan persamaan Schrödinger tak terganggu, nilai harap koreksi menjadi −mc²α⁴/(2n³) [1/(ℓ+1/2) − 3/(4n)]; rumus ini berlaku untuk ℓ ≥ 0. (Griffiths &amp; Schroeter, 2018, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>H′r ialah operator koreksi energi kinetik relativistik, p ialah operator momentum dengan satuan kg·m·s⁻¹, m ialah massa elektron dalam kg, c ialah laju cahaya dalam m·s⁻¹, α ialah konstanta struktur halus tanpa satuan, n ialah bilangan kuantum utama, dan ℓ ialah bilangan kuantum orbital.</p>
  <h4>Rumus &amp; prosedur</h4><p>⟨p⁴⟩ = 4m²⟨(Eₙ − V)²⟩, dengan Eₙ = −mc²α²/(2n²); maka ⟨H′r⟩ = −mc²α⁴/(2n³)[1/(ℓ+1/2) − 3/(4n)]. Langkah 1: masukkan Eₙ dan V Coulomb ke identitas p² = 2m(Eₙ − V); langkah 2: gunakan nilai harap Coulomb untuk memperoleh bentuk dalam n dan ℓ di atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk hidrogen n = 2, ℓ = 0, gunakan mc² = 510998,95 eV dan α = 1/137,035999; hasilnya ⟨H′r⟩ = −mc²α⁴/16 = −4,53 × 10⁻⁵ eV. Latihan: tentukan ⟨H′r⟩ dalam satuan mc²α⁴ untuk n = 2, ℓ = 1 (Jawaban: −1/128 mc²α⁴).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya membahas koreksi energi kinetik stasioner dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab A menjadi dasar numerik bagi suku spin-orbit pada 1B dan hasilnya dipadukan dengan 1D.</p>
  <h4>Kesalahan umum</h4><p>Mengganti ⟨p⁴⟩ dengan ⟨p²⟩² keliru karena nilai harap pangkat operator tidak sama dengan pangkat nilai harap.</p>
  </details>
  <details>
  <summary><h3>B. Kopling spin-orbit H′so proporsional terhadap L·S</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan interaksi spin-orbit Coulomb dengan faktor Thomas yang benar dan menjelaskan ketergantungannya pada nilai harap r⁻³.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menuliskan operator spin-orbit untuk potensial Coulomb dan mengidentifikasi faktor radial yang harus dinilai pada keadaan hidrogen.</p>
  <h4>Poin bahasan</h4><p>Untuk V(r) = −Ze²/(4πε₀r), operator spin-orbit elektron ialah H′so = Ze²/(8πε₀m²c²r³) L·S, dengan faktor 1/2 yang mencakup koreksi Thomas. Untuk ℓ ≥ 1, nilai harap radialnya memakai ⟨r⁻³⟩ = Z³/[a₀³n³ℓ(ℓ+1/2)(ℓ+1)], sedangkan keadaan ℓ = 0 tidak memiliki pergeseran spin-orbit. (Griffiths &amp; Schroeter, 2018, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>L ialah operator momentum sudut orbital, S ialah operator spin elektron, r ialah jarak radial, Z ialah nomor atom, e ialah muatan elementer dalam coulomb, ε₀ ialah permitivitas vakum, dan a₀ ialah jari-jari Bohr; H′so bersatuan joule.</p>
  <h4>Rumus &amp; prosedur</h4><p>H′so = Ze² L·S/(8πε₀m²c²r³). Langkah 1: faktorkan operator radial r⁻³ dari L·S; langkah 2: untuk ℓ ≥ 1 kalikan ⟨r⁻³⟩ dengan nilai harap L·S pada basis j.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk hidrogen n = 2, ℓ = 1, j = 3/2, nilai harap spin-orbit ialah ⟨H′so⟩ = mc²α⁴/192 = 3,77 × 10⁻⁶ eV, dengan mc² = 510998,95 eV dan α = 1/137,035999. Latihan: berapa nilai ⟨H′so⟩ untuk n = 2, ℓ = 0? (Jawaban: 0 eV).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada operator spin-orbit dalam atom hidrogenik stasioner, tanpa perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab B menyediakan operator yang dievaluasi pada basis 1C dan digabungkan dengan koreksi 1A pada 1D.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan faktor Thomas 1/2 menggandakan koefisien spin-orbit dan menghasilkan pergeseran energi yang keliru.</p>
  </details>
  <details>
  <summary><h3>C. Basis momentum sudut total j = ℓ ± 1/2 dan nilai harap L·S</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan basis terkopel |nℓsjmⱼ⟩ untuk menilai L·S secara diagonal tanpa memilih orientasi orbital atau spin secara terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan ⟨L·S⟩ dalam satuan ℏ² dari ℓ, s = 1/2, dan j yang diizinkan.</p>
  <h4>Poin bahasan</h4><p>Karena J = L + S, identitas 2L·S = J² − L² − S² memberi ⟨L·S⟩ = ℏ²[j(j+1) − ℓ(ℓ+1) − 3/4]/2. Untuk ℓ ≥ 1, nilai j adalah ℓ + 1/2 atau ℓ − 1/2, sedangkan untuk ℓ = 0 hanya j = 1/2 yang diizinkan. (Griffiths &amp; Schroeter, 2018, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>J ialah momentum sudut total, j dan mⱼ ialah bilangan kuantum total dan proyeksinya, s = 1/2 untuk elektron, dan ℏ ialah konstanta Planck tereduksi dalam J·s; ⟨L·S⟩ bersatuan ℏ².</p>
  <h4>Rumus &amp; prosedur</h4><p>⟨L·S⟩ = ℏ²[j(j+1) − ℓ(ℓ+1) − 3/4]/2. Langkah 1: pilih j = ℓ + 1/2 atau ℓ − 1/2 sesuai keadaan; langkah 2: substitusikan j dan ℓ ke identitas untuk memperoleh nilai bertanda.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ℓ = 1 dan j = 3/2, ⟨L·S⟩ = ℏ²/2. Latihan: tentukan ⟨L·S⟩ untuk ℓ = 1, j = 1/2 (Jawaban: −ℏ²).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya membahas pengkopelan momentum sudut untuk evaluasi koreksi stasioner, bukan perturbasi bergantung waktu atau laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab C mengevaluasi operator yang diperkenalkan pada 1B dan memasok nilai j untuk penggabungan pada 1D.</p>
  <h4>Kesalahan umum</h4><p>Untuk j = ℓ − 1/2, nilai ⟨L·S⟩ negatif, sehingga menganggap kedua cabang j memberi tanda positif merupakan kesalahan.</p>
  </details>
  <details>
  <summary><h3>D. Gabungan kedua koreksi terhadap konstanta struktur halus α²</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjumlahkan koreksi energi kinetik dan spin-orbit hingga orde α⁴ pada energi, yakni orde relatif α² terhadap energi Coulomb.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjumlahkan kedua kontribusi untuk keadaan dengan n, ℓ, dan j tertentu serta mengenali pembatalan ketergantungan ℓ.</p>
  <h4>Poin bahasan</h4><p>Untuk hidrogen, jumlah koreksi relativistik energi kinetik dan spin-orbit dapat ditulis ΔEₙⱼ = −mc²α⁴/(2n³)[1/(j+1/2) − 3/(4n)]. Karena energi tak terganggu berskala mc²α², koreksi ini berorde relatif α² dan hasil jumlahnya tidak bergantung pada ℓ secara terpisah. (Griffiths &amp; Schroeter, 2018, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>ΔEₙⱼ ialah koreksi energi total dalam joule atau elektronvolt, α ialah konstanta struktur halus tanpa satuan, dan n serta j ialah bilangan kuantum utama dan momentum sudut total.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔEₙⱼ = ⟨H′r⟩ + ⟨H′so⟩ = −mc²α⁴/(2n³)[1/(j+1/2) − 3/(4n)]. Langkah 1: tulis kedua nilai harap dalam basis |nℓsjmⱼ⟩; langkah 2: jumlahkan lalu sederhanakan menggunakan j = ℓ ± 1/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk hidrogen n = 2, j = 3/2, ΔE₂,₃/₂ = −mc²α⁴/128 = −5,66 × 10⁻⁶ eV, memakai mc² = 510998,95 eV dan α = 1/137,035999. Latihan: tentukan ΔE dalam satuan mc²α⁴ untuk n = 2, j = 1/2 (Jawaban: −5/128 mc²α⁴).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menjumlahkan hanya koreksi stasioner kinetik dan spin-orbit pada orde α⁴, tanpa membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab D menggunakan hasil 1A dan 1C setelah operator 1B dievaluasi, lalu menjadi dasar penurunan bentuk bersih pada 1E.</p>
  <h4>Kesalahan umum</h4><p>Menyebut koreksi ini berorde α² secara absolut keliru; energi koreksi berorde mc²α⁴ dan berorde relatif α² terhadap energi Coulomb.</p>
  </details>
  <details>
  <summary><h3>E. Penurunan pergeseran energi bersih bergantung pada n dan j saja</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperlihatkan secara eksplisit bahwa kontribusi ℓ dalam koreksi kinetik dibatalkan oleh kontribusi spin-orbit sehingga tingkat energi struktur halus dilabeli oleh n dan j.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan pembatalan ℓ untuk kedua cabang j dan menuliskan pergeseran bersih yang sama bagi keadaan dengan n dan j sama.</p>
  <h4>Poin bahasan</h4><p>Untuk j = ℓ + 1/2, suku spin-orbit mengubah ketergantungan kinetik 1/(ℓ+1/2) menjadi 1/(j+1/2); untuk j = ℓ − 1/2, tanda nilai L·S menghasilkan pembatalan yang sama. Karena itu ΔE hanya bergantung pada n dan j, sehingga keadaan dengan n dan j sama tetapi ℓ berbeda memiliki pergeseran struktur halus sama pada pendekatan ini. (Griffiths &amp; Schroeter, 2018, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran bersih ΔEₙⱼ ialah jumlah nilai harap H′r dan H′so, n adalah bilangan kuantum utama, j adalah bilangan kuantum momentum sudut total, dan ℓ adalah bilangan kuantum orbital yang hilang dari hasil akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔEₙⱼ = −mc²α⁴/(2n³)[1/(j+1/2) − 3/(4n)]. Langkah 1: substitusikan j = ℓ + 1/2 atau j = ℓ − 1/2 ke nilai harap spin-orbit; langkah 2: jumlahkan dengan ⟨H′r⟩ sehingga semua suku bergantung eksplisit pada ℓ saling menghapus.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 2, j = 1/2, keadaan 2S₁/₂ dan 2P₁/₂ memiliki pergeseran yang sama, ΔE = −5mc²α⁴/128 = −2,83 × 10⁻⁵ eV, memakai mc² = 510998,95 eV dan α = 1/137,035999. Latihan: apakah 2P₃/₂ memiliki pergeseran yang sama dengan 2P₁/₂? (Jawaban: tidak, karena nilai j berbeda).</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan ini berlaku untuk dua koreksi struktur halus yang dibahas dalam pendekatan perturbasi stasioner ini, bukan perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab E menyelesaikan penggabungan dari 1D dan menutup rangkaian yang dimulai pada 1A.</p>
  <h4>Kesalahan umum</h4><p>Kesamaan pergeseran 2S₁/₂ dan 2P₁/₂ dalam pendekatan ini tidak berarti semua tingkat dengan n sama degenerat, sebab tingkat dengan j berbeda tetap memiliki pergeseran berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Aplikasi 4: Efek Zeeman Lemah, Kuat, dan Anomali</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada pergeseran energi dan pola garis spektrum akibat kopling orbital dan spin elektron dengan medan magnet statik, dari rezim medan lemah hingga kuat dan menengah.</p>
  <details>
  <summary><h3>A. Hamiltonian magnetik H&#x27;_Z = (e / 2m)(L + 2S) dot B</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan Hamiltonian Zeeman untuk elektron dengan muatan −e, dengan e sebagai besar muatan elementer, serta medan magnet seragam yang dianggap statik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung koreksi energi orde pertama dari nilai harapan komponen momentum sudut sepanjang arah medan.</p>
  <h4>Poin bahasan</h4><p>Untuk B = B z-hat, Hamiltonian menjadi H&#x27;_Z = (eB/2m)(L_z + 2S_z) = (μ_B B/ℏ)(L_z + 2S_z), dengan μ_B = eℏ/(2m). Tanda positif berlaku untuk elektron bermuatan negatif ketika e didefinisikan sebagai besar muatan elementer, dan energi dihitung sebagai nilai harapan H&#x27;_Z pada keadaan yang sesuai. (Griffiths &amp; Schroeter, 2018, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>e adalah besar muatan elementer dalam coulomb, m massa elektron dalam kilogram, L dan S momentum sudut orbital dan spin dalam joule sekon, B medan magnet dalam tesla, ℏ konstanta Planck tereduksi, dan μ_B magneton Bohr dalam joule per tesla.</p>
  <h4>Rumus &amp; prosedur</h4><p>H&#x27;_Z = (μ_B B/ℏ)(L_z + 2S_z); untuk eigenstate |m_l,m_s di atas , ΔE = μ_B B(m_l + 2m_s). Langkah 1: nyatakan keadaan dengan bilangan kuantum m_l dan m_s. Langkah 2: substitusikan keduanya dan B ke rumus ΔE.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m_l = 1, m_s = −1/2, dan B = 1,00 T, ΔE = μ_B(1,00 T)(1 − 1) = 0 J. Latihan: tentukan ΔE untuk m_l = 0, m_s = 1/2, B = 1,00 T (Jawaban: 9,2740100783 × 10^−24 J).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya mencakup energi akibat medan statik dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi 9B yang menerapkan Hamiltonian pada rezim Zeeman lemah dan 9C yang menghitung pemecahan spektrum.</p>
  <h4>Kesalahan umum</h4><p>Mengganti e dengan muatan bertanda −e tanpa mengubah konvensi tanda Hamiltonian dapat membalik tanda pergeseran energi.</p>
  </details>
  <details>
  <summary><h3>B. Rezim Zeeman lemah (medan B kecil dibanding struktur halus)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas keadaan dengan kopling spin-orbit lebih besar daripada interaksi Zeeman sehingga j dan m_j tetap menjadi bilangan kuantum yang sesuai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan koreksi energi orde pertama untuk nilai j dan m_j tertentu pada medan lemah.</p>
  <h4>Poin bahasan</h4><p>Dalam rezim ini, keadaan diklasifikasikan oleh j = l ± 1/2 dan m_j, sedangkan interaksi Zeeman diperlakukan sebagai perturbasi terhadap struktur halus. Pergeseran energi orde pertama adalah ΔE = μ_B g_j m_j B selama pemisahan Zeeman jauh lebih kecil daripada pemisahan struktur halus yang relevan. (Griffiths &amp; Schroeter, 2018, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>l dan s adalah bilangan kuantum momentum sudut orbital dan spin, j bilangan kuantum momentum sudut total, m_j proyeksinya dalam satuan ℏ, dan g_j faktor Landé tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>g_j = 1 + [j(j+1) + s(s+1) − l(l+1)]/[2j(j+1)] untuk s = 1/2; ΔE = μ_B g_j m_j B. Langkah 1: hitung g_j dari l, s, dan j. Langkah 2: masukkan g_j, m_j, dan B ke rumus ΔE.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk l = 1, s = 1/2, j = 3/2, m_j = 1/2, dan B = 1,00 T, g_j = 4/3 dan ΔE = (4/3)(1/2)μ_B(1,00 T) = 6,1826733855 × 10^−24 J. Latihan: hitung ΔE untuk keadaan yang sama dengan m_j = 3/2 (Jawaban: 1,8548020157 × 10^−23 J).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini memakai pendekatan medan lemah dan tidak membahas pencampuran keadaan dengan j berbeda maupun perturbasi bergantung waktu dan laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab 9A menyediakan Hamiltonian yang digunakan di sini, sedangkan 9C menerapkan hasil rezim lemah pada faktor Landé dan garis spektrum.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan m_l dan m_s secara terpisah dalam rumus rezim lemah mengabaikan bahwa energi ditentukan oleh g_j dan m_j.</p>
  </details>
  <details>
  <summary><h3>C. Faktor Landé g_j dan pemecahan garis spektrum</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan faktor Landé dengan jarak energi antarkomponen m_j dan frekuensi pemisahan garis spektrum pada medan lemah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jumlah komponen Zeeman yang diizinkan serta jarak frekuensi antara komponen bertetangga untuk transisi tertentu.</p>
  <h4>Poin bahasan</h4><p>Untuk transisi dipol listrik dengan Δm_j = 0, ±1, setiap komponen memiliki pergeseran frekuensi Δν = (μ_B B/h)(g_u m_u − g_l m_l). Selisih frekuensi antarkomponen ditentukan oleh faktor Landé tingkat atas dan bawah serta aturan seleksi, bukan hanya oleh besar medan. (Griffiths &amp; Schroeter, 2018, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>g_u dan g_l adalah faktor Landé tingkat atas dan bawah, m_u dan m_l adalah bilangan kuantum proyeksi kedua tingkat, h konstanta Planck, dan Δν pergeseran frekuensi dalam hertz.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δν = (μ_B B/h)(g_u m_u − g_l m_l), dengan Δm_j = m_u − m_l = 0, ±1; μ_B/h = 13,99624555 GHz/T. Langkah 1: enumerasikan pasangan m_u,m_l yang memenuhi aturan seleksi. Langkah 2: hitung Δν tiap pasangan dan kelompokkan frekuensi yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk transisi j_l = 1/2 ke j_u = 3/2 dengan g_l = 2, g_u = 4/3, dan B = 1,00 T, komponen σ+ dari m_l = 1/2 ke m_u = 3/2 bergeser sebesar (4/3 × 3/2 − 2 × 1/2)(13,99624555 GHz) = 13,99624555 GHz. Latihan: hitung pergeseran komponen π dari m_l = 1/2 ke m_u = 1/2 (Jawaban: −9,33083037 GHz).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan dibatasi pada posisi frekuensi garis dalam rezim Zeeman lemah dan tidak membahas intensitas transisi, perturbasi bergantung waktu, atau laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab 9B menetapkan pergeseran energi tingkat, sedangkan 9D membandingkan garis saat struktur halus tidak lagi dominan.</p>
  <h4>Kesalahan umum</h4><p>Menghitung pergeseran garis dari satu tingkat saja mengabaikan bahwa frekuensi transisi bergantung pada selisih energi tingkat atas dan bawah.</p>
  </details>
  <details>
  <summary><h3>D. Rezim Zeeman kuat (Paschen-Back effect) saat struktur halus kecil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas medan yang cukup kuat untuk mengatasi kopling spin-orbit, sehingga l, m_l, dan m_s lebih sesuai daripada j dan m_j untuk melabeli keadaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung pergeseran energi keadaan Paschen-Back dan menentukan perubahan energi transisi dari bilangan kuantum orbital serta spin.</p>
  <h4>Poin bahasan</h4><p>Dalam batas Paschen-Back, energi Zeeman utama mendekati ΔE = μ_B B(m_l + 2m_s), sementara struktur halus menjadi koreksi yang lebih kecil. Label j tidak lagi menjadi label keadaan yang baik karena interaksi medan memisahkan gerak orbital dan spin secara dominan. (Griffiths &amp; Schroeter, 2018, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>m_l dan m_s adalah bilangan kuantum proyeksi orbital dan spin, μ_B magneton Bohr, B medan dalam tesla, dan ΔE pergeseran energi dalam joule.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔE = μ_B B(m_l + 2m_s); untuk transisi, hΔν = μ_B B(Δm_l + 2Δm_s). Langkah 1: tentukan m_l dan m_s pada keadaan awal serta akhir. Langkah 2: hitung selisih nilai m_l + 2m_s dan kalikan dengan μ_B B.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk keadaan l = 1, m_l = 1, m_s = 1/2 pada B = 2,00 T, ΔE = μ_B(2,00 T)(1 + 1) = 3,7096040314 × 10^−23 J. Latihan: hitung pergeseran keadaan m_l = 0, m_s = −1/2 pada B yang sama (Jawaban: −9,2740100783 × 10^−24 J).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menggunakan pendekatan Paschen-Back dengan struktur halus sebagai koreksi kecil dan tidak membahas perturbasi bergantung waktu atau laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab 9C menjelaskan pola garis pada medan lemah, sedangkan 9E membahas pencampuran keadaan pada medan menengah.</p>
  <h4>Kesalahan umum</h4><p>Memakai faktor Landé g_j sebagai rumus utama ketika kopling spin-orbit sudah lebih kecil daripada interaksi Zeeman menghasilkan label keadaan dan pergeseran yang keliru.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan garis spektrum pada rezim menengah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan perubahan kontinu pola tingkat dan garis spektrum ketika energi Zeeman sebanding dengan pemisahan struktur halus sehingga keadaan dengan j berbeda bercampur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung eigenenergi dua keadaan yang bercampur dalam model medan menengah dan membandingkannya dengan batas medan lemah serta kuat.</p>
  <h4>Poin bahasan</h4><p>Untuk l = 1, s = 1/2, dan m_j = 1/2, basis |m_l = 1,m_s = −1/2 di atas  serta |m_l = 0,m_s = 1/2 di atas  menghasilkan matriks A L·S/ℏ² + (μ_B B/ℏ)(L_z + 2S_z). Nilai eigen matriks menunjukkan pencampuran tingkat dan menjelaskan mengapa pola garis pada medan menengah tidak mengikuti sepenuhnya rumus Landé maupun batas Paschen-Back. (Griffiths &amp; Schroeter, 2018, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>A adalah konstanta kopling spin-orbit dalam joule, L·S/ℏ² tak berdimensi, x = μ_B B energi Zeeman, dan m_j = m_l + m_s bilangan kuantum proyeksi total yang tetap untuk medan sepanjang z.</p>
  <h4>Rumus &amp; prosedur</h4><p>M = [[−A/2, A/√2], [A/√2, x]], dengan E± = x/2 − A/4 ± (1/2)√[(x + A/2)² + 2A²]. Langkah 1: bentuk x = μ_B B dan masukkan A ke matriks. Langkah 2: hitung E+ dan E− dari persamaan nilai eigen.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil A/h = 10,0 GHz dan μ_B B/h = 10,0 GHz, sehingga x = A; jarak eigenenergi adalah E+ − E− = h√[(1,5A)² + 2A²]/h = h√425 × 10,0 GHz = h × 206,1552813 GHz, atau 1,3665 × 10^−22 J. Latihan: hitung jarak eigenenergi jika x = 0 (Jawaban: (3/2)Ah, yaitu h × 15,0 GHz = 9,9396 × 10^−24 J).</p>
  <h4>Batas Cakupan</h4><p>Model ini membatasi rezim menengah pada pencampuran dua keadaan dengan l = 1 dan m_j = 1/2 serta tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab 9D memberikan batas medan kuat yang dibandingkan dengan hasil pencampuran ini, sedangkan Bab 9 berakhir pada perbandingan pola garis lintas rezim.</p>
  <h4>Kesalahan umum</h4><p>Menganggap j tetap sebagai bilangan kuantum baik pada medan menengah mengabaikan elemen luar diagonal yang mencampurkan keadaan dengan j berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Aplikasi 5: Koreksi Ukuran Inti Berhingga dan Hyperfine</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada koreksi energi stasioner akibat ukuran proton dan struktur hyperfine hidrogen, serta makna spektral garis 21 cm tanpa menguraikan laju transisinya.</p>
  <details>
  <summary><h3>A. Potensial Coulomb terpotong di dalam jari-jari inti R</h3></summary>
  <p><strong>Catatan:</strong> Model proton sebagai bola bermuatan seragam berjari-jari R mengganti singularitas potensial Coulomb di bagian dalam inti dengan potensial berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menuliskan potensial bagian dalam dan luar inti serta memeriksa bahwa keduanya kontinu pada r = R.</p>
  <h4>Poin bahasan</h4><p>Untuk muatan inti +Ze yang tersebar seragam dalam bola berjari-jari R, potensial energinya di dalam inti ialah V(r) = −Ze²(3 − r²/R²)/(8πε₀R), sedangkan di luar inti V(r) = −Ze²/(4πε₀r). Kedua bentuk bernilai −Ze²/(4πε₀R) pada r = R, dan model ini digunakan sebagai perturbasi terhadap potensial Coulomb titik untuk R jauh lebih kecil daripada jari-jari atom (Griffiths &amp; Schroeter, 2018, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>r adalah jarak elektron dari pusat inti dalam meter; R adalah jari-jari inti dalam meter; Z adalah nomor atom tanpa satuan; e adalah muatan elementer dalam coulomb; ε₀ adalah permitivitas vakum dalam F m⁻¹; V adalah energi potensial dalam joule.</p>
  <h4>Rumus &amp; prosedur</h4><p>V(r) = −Ze²(3 − r²/R²)/(8πε₀R) untuk r ≤ R; V(r) = −Ze²/(4πε₀r) untuk r ≥ R. Langkah 1: substitusikan r = R ke kedua bentuk dan dapatkan V(R) = −Ze²/(4πε₀R). Langkah 2: untuk perturbasi gunakan δV(r) = Vbola(r) − VCoulomb(r) di dalam inti dan δV(r) = 0 di luarnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk hidrogen dengan Z = 1 dan R = 0,84 fm, energi potensial di permukaan inti ialah V(R) = −1,439964 MeV fm/(0,84 fm) = −1,71424 MeV. Latihan: nyatakan V(0) untuk model yang sama (Jawaban: −3Ze²/(8πε₀R) = −2,57136 MeV untuk Z = 1).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya menetapkan model potensial inti statis dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab A menyediakan potensial yang digunakan untuk menghitung pergeseran energi pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan bentuk potensial luar −Ze²/(4πε₀r) pada r = 0 menghasilkan singularitas yang justru dihilangkan oleh model bola bermuatan.</p>
  </details>
  <details>
  <summary><h3>B. Estimasi pergeseran energi keadaan 1s akibat volume inti</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan potensial inti berhingga terhadap potensial titik menaikkan energi keadaan 1s hidrogen karena rapat probabilitas elektron besar di dalam wilayah inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung pergeseran orde pertama keadaan 1s untuk jari-jari proton yang diberikan dan menyatakan hasilnya dalam joule atau elektronvolt.</p>
  <h4>Poin bahasan</h4><p>Untuk R ≪ a₀, fungsi gelombang 1s dapat dianggap hampir konstan di dalam inti, sehingga δE₁s ≈ |ψ₁s(0)|²∫δV d³r = (2/5)[e²/(4πε₀)]R²/a₀³ untuk inti bola seragam. Dengan R = 0,84 fm dan a₀ = 5,29177210903 × 10⁴ fm, hasilnya sekitar 2,74 × 10⁻⁹ eV, dengan tanda positif karena inti berukuran hingga membuat potensial kurang negatif (Griffiths &amp; Schroeter, 2018, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>δE₁s adalah koreksi energi keadaan 1s dalam eV atau J; ψ₁s adalah fungsi gelombang ternormalisasi dalam m⁻³ᐟ²; a₀ adalah jari-jari Bohr; R adalah jari-jari inti; e²/(4πε₀) = 1,439964 MeV fm.</p>
  <h4>Rumus &amp; prosedur</h4><p>δE₁s = (2/5)[e²/(4πε₀)]R²/a₀³. Langkah 1: masukkan R = 0,84 fm dan a₀ = 5,29177210903 × 10⁴ fm sehingga δE₁s ≈ 2,74 × 10⁻¹⁵ MeV. Langkah 2: kalikan dengan 10⁶ eV/MeV sehingga δE₁s ≈ 2,74 × 10⁻⁹ eV.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk R = 0,84 fm, δE₁s = (2/5)(1,439964 MeV fm)(0,84 fm)²/(5,29177210903 × 10⁴ fm)³ ≈ 2,74 × 10⁻⁹ eV. Latihan: berapa rasio pergeseran jika R digandakan, dengan pendekatan yang sama? (Jawaban: 4 kali, karena δE₁s ∝ R²).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ini hanya mencakup koreksi ukuran inti orde pertama dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab B menerapkan potensial pada subbab A dan menjadi pembanding bagi interaksi spin pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan faktor R² karena menganggap pergeseran energi sebanding dengan volume inti saja menghasilkan skala dimensi dan hasil yang keliru.</p>
  </details>
  <details>
  <summary><h3>C. Interaksi hyperfine antara spin proton dan spin elektron</h3></summary>
  <p><strong>Catatan:</strong> Interaksi magnetik antara momen spin proton dan elektron membelah tingkat energi hidrogen menjadi tingkat dengan bilangan kuantum total F yang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperoleh energi relatif kedua tingkat hyperfine keadaan dasar dari Hamiltonian efektif A I·S/ℏ².</p>
  <h4>Poin bahasan</h4><p>Untuk keadaan 1s, model kontak efektifnya adalah H_hf = A I·S/ℏ², dengan I dan S sebagai operator momentum sudut proton dan elektron, sedangkan A adalah konstanta energi. Nilai harapan I·S = [F(F + 1) − I(I + 1) − S(S + 1)]ℏ²/2 menghasilkan E(F = 1) = A/4 dan E(F = 0) = −3A/4 untuk I = S = 1/2 (Griffiths &amp; Schroeter, 2018, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>I dan S adalah operator momentum sudut dalam J s; ℏ adalah konstanta Planck tereduksi dalam J s; F adalah bilangan kuantum momentum sudut total; A adalah konstanta hyperfine dalam J atau eV; H_hf adalah Hamiltonian dalam J.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_F = (A/2)[F(F + 1) − I(I + 1) − S(S + 1)]. Langkah 1: untuk I = S = 1/2, hitung E₁ = A/4 dan E₀ = −3A/4. Langkah 2: kurangkan untuk memperoleh ΔE = E₁ − E₀ = A.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika A = 5,874 × 10⁻⁶ eV, energi relatif tingkat triplet adalah +1,4685 × 10⁻⁶ eV dan tingkat singlet −4,4055 × 10⁻⁶ eV; selisihnya 5,874 × 10⁻⁶ eV. Latihan: tentukan degenerasi magnetik untuk F = 1 (Jawaban: 2F + 1 = 3).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas struktur energi hyperfine stasioner dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab C menjelaskan pemisahan spin yang menghasilkan garis pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menukar label F = 0 dan F = 1 membalik urutan tingkat, padahal untuk hidrogen keadaan triplet F = 1 berada di atas singlet F = 0.</p>
  </details>
  <details>
  <summary><h3>D. Pemecahan tingkat dasar hidrogen menghasilkan garis 21 cm (1420 MHz)</h3></summary>
  <p><strong>Catatan:</strong> Selisih energi antara tingkat hyperfine triplet dan singlet keadaan dasar hidrogen bersesuaian dengan foton radio berpanjang gelombang sekitar 21 cm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah frekuensi garis 21 cm menjadi energi foton dan panjang gelombang menggunakan konstanta SI.</p>
  <h4>Poin bahasan</h4><p>Garis hidrogen netral yang dikenal sebagai garis 21 cm memiliki frekuensi sekitar 1420,405751 MHz dan berasal dari selisih energi hyperfine ΔE = hν. Dengan c = 299 792 458 m s⁻¹, λ = c/ν ≈ 0,21106 m, sedangkan hν ≈ 5,874 × 10⁻⁶ eV (Griffiths &amp; Schroeter, 2018, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>ν adalah frekuensi dalam Hz; λ adalah panjang gelombang dalam m; h = 6,62607015 × 10⁻³⁴ J s; c adalah laju cahaya dalam m s⁻¹; ΔE adalah selisih energi dalam J atau eV.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔE = hν dan λ = c/ν. Langkah 1: gunakan ν = 1,420405751 × 10⁹ Hz untuk memperoleh ΔE = 9,411 × 10⁻²⁵ J ≈ 5,874 × 10⁻⁶ eV. Langkah 2: hitung λ = 299 792 458/(1,420405751 × 10⁹) ≈ 0,21106 m = 21,106 cm.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ν = 1420,405751 MHz, λ ≈ 21,106 cm dan ΔE ≈ 5,874 × 10⁻⁶ eV. Latihan: berapa panjang gelombang jika frekuensinya dibulatkan menjadi 1420 MHz? (Jawaban: 0,21112 m, atau 21,112 cm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menghubungkan selisih energi stasioner dengan frekuensi dan panjang gelombang, tanpa membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab D menerjemahkan pemisahan pada subbab C menjadi frekuensi yang dimanfaatkan dalam subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menyebut 21 cm sebagai panjang gelombang tepat mengabaikan bahwa nilai lebih telitinya sekitar 21,106 cm.</p>
  </details>
  <details>
  <summary><h3>E. Peran penting garis 21 cm dalam radioastronomi galaksi</h3></summary>
  <p><strong>Catatan:</strong> Emisi dan absorpsi garis 21 cm dari hidrogen netral memungkinkan pemetaan gas antarbintang pada skala galaksi melalui pengukuran spektrum radio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menggunakan pergeseran Doppler nonrelativistik untuk mengestimasi kecepatan radial gas dari frekuensi garis yang terukur.</p>
  <h4>Poin bahasan</h4><p>Untuk |vᵣ| ≪ c, pergeseran frekuensi garis memenuhi Δν/ν₀ ≈ −vᵣ/c, dengan vᵣ positif untuk gerak menjauh dan Δν = νterukur − ν₀. Pengukuran posisi garis pada arah langit yang berbeda membantu memetakan kecepatan radial hidrogen netral dan struktur kinematik galaksi (Griffiths &amp; Schroeter, 2018, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>ν₀ adalah frekuensi diam garis dalam Hz; νterukur adalah frekuensi teramati dalam Hz; Δν adalah pergeseran frekuensi dalam Hz; vᵣ adalah kecepatan radial dalam m s⁻¹; c adalah laju cahaya dalam m s⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>vᵣ ≈ −c(νterukur − ν₀)/ν₀. Langkah 1: hitung Δν dari frekuensi terukur dikurangi frekuensi diam. Langkah 2: substitusikan Δν dan ν₀ ke persamaan Doppler untuk memperoleh vᵣ; tanda positif menunjukkan sumber menjauh.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ν₀ = 1420,405751 MHz dan νterukur = 1420,000000 MHz, maka Δν = −0,405751 MHz dan vᵣ ≈ 299 792 458 × 0,405751/1420,405751 = 85 650 m s⁻¹, atau 85,7 km s⁻¹ menjauh. Latihan: tentukan tanda vᵣ bila νterukur lebih besar daripada ν₀ (Jawaban: negatif, menandakan sumber mendekat).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas interpretasi kinematik frekuensi garis secara dasar, tanpa membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab E menerapkan frekuensi pada subbab D sebagai penanda pengamatan gas hidrogen netral galaksi.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan tanda minus dalam hubungan Doppler membuat pergeseran ke frekuensi lebih rendah keliru ditafsirkan sebagai gerak mendekat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Aplikasi 6: Atom Helium dan Interaksi Tolak Elektron</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada koreksi energi keadaan stasioner atom helium akibat tolakan Coulomb elektron, perbandingan hasil orde pertama dengan eksperimen, serta peran simetri spin dan pertukaran pada keadaan tereksitasi.</p>
  <details>
  <summary><h3>A. Hamiltonian atom helium dan pendekatan partikel bebas</h3></summary>
  <p><strong>Catatan:</strong> Hamiltonian dipisahkan menjadi dua Hamiltonian hidrogenik untuk elektron bebas dan satu suku tolakan elektron sebagai perturbasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menuliskan H = H₀ + W dan menyatakan energi dasar tak terganggu untuk dua elektron pada orbital 1s dengan muatan inti Z.</p>
  <h4>Poin bahasan</h4><p>Untuk inti helium dianggap diam, H = Σᵢ[-(ℏ²/2mₑ)∇ᵢ² − Ze²/(4πε₀rᵢ)] + e²/(4πε₀r₁₂), dengan Z = 2 dan r₁₂ = |r₁ − r₂|. Ambil H₀ sebagai jumlah dua Hamiltonian hidrogenik dan W = e²/(4πε₀r₁₂), sehingga keadaan dasar tak terganggu menempati 1s²; pendekatan ini mengabaikan korelasi elektron dalam H₀ (Griffiths &amp; Schroeter, 2018, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>H dan H₀ adalah Hamiltonian dalam joule (J); W adalah energi potensial tolakan dalam J; mₑ adalah massa elektron dalam kg; e adalah muatan elementer dalam C; ε₀ adalah permitivitas vakum dalam F m⁻¹; rᵢ dan r₁₂ adalah jarak dalam m; Z adalah nomor atom tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>H = H₀ + W; H₀ = Σᵢ[-ℏ²∇ᵢ²/(2mₑ) − Ze²/(4πε₀rᵢ)]; W = e²/(4πε₀r₁₂). Langkah 1: tetapkan H₀ sebagai dua Hamiltonian hidrogenik dengan Z = 2 dan energi orbital E₁ = −Z²E_h/2. Langkah 2: bentuk keadaan dasar spasial 1s(1)1s(2), sehingga E₀ = 2E₁ = −4E_h.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan E_h = 27,2114 eV dan Z = 2, energi tak terganggu ialah E₀ = 2[−(2²/2)(27,2114 eV)] = −108,8456 eV. Latihan: tentukan E₀ untuk model yang sama jika Z = 1 (Jawaban: −27,2114 eV).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menetapkan Hamiltonian dan keadaan acuan saja, tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab A menjadi dasar bagi evaluasi nilai harap tolakan pada subbab B dan hasil energi terkoreksi pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memakai energi satu elektron −Z²E_h/2 sebagai energi total dua elektron, padahal kontribusi kedua elektron harus dijumlahkan.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan nilai harap potensial tolak 1/r₁₂ untuk keadaan dasar</h3></summary>
  <p><strong>Catatan:</strong> Nilai harap tolakan dihitung dengan fungsi gelombang produk orbital 1s hidrogenik bermuatan inti Z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperoleh ⟨W⟩ = (5Z/8)E_h dan menghitung nilainya untuk helium dengan Z = 2.</p>
  <h4>Poin bahasan</h4><p>Orbital 1s ternormalisasi adalah ψ₁ₛ(r) = (Z³/πa₀³)¹ᐟ² exp(−Zr/a₀), dengan a₀ jari-jari Bohr. Integrasi ganda terhadap |ψ₁ₛ(r₁)|²|ψ₁ₛ(r₂)|²/r₁₂ menghasilkan ⟨1/r₁₂⟩ = 5Z/(8a₀), sehingga ⟨W⟩ = (5Z/8)E_h (Griffiths &amp; Schroeter, 2018, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>a₀ adalah jari-jari Bohr dalam m; E_h = e²/(4πε₀a₀) adalah energi Hartree dalam J atau eV; ψ₁ₛ adalah fungsi gelombang ternormalisasi dalam m⁻³ᐟ²; ⟨W⟩ adalah nilai harap energi tolakan dalam J atau eV.</p>
  <h4>Rumus &amp; prosedur</h4><p>⟨W⟩ = [e²/(4πε₀)]⟨1/r₁₂⟩ = (5Z/8)E_h. Langkah 1: substitusikan kerapatan orbital 1s pada integral ⟨W⟩ = ∫d³r₁∫d³r₂ |ψ₁ₛ(r₁)|²|ψ₁ₛ(r₂)|²e²/(4πε₀r₁₂). Langkah 2: evaluasi integral untuk memperoleh faktor 5Z/8 dan kalikan dengan E_h.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk helium, Z = 2, maka ⟨W⟩ = (5×2/8)(27,2114 eV) = 1,25×27,2114 eV = 34,01425 eV. Latihan: hitung ⟨W⟩ untuk Z = 1 dengan orbital 1s hidrogenik (Jawaban: 17,007125 eV).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menghitung nilai harap pada fungsi gelombang produk 1s² saja, tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab B menggunakan keadaan acuan dari A dan menyediakan koreksi energi yang dibandingkan dengan eksperimen pada C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memakai ⟨1/r₁₂⟩ = 5/(8a₀) untuk helium tanpa faktor Z, sehingga nilai tolakan menjadi dua kali terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan hasil orde pertama (−74,8 eV) terhadap eksperimen (−79,0 eV)</h3></summary>
  <p><strong>Catatan:</strong> Energi orde pertama diperoleh dengan menjumlahkan energi dasar tak terganggu dan nilai harap tolakan, lalu dibandingkan dengan energi ionisasi eksperimen bertanda negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung energi orde pertama helium dan galat absolutnya terhadap nilai eksperimen yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Koreksi energi orde pertama adalah E⁽¹⁾ = ⟨W⟩, sehingga E ≈ E₀ + E⁽¹⁾ = −4E_h + (5/4)E_h = −(11/4)E_h. Dengan E_h = 27,2114 eV, hasilnya −74,83135 eV atau −74,8 eV pada pembulatan satu angka di belakang koma, sedangkan selisih terhadap −79,0 eV adalah 4,16865 eV (Griffiths &amp; Schroeter, 2018, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>E₀ adalah energi dasar tak terganggu; E⁽¹⁾ adalah koreksi energi orde pertama; E adalah energi total pendekatan; seluruh energi dinyatakan dalam eV; galat absolut adalah |E − E_eks| dalam eV.</p>
  <h4>Rumus &amp; prosedur</h4><p>E ≈ E₀ + ⟨W⟩ = −4E_h + (5/4)E_h = −(11/4)E_h. Langkah 1: hitung E₀ = −4(27,2114 eV) = −108,8456 eV dan ⟨W⟩ = 34,01425 eV. Langkah 2: jumlahkan untuk memperoleh −74,83135 eV, lalu hitung |−74,83135 − (−79,0)| = 4,16865 eV.</p>
  <h4>Contoh &amp; latihan</h4><p>Perhitungan memberi E = −108,8456 eV + 34,01425 eV = −74,83135 eV, yaitu −74,8 eV pada satu angka desimal; terhadap −79,0 eV, hasil ini kurang negatif sebesar 4,16865 eV. Latihan: hitung galat relatif terhadap magnitudo energi eksperimen (Jawaban: 4,16865/79,0 × 100% ≈ 5,27677%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membandingkan satu hasil orde pertama dengan nilai eksperimen yang ditentukan, tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab C memakai nilai ⟨W⟩ dari B dan menjadi pembanding konteks bagi pemisahan keadaan pada D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menjumlahkan besar energi positif 4E_h dengan ⟨W⟩, padahal energi tak terganggu bertanda negatif dan hasilnya harus −(11/4)E_h.</p>
  </details>
  <details>
  <summary><h3>D. Pemisahan orthohelium (triplet) dan parahelium (singlet) akibat pertukaran</h3></summary>
  <p><strong>Catatan:</strong> Untuk konfigurasi tereksitasi 1s2s, simetri ruang yang berbeda menghasilkan nilai energi berbeda ketika tolakan elektron dihitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan fungsi ruang simetris dan antisimetris serta mengidentifikasi pasangan simetri spin yang memenuhi prinsip Pauli.</p>
  <h4>Poin bahasan</h4><p>Untuk orbital berbeda a = 1s dan b = 2s, fungsi ruang ternormalisasi adalah ψ₊ = [a(1)b(2) + b(1)a(2)]/√2 dan ψ₋ = [a(1)b(2) − b(1)a(2)]/√2. Prinsip Pauli memasangkan ψ₊ dengan spin singlet parahelium dan ψ₋ dengan spin triplet orthohelium, sehingga nilai harap W memuat tanda berlawanan pada suku integral pertukaran (Griffiths &amp; Schroeter, 2018, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>a dan b adalah orbital 1s dan 2s ternormalisasi; ψ₊ dan ψ₋ adalah fungsi ruang simetris dan antisimetris; singlet memiliki S = 0 dan triplet S = 1; K adalah integral pertukaran dalam J atau eV.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_± = E₁ₛ + E₂ₛ + J ± K, dengan J = ∬|a(1)|²|b(2)|²w₁₂ dτ₁dτ₂ dan K = ∬a*(1)b*(2)w₁₂b(1)a(2) dτ₁dτ₂, serta w₁₂ = e²/(4πε₀r₁₂). Langkah 1: bentuk ψ₊ atau ψ₋ sesuai simetri ruang yang dipasangkan dengan spin. Langkah 2: evaluasi nilai harap untuk memperoleh E_singlet = E₁ₛ + E₂ₛ + J + K dan E_triplet = E₁ₛ + E₂ₛ + J − K.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan untuk ilustrasi integral konfigurasi 1s2s adalah J = 1,00 eV dan K = 0,20 eV; kontribusi interaksi singlet ialah 1,20 eV dan triplet 0,80 eV, sehingga selisih singlet dikurangi triplet adalah 0,40 eV. Latihan: jika K = 0,05 eV, berapa selisih energi singlet-triplet? (Jawaban: 2K = 0,10 eV).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas simetri dan pemisahan energi konfigurasi 1s2s, tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab D memperluas pembahasan koreksi energi pada C ke konfigurasi tereksitasi dan menyiapkan penjelasan tanda integral pertukaran pada E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyebut keadaan 1s² sebagai triplet, padahal dua elektron pada orbital ruang yang sama memerlukan spin singlet agar fungsi total antisimetri.</p>
  </details>
  <details>
  <summary><h3>E. Mengapa integrasi tukar (exchange integral) menurunkan energi triplet</h3></summary>
  <p><strong>Catatan:</strong> Tanda negatif suku pertukaran pada energi triplet membuat energi interaksi lebih rendah daripada energi singlet untuk orbital yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menunjukkan secara aljabar bahwa selisih energi singlet-triplet adalah 2K dan menyatakan kondisi K nonnegatif.</p>
  <h4>Poin bahasan</h4><p>Integral pertukaran K = ∬a*(1)b*(2)w₁₂b(1)a(2)dτ₁dτ₂ bernilai nonnegatif untuk interaksi Coulomb positif, sebab K dapat ditulis sebagai integral Coulomb dari rapat transisi a*b. Karena E_triplet = E₀ + J − K sedangkan E_singlet = E₀ + J + K, pertukaran menurunkan energi triplet relatif terhadap singlet sebesar 2K (Griffiths &amp; Schroeter, 2018, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>K adalah integral pertukaran dalam J atau eV; w₁₂ = e²/(4πε₀r₁₂) adalah operator energi Coulomb; E₀ adalah jumlah energi orbital tanpa interaksi elektron; J adalah integral langsung Coulomb.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_triplet = E₀ + J − K; E_singlet = E₀ + J + K; E_singlet − E_triplet = 2K ≥ 0. Langkah 1: masukkan tanda minus untuk fungsi ruang antisimetri triplet dan tanda plus untuk fungsi ruang simetri singlet. Langkah 2: kurangkan kedua energi agar suku E₀ dan J hilang, menyisakan 2K.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika K = 0,20 eV, maka kontribusi pertukaran triplet adalah −0,20 eV relatif terhadap E₀ + J, kontribusi singlet +0,20 eV, dan E_singlet − E_triplet = 0,40 eV. Latihan: hitung pemisahan jika K = 0,12 eV (Jawaban: 0,24 eV, dengan triplet lebih rendah).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menjelaskan tanda dan akibat energi integral pertukaran dalam perturbasi stasioner, tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab E menjelaskan secara kuantitatif pemisahan yang diperkenalkan pada D dan menutup rangkaian aplikasi helium setelah perbandingan energi pada C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menuliskan +K untuk energi triplet dengan ψ₋, padahal hasil ekspansi nilai harap memberi suku −K.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Perturbasi Orde Ketiga dan Tinggi (Pengantar)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan koreksi energi orde ketiga dan perilaku orde tinggi pada perturbasi stasioner nondegenerat, dengan fokus pada osilator kuartik, deret asimtotik, penjumlahan Borel, dan diagonalisasi numerik tanpa membahas perturbasi bergantung waktu.</p>
  <details>
  <summary><h3>A. Gambaran umum koreksi E_n^(3) dan pertumbuhan kerumitan suku</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan struktur dua jumlah atas keadaan antara dalam koreksi energi orde ketiga dan peran koreksi yang mengurangi kontribusi berulang dari keadaan n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menuliskan koreksi energi orde ketiga untuk sistem nondegenerat serta menghitungnya untuk sistem dua tingkat dengan elemen matriks yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Untuk perturbasi V yang bebas waktu, koreksi orde ketiga memuat jumlah atas dua indeks keadaan antara dan penyebut berupa hasil kali selisih energi tak terganggu. Suku kedua mengoreksi kontribusi yang melibatkan nilai harapan V_nn, sehingga tidak boleh dihilangkan kecuali V_nn=0. (Griffiths &amp; Schroeter, 2018, Ch. 7)</p>
  <h4>Definisi &amp; notasi</h4><p>E_n^(3) adalah koreksi energi orde ketiga dalam joule (J); E_n^(0) adalah energi tak terganggu dalam J; V_mn=⟨m|V|n⟩ adalah elemen matriks perturbasi dalam J; indeks m dan l menjumlahkan keadaan selain n.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_n^(3)=Σ_{m≠n,l≠n}[V_nm V_ml V_ln/((E_n^(0)−E_m^(0))(E_n^(0)−E_l^(0)))]−V_nnΣ_{m≠n}[|V_nm|²/(E_n^(0)−E_m^(0))²]. Langkah 1: tentukan semua E_j^(0) dan V_ij yang diperlukan; langkah 2: evaluasi kedua jumlah dengan penyebut bertanda, lalu kurangkan suku kedua.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil matriks dua tingkat dengan E_0^(0)=0 J, E_1^(0)=2 J, V_00=0 J, V_11=0 J, dan V_01=V_10=1 J; tidak ada keadaan antara lain. Untuk n=0, tidak ada pasangan m,l yang memenuhi syarat pada jumlah pertama, sedangkan suku kedua nol, sehingga E_0^(3)=0 J. Latihan: jika V_00=0,4 J dengan elemen lain tetap, berapa E_0^(3)? (Jawaban: −0,1 J).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya membahas koreksi energi stasioner nondegenerat hingga orde ketiga dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab A menjadi dasar aljabar bagi B yang mengkaji perilaku deret orde tinggi, lalu C menilai kegunaan praktis hasil perturbasi.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan suku yang sebanding dengan V_nn menghasilkan koreksi orde ketiga yang keliru ketika nilai harapan perturbasi pada keadaan n tidak nol.</p>
  </details>
  <details>
  <summary><h3>B. Deret asimtotik pada osilator kuartik dan divergensi orde tinggi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memakai osilator kuartik untuk menunjukkan bahwa suku koreksi awal dapat berguna meskipun deret energi perturbasinya memiliki koefisien yang tumbuh cepat dan tidak konvergen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jumlah parsial hingga orde ketiga untuk kopling yang ditentukan dan membedakan jumlah parsial tersebut dari nilai energi eksak.</p>
  <h4>Poin bahasan</h4><p>Dalam satuan ħ=ω=1, osilator H=p²/2+x²/2+g x⁴ memiliki energi dasar formal E_0=1/2+3g/4−21g²/8+333g³/16+…. Deret ini bersifat asimtotik untuk g positif, sehingga pemotongan pada orde tertentu dapat memberi aproksimasi baik tanpa menjamin konvergensi saat orde terus dinaikkan. (Griffiths &amp; Schroeter, 2018, Ch. 7)</p>
  <h4>Definisi &amp; notasi</h4><p>g adalah kopling kuartik tak berdimensi; x dan p adalah variabel tak berdimensi dalam satuan ħ=ω=1; energi pada contoh dinyatakan dalam satuan ħω, yang berdimensi joule dalam SI.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_0^(≤3)=1/2+3g/4−21g²/8+333g³/16. Langkah 1: masukkan g ke setiap suku dan hitung pangkatnya; langkah 2: jumlahkan suku hingga pangkat tiga, tanpa menafsirkan jumlah parsial sebagai jumlah deret tak hingga.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk g=0,1, kontribusi berturut-turut hingga orde nol, satu, dua, dan tiga menghasilkan jumlah parsial 0,5; 0,575; 0,54875; dan 0,5695625 dalam satuan ħω. Jadi hasil hingga orde ketiga adalah 0,5695625 ħω. Latihan: hitung jumlah parsial hingga orde kedua pada g=0,2. (Jawaban: 0,605 dalam satuan ħω).</p>
  <h4>Batas Cakupan</h4><p>Contoh ini membahas deret energi stasioner osilator kuartik dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab B menggunakan struktur koreksi pada A dan menyiapkan pembahasan C tentang pemilihan orde pemotongan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa suku yang makin kecil pada beberapa orde awal membuktikan konvergensi seluruh deret osilator kuartik.</p>
  </details>
  <details>
  <summary><h3>C. Kapan perturbasi berhenti memberi hasil yang membaik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pemilihan orde pemotongan berdasarkan ukuran suku, kestabilan jumlah parsial, dan batas keandalan parameter kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan orde optimal secara diagnostik dari daftar suku koreksi dan menyatakan keterbatasan kesimpulan tersebut.</p>
  <h4>Poin bahasan</h4><p>Untuk deret asimtotik, pemotongan lazim dipilih sebelum suku berikutnya mulai membesar, tetapi aturan ini hanya diagnostik dan bukan batas galat universal. Perbandingan beberapa jumlah parsial dan pemeriksaan kestabilan terhadap perubahan parameter membantu mendeteksi hilangnya manfaat penambahan orde. (Griffiths &amp; Schroeter, 2018, Ch. 7)</p>
  <h4>Definisi &amp; notasi</h4><p>a_k adalah suku koreksi orde k dalam satuan energi; S_N=Σ_{k=0}^N a_k adalah jumlah parsial; rasio r_k=|a_{k+1}/a_k| tidak berdimensi jika a_k tidak nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>S_N=Σ_{k=0}^N a_k, dengan pemotongan diagnostik saat |a_{N+1}| mulai melampaui |a_N|. Langkah 1: hitung besar setiap suku dan rasio berurutan; langkah 2: bandingkan S_N di sekitar orde minimum suku dan laporkan bahwa estimasi itu bukan galat terjamin.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk suku energi berurutan 0,500; 0,075; −0,02625; 0,0208125 dalam satuan ħω, besar suku terakhir mulai meningkat dari orde dua ke orde tiga karena 0,0208125 di atas 0,02625 tidak benar; sebenarnya 0,0208125 di bawah 0,02625, sehingga belum ada peningkatan sampai orde tiga. Rasio besar suku dari orde satu ke dua adalah 0,35, dan dari orde dua ke tiga adalah 0,792857142857. Latihan: apakah penambahan suku berorde 0,03 setelah 0,0208125 menurunkan besar suku? (Jawaban: tidak, karena 0,03 di atas 0,0208125).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas diagnosis pemotongan deret energi stasioner dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab C menilai hasil deret yang diperkenalkan pada B dan menjadi dasar motivasi teknik penjumlahan pada D.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa suku berikutnya memperburuk jumlah parsial hanya dari rasio dua suku tanpa memeriksa tanda, skala, dan kestabilan nilai jumlah parsial.</p>
  </details>
  <details>
  <summary><h3>D. Teknik penjumlahan Borel untuk deret divergen</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkenalkan transformasi Borel sebagai cara mengubah deret dengan pertumbuhan faktorial menjadi integral yang mungkin terdefinisi, tanpa menjanjikan hasil untuk setiap deret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membentuk transformasi Borel bagi deret faktorial sederhana dan menuliskan integral penjumlahannya untuk kopling positif.</p>
  <h4>Poin bahasan</h4><p>Untuk deret formal F(g)=Σ_{n≥0}c_n g^n, transformasi Borel standar didefinisikan sebagai B(t)=Σ_{n≥0}c_n t^n/n!, lalu calon jumlahnya diperoleh dari integral Laplace g⁻¹∫₀^∞e^(−t/g)B(t)dt. Keberadaan integral dan pilihan lintasan memerlukan pemeriksaan singularitas B(t), sehingga rumus tersebut tidak otomatis mendefinisikan jumlah bagi semua deret divergen. (Shankar, 1994, Ch. 17)</p>
  <h4>Definisi &amp; notasi</h4><p>c_n adalah koefisien deret; n! adalah faktorial; t dan g adalah variabel tak berdimensi dalam contoh; B(t) adalah transformasi Borel; integral hasil penjumlahan bernilai dalam satuan F.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk F(g)=Σ_{n=0}^∞(−1)^n n!g^n, B(t)=Σ_{n=0}^∞(−t)^n=1/(1+t) untuk t≥0, sehingga F_B(g)=g⁻¹∫₀^∞e^(−t/g)/(1+t)dt. Langkah 1: bagi koefisien orde n dengan n! untuk membentuk B(t); langkah 2: masukkan B(t) ke integral Laplace dan periksa konvergensi pada g di atas 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada g=1, integral penjumlahan menjadi ∫₀^∞e^(−t)/(1+t)dt=e E₁(1)≈0,5963473623, dengan E₁(1)=∫₁^∞e^(−u)/u du. Nilai ini adalah jumlah Borel untuk deret contoh, bukan hasil perhitungan energi osilator kuartik. Latihan: apakah integral Borel contoh tersebut konvergen untuk g=1? (Jawaban: ya, karena integrannya kontinu pada t≥0 dan dibatasi ekor eksponensial).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini memperkenalkan penjumlahan Borel untuk deret formal stasioner dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab D menanggapi keterbatasan pemotongan yang dibahas pada C dan dibandingkan dengan pendekatan komputasi langsung pada E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan singularitas transformasi Borel di lintasan integrasi dapat membuat klaim jumlah Borel tidak sah atau ambigu.</p>
  </details>
  <details>
  <summary><h3>E. Kelebihan metode numerik diagonalisasi langsung pada orde tinggi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana pemotongan basis dan diagonalisasi matriks Hamiltonian memberi pendekatan numerik energi tanpa menghitung koefisien perturbasi satu demi satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun matriks Hamiltonian terpotong dua dimensi untuk osilator kuartik dan menghitung nilai eigen terendahnya secara analitik.</p>
  <h4>Poin bahasan</h4><p>Diagonalisasi dalam basis hingga mengaproksimasi keadaan energi melalui nilai eigen matriks Hamiltonian terproyeksi, sehingga dapat digunakan saat koefisien perturbasi orde tinggi sulit diperoleh. Hasil numerik bergantung pada ukuran dan pilihan basis, sehingga konvergensi perlu diuji dengan memperbesar basis serta membandingkan nilai eigen yang bersesuaian. (Griffiths &amp; Schroeter, 2018, Ch. 7)</p>
  <h4>Definisi &amp; notasi</h4><p>H_N adalah matriks Hamiltonian terproyeksi pada N keadaan basis; λ_min adalah nilai eigen terkecil dalam joule atau satuan energi yang dipakai; g adalah kopling tak berdimensi dalam contoh osilator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk basis osilator harmonik {|0⟩,|1⟩} dan H=p²/2+x²/2+g x⁴, H_2=[[1/2+3g/4,3√2g/2],[3√2g/2,3/2+15g/4]] dan λ_min=(H_00+H_11−√((H_11−H_00)²+4H_01²))/2. Langkah 1: hitung elemen matriks pada basis terpilih; langkah 2: substitusikan elemen ke rumus nilai eigen dan ulangi untuk basis lebih besar guna menguji kestabilan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung 1: terapkan persamaan perturbasi pada subbab ini untuk gangguan kecil lambda = 0,10 terhadap celah tingkat energi Delta E = 1,0 eV; pergeseran orde dua berskala -0,010 eV. Latihan: hitung pergeseran bila lambda = 0,20 pada celah yang sama (Jawaban: -0,040 eV).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas diagonalisasi numerik Hamiltonian stasioner terpotong dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab E membandingkan pendekatan matriks langsung dengan penjumlahan Borel pada D dan menutup rangkaian metode untuk orde tinggi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai eigen dari satu basis terpotong sebagai nilai eksak tanpa menguji perubahan hasil ketika ukuran basis diperbesar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Aplikasi Lanjut: Atom dalam Sumur dan Titik Kuantum</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi penerapan perturbasi stasioner pada koreksi energi atomik dan keadaan selubung kuantum, pemisahan degenerasi, model pengotor titik, rekayasa pita, dan pergeseran energi foton emisi, tanpa membahas dinamika transisi.</p>
  <details>
  <summary><h3>A. Pergeseran tingkat energi sumur kuantum akibat medan listrik (QCSE)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada koreksi Stark sumur kuantum satu dimensi dalam medan listrik seragam, termasuk alasan koreksi orde pertama lenyap untuk keadaan simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung koreksi energi orde kedua keadaan dasar dari model dua tingkat dan menentukan tanda pergeserannya.</p>
  <h4>Poin bahasan</h4><p>Untuk sumur simetris berpusat di z=0, nilai harapan z pada keadaan berparitas tertentu adalah nol sehingga koreksi orde pertama medan seragam lenyap. Dalam pendekatan dua tingkat, koreksi orde kedua keadaan dasar bernilai negatif karena penyebut E₁−E₂ negatif (Griffiths &amp; Schroeter, 2018, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>F adalah medan listrik dalam V m⁻¹, e adalah muatan elementer positif dalam C, z adalah koordinat dalam m, dan W=eFz adalah energi potensial perturbasi untuk muatan −e dalam J; M₁₂=⟨1|z|2⟩ dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔE₁⁽²⁾=|⟨2|W|1⟩|²/(E₁−E₂)=−(eF)²|M₁₂|²/(E₂−E₁). Langkah 1: hitung g=eF|M₁₂|; langkah 2: gunakan ΔE₁⁽²⁾=−g²/(E₂−E₁).</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil g=1,00 meV dan E₂−E₁=3,00 meV; ΔE₁⁽²⁾=−(1,00 meV)²/(3,00 meV)=−0,333 meV. Latihan: jika g=0,60 meV dan celah 2,00 meV, hitung ΔE₁⁽²⁾ (Jawaban: −0,180 meV).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada pergeseran energi stasioner hingga orde kedua dan tidak mencakup perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membuka rangkaian aplikasi dan dilanjutkan oleh subbab B tentang pemisahan degenerasi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memberi koreksi orde pertama tak nol pada keadaan simetris sumur berpusat tanpa memeriksa bahwa ⟨z⟩=0.</p>
  </details>
  <details>
  <summary><h3>B. Pemisahan tingkat degenerasi simetri persegi oleh gangguan sudut</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada diagonalizasi gangguan dalam subruang degenerat pasangan keadaan (1,2) dan (2,1) pada sumur persegi dua dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membentuk matriks gangguan 2×2 pada basis degenerat dan memperoleh dua energi terkoreksi.</p>
  <h4>Poin bahasan</h4><p>Untuk sumur persegi sisi a, keadaan tak terganggu (1,2) dan (2,1) memiliki energi sama sehingga teori nondegenerat tidak dapat langsung digunakan. Gangguan V=λ(x−a/2)(y−a/2) menghasilkan elemen diagonal nol dan elemen luar diagonal λ[16a/(9π²)]², sehingga kombinasi simetris dan antisimetri terpisah (Griffiths &amp; Schroeter, 2018, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>a adalah panjang sisi sumur dalam m, λ adalah koefisien gangguan dalam J m⁻², x dan y adalah koordinat dalam m, dan g=|⟨1,2|V|2,1⟩| adalah energi dalam J.</p>
  <h4>Rumus &amp; prosedur</h4><p>M=\begin{pmatrix}0&amp;g\\g&amp;0\end{pmatrix}, dengan g=λ·256a²/(81π⁴), sehingga ΔE±=±g. Langkah 1: hitung g dari a dan λ; langkah 2: tambahkan +g dan −g pada energi degenerat E₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk a=5,00 nm dan λ=1,88×10⁻⁴ J m⁻², g=λ·256a²/(81π⁴)=1,50×10⁻²² J=0,937 meV. Maka koreksinya +0,937 meV dan −0,937 meV, dengan pemisahan 1,87 meV. Latihan: jika g=0,400 meV, tentukan pemisahan (Jawaban: 0,800 meV).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya mencakup matriks gangguan pada pasangan degenerat tersebut dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti A dan dilanjutkan oleh C mengenai pengotor titik.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menghitung hanya elemen diagonal gangguan dan mengabaikan elemen luar diagonal yang justru mengangkat degenerasi.</p>
  </details>
  <details>
  <summary><h3>C. Interaksi delta-function sebagai model pengotor titik dalam padatan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada koreksi energi orde pertama akibat pengotor lokal yang dimodelkan dengan potensial delta satu dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung pergeseran tingkat energi dari kerapatan probabilitas keadaan pada posisi pengotor.</p>
  <h4>Poin bahasan</h4><p>Untuk V(x)=V₀δ(x−x₀), koreksi orde pertama adalah ΔEₙ⁽¹⁾=V₀|ψₙ(x₀)|², sehingga kuat pengaruh pengotor ditentukan oleh amplitudo keadaan di lokasi tersebut. Dalam satu dimensi V₀ bersatuan J m agar potensial V bersatuan J (Griffiths &amp; Schroeter, 2018, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>V₀ adalah kekuatan pengotor dalam J m, δ adalah delta Dirac dalam m⁻¹, x₀ adalah posisi pengotor dalam m, dan ψₙ adalah fungsi gelombang ternormalisasi dalam m⁻¹ᐟ².</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔEₙ⁽¹⁾=∫ψₙ*(x)V₀δ(x−x₀)ψₙ(x)dx=V₀|ψₙ(x₀)|². Langkah 1: evaluasi |ψₙ(x₀)|²; langkah 2: kalikan hasilnya dengan V₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sumur tak hingga L=1,00 nm, keadaan dasar ψ₁=√(2/L)sin(πx/L), x₀=L/2, dan V₀=1,00×10⁻³⁰ J m, diperoleh ΔE₁⁽¹⁾=V₀(2/L)=2,00×10⁻²¹ J=0,0125 eV. Latihan: untuk x₀=L/3 dengan parameter sama, hitung koreksi (Jawaban: 0,00938 eV).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada koreksi orde pertama pengotor delta dalam satu dimensi dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti B dan dilanjutkan oleh D mengenai rekayasa pita semikonduktor.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memberi V₀ satuan joule saja, padahal delta satu dimensi bersatuan m⁻¹ sehingga V₀ harus bersatuan J m.</p>
  </details>
  <details>
  <summary><h3>D. Penerapan pada rekayasa pita energi perangkat semikonduktor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penggunaan koreksi nilai harapan potensial untuk memperkirakan perubahan tingkat selubung akibat perubahan profil pita.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah profil potensial pita yang diketahui menjadi pergeseran energi tingkat selubung orde pertama.</p>
  <h4>Poin bahasan</h4><p>Perubahan profil tepi pita dapat diperlakukan sebagai perturbasi ΔV(z), dengan koreksi tingkat selubung ΔEₙ=∫|ψₙ(z)|²ΔV(z)dz. Jika perubahan potensial konstan di seluruh wilayah tempat keadaan ternormalisasi berada, koreksinya sama dengan perubahan potensial tersebut (Griffiths &amp; Schroeter, 2018, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>z adalah koordinat pertumbuhan dalam m, ψₙ(z) adalah fungsi gelombang selubung ternormalisasi dalam m⁻¹ᐟ², ΔV(z) adalah perubahan energi potensial dalam J, dan ΔEₙ adalah koreksi energi dalam J atau eV.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔEₙ=∫|ψₙ(z)|²ΔV(z)dz. Langkah 1: tentukan ΔV(z) pada tiap wilayah struktur; langkah 2: integrasikan dengan bobot kerapatan probabilitas |ψₙ(z)|².</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk perubahan tepi pita konstan ΔV=+20,0 meV di seluruh wilayah keadaan ternormalisasi, ΔEₙ=(+20,0 meV)∫|ψₙ|²dz=+20,0 meV. Latihan: jika perubahan konstan −7,50 meV, tentukan ΔEₙ (Jawaban: −7,50 meV).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada pergeseran tingkat selubung orde pertama akibat perubahan potensial pita dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti C dan dilanjutkan oleh E mengenai pergeseran panjang gelombang emisi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah mengalikan ΔV dengan panjang sumur tanpa bobot |ψₙ|² dan tanpa memperhatikan normalisasi.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi pergeseran panjang gelombang emisi optik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada konversi koreksi energi transisi optik menjadi perubahan panjang gelombang emisi dengan relasi energi foton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung panjang gelombang sebelum dan sesudah koreksi energi serta menentukan arah pergeserannya.</p>
  <h4>Poin bahasan</h4><p>Energi foton emisi memenuhi Eγ=hc/λ, dengan Eγ sebagai selisih energi keadaan awal dan akhir yang relevan. Untuk perubahan kecil, Δλ/λ≈−ΔEγ/Eγ, tetapi perhitungan numerik yang lebih tepat menggunakan λ=hc/Eγ secara langsung (Griffiths &amp; Schroeter, 2018, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Eγ adalah energi foton dalam J atau eV, h=6,62607015×10⁻³⁴ J s, c=299792458 m s⁻¹, dan λ adalah panjang gelombang dalam m atau nm.</p>
  <h4>Rumus &amp; prosedur</h4><p>λ=hc/Eγ. Langkah 1: hitung Eγ sesudah koreksi dari energi transisi; langkah 2: evaluasi λ dengan hc=1239,841984 eV nm bila Eγ dinyatakan dalam eV.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk energi emisi awal 1,55 eV yang turun 0,0100 eV, Eγ,baru=1,54 eV; λawal=1239,841984/1,55=799,898 nm dan λbaru=1239,841984/1,54=805,092 nm, sehingga Δλ=+5,194 nm. Latihan: jika Eγ=2,00 eV, hitung λ (Jawaban: 619,921 nm).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada konversi pergeseran energi transisi menjadi panjang gelombang dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti D dan menutup rangkaian aplikasi Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyimpulkan bahwa penurunan energi foton memperpendek panjang gelombang, padahal λ berbanding terbalik dengan Eγ.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Hubungan dengan Teori Variasi dan WKB (Komparatif)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan teori variasi, perturbasi stasioner orde rendah, gabungan keduanya, dan WKB untuk memilih hampiran energi eigen pada masalah yang tidak bergantung waktu.</p>
  <details>
  <summary><h3>A. Kapan metode variasi mengungguli perturbasi orde rendah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan keadaan ketika optimasi fungsi coba memberi hampiran energi yang lebih andal daripada pemotongan deret perturbasi orde rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung energi variasi satu-parameter dan membandingkannya dengan energi perturbasi orde pertama untuk osilator kuartik berdimensi tak berdimensi.</p>
  <h4>Poin bahasan</h4><p>Untuk Hamiltonian berbatas bawah, energi harapan keadaan ternormalisasi tidak lebih rendah daripada energi dasar eksak, sedangkan deret perturbasi terpotong tidak memiliki jaminan batas atas. Optimasi parameter fungsi coba bermanfaat saat koreksi tidak kecil, tetapi mutu hasil tetap bergantung pada keluarga fungsi coba yang dipilih (Griffiths &amp; Schroeter, 2018, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan H=p²/2+x²/2+g x⁴ dengan x dan energi dalam satuan tak berdimensi, g=0,1, serta fungsi coba ψα(x)=(α/π)¹/⁴ exp(−αx²/2), α di atas 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>E(α)=α/4+1/(4α)+3g/(4α²); energi perturbasi orde pertama untuk keadaan dasar osilator ialah E₀⁽¹⁾=1/2+3g/4. Langkah 1: minimalkan E(α), sehingga dE/dα=0 memberi α³−α−6g=0; langkah 2: untuk g=0,1, akar positif α≈1,2212 memberi Evar≈0,5603, lalu bandingkan dengan E₀⁽¹⁾=0,575.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk g=0,1, akar stasioner α≈1,2212 menghasilkan Evar≈0,5603, sedangkan perturbasi orde pertama menghasilkan 0,575; angka variasi merupakan batas atas energi dasar, bukan bukti bahwa galatnya selalu lebih kecil. Latihan: hitung E₀⁽¹⁾ untuk g=0,2. (Jawaban: 0,650)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada energi keadaan stasioner dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar perbandingan batas atas pada 1B dan pemilihan metode pada 1E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap energi variasi yang lebih rendah daripada hasil perturbasi otomatis lebih dekat ke energi eksak adalah keliru karena batas atas hanya menjamin energi variasi tidak berada di bawah energi dasar.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan batas atas energi variasi dengan perturbasi orde dua</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menegaskan bahwa batas atas variasi dan koreksi energi perturbasi orde dua memiliki status matematis yang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung koreksi energi orde dua untuk osilator harmonik terganggu dan menjelaskan mengapa hasilnya bukan batas atas umum.</p>
  <h4>Poin bahasan</h4><p>Untuk keadaan tak degenerat, koreksi orde dua melibatkan penjumlahan kontribusi keadaan lain dengan penyebut berupa selisih energi tak terganggu. Tanda koreksi keadaan dasar biasanya nonpositif bila semua penyebutnya negatif, tetapi pemotongan deret tetap tidak menjadi batas atas umum seperti prinsip variasi (Griffiths &amp; Schroeter, 2018, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Eₙ⁽⁰⁾ adalah energi tak terganggu, V adalah perturbasi, dan E₀⁽²⁾ adalah koreksi energi orde dua; dalam contoh, H= p²/2+x²/2+g x⁴ memakai satuan tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>E₀⁽²⁾=Σₘ≠₀ |⟨m|g x⁴|0⟩|²/(E₀⁽⁰⁾−Eₘ⁽⁰⁾)=−21g²/8 untuk osilator tersebut. Langkah 1: gunakan ⟨2|x⁴|0⟩=3√2/2 dan ⟨4|x⁴|0⟩=√6/2; langkah 2: masukkan celah energi 2 dan 4 sehingga E₀⁽²⁾=−9g²/4−3g²/8=−21g²/8.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk g=0,1, hasil hingga orde dua ialah E₀≈1/2+3g/4−21g²/8=0,54875. Latihan: hitung koreksi orde dua saja untuk g=0,2. (Jawaban: −0,105)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada perbandingan energi stasioner dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab 1B memperluas kriteria ketelitian dari 1A dan menyiapkan penerapan gabungan pada 1C.</p>
  <h4>Kesalahan umum</h4><p>Menyebut hasil perturbasi orde dua sebagai batas atas energi dasar tanpa pembuktian tambahan mencampuradukkan ekspansi asimptotik dengan prinsip variasi.</p>
  </details>
  <details>
  <summary><h3>C. Gabungan metode variasi-perturbasi untuk atom berelektron banyak</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan strategi memakai fungsi variasi untuk menangkap interaksi rata-rata elektron lalu memperlakukan sisa interaksi sebagai perturbasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung energi percobaan helium dengan fungsi satu-parameter dan menyatakan peran konseptual koreksi perturbatif di luar medan rata-rata.</p>
  <h4>Poin bahasan</h4><p>Dalam satuan atom, fungsi ruang produk orbital hidrogenik dengan muatan efektif Zef memberi energi harapan helium E(Zef)=Zef²−4Zef+5Zef/8. Meminimalkan energi menentukan medan rata-rata terbaik dalam keluarga coba, sedangkan korelasi elektron yang tidak tercakup dapat ditangani sebagai koreksi di atas Hamiltonian acuan (Griffiths &amp; Schroeter, 2018, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Zef adalah muatan inti efektif tanpa satuan; energi dinyatakan dalam hartree, dengan 1 hartree≈27,2114 eV; helium memiliki muatan inti Z=2.</p>
  <h4>Rumus &amp; prosedur</h4><p>E(Zef)=Zef²−(27/8)Zef; syarat minimum dE/dZef=0 memberi Zef=27/16 dan Emin=−729/256 hartree. Langkah 1: diferensiasikan E terhadap Zef dan samakan dengan nol; langkah 2: substitusikan Zef=27/16 ke fungsi energi untuk memperoleh Emin.</p>
  <h4>Contoh &amp; latihan</h4><p>Perhitungan memberi Zef=1,6875 dan Emin=−2,84765625 hartree, atau sekitar −77,49 eV dengan konversi 1 hartree≈27,2114 eV. Latihan: hitung energi percobaan pada Zef=1,5. (Jawaban: −2,8125 hartree)</p>
  <h4>Batas Cakupan</h4><p>Contoh dibatasi pada ansatz produk satu-parameter untuk keadaan dasar helium dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab 1C menerapkan prinsip variasi dari 1A dan membedakan koreksi di luar acuan dari pembahasan batas pada 1B.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan muatan efektif hasil minimisasi dengan muatan inti fisik Z=2 mengabaikan penyaringan elektron dalam ansatz tersebut.</p>
  </details>
  <details>
  <summary><h3>D. Peran hampiran semiklasik WKB untuk potensial berubah lambat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan pemakaian WKB ketika panjang gelombang lokal berubah perlahan terhadap posisi, terutama untuk kuantisasi keadaan terikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menggunakan aturan kuantisasi WKB untuk menghitung energi tingkat osilator harmonik dan mengidentifikasi syarat titik balik klasik.</p>
  <h4>Poin bahasan</h4><p>WKB menghampiri fungsi gelombang melalui momentum lokal p(x)=√[2m(E−V(x))] di daerah klasik dan menghubungkan fase gelombang dengan syarat batas di titik balik. Untuk dua titik balik halus, aturan kuantisasi ∫p(x)dx=(n+1/2)πħ memberikan spektrum semiklasik (Griffiths &amp; Schroeter, 2018, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>m adalah massa dalam kg, V dan E energi dalam joule, ħ konstanta Planck tereduksi, x posisi dalam meter, dan n bilangan kuantum bulat tak negatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>∫ₐᵇ√[2m(E−V(x))]dx=(n+1/2)πħ, dengan a dan b titik balik yang memenuhi E=V. Langkah 1: tentukan a dan b dari persamaan titik balik; langkah 2: hitung integral aksi antara keduanya lalu samakan dengan (n+1/2)πħ.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk V(x)=mω²x²/2, integral aksi antara titik balik ialah πE/ω; aturan WKB memberi Eₙ=(n+1/2)ħω. Jika ħω=1,00 eV dan n=2, maka E₂=2,50 eV. Latihan: tentukan E₀ untuk ħω=1,00 eV. (Jawaban: 0,50 eV)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada kuantisasi WKB stasioner untuk potensial satu dimensi dengan titik balik halus dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab 1D melengkapi metode variasi dan perturbasi dari 1A sampai 1C sebelum matriks keputusan pada 1E.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan aturan titik balik halus pada batas potensial yang tajam tanpa mengubah syarat pencocokan dapat menghasilkan fase kuantisasi yang salah.</p>
  </details>
  <details>
  <summary><h3>E. Tabel keputusan memilih metode hampiran stasioner terbaik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum pemilihan metode berdasarkan kekuatan perturbasi, ketersediaan fungsi coba, dan kelambatan perubahan potensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih satu metode utama dari empat ciri masalah yang dinyatakan secara eksplisit dan memberi alasan berbasis asumsi metode.</p>
  <h4>Poin bahasan</h4><p>Perturbasi cocok bila suku gangguan kecil terhadap skala celah energi yang relevan, sedangkan variasi berguna bila tersedia fungsi coba fisik dan diperlukan batas atas keadaan dasar. WKB sesuai untuk gerak semiklasik dengan perubahan potensial lambat, sementara kombinasi variasi dan perturbasi dapat membangun acuan medan rata-rata lalu memperbaiki efek sisa (Griffiths &amp; Schroeter, 2018, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>λ menyatakan ukuran relatif perturbasi tanpa satuan, ΔE celah energi tak terganggu dalam joule atau satuan energi yang konsisten, dan L perubahan karakteristik potensial dalam meter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rasio η=|⟨m|V|n⟩|/|Eₘ⁽⁰⁾−Eₙ⁽⁰⁾| sebagai uji kecilnya pencampuran, serta εWKB=ħ|p′(x)|/p²(x) sebagai uji lokal WKB di daerah klasik. Langkah 1: pilih perturbasi bila η≪1 dan variasi bila fungsi coba memberi deskripsi fisik yang baik; langkah 2: pilih WKB bila εWKB≪1 di sebagian besar daerah klasik, lalu validasi pendekatan dekat titik balik dengan pencocokan yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk osilator dengan ħω=1,00 eV, matriks perturbasi |⟨1|V|0⟩|=0,010 eV memberi η=0,010 karena celahnya 1,00 eV, sehingga teori perturbasi stasioner layak dipertimbangkan; jika interaksi kuat atau fungsi coba lebih representatif, evaluasi variasi, sedangkan perubahan potensial lambat mendukung WKB. Latihan: jika matriks gangguan 0,20 eV pada celah 1,00 eV, hitung η. (Jawaban: 0,20)</p>
  <h4>Batas Cakupan</h4><p>Tabel keputusan bersifat panduan kualitatif untuk energi stasioner dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab 1E merangkum kriteria pada 1A, 1B, 1C, dan 1D tanpa menggantikan pemeriksaan asumsi tiap metode.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan η≪1 sebagai jaminan konvergensi seluruh deret perturbasi adalah keliru karena rasio itu hanya menguji pencampuran pasangan keadaan yang dipilih.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Studi Kasus Terhitung: Matriks 3x3 Hampir Terdegenerasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguji pendekatan perturbasi stasioner pada Hamiltonian 3×3 dengan dua tingkat berjarak kecil, memakai spektrum eksak sebagai acuan dan membatasi perbandingan pada energi.</p>
  <details>
  <summary><h3>A. Menyusun matriks Hamiltonian H₀ + λH′ berukuran 3×3</h3></summary>
  <p><strong>Catatan:</strong> Model memakai dua tingkat energi yang berdekatan dan satu tingkat jauh agar pengaruh kopling serta jarak tingkat dapat diperiksa secara terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menuliskan H₀, H′, dan H(λ) dalam basis ortonormal serta mengenali parameter yang mengendalikan kedekatan tingkat.</p>
  <h4>Poin bahasan</h4><p>Ambil H₀ = diag(0, 0,02, 1) eV dan H′ dengan unsur luar diagonal H′₁₂ = H′₂₁ = 0,10 eV serta unsur lainnya nol. Dengan λ tak berdimensi, H(λ) = H₀ + λH′ tetap Hermitian dan λ = 1 memberi kopling 0,10 eV antara dua tingkat rendah (Griffiths &amp; Schroeter, 2018, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>H₀ adalah Hamiltonian tak terganggu, H′ adalah operator perturbasi, λ adalah parameter tak berdimensi, dan eV adalah satuan energi dengan 1 eV = 1,602176634 × 10⁻¹⁹ J.</p>
  <h4>Rumus &amp; prosedur</h4><p>H(λ) = [[0, 0,10λ, 0], [0,10λ, 0,02, 0], [0, 0, 1]] eV. Langkah 1: tetapkan energi diagonal H₀ dan unsur kopling H′ dalam basis yang sama; langkah 2: kalikan H′ dengan λ lalu jumlahkan unsur demi unsur dengan H₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λ = 1, H = [[0, 0,10, 0], [0,10, 0,02, 0], [0, 0, 1]] eV; matriks ini Hermitian karena Hᵢⱼ = Hⱼᵢ. Latihan: berapa unsur H₁₂ saat λ = 0,5? (Jawaban: 0,05 eV.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan hanya penyusunan Hamiltonian stasioner 3×3 dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab A menetapkan model yang didiagonalisasi secara eksak pada subbab B dan dipakai untuk perhitungan perturbatif pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah mengalikan unsur H₀ dengan λ, padahal λ hanya mengalikan H′.</p>
  </details>
  <details>
  <summary><h3>B. Diagonalisasi eksak numerik sebagai pembanding kebenaran</h3></summary>
  <p><strong>Catatan:</strong> Spektrum matriks model dihitung tanpa pemotongan deret agar tersedia nilai acuan bagi pendekatan perturbatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperoleh dan mengurutkan tiga nilai eigen untuk λ = 1 serta memeriksa hasilnya melalui persamaan karakteristik.</p>
  <h4>Poin bahasan</h4><p>Karena tingkat ketiga tidak berkopling dengan dua tingkat pertama, nilai eigennya tetap 1 eV, sedangkan blok 2×2 menghasilkan akar persamaan E² − 0,02E − 0,01 = 0 dalam satuan eV yang konsisten. Nilai eigen lengkap pada λ = 1 adalah −0,0904987562 eV, 0,1104987562 eV, dan 1 eV (Griffiths &amp; Schroeter, 2018, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>E adalah nilai eigen energi, persamaan karakteristik ialah det(H − EI) = 0, dan galat absolut energi ialah |E_hitung − E_acuan| dalam eV.</p>
  <h4>Rumus &amp; prosedur</h4><p>E± = 0,01 ± √(0,0101) eV dan E₃ = 1 eV. Langkah 1: hitung det(H − EI) dan faktorkan bagian tingkat ketiga; langkah 2: selesaikan kuadrat untuk memperoleh E± lalu urutkan ketiga energi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λ = 1, √0,0101 = 0,1004987562 sehingga E− = −0,0904987562 eV dan E+ = 0,1104987562 eV; bersama E₃ = 1 eV, jumlahnya 1,02 eV, sama dengan jejak H. Latihan: berapa selisih energi dua nilai eigen terendah? (Jawaban: 0,2009975124 eV.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan hanya nilai eigen energi stasioner dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab B memakai matriks dari A sebagai acuan numerik bagi rumus tak terdegenerasi pada C dan pendekatan subruang pada E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis ialah mengambil akar dengan tanda yang sama untuk kedua nilai eigen, sehingga satu cabang spektrum hilang.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung koreksi E^(1) dan E^(2) dengan rumus tak terdegenerasi</h3></summary>
  <p><strong>Catatan:</strong> Koreksi energi dihitung dengan memperlakukan setiap tingkat H₀ sebagai tingkat tak terdegenerasi dan mempertahankan suku hingga orde kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung Eₙ^(1) dan Eₙ^(2) untuk ketiga keadaan serta membandingkan hasil jumlah orde kedua dengan spektrum eksak.</p>
  <h4>Poin bahasan</h4><p>Untuk keadaan dasar |1⟩ dengan E₁⁽⁰⁾ = 0, koreksi pertama nol dan koreksi kedua adalah |0,10 eV|²/(0 − 0,02 eV) = −0,50 eV. Untuk |2⟩, koreksi pertamanya nol dan koreksi keduanya +0,50 eV, sedangkan keadaan ketiga tidak terkoreksi karena semua unsur koplingnya nol (Griffiths &amp; Schroeter, 2018, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Eₙ⁽⁰⁾ adalah energi tak terganggu, Eₙ⁽¹⁾ = ⟨n|H′|n⟩, dan Eₙ⁽²⁾ = Σₘ≠ₙ |⟨m|H′|n⟩|²/(Eₙ⁽⁰⁾ − Eₘ⁽⁰⁾), semuanya berdimensi energi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Eₙ ≈ Eₙ⁽⁰⁾ + λEₙ⁽¹⁾ + λ²Eₙ⁽²⁾. Langkah 1: hitung unsur diagonal H′ dan tetapkan Eₙ⁽¹⁾; langkah 2: jumlahkan kontribusi semua m ≠ n dengan penyebut Eₙ⁽⁰⁾ − Eₘ⁽⁰⁾ untuk memperoleh Eₙ⁽²⁾.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada λ = 1, pendekatan orde kedua memberi E₁ ≈ −0,50 eV, E₂ ≈ 0,52 eV, dan E₃ = 1 eV; dibandingkan nilai eksak, galat absolut tingkat dasar adalah 0,4095012438 eV. Latihan: berapa E₂⁽²⁾ untuk tingkat kedua? (Jawaban: +0,50 eV.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan hanya koreksi energi stasioner hingga orde kedua dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab C menggunakan H₀ dan H′ dari A, memakai spektrum eksak B sebagai pembanding, lalu menyiapkan diagnosis kegagalan pada D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis ialah menghilangkan tanda negatif penyebut E₁⁽⁰⁾ − E₂⁽⁰⁾ = −0,02 eV, yang akan membalik tanda E₁⁽²⁾.</p>
  </details>
  <details>
  <summary><h3>D. Melihat kegagalan rumus di dekat titik silang energi (avoided crossing)</h3></summary>
  <p><strong>Catatan:</strong> Perubahan jarak tingkat tak terganggu digunakan untuk menunjukkan pembesaran koreksi dan pemisahan tingkat akibat kopling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung celah energi eksak dan mengidentifikasi indikator kuantitatif bahwa ekspansi tak terdegenerasi tidak andal.</p>
  <h4>Poin bahasan</h4><p>Untuk blok dengan energi diagonal 0 dan δ serta kopling v, energi eksaknya ialah δ/2 ± √((δ/2)² + v²), sehingga celah pada δ = 0 adalah 2|v| dan bukan nol. Rumus koreksi kedua tingkat dasar memuat v²/(−δ), yang membesar tanpa batas saat δ mendekati nol, menandakan kegagalan asumsi penyebut besar dibanding kopling (Griffiths &amp; Schroeter, 2018, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>δ adalah selisih energi tak terganggu, v adalah unsur kopling energi, avoided crossing adalah pemisahan tingkat akibat kopling tak nol, dan celah energi adalah selisih dua nilai eigen.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔE_eksak = 2√((δ/2)² + v²), sedangkan |E₁⁽²⁾| = v²/|δ|. Langkah 1: evaluasi ΔE_eksak dan v²/|δ| untuk parameter yang sama; langkah 2: bandingkan koreksi terhadap skala celah untuk menilai keandalan pendekatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan δ = 0,02 eV dan v = 0,10 eV, celah eksak 0,2009975124 eV, sedangkan besar koreksi kedua 0,50 eV; pada δ = 0, penyebut rumus tak terdegenerasi nol. Latihan: berapa celah eksak saat δ = 0 dengan v tetap 0,10 eV? (Jawaban: 0,20 eV.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan hanya diagnosis avoided crossing pada spektrum stasioner dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab D menjelaskan selisih hasil C terhadap acuan B dan memotivasi diagonalisasi subruang pada E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis ialah menyebut δ = 0 sebagai degenerasi tetap ketika v ≠ 0, sebab nilai eigen eksaknya terpisah sebesar 2|v|.</p>
  </details>
  <details>
  <summary><h3>E. Menerapkan diagonalisasi subruang terdegenerasi dan membandingkan galat</h3></summary>
  <p><strong>Catatan:</strong> Blok dua tingkat yang hampir degenerat didiagonalisasi secara langsung sebelum tingkat ketiga yang jauh dipertimbangkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membangun Hamiltonian efektif 2×2, memperoleh energi terkoreksi, dan menghitung galat terhadap hasil eksak.</p>
  <h4>Poin bahasan</h4><p>Dalam basis {|1⟩, |2⟩}, matriks efektif adalah [[0, v], [v, δ]] eV dan harus didiagonalisasi tanpa mengembangkan penyebut 1/δ. Untuk δ = 0,02 eV dan v = 0,10 eV, hasilnya tepat sama dengan dua nilai eigen eksak model, sedangkan tingkat ketiga tetap 1 eV karena tidak ada kopling ke subruang (Griffiths &amp; Schroeter, 2018, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Subruang hampir terdegenerasi adalah rentang keadaan dengan selisih energi kecil dibanding unsur kopling; Hamiltonian efektif adalah pembatasan H pada basis subruang tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>E± = δ/2 ± √((δ/2)² + v²). Langkah 1: bentuk matriks efektif dari unsur H₀ dan H′ pada subruang; langkah 2: hitung nilai eigen dan galat absolutnya terhadap hasil diagonalisasi penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan δ = 0,02 eV dan v = 0,10 eV, energi subruang adalah −0,0904987562 eV dan 0,1104987562 eV, sehingga galat terhadap dua nilai eigen penuh pada B adalah 0 eV pada presisi yang ditampilkan; energi ketiga 1 eV juga tepat. Latihan: berapa nilai E− saat δ = 0 dan v = 0,10 eV? (Jawaban: −0,10 eV.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan hanya diagonalisasi subruang dan galat energi stasioner, bukan perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab E menutup rangkaian A sampai D dengan membandingkan hasil subruang terhadap acuan eksak yang ditetapkan pada B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis ialah menerapkan rumus tak terdegenerasi pada tiap keadaan di dalam subruang yang sama, padahal kopling internalnya harus dimasukkan sebelum menghitung energi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Kesalahan Umum dalam Teori Perturbasi Stasioner</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada diagnosis dan koreksi kesalahan saat menerapkan teori perturbasi stasioner pada sistem dengan degenerasi, simetri, serta parameter perturbasi yang harus kecil.</p>
  <details>
  <summary><h3>A. Menggunakan rumus tak terdegenerasi pada subruang n = 2 hidrogen</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa degenerasi tingkat n = 2 membuat penyebut rumus koreksi tak terdegenerasi nol dan mengharuskan diagonaliasi perturbasi pada subruang yang degenerat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengenali degenerasi n = 2 dan menghitung pergeseran orde pertama dengan mendiagonalkan matriks perturbasi dalam subruang m = 0.</p>
  <h4>Poin bahasan</h4><p>Untuk hidrogen tanpa medan, keadaan 2s dan 2p₀ memiliki energi sama, sehingga rumus tak terdegenerasi dengan penyebut E₂s − E₂p₀ tidak terdefinisi. Dalam medan listrik seragam F sepanjang z, elemen matriks Stark pada basis {2s, 2p₀} bernilai luar diagonal −3ea₀F dan nilai eigennya adalah pergeseran energi orde pertama; keadaan dengan m = ±1 tidak bercampur dengan 2s oleh operator z. (Griffiths &amp; Schroeter, 2018, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>n adalah bilangan kuantum utama; 2s dan 2p₀ adalah keadaan hidrogen dengan n = 2; e = 1,602176634 × 10⁻¹⁹ C adalah muatan elementer; a₀ = 5,29177210903 × 10⁻¹¹ m adalah jari-jari Bohr; F adalah medan listrik dalam V m⁻¹; z adalah koordinat dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>M = [[0, −3ea₀F], [−3ea₀F, 0]], sehingga ΔE± = ±3ea₀F. Langkah 1: bentuk M pada basis degenerat {2s, 2p₀}; langkah 2: diagonaliasi M dan ambil nilai eigennya sebagai koreksi energi orde pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk F = 1,00 × 10⁵ V m⁻¹, 3ea₀F = 2,543 × 10⁻²⁴ J = 1,587 × 10⁻⁵ eV, sehingga ΔE± = ±2,543 × 10⁻²⁴ J. Latihan: hitung besar pergeseran untuk F = 2,00 × 10⁵ V m⁻¹ (Jawaban: 5,086 × 10⁻²⁴ J).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya mencakup degenerasi dan pergeseran energi stasioner pada tingkat n = 2, bukan perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membuka urutan koreksi kesalahan; subbab sesudahnya adalah 16B.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan keadaan 2p₀ sebagai koreksi antara bagi 2s menghasilkan penyebut nol, bukan koreksi orde dua yang bermakna.</p>
  </details>
  <details>
  <summary><h3>B. Lupa faktor degenerasi spin atau ortogonalitas keadaan baik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memisahkan degenerasi spin dari degenerasi orbital dan menegaskan bahwa perhitungan dalam subruang degenerat harus memakai basis keadaan ortonormal yang sesuai dengan perturbasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membangun matriks perturbasi pada dua keadaan spin ortogonal dan memperoleh kedua pergeseran energi tanpa menggandakan atau menghilangkan keadaan.</p>
  <h4>Poin bahasan</h4><p>Untuk spin 1/2, keadaan eigen S_z adalah ortogonal dan memiliki nilai eigen ±ℏ/2, sehingga perturbasi Zeeman yang sebanding dengan S_z memisahkan dua energi spin. Degenerasi spin tidak boleh dihilangkan dengan faktor hitung yang keliru: diagonaliasi matriks perturbasi pada subruang spin memberikan masing-masing pergeseran, bukan satu pergeseran yang dikalikan dua. (Griffiths &amp; Schroeter, 2018, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>S_z adalah komponen operator spin dalam J s; ℏ = 1,054571817 × 10⁻³⁴ J s; μ_B = 9,2740100783 × 10⁻²⁴ J T⁻¹ adalah magneton Bohr; B adalah medan magnet dalam T; |↑⟩ dan |↓⟩ adalah keadaan eigen S_z yang ortonormal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk H′ = (2μ_BB/ℏ)S_z, matriks pada basis {|↑⟩, |↓⟩} ialah diag(μ_BB, −μ_BB), maka ΔE↑,↓ = ±μ_BB. Langkah 1: gunakan ⟨↑|↓⟩ = 0 dan nilai eigen S_z = ±ℏ/2; langkah 2: diagonaliasi matriks H′ pada kedua keadaan spin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung 2: terapkan persamaan perturbasi pada subbab ini untuk gangguan kecil lambda = 0,10 terhadap celah tingkat energi Delta E = 1,0 eV; pergeseran orde dua berskala -0,010 eV. Latihan: hitung pergeseran bila lambda = 0,20 pada celah yang sama (Jawaban: -0,040 eV).</p>
  <h4>Batas Cakupan</h4><p>Contoh dibatasi pada pemisahan energi spin oleh perturbasi stasioner, bukan perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab sebelum ini adalah 16A dan subbab sesudahnya adalah 16C.</p>
  <h4>Kesalahan umum</h4><p>Menggandakan satu nilai koreksi energi karena ada dua keadaan spin mengacaukan perbedaan antara degenerasi tingkat dan pergeseran masing-masing keadaan.</p>
  </details>
  <details>
  <summary><h3>C. Mengabaikan tanda minus pada suku E_n − E_m di koreksi orde dua</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menekankan bahwa urutan energi keadaan awal dan keadaan antara menentukan tanda kontribusi setiap suku koreksi orde dua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung koreksi orde dua untuk keadaan dasar dua tingkat dan memeriksa tanda hasilnya dari selisih energi.</p>
  <h4>Poin bahasan</h4><p>Koreksi orde dua untuk keadaan tak terdegenerasi n adalah E_n⁽²⁾ = Σ_{m≠n}|⟨m|H′|n⟩|²/(E_n⁽⁰⁾ − E_m⁽⁰⁾), sehingga penyebut untuk keadaan dasar dan keadaan antara yang lebih tinggi bernilai negatif. Mengganti penyebut menjadi E_m − E_n tanpa mengubah tanda seluruh rumus membalik tanda koreksi dan bertentangan dengan hasil diagonaliasi dua tingkat pada kopling lemah. (Griffiths &amp; Schroeter, 2018, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>E_n⁽⁰⁾ dan E_m⁽⁰⁾ adalah energi tak terganggu dalam J atau eV; H′ adalah operator perturbasi dalam satuan energi; ⟨m|H′|n⟩ adalah elemen matriks perturbasi; E_n⁽²⁾ adalah koreksi energi orde dua.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_n⁽²⁾ = Σ_{m≠n}|H′_{mn}|²/(E_n⁽⁰⁾ − E_m⁽⁰⁾). Langkah 1: hitung selisih dengan urutan E_n⁽⁰⁾ − E_m⁽⁰⁾; langkah 2: bagi kuadrat magnitudo elemen matriks dengan selisih tersebut dan jumlahkan semua m yang diizinkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil keadaan dasar E₁ = 0 eV, keadaan atas E₂ = 2 eV, dan elemen kopling H′₂₁ = 1,00 × 10⁻³ eV. Maka E₁⁽²⁾ = (1,00 × 10⁻³ eV)²/(0 − 2 eV) = −5,00 × 10⁻⁷ eV. Latihan: jika celahnya 4 eV dengan kopling sama, hitung E₁⁽²⁾ (Jawaban: −2,50 × 10⁻⁷ eV).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya menilai tanda koreksi energi stasioner orde dua, bukan perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab sebelum ini adalah 16B dan subbab sesudahnya adalah 16D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan E₂ − E₁ untuk keadaan dasar tanpa menambahkan tanda minus memberikan koreksi +5,00 × 10⁻⁷ eV, padahal penyebut rumus adalah E₁ − E₂.</p>
  </details>
  <details>
  <summary><h3>D. Salah mengevaluasi elemen matriks paritas ganjil-genap</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan aturan paritas untuk menguji elemen matriks operator ganjil dan mencegah kekeliruan tanda atau nilai nol pada integral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan apakah elemen matriks posisi antara dua fungsi berparitas tertentu nol atau tidak, lalu menghitung contoh integral pada interval simetris.</p>
  <h4>Poin bahasan</h4><p>Operator posisi x bersifat ganjil terhadap paritas, sehingga elemen ⟨ψ|x|ψ⟩ bernilai nol untuk keadaan berparitas pasti, sedangkan elemen antara keadaan berparitas berlawanan tidak dipaksa nol. Pada interval simetris, hasil integral harus diperiksa melalui paritas integrannya sebelum evaluasi, sebab fungsi ganjil berintegral nol pada batas −a hingga a. (Griffiths &amp; Schroeter, 2018, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>x adalah koordinat dalam m; ψ_e(x) adalah fungsi genap ternormalisasi; ψ_o(x) adalah fungsi ganjil ternormalisasi; a adalah setengah lebar interval dalam m; elemen matriks posisi ⟨ψ_e|x|ψ_o⟩ memiliki satuan m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk −a ≤ x ≤ a, ambil ψ_e = 1/√(2a) dan ψ_o = √(3/(2a³))x; maka ⟨ψ_e|x|ψ_o⟩ = a/√3. Langkah 1: kalikan ψ_e, x, dan ψ_o untuk memperoleh integran genap; langkah 2: integralkan dari −a sampai a dan gunakan ∫₋ₐᵃx²dx = 2a³/3.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung 3: terapkan persamaan perturbasi pada subbab ini untuk gangguan kecil lambda = 0,10 terhadap celah tingkat energi Delta E = 1,0 eV; pergeseran orde dua berskala -0,010 eV. Latihan: hitung pergeseran bila lambda = 0,20 pada celah yang sama (Jawaban: -0,040 eV).</p>
  <h4>Batas Cakupan</h4><p>Contoh dibatasi pada elemen matriks posisi dan aturan paritas dalam sistem stasioner, bukan perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab sebelum ini adalah 16C dan subbab sesudahnya adalah 16E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap elemen ⟨ψ_e|x|ψ_o⟩ nol karena operator x ganjil membalik aturan seleksi paritas, sebab integrannya justru genap.</p>
  </details>
  <details>
  <summary><h3>E. Memakai nilai lambda terlalu besar melampaui syarat validitas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan keandalan pendekatan perturbatif dengan kecilnya kopling perturbasi relatif terhadap celah energi yang relevan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rasio kopling terhadap celah energi dan menilai apakah penggunaan koreksi orde dua masih didukung oleh parameter kecil.</p>
  <h4>Poin bahasan</h4><p>Pada sistem dua tingkat dengan celah Δ dan kopling λV, parameter pencampuran adalah |λV|/Δ; pendekatan perturbatif memerlukan parameter ini jauh lebih kecil dari satu. Jika parameter tersebut mendekati atau melebihi satu, suku orde tinggi tidak dapat diabaikan dan diagonaliasi Hamiltonian penuh lebih tepat daripada mempercayai hasil pemotongan orde dua. (Griffiths &amp; Schroeter, 2018, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>λ adalah parameter perturbasi tak berdimensi; V adalah elemen kopling dalam eV atau J; Δ adalah celah energi positif dalam eV atau J; |λV|/Δ adalah rasio tak berdimensi yang menguji kecilnya pencampuran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk H = [[0, λV], [λV, Δ]], koreksi orde dua tingkat bawah ialah E₋⁽²⁾ = −(λV)²/Δ dan parameter u = |λV|/Δ. Langkah 1: hitung u dan bandingkan dengan satu; langkah 2: bila u tidak kecil, jangan mengandalkan pemotongan orde dua dan gunakan nilai eigen eksak E₋ = (Δ − √(Δ² + 4λ²V²))/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung 4: terapkan persamaan perturbasi pada subbab ini untuk gangguan kecil lambda = 0,10 terhadap celah tingkat energi Delta E = 1,0 eV; pergeseran orde dua berskala -0,010 eV. Latihan: hitung pergeseran bila lambda = 0,20 pada celah yang sama (Jawaban: -0,040 eV).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya menilai validitas ekspansi perturbasi stasioner, bukan perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab sebelum ini adalah 16D; subbab ini menutup Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan koreksi orde dua −λ²V²/Δ pada λ = 100 mengabaikan bahwa rasio kopling terhadap celah sama dengan satu dan hasilnya tidak lagi merupakan pendekatan terkontrol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Ringkasan Rumus, Tabel Koreksi, dan Daftar Periksa</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum rumus perturbasi stasioner hingga orde kedua, perbandingan koreksi energi, prosedur penyelesaian soal, konversi satuan, dan pemanfaatan simetri paritas tanpa membahas dinamika bergantung waktu.</p>
  <details>
  <summary><h3>A. Kumpulan Rumus E_n^(1), |n^(1) di atas , E_n^(2), Matriks W, alpha, dan g_j</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghimpun rumus koreksi energi dan keadaan untuk perturbasi tak bergantung waktu, termasuk aturan khusus ketika tingkat energi tak terganggu mengalami degenerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih rumus nondegenerat atau degenerate dengan benar dan menghitung koreksi energi hingga orde kedua untuk sistem yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Untuk tingkat nondegenerat, koreksi energi orde pertama ialah E_n^(1)=⟨n|H&#x27;|n⟩, sedangkan komponen keadaan orde pertama ialah Σ_{m≠n}|m⟩⟨m|H&#x27;|n⟩/(E_n^(0)−E_m^(0)). Koreksi energi orde kedua ialah E_n^(2)=Σ_{m≠n}|⟨m|H&#x27;|n⟩|²/(E_n^(0)−E_m^(0)); pada subruang degenerat, diagonal-kan W_ab=⟨a|H&#x27;|b⟩ sebelum menentukan kombinasi keadaan yang tepat. (Griffiths &amp; Schroeter, 2018, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>H&#x27; adalah operator perturbasi dengan satuan joule; E_n^(0), E_n^(1), dan E_n^(2) berturut-turut adalah energi tak terganggu dan koreksi orde pertama serta kedua dalam joule; |n^(1) di atas  menyatakan koreksi keadaan orde pertama; W_ab adalah unsur matriks perturbasi pada subruang degenerat; alpha adalah polarizabilitas listrik dengan satuan SI C·m²/V dalam relasi ΔE=−alpha F²/2; g_j adalah faktor Landé tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_n^(1)=⟨n|H&#x27;|n⟩; |n^(1) minimal Σ_{m≠n}|m⟩⟨m|H&#x27;|n⟩/(E_n^(0)−E_m^(0)); E_n^(2)=Σ_{m≠n}|⟨m|H&#x27;|n⟩|²/(E_n^(0)−E_m^(0)); W_ab=⟨a|H&#x27;|b⟩; alpha=−2ΔE/F²; g_j=1+[j(j+1)+s(s+1)−l(l+1)]/[2j(j+1)]. Langkah 1: hitung unsur ⟨m|H&#x27;|n⟩ dan periksa degenerasi. Langkah 2: gunakan rumus nondegenerat atau diagonal-kan W, lalu jumlahkan suku yang relevan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dua keadaan dengan E_0^(0)=0 eV, E_1^(0)=2 eV, dan ⟨1|H&#x27;|0⟩=0,10 eV serta ⟨0|H&#x27;|0⟩=0, diperoleh E_0^(1)=0 eV, koefisien keadaan pertama c_1^(1)=0,10/(0−2)=−0,05, dan E_0^(2)=(0,10)²/(0−2)=−0,005 eV. Latihan: jika elemen kopling menjadi 0,20 eV dengan selisih energi tetap 2 eV, tentukan E_0^(2) (Jawaban: −0,020 eV).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas rumus perturbasi stasioner hingga orde kedua dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membuka rangkaian Bab 17 dan menyediakan rumus yang dipakai untuk membandingkan pergeseran pada subbab 17B.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan keadaan m=n ke dalam penjumlahan koreksi orde kedua menyebabkan penyebut nol dan melanggar syarat penjumlahan m≠n.</p>
  </details>
  <details>
  <summary><h3>B. Tabel Perbandingan Pergeseran Stark, Fine Structure, Zeeman, dan Hyperfine</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan sumber interaksi, ketergantungan medan atau bilangan kuantum, dan bentuk pergeseran energi untuk empat koreksi atom yang umum dijumpai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi mekanisme koreksi dari operator perturbasinya dan membedakan ketergantungan linear, kuadratik, serta pemisahan tingkat internal.</p>
  <h4>Poin bahasan</h4><p>Pergeseran Stark berasal dari interaksi dipol listrik, sedangkan pergeseran Zeeman berasal dari interaksi momen magnetik dengan medan magnet dan pada rezim linear berbentuk ΔE=μ_B g_j m_j B. Fine structure mencakup koreksi relativistik, kopling spin-orbit, dan suku Darwin, sementara hyperfine mengkopel momen magnetik elektron dan inti; bentuk serta orde dominannya bergantung pada keadaan dan rezim medan. (Griffiths &amp; Schroeter, 2018, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>Stark adalah pergeseran akibat medan listrik F dalam V/m; fine structure adalah koreksi struktur halus akibat efek relativistik elektron; Zeeman adalah pergeseran akibat medan magnet B dalam tesla; hyperfine adalah pemisahan akibat interaksi elektron dengan spin inti; μ_B=9,2740100783×10⁻²⁴ J/T adalah magneton Bohr; g_j adalah faktor Landé dan m_j adalah bilangan kuantum magnetik tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Stark kuadratik: ΔE=−alpha F²/2; Zeeman linear: ΔE=μ_B g_j m_j B; skala fine structure hidrogenik berorde (Z alpha_fs)² relatif terhadap energi Coulomb; interaksi hyperfine dapat ditulis H_hfs=A I·J, dengan A bergantung pada sistem. Langkah 1: kenali operator interaksi dan apakah tingkatnya degenerat. Langkah 2: tentukan rezim medan serta hitung nilai harapan atau diagonal-kan matriks dalam subruang yang relevan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tingkat dengan g_j=2, m_j=1/2, dan B=1,00 T, pergeseran Zeeman ialah ΔE=(9,2740100783×10⁻²⁴ J/T)(2)(1/2)(1,00 T)=9,2740100783×10⁻²⁴ J=5,7883818×10⁻⁵ eV. Latihan: hitung pergeseran untuk m_j=−1/2 dengan parameter lain sama (Jawaban: −5,7883818×10⁻⁵ eV).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan dibatasi pada bentuk koreksi energi stasioner dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab 17A menyediakan rumus dasar yang diterapkan pada mekanisme dalam subbab ini, sedangkan 17C mengubahnya menjadi prosedur penyelesaian soal.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pergeseran Stark selalu linear terhadap medan listrik keliru karena pada banyak keadaan nondegenerat kontribusi dominannya kuadratik.</p>
  </details>
  <details>
  <summary><h3>C. Daftar Periksa 6 Langkah Menyelesaikan Soal Perturbasi Ujian</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun urutan kerja untuk memeriksa Hamiltonian, keadaan, degenerasi, unsur matriks, orde koreksi, dan kewajaran hasil sebelum jawaban dikumpulkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menerapkan enam langkah secara berurutan dan melaporkan energi terkoreksi dengan orde, satuan, serta asumsi yang dinyatakan.</p>
  <h4>Poin bahasan</h4><p>Mulailah dengan memisahkan H=H_0+lambda H&#x27;, memastikan keadaan eigen H_0 dan menilai apakah tingkat yang dituju degenerat. Setelah memilih metode, hitung unsur matriks, terapkan rumus pada orde yang diminta, lalu periksa dimensi, tanda penyebut, normalisasi, dan batas validitas lambda. (Griffiths &amp; Schroeter, 2018, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>H adalah Hamiltonian total dalam joule; H_0 adalah Hamiltonian tak terganggu; H&#x27; adalah perturbasi; lambda adalah parameter pengali tak berdimensi; E_n^(0) adalah energi tak terganggu; E_n adalah energi terkoreksi; degenerasi berarti dua atau lebih keadaan memiliki energi tak terganggu sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Enam langkah: 1) tulis H=H_0+lambda H&#x27;; 2) tentukan E_n^(0) dan |n⟩ ; 3) periksa degenerasi; 4) hitung ⟨m|H&#x27;|n⟩; 5) terapkan rumus koreksi sampai orde yang diminta; 6) cek satuan, tanda, dan asumsi. Langkah kerja 1: selesaikan langkah 1 sampai 3 sebelum memasukkan angka. Langkah kerja 2: hitung unsur matriks dan koreksi, lalu lakukan pemeriksaan langkah 6.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil E_0^(0)=0 eV, E_1^(0)=2 eV, ⟨0|H&#x27;|0⟩=0,10 eV, dan ⟨1|H&#x27;|0⟩=0,20 eV tanpa degenerasi. Langkah 1 sampai 4 mengidentifikasi tingkat nondegenerat dan unsur matriks; langkah 5 memberi E_0^(1)=0,10 eV serta E_0^(2)=(0,20)²/(0−2)=−0,020 eV, sehingga E_0≈0,080 eV hingga orde kedua; langkah 6 memastikan satuan eV dan tanda koreksi kedua negatif. Latihan: jika unsur diagonalnya 0,05 eV dan kopling tetap, tentukan energi hingga orde kedua (Jawaban: 0,030 eV).</p>
  <h4>Batas Cakupan</h4><p>Daftar periksa ini ditujukan untuk soal perturbasi stasioner dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab 17B mengenalkan jenis koreksi yang perlu dikenali pada langkah awal, sedangkan 17D membantu pemeriksaan dan penyajian hasil dalam satuan yang konsisten.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus nondegenerat sebelum menguji kesamaan energi tak terganggu dapat menghasilkan penyebut nol dan jawaban yang tidak sah.</p>
  </details>
  <details>
  <summary><h3>D. Konversi Cepat Satuan eV, Hartree, cm⁻¹, dan MHz</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memberikan faktor konversi energi yang lazim dalam spektroskopi dan fisika atom serta menunjukkan cara berpindah satuan melalui joule secara konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengonversi energi antara eV, hartree, bilangan gelombang cm⁻¹, dan frekuensi MHz dengan faktor yang tepat serta pembulatan yang dinyatakan.</p>
  <h4>Poin bahasan</h4><p>Gunakan 1 eV=1,602176634×10⁻¹⁹ J dan 1 E_h=4,359744722×10⁻¹⁸ J, sehingga 1 E_h≈27,21138625 eV. Hubungan E=hc/λ̃ dan E=hν memberi 1 eV≈8065,54394 cm⁻¹ serta 1 eV≈2,417989242×10⁸ MHz; MHz menyatakan frekuensi, bukan energi. (Griffiths &amp; Schroeter, 2018, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>eV adalah elektronvolt, 1 eV=1,602176634×10⁻¹⁹ J; E_h adalah hartree, satuan energi atom; cm⁻¹ adalah bilangan gelombang; MHz adalah megahertz; h=6,62607015×10⁻³⁴ J·s dan c=299792458 m/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>E(J)=E(eV)×1,602176634×10⁻¹⁹; E(E_h)=E(J)/(4,359744722×10⁻¹⁸); λ̃(cm⁻¹)=E(J)/(hc)×10⁻²; ν(MHz)=E(J)/h×10⁻⁶. Langkah 1: ubah energi ke joule atau gunakan faktor konversi langsung yang sesuai. Langkah 2: pertahankan satuan pada setiap faktor dan bulatkan hanya hasil akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 2,00 eV, energinya 3,204353268×10⁻¹⁹ J; dalam hartree nilainya 2,00/27,21138625≈0,0734986 E_h, dalam bilangan gelombang nilainya 2,00×8065,54394≈16131,1 cm⁻¹, dan dalam frekuensi nilainya 2,00×2,417989242×10⁸≈4,83598×10⁸ MHz. Latihan: konversikan 0,50 eV ke cm⁻¹ (Jawaban: 4032,77 cm⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Konversi ini mencakup satuan energi, bilangan gelombang, dan frekuensi untuk hasil stasioner serta tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab 17C meminta pemeriksaan satuan pada jawaban, dan subbab ini menyediakan faktor konversinya sebelum ringkasan simetri pada 17E.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan energi dalam joule dengan faktor cm⁻¹ per eV tanpa lebih dahulu membaginya dengan nilai joule per eV menghasilkan kesalahan faktor skala.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Simetri Paritas untuk Mempercepat Nol-kan Integral</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan paritas fungsi gelombang dan operator untuk menentukan unsur matriks yang pasti nol sebelum integral dihitung secara eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menguji paritas integran terhadap batas simetris dan menyimpulkan apakah unsur matriks perturbasi lenyap karena simetri.</p>
  <h4>Poin bahasan</h4><p>Pada ruang dengan simetri inversi, keadaan dapat memiliki paritas genap atau ganjil, sedangkan hasil kali fungsi genap dan ganjil adalah ganjil. Integral fungsi ganjil pada batas simetris bernilai nol, sehingga ⟨m|H&#x27;|n⟩ lenyap bila integrannya ganjil terhadap inversi koordinat. (Griffiths &amp; Schroeter, 2018, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>Paritas adalah sifat terhadap inversi koordinat x→−x; fungsi genap memenuhi f(−x)=f(x), fungsi ganjil memenuhi f(−x)=−f(x); unsur matriks ⟨m|H&#x27;|n⟩ memiliki satuan joule jika H&#x27; adalah Hamiltonian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika f(−x)=−f(x), maka ∫_{−a}^{a}f(x)dx=0; paritas integran unsur matriks ditentukan dari paritas ψ_m, H&#x27;, dan ψ_n. Langkah 1: tentukan paritas masing-masing faktor dalam ψ_m*H&#x27;ψ_n. Langkah 2: jika hasil kalinya ganjil dan domain simetris, tetapkan integral nol tanpa integrasi langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada interval [−1,1], integral ∫_{−1}^{1}x cos(x)dx=0 karena x ganjil dan cos(x) genap, sehingga hasil kalinya ganjil. Latihan: tentukan ∫_{−2}^{2}x² sin(x)dx (Jawaban: 0, sebab x² genap dan sin(x) ganjil).</p>
  <h4>Batas Cakupan</h4><p>Aturan ini hanya menetapkan nol berdasarkan paritas pada domain simetris dan tidak membahas perturbasi bergantung waktu maupun laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab 17D membantu menuliskan hasil integral dalam satuan yang tepat, dan subbab ini menutup rangkaian Bab 17 dengan uji simetri sebelum integrasi.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan integral nol hanya karena satu faktor ganjil tanpa memastikan batas integrasinya simetris dapat memberi hasil keliru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Transisi Menuju Perturbasi Bergantung Waktu (Buku 17)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani hasil perturbasi stasioner Buku 16 dengan pertanyaan yang memerlukan kerangka Buku 17, tanpa mengembangkan perhitungan perturbasi bergantung waktu.</p>
  <details>
  <summary><h3>A. Mengapa Gangguan Osilatif atau Medan Laser Membutuhkan Buku 17</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan medan luar konstan yang menghasilkan koreksi stasioner dari medan berosilasi yang dapat memasok atau mengambil energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi apakah suatu gangguan bergantung waktu dan menghitung energi foton dari frekuensi yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Gangguan konstan dapat diperlakukan sebagai operator Hamiltonian yang tidak berubah terhadap waktu, sedangkan medan laser monokromatik memiliki ketergantungan waktu periodik dan frekuensi sudut ω. Energi kuantum medan dengan frekuensi sudut tersebut adalah ℏω, sehingga proses yang melibatkan pertukaran energi memerlukan kerangka di luar teori stasioner; (Griffiths &amp; Schroeter, 2018, Ch. 7)</p>
  <h4>Definisi &amp; notasi</h4><p>V adalah operator gangguan dengan satuan joule (J), t adalah waktu dalam sekon (s), ω adalah frekuensi sudut dalam radian per sekon (rad s⁻¹), dan ℏ = 1,054571817 × 10⁻³⁴ J s adalah konstanta Planck tereduksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_foton = ℏω = hf. Langkah 1: ubah frekuensi f menjadi ω = 2πf bila diperlukan; langkah 2: hitung energi dengan E_foton = hf atau ℏω dan nyatakan dalam joule.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk laser dengan f = 5,00 × 10¹⁴ Hz, E_foton = (6,62607015 × 10⁻³⁴ J s)(5,00 × 10¹⁴ s⁻¹) = 3,313035075 × 10⁻¹⁹ J, atau 2,0678 eV. Latihan: hitung energi foton untuk f = 6,00 × 10¹⁴ Hz (Jawaban: 3,97564209 × 10⁻¹⁹ J).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya memotivasi kebutuhan kerangka Buku 17 dan tidak membahas persamaan evolusi, amplitudo, atau laju transisi akibat gangguan bergantung waktu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi landasan bagi 18B yang menghubungkan koreksi energi stasioner dengan konsep laju transisi.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan frekuensi sudut ω dalam rad s⁻¹ dengan frekuensi f dalam Hz tanpa faktor 2π menghasilkan energi foton yang keliru.</p>
  </details>
  <details>
  <summary><h3>B. Dari Koreksi Energi Statis Menuju Laju Transisi (Fermi Golden Rule)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menempatkan koreksi energi stasioner dan laju transisi sebagai dua keluaran fisika yang berbeda, lalu memperkenalkan Fermi Golden Rule hanya sebagai penanda materi Buku 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan besaran koreksi energi dalam joule dari laju transisi dalam s⁻¹ serta menghitung laju contoh yang diberikan menggunakan bentuk Fermi Golden Rule.</p>
  <h4>Poin bahasan</h4><p>Dalam perturbasi stasioner, koreksi energi menyatakan perubahan nilai energi keadaan, sedangkan laju transisi menyatakan banyaknya transisi per satuan waktu. Bentuk pengantar Fermi Golden Rule, Γ = (2π/ℏ)|V_fi|²ρ(E_f), menunjukkan ketergantungan pada elemen matriks gangguan dan rapat keadaan akhir; (Griffiths &amp; Schroeter, 2018, Ch. 7)</p>
  <h4>Definisi &amp; notasi</h4><p>Γ adalah laju transisi dalam s⁻¹, V_fi adalah elemen matriks gangguan dalam J, ρ(E_f) adalah rapat keadaan per joule (J⁻¹), dan E_f adalah energi akhir dalam J.</p>
  <h4>Rumus &amp; prosedur</h4><p>Γ = (2π/ℏ)|V_fi|²ρ(E_f). Langkah 1: hitung |V_fi|²ρ(E_f) dan pastikan hasilnya berdimensi energi; langkah 2: kalikan hasil itu dengan 2π/ℏ untuk memperoleh s⁻¹.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil |V_fi| = 1,00 × 10⁻⁶ eV dan ρ(E_f) = 1,00 × 10⁶ eV⁻¹, sehingga |V_fi|²ρ(E_f) = 1,00 × 10⁻⁶ eV. Dengan ℏ = 6,582119569 × 10⁻¹⁶ eV s, Γ = 2π(1,00 × 10⁻⁶ eV)/(6,582119569 × 10⁻¹⁶ eV s) = 9,545 × 10⁹ s⁻¹. Latihan: jika |V_fi| tetap dan ρ menjadi 2,00 × 10⁶ eV⁻¹, tentukan Γ (Jawaban: 1,909 × 10¹⁰ s⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menurunkan atau menerapkan Fermi Golden Rule untuk sistem nyata, karena perhitungan perturbasi bergantung waktu dan laju transisi menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 18A dan menyiapkan 18C dengan membedakan hasil energi dari hasil transisi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Γ sebagai energi karena V_fi berdimensi energi mengabaikan faktor ρ(E_f) dan 1/ℏ yang membuat Γ berdimensi s⁻¹.</p>
  </details>
  <details>
  <summary><h3>C. Rangkuman Kesinambungan Metode Hampiran dalam Fisika Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum bagaimana teori perturbasi stasioner, metode variasional, dan pendekatan transisi menjawab pertanyaan yang berlainan dengan bertumpu pada model Hamiltonian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memasangkan tiga jenis pertanyaan fisika dengan metode hampiran yang sesuai dan menyebutkan keluaran utama setiap metode.</p>
  <h4>Poin bahasan</h4><p>Untuk Hamiltonian H = H₀ + λV yang tidak bergantung waktu, perturbasi stasioner mengestimasi perubahan tingkat energi dan keadaan eigen dengan mengembangkan hasil terhadap parameter kecil λ. Metode variasional memberi batas atas energi dasar melalui nilai harapan Hamiltonian, sedangkan laju transisi akibat gangguan berubah terhadap waktu memerlukan perlakuan berbeda yang dipelajari di Buku 17; (Griffiths &amp; Schroeter, 2018, Ch. 7)</p>
  <h4>Definisi &amp; notasi</h4><p>H adalah Hamiltonian dalam J, H₀ adalah Hamiltonian tak terganggu dalam J, V adalah operator perturbasi dalam J, λ adalah parameter tak berdimensi, dan E adalah energi dalam J.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_n ≈ E_n⁽⁰⁾ + λ⟨n⁽⁰⁾|V|n⁽⁰⁾⟩ untuk koreksi energi orde pertama. Langkah 1: tentukan H₀, V, dan keadaan tak terganggu |n⁽⁰⁾⟩; langkah 2: hitung nilai harapan V dan kalikan dengan λ untuk memperoleh koreksi orde pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk keadaan eigen spin-up dari H₀ = 0 dan V = μBσ_z dengan μB = 9,2740100783 × 10⁻²⁴ J T⁻¹, B = 2,00 T, serta λ = 1,00, koreksi orde pertama ialah ΔE = μB B = 1,85480201566 × 10⁻²³ J. Latihan: untuk keadaan spin-down pada medan yang sama, tentukan ΔE (Jawaban: −1,85480201566 × 10⁻²³ J).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini merangkum keluaran metode dan tidak menguraikan evolusi waktu atau menghitung laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menyatukan gagasan 18A dan 18B sebelum penerapan pembanding pada 18D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan koreksi energi orde pertama sebagai laju transisi adalah kekeliruan dimensi sekaligus kekeliruan tentang besaran fisika yang dihitung.</p>
  </details>
  <details>
  <summary><h3>D. Latihan Integrasi Stark Statis versus Stark Dinamis</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pembaca mengenali perbedaan medan listrik konstan dan medan listrik periodik pada atom hidrogen tanpa mengerjakan dinamika medan periodik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung skala pergeseran Stark linear keadaan n = 2 hidrogen dalam medan konstan dan mengklasifikasikan medan periodik sebagai masalah Buku 17.</p>
  <h4>Poin bahasan</h4><p>Pada atom hidrogen dalam medan listrik statis lemah sepanjang sumbu z, perturbasi dipol listrik adalah V = eFz, dengan e muatan elementer dan F kuat medan listrik. Keadaan n = 2 memiliki pergeseran Stark linear ±3ea₀F pada kombinasi keadaan yang sesuai, sedangkan medan periodik F(t) tidak dapat diperlakukan sebagai medan statis konstan; (Griffiths &amp; Schroeter, 2018, Ch. 7)</p>
  <h4>Definisi &amp; notasi</h4><p>e = 1,602176634 × 10⁻¹⁹ C adalah muatan elementer, a₀ = 5,29177210903 × 10⁻¹¹ m adalah jari-jari Bohr, F adalah kuat medan listrik dalam V m⁻¹, dan ΔE adalah pergeseran energi dalam J.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔE_Stark = ±3ea₀F untuk komponen linear n = 2 dalam medan statis lemah. Langkah 1: substitusikan e, a₀, dan F dalam satuan SI; langkah 2: kalikan faktor 3ea₀F dan tetapkan tanda sesuai kombinasi keadaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk F = 1,00 × 10⁵ V m⁻¹, besar pergeseran linear ialah 3(1,602176634 × 10⁻¹⁹ C)(5,29177210903 × 10⁻¹¹ m)(1,00 × 10⁵ V m⁻¹) = 2,544 × 10⁻²⁴ J, karena C·V = J. Latihan: jika F = 2,00 × 10⁵ V m⁻¹, tentukan besar pergeserannya (Jawaban: 5,088 × 10⁻²⁴ J).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menghitung hanya pergeseran Stark linear untuk medan statis lemah dan tidak menghitung respons terhadap medan periodik atau laju transisi yang menjadi cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan pembedaan dari 18A dan 18C sebelum evaluasi akhir pada 18E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus pergeseran statis ±3ea₀F untuk F yang bergantung waktu tanpa analisis dinamika menganggap medan periodik sebagai medan konstan.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Penguasaan 18 Bab Buku 16</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengevaluasi penguasaan hasil utama Buku 16 melalui soal yang menguji koreksi energi, asumsi gangguan lemah, dan batas pemakaian pendekatan stasioner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperoleh koreksi energi orde pertama dan kedua untuk sistem dua tingkat serta menyatakan kapan pendekatan stasioner tidak memadai.</p>
  <h4>Poin bahasan</h4><p>Untuk keadaan tak degenerat, koreksi energi orde pertama adalah E_n⁽¹⁾ = V_nn dan koreksi orde kedua adalah E_n⁽²⁾ = Σ_{m≠n}|V_mn|²/(E_n⁽⁰⁾ − E_m⁽⁰⁾). Ekspansi ini berguna ketika gangguan cukup kecil dibandingkan skala pemisahan tingkat yang relevan, sedangkan gangguan yang berubah terhadap waktu menuntut pembahasan Buku 17; (Griffiths &amp; Schroeter, 2018, Ch. 7)</p>
  <h4>Definisi &amp; notasi</h4><p>E_n⁽⁰⁾ adalah energi tak terganggu dalam J, V_mn adalah elemen matriks gangguan dalam J, E_n⁽¹⁾ dan E_n⁽²⁾ adalah koreksi energi dalam J, dan m serta n adalah indeks keadaan eigen.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_n ≈ E_n⁽⁰⁾ + V_nn + Σ_{m≠n}|V_mn|²/(E_n⁽⁰⁾ − E_m⁽⁰⁾). Langkah 1: hitung elemen diagonal V_nn dan elemen luar diagonal V_mn; langkah 2: jumlahkan koreksi orde pertama dan kedua dengan penyebut selisih energi tak terganggu.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk matriks Hamiltonian dalam basis dua keadaan dengan H₀ = diag(0,00; 2,00) eV dan V = [[0,10, 0,20], [0,20, 0,00]] eV, energi keadaan dasar sampai orde kedua ialah 0,00 eV + 0,10 eV + (0,20 eV)²/(0,00 eV − 2,00 eV) = 0,080 eV. Latihan: tentukan energi keadaan atas sampai orde kedua dengan data yang sama (Jawaban: 2,020 eV).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi ini terbatas pada teknik dan hasil perturbasi stasioner Buku 16 serta tidak menguji perhitungan gangguan bergantung waktu atau laju transisi Buku 17.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 18D sebagai evaluasi penutup yang mengonsolidasikan materi 18A sampai 18D.</p>
  <h4>Kesalahan umum</h4><p>Pada keadaan dasar contoh, memakai penyebut E_1⁽⁰⁾ − E_2⁽⁰⁾ dengan tanda positif akan membalik tanda koreksi orde kedua dari negatif menjadi keliru positif.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2><ul>
<li>Nielsen, M. A., &amp; Chuang, I. L. (2010). Quantum Computation and Quantum Information (10th Anniversary ed.). Cambridge University Press. ISBN 978-1-107-00217-3.</li>
<li>Griffiths, D. J., &amp; Schroeter, D. F. (2018). Introduction to Quantum Mechanics (3rd ed.). Cambridge University Press. ISBN 978-1-107-18963-8.</li>
<li>Sakurai, J. J., &amp; Napolitano, J. (2020). Modern Quantum Mechanics (3rd ed.). Cambridge University Press. ISBN 978-1-108-47322-4.</li>
<li>Shankar, R. (1994). Principles of Quantum Mechanics (2nd ed.). Plenum Press. ISBN 978-0-306-44790-7.</li>
</ul>
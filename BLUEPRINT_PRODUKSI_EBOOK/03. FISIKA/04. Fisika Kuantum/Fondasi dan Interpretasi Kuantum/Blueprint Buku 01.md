<h1>Masalah Pengukuran Kuantum: Runtuhnya Fungsi Gelombang</h1>

<h2>Identitas dan Peta Cakupan Buku 01</h2>

<p><strong>Bidang / Cabang / Rumpun:</strong> 03. FISIKA / 04. Fisika Kuantum / Fondasi dan Interpretasi Kuantum</p>
<p><strong>Sasaran Pembaca &amp; Level:</strong> Mahasiswa sarjana dan pascasarjana fisika, peneliti optik dan teknologi kuantum, serta pembaca sains lanjut yang telah memahami aljabar linear ruang Hilbert, persamaan Schrödinger dasar, dan konsep operator Hermit.</p>
<p><strong>Batas Cakupan:</strong> Blueprint ini membahas secara menyeluruh masalah pengukuran kuantum dan dinamika keruntuhan fungsi gelombang meliputi formalisme Dirac-von Neumann dan aturan Born, postulat proyeksi Lüders dan pengukuran berurutan/QND, eksperimen Stern-Gerlach, model kopling impulsif von Neumann dan regres pengamat, matriks densitas dan entropi, prinsip ketidakpastian Robertson vs relasi galat-gangguan Ozawa, efek Zeno dan anti-Zeno, paradoks kucing Schrödinger dan Teman Wigner, pilihan tertunda dan penghapus kuantum, kerangka POVM dan instrumen Kraus, pengukuran lemah Aharonov (WVA), pengukuran kontinu dan persamaan master stokastik (SME), teorema no-go (Gleason, Kochen-Specker, PBR), model keruntuhan objektif (GRW, CSL, Diósi-Penrose), pengujian eksperimental batas makroskopis, tomografi/presisi detektor nyata, serta termodinamika pencatatan Landauer. <strong>Tidak membahas:</strong> uraian panjang interpretasi alternatif selain Kopenhagen seperti Banyak-Dunia atau Bohmian Mechanics (Buku 02), penurunan penuh teorema Bell dan nonlokalitas (Buku 03), teori mendalam decoherence lingkungan (Buku 04), sejarah eksperimen landmark sinar katoda hingga cavity QED (Buku 05), kuantum gravitasi (Buku 06), interpretasi informasional (Buku 07), maupun algoritma dan komputasi kuantum.</p>

<h2>Daftar Bab Buku 01</h2>

<details>
<summary><h2>Bab 1: Postulat Ruang Hilbert, Keadaan Kuantum, dan Observabel Hermit</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyiapkan kerangka formalisme Dirac-von Neumann yang menjadi prasyarat mutlak analisis pengukuran kuantum, tanpa memasuki interpretasi alternatif (Buku 02).</p>
  <details>
  <summary><h3>A. Ruang Hilbert, notasi bra-ket Dirac, dan prinsip superposisi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan representasi vektor keadaan kuantum dalam ruang Hilbert kompleks dan kombinasi linier basis ortonormal.</p>
  <h4>Poin bahasan</h4>
  <p>Keadaan sistem fisika murni direpresentasikan oleh sinar (ray) vektor ternormalisasi |ψ⟩ di ruang Hilbert H dengan ⟨ψ|ψ⟩ = 1; prinsip superposisi menyatakan kombinasi linier Σ c_n |n⟩ juga merupakan keadaan sah yang membawa fasa relatif teramati secara interferometri [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ket |ψ⟩; bra ⟨ψ|; hasil kali dalam ⟨φ|ψ⟩; koefisien amplitudo kompleks c_n = ⟨n|ψ⟩.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Normalisasi vektor |ψ⟩ = Σ c_n |n⟩ menuntut Σ |c_n|² = 1; perubahan fasa global |ψ⟩ → e^(iθ)|ψ⟩ tidak mengubah statistik pengukuran apa pun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: keadaan spin-½ |ψ⟩ = (1/√2)|+z⟩ + (i/√2)|−z⟩ memenuhi |1/√2|² + |i/√2|² = 1 dan berbeda secara fisis dari (1/√2)|+z⟩ + (1/√2)|−z⟩ (terlihat bila diukur di sumbu x/y) [S1]. Latihan: normalisasi |φ⟩ = 3|+⟩ − 4i|−⟩ dan hitung amplitudo ⟨+|φ⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Formalisme sinar ruang Hilbert murni tidak langsung menggambarkan campuran statistik klasik (dibahas melalui matriks densitas pada Bab 5).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan matematis postulat proyeksi Lüders (Bab 2) dan eksperimen Stern-Gerlach (Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap fasa relatif kompleks antar-suku superposisi dapat diabaikan seperti fasa global.</p>
  </details>
  <details>
  <summary><h3>B. Operator Hermit, nilai eigen riil, dan ortogonalitas basis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan mengapa besaran fisis yang dapat diukur (observabel) wajib direpresentasikan oleh operator linear Hermit (self-adjoint).</p>
  <h4>Poin bahasan</h4>
  <p>Syarat Hermitisitas Â† = Â menjamin seluruh nilai eigen a_n bernilai riil serta vektor eigen untuk nilai eigen berbeda saling ortogonal (⟨a_m|a_n⟩ = δ_mn); teorema spektral menyediakan dekomposisi Â = Σ a_n |a_n⟩⟨a_n| [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator Hermit Â; nilai eigen a_n ∈ ℝ; proyektor P̂_n = |a_n⟩⟨a_n|; sifat P̂_n² = P̂_n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji matriks: periksa apakah (A^T)* = A. Untuk operator kontinu seperti posisi x̂ atau momentum p̂, syarat self-adjoint menuntut syarat batas fungsi gelombang di tak hingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: matriks Pauli σ_y = [[0, −i], [i, 0]] bersifat Hermit dengan nilai eigen +1 dan −1 serta vektor eigen ortogonal |±y⟩ = (1/√2)(|+z⟩ ± i|−z⟩) [S1]. Latihan: buktikan secara aljabar bahwa nilai harapan ⟨ψ|Â|ψ⟩ selalu bilangan riil jika Â† = Â.</p>
  <h4>Batas Cakupan</h4>
  <p>Observabel tak terbatas pada ruang berdimensi tak hingga (x̂, p̂) memiliki perbedaan teknis antara simetris dan self-adjoint.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam konstruksi pengukuran proyektif PVM (Bab 2.B) dan operator ketidakpastian (Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap matriks dengan entri bilangan riil otomatis bersifat Hermit (hanya berlaku jika matriks tersebut juga simetris).</p>
  </details>
  <details>
  <summary><h3>C. Aturan Born: probabilitas hasil ukur dan makna statistik amplitudo</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan amplitudo kompleks fungsi gelombang dengan frekuensi relatif hasil eksperimen pada ensembel pengukuran identik.</p>
  <h4>Poin bahasan</h4>
  <p>Menurut aturan Born, probabilitas memperoleh nilai eigen diskret a_n saat mengukur Â pada keadaan |ψ⟩ adalah P(a_n) = |⟨a_n|ψ⟩|² = ⟨ψ|P̂_n|ψ⟩; untuk spektrum kontinu x, rapat probabilitasnya |ψ(x)|² dx [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Probabilitas Born P(a_n) = |c_n|²; proyektor subruang degenerat P̂_a = Σ_k |a, k⟩⟨a, k|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan kuadrat modulus seluruh amplitudo di dalam subruang eigen yang bersesuaian: P(a) = Σ_k |⟨a, k|ψ⟩|². Pastikan total probabilitas Σ P(a) = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada |ψ⟩ = √(3/4)|+z⟩ + (1/2)|−z⟩, peluang mengukur +ħ/2 di sumbu z adalah 3/4 = 75% dan −ħ/2 adalah 1/4 = 25% [S2]. Latihan: hitung peluang mengukur +ħ/2 di sumbu x untuk keadaan yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan Born hanya memprediksi distribusi statistik atas banyak pengulangan identik; mekanisme mengapa satu hasil tunggal muncul merupakan inti masalah pengukuran (Bab 8).</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari definisi nilai harapan (Bab 1.D) dan pengujian empiris postulat proyeksi (Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan nilai probabilitas |c_n|² dengan kemungkinan adanya nilai eigen tersembunyi sebelum pengukuran dilakukan.</p>
  </details>
  <details>
  <summary><h3>D. Nilai harapan, variansi, dan keadaan eigen sebagai pengukuran pasti</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rata-rata statistik dan sebaran fluktuasi kuantum dari hasil pengukuran berulang pada ensembel keadaan murni.</p>
  <h4>Poin bahasan</h4>
  <p>Nilai harapan observabel Â didefinisikan ⟨Â⟩ = ⟨ψ|Â|ψ⟩ = Σ a_n P(a_n); variansi (ΔA)² = ⟨Â²⟩ − ⟨Â⟩² bernilai tepat nol jika dan hanya jika |ψ⟩ merupakan keadaan eigen dari Â [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai harapan ⟨Â⟩; simpangan baku ketidakpastian ΔA = √(⟨Â²⟩ − ⟨Â⟩²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ⟨Â⟩ = Σ a_n |c_n|² dan ⟨Â²⟩ = Σ a_n² |c_n|², lalu evaluasi ΔA = √(⟨Â²⟩ − ⟨Â⟩²). Nilai ΔA = 0 menandakan hasil pengukuran deterministik tanpa acak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk keadaan eigen σ_z yaitu |+z⟩, pengukuran σ_x memberi ⟨σ_x⟩ = 0 dan ⟨σ_x²⟩ = ⟨I⟩ = 1 sehingga ketidakpastian maksimum Δσ_x = 1 (setara ±ħ/2 untuk S_x) [S1]. Latihan: hitung ⟨S_z⟩ dan ΔS_z pada keadaan (1/√5)|+z⟩ + (2/√5)|−z⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>⟨Â⟩ bukan berarti hasil satu pengukuran tunggal akan bernilai ⟨Â⟩; sering kali ⟨Â⟩ bahkan bukan nilai eigen Â (seperti ⟨σ_x⟩ = 0).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan Born (Bab 1.C) ke prinsip ketidakpastian Heisenberg-Robertson (Bab 6.A).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan sebuah alat ukur tunggal menampilkan angka 0 saat mengukur spin-½ di sumbu x padahal hanya +ħ/2 atau −ħ/2 yang mungkin muncul.</p>
  </details>
  <details>
  <summary><h3>E. Dua dinamika dalam mekanika kuantum: evolusi uniter vs proses pengukuran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan secara tajam evolusi linier deterministik persamaan Schrödinger terhadap perubahan non-uniter stokastik saat pengukuran.</p>
  <h4>Poin bahasan</h4>
  <p>Menurut formulasi von Neumann, sistem terisolasi berkembang melalui operator uniter Û(t) = exp(−iĤt/ħ) yang bersifat linier, kontinu, dan reversibel (Proses 2); sebaliknya saat pengukuran terjadi lompatan non-linier, diskontinu, dan ireversibel menuju keadaan eigen observabel (Proses 1) [S3] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator evolusi uniter Û(t) (Û†Û = I); Proses 1 (reduksi von Neumann); Proses 2 (evolusi Schrödinger).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan sifat: Proses 2 mempertahankan hasil kali dalam ⟨φ(t)|ψ(t)⟩ = tetap dan menjaga kemurnian keadaan; Proses 1 memetakan superposisi murni ke campuran klasik sebelum seleksi satu hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: evolusi spin-½ dalam medan magnet seragam B_z menghasilkan presesi Larmor kontinu θ(t) = ω_L t yang reversibel, sedangkan pengukuran σ_x memaksa keadaan melompat seketika ke |+x⟩ atau |−x⟩ [S1] [S3]. Latihan: sebutkan mengapa tidak ada operator uniter linear Û yang dapat memetakan dua keadaan superposisi berbeda menjadi satu keadaan eigen pasti tanpa melanggar sifat uniter.</p>
  <h4>Batas Cakupan</h4>
  <p>Ketegangan ontologis antara Proses 1 dan Proses 2 inilah yang dirumuskan sebagai Masalah Pengukuran Kuantum; solusi interpretatif alternatif dibahas pada Buku 02.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tesis sentral seluruh Bab 2 hingga Bab 18 dalam buku ini.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keruntuhan fungsi gelombang dapat diturunkan langsung dari persamaan Schrödinger satu-benda tanpa asumsi tambahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Postulat Proyeksi von Neumann, Aturan Lüders, dan Pengukuran Berurutan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan aturan pembaruan keadaan pasca-pengukuran untuk spektrum non-degenerat maupun degenerat serta keterkaitannya dengan pengukuran non-destruktif.</p>
  <details>
  <summary><h3>A. Postulat reduksi von Neumann untuk observabel non-degenerat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan keadaan sistem tepat setelah pengukuran tunggal memperoleh nilai eigen non-degenerat a_n.</p>
  <h4>Poin bahasan</h4>
  <p>Jika pengukuran ideal observabel Â pada keadaan |ψ⟩ menghasilkan nilai a_n yang non-degenerat, keadaan sesaat sesudah pengukuran langsung terproyeksi menjadi |ψ'⟩ = |a_n⟩; pengulangan segera pengukuran Â yang sama pasti mengembalikan a_n dengan probabilitas 1 (repeatability) [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Transisi |ψ⟩ → |a_n⟩; sifat pengulangan P(a_n | a_n) = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi nilai hasil ukur a_n, buang seluruh komponen basis lain selain |a_n⟩, lalu normalisasi ulang (otomatis bernilai 1 untuk eigenstate ternormalisasi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika foton terpolarisasi diagonal |D⟩ = (|H⟩ + |V⟩)/√2 melewati polarisator horizontal dan terdeteksi lolos, keadaannya langsung menjadi |H⟩ dan peluang lolos polarisator horizontal kedua tepat 100% [S2]. Latihan: hitung peluang foton tersebut kemudian lolos polarisator vertikal.</p>
  <h4>Batas Cakupan</h4>
  <p>Banyak detektor nyata di laboratorium (seperti fotodioda tunggal) menghancurkan foton saat pengukuran sehingga tidak memenuhi sifat keterulangan ideal.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan kasus khusus aturan Lüders ketika dimensi subruang degenerasi sama dengan 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pengukuran berikutnya pada observabel yang tidak komutatif tetap mengembalikan keadaan semula sebelum pengukuran pertama.</p>
  </details>
  <details>
  <summary><h3>B. Aturan proyeksi Lüders untuk nilai eigen degenerat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan pembaruan keadaan pasca-pengukuran yang mempertahankan koherensi relatif di dalam subruang eigen berdimensi lebih dari satu.</p>
  <h4>Poin bahasan</h4>
  <p>Ketika nilai eigen a memiliki degenerasi lebih dari 1, proyektornya adalah P̂_a = Σ_k |a, k⟩⟨a, k|; aturan Lüders memetakan keadaan menjadi |ψ'⟩ = P̂_a|ψ⟩ / √⟨ψ|P̂_a|ψ⟩, yang menjaga superposisi internal dalam subruang eigen a tanpa merusak informasi lain yang tidak diukur [S3] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Proyektor ortogonal P̂_a; rumus pembaruan Lüders |ψ'⟩ = P̂_a|ψ⟩ / ‖P̂_a|ψ⟩‖.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Proyeksikan |ψ⟩ dengan P̂_a, lalu bagi dengan akar probabilitas Born P(a) = ⟨ψ|P̂_a|ψ⟩. Jika degenerasi tidak dipecahkan oleh detektor, koherensi antar-indeks k wajib dipertahankan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sistem dua qubit |ψ⟩ = (|00⟩ + |01⟩ + |10⟩)/√3, mengukur paritas saja dan memperoleh hasil genap memproyeksikan keadaan untuk hasil paritas ganjil (jumlah bit 1): P̂_1 = |01⟩⟨01| + |10⟩⟨10| menghasilkan |ψ'⟩ = (|01⟩ + |10⟩)/√2, mempertahankan keterbelitan Bell [S4]. Latihan: verifikasi normalisasi |ψ'⟩ dan peluang memperoleh hasil ganjil.</p>
  <h4>Batas Cakupan</h4>
  <p>Berbeda dari von Neumann awal yang memperbolehkan keruntuhan penuh ke basis pilihan detektor, aturan Lüders bersifat unik dan minimal mengganggu (least disturbing).</p>
  <h4>Keterkaitan</h4>
  <p>Sangat krusial dalam pengukuran sindrom koreksi kuantum (dibahas sekilas sebagai ilustrasi tanpa masuk komputasi kuantum penuh).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus fasa relatif antara |a, 1⟩ dan |a, 2⟩ ketika detektor hanya mengukur nilai eigen degenerat a.</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran berurutan dua observabel: komutatif versus non-komutatif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan hasil statistik rangkaian pengukuran A lalu B terhadap B lalu A menggunakan komutator [Â, B̂].</p>
  <h4>Poin bahasan</h4>
  <p>Jika [Â, B̂] = 0, kedua observabel memiliki basis eigen bersama sehingga urutan pengukuran tidak mengubah distribusi peluang maupun menghancurkan hasil pertama; jika [Â, B̂] ≠ 0, pengukuran B mengacak kembali hasil A (urutan sangat menentukan) [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Komutator [Â, B̂] = ÂB̂ − B̂Â; himpunan lengkap observabel yang saling komutatif (CSCO).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung komutator [Â, B̂] sebelum menganalisis eksperimen berantai. Jika nol, keduanya dapat diukur bersama tanpa gangguan balik; jika tak nol, perbarui keadaan menurut aturan Lüders di setiap tahap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada spin-½, pengukuran berurutan S_z → S_x → S_z dari keadaan awal |+z⟩ memberi peluang akhir +ħ/2 sebesar 1/2 × 1/2 + 1/2 × 1/2 = 50% (setengah populasi terbalik!), jauh berbeda dari 100% jika S_x tidak disisipkan [S1]. Latihan: hitung peluang akhir bila sudut polarisator tengah diputar ke arah 45° dari sumbu z.</p>
  <h4>Batas Cakupan</h4>
  <p>Meskipun [Â, B̂] = 0, keberadaan degenerasi menuntut pemilihan CSCO lengkap agar identitas keadaan eigen tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari analisis eksperimen Stern-Gerlach berantai pada Bab 3.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua observabel dengan nilai harapan sama selalu dapat diukur bersamaan secara presisi.</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran kuantum non-demolisi (QND) dan pengamatan berulang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan syarat fisika agar interaksi dengan alat ukur tidak mengganggu evolusi bebas dari observabel yang sedang diukur.</p>
  <h4>Poin bahasan</h4>
  <p>Pengukuran kuantum non-demolisi (QND) menuntut observabel Â memenuhi syarat komutasi terhadap Hamiltonian sistem bebas [Â, Ĥ_S] = 0 serta terhadap Hamiltonian interaksi alat ukur [Â, Ĥ_int] = 0 (sementara alat ukur tetap sensitif terhadap Â) [S4] [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat QND: [Â, Ĥ_S] = 0 dan [Â, Ĥ_int] = 0; galat gangguan balik (back-action).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa komutator observabel target terhadap Hamiltonian sistem dan interaksi detektor. Contoh klasik adalah pengukuran jumlah foton n̂ di rongga optik dengan menggeser fasa atom melintas tanpa menyerap foton.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: detektor fotodioda menyerap foton sehingga bersifat destruktif (demolisi), sedangkan atom Rydberg melintas rongga superkonduktor (eksperimen Haroche) menggeser fasa atom sebesar Δφ per foton tanpa mengubah n̂ — pengukuran QND sejati [S5]. Latihan: jelaskan mengapa pengukuran posisi bebas x̂(t) bukan pengukuran QND.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran posisi x̂ tetap memicu gangguan balik momentum Δp ≥ ħ/(2Δx) yang kemudian melebar menjadi ketidakpastian posisi di waktu berikutnya.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantisipasi pembahasan pengukuran lemah dan pelacakan kontinu pada Bab 12–13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan semua pengukuran berulang dengan QND; QND menuntut stabilitas nilai eigen di bawah evolusi Hamiltonian bebas sistem.</p>
  </details>
  <details>
  <summary><h3>E. Hukum probabilitas berantai, aturan Bayes kuantum, dan efek interferensi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa aturan penjumlahan peluang klasik gagal jika pengukuran antara tidak benar-benar dilakukan.</p>
  <h4>Poin bahasan</h4>
  <p>Pada celah ganda atau interferometer Mach-Zehnder, jika tidak ada detektor jalur (which-path), amplitudo dijumlahkan terlebih dahulu lalu dikuadratkan |ψ₁ + ψ₂|² memunculkan suku interferensi 2 Re(ψ₁*ψ₂); begitu proyektor jalur diterapkan, suku silang lenyap dan berubah menjadi jumlah klasik |ψ₁|² + |ψ₂|² [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku interferensi 2 Re(ψ₁*ψ₂); proyeksi jalur P̂_1, P̂_2; transisi amplitudo ke probabilitas klasik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi P_total = |⟨f|ψ₁⟩ + ⟨f|ψ₂⟩|² saat tidak diukur di tengah, versus P_klasik = |⟨f|P̂_1|ψ⟩|² + |⟨f|P̂_2|ψ⟩|² bila detektor jalur aktif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam interferometer Mach-Zehnder seimbang, tanpa detektor jalur 100% foton keluar di port terang (konstruktif) dan 0% di port gelap; memasang polarisator ortogonal di kedua lengan memulihkan pembagian klasik 50%–50% [S2]. Latihan: hitung visibilitas interferensi jika detektor jalur hanya bekerja sempurna pada 50% kasus.</p>
  <h4>Batas Cakupan</h4>
  <p>Penghapusan informasi jalur di kemudian hari (quantum eraser) tidak mengirim sinyal mundur dalam waktu; korelasi hanya muncul dalam data koinsidensi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan proyeksi (Bab 2.A) dengan paradoks which-way dan quantum eraser (Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjelaskan hilangnya interferensi semata-mata akibat benturan mekanis kasar tanpa peran informasi ortogonalitas keadaan detektor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Eksperimen Stern-Gerlach dan Pengukuran Spin Diskret</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas secara fisika eksperimen klasik Stern-Gerlach tahun 1922 sebagai prototipe paling jernih bagi korelasi posisi-spin dan pengukuran proyeksi.</p>
  <details>
  <summary><h3>A. Prinsip fisis gaya gradien medan magnet tak seragam pada dipol spin</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan gaya magnetik Stern-Gerlach yang membelokkan berkas atom perak netral berdasarkan komponen spin μ_z.</p>
  <h4>Poin bahasan</h4>
  <p>Energi potensial dipol magnetik dalam medan B adalah U = −μ · B; gaya total F_z = μ_z (∂B_z/∂z) mengarahkan berkas ke atas atau ke bawah sesuai proyeksi spin elektron terluar 5s¹ atom perak; netralitas muatan atom menghilangkan gaya Lorentz pengganggu q v × B [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Momen magnetik μ_z = −g_s (e/2m_e) S_z; gradien medan ∂B_z/∂z (T/m); simpangan layar Δz.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung percepatan a_z = F_z / M_Ag, lalu gunakan kinematika waktu terbang t_1 = L_1/v_x di dalam magnet sepanjang L_1 dan lintasan bebas L_2 menuju layar detektor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk atom perak (M ≈ 1,79 × 10⁻²⁵ kg, μ_z ≈ ±9,27 × 10⁻²⁴ J/T) dengan v_x ≈ 500 m/s, L_1 = 0,04 m, dan gradien ∂B_z/∂z = 1.000 T/m, simpangan keluar magnet mencapai Δz ≈ ½ (μ_z ∂B_z/∂z / M)(L_1/v_x)² ≈ 0,17 mm — cukup jelas terpisah di pelat kaca [S1]. Latihan: hitung pemisahan kedua bercak jika suhu oven dinaikkan 2 kali lipat.</p>
  <h4>Batas Cakupan</h4>
  <p>Eksperimen Stern-Gerlach tidak dapat dilakukan secara langsung pada elektron bebas akibat penyebaran difraksi dan gaya Lorentz (argumen Bohr-Pauli).</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan realisasi laboratorium nyata atas operator σ_z di Bab 1.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira medan magnet seragam (∂B_z/∂z = 0) sudah cukup untuk membelokkan dan memisahkan berkas spin Stern-Gerlach.</p>
  </details>
  <details>
  <summary><h3>B. Korelasi keterbelitan posisi-spin (pra-pengukuran von Neumann)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan secara kuantum bagaimana gradien medan magnet mengikat koordinat gerak vertikal atom ke keadaan spinnya.</p>
  <h4>Poin bahasan</h4>
  <p>Hamiltonian interaksi Ĥ_int = −μ_z (∂B_z/∂z) ẑ menghasilkan evolusi uniter yang mengorelasikan |+z⟩ dengan paket gelombang posisi naik |ψ_↑(z)⟩ dan |−z⟩ dengan paket gelombang turun |ψ_↓(z)⟩; ini adalah tahap pra-pengukuran yang masih reversibel sebelum mengenai pelat detektor [S3] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keadaan terbelit |Ψ_akhir⟩ = c_+ |+z⟩|ψ_↑⟩ + c_− |−z⟩|ψ_↓⟩; pemisahan ruang Δz lebih besar daripada lebar paket σ_z.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi kriteria pemisahan: agar pengukuran efektif bersifat tajam (projective), pergeseran pusat paket Δz harus jauh melampaui lebar sebaran difraksi awal σ_z sehingga ⟨ψ_↑|ψ_↓⟩ ≈ 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: apabila dua berkas keluaran Stern-Gerlach disatukan kembali secara koheren memakai medan pembalik (quantum eraser Stern-Gerlach), keadaan superposisi awal seperti |+x⟩ pulih kembali secara utuh tanpa keruntuhan [S1]. Latihan: hitung nilai tumpang tindih ⟨ψ_↑|ψ_↓⟩ untuk dua paket Gaussian berjarak Δz = 4 σ_z.</p>
  <h4>Batas Cakupan</h4>
  <p>Tahap pra-pengukuran uniter belum menjelaskan mengapa atom akhirnya tercatat di satu titik perak tertentu pada layar.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara formal model von Neumann (Bab 4) dengan aparat eksperimen nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap berkas atom sudah runtuh seketika di dalam celah magnet sebelum terdeteksi secara makroskopis.</p>
  </details>
  <details>
  <summary><h3>C. Eksperimen Stern-Gerlach berantai: SG-z, SG-x, dan SG-z kedua</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sifat ketidakkomutasian operator spin [S_x, S_z] = iħS_y melalui tiga konfigurasi magnet seri.</p>
  <h4>Poin bahasan</h4>
  <p>Skenario 1 (SG-z+ → SG-z): 100% muncul di +z; Skenario 2 (SG-z+ → SG-x → SG-z): memilih +x menghancurkan informasi z sehingga luaran akhir terbelah 50% +z dan 50% −z; Skenario 3 (SG-z+ → SG-x kedua berkas digabung → SG-z): koherensi pulih dan 100% kembali ke +z [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bloker berkas; operator proyektor |+x⟩⟨+x|; rasio intensitas keluar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan perkalian matriks proyektor: untuk Skenario 2, hitung P(+z) = |⟨+z|+x⟩⟨+x|+z⟩|² = (1/√2 × 1/√2)² = 1/4 dari berkas +x saja (50% dari berkas +x yang lolos).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Skenario 2, jika 1.000 atom |+z⟩ memasuki SG-x, sekitar 500 lolos dari celah +x; ketika memasuki SG-z kedua, sekitar 250 keluar di +z dan 250 keluar di −z (meskipun atom −z sebelumnya telah diblokir!) [S1]. Latihan: ubah sudut SG tengah menjadi 60° terhadap sumbu z dan hitung fraksi atom keluar di celah −z akhir.</p>
  <h4>Batas Cakupan</h4>
  <p>Penjelasan eksperimen ini mustahil memakai fisika magnet klasik yang memprediksi pita kontinu antara −μ dan +μ.</p>
  <h4>Keterkaitan</h4>
  <p>Ilustrasi kanonik dari aturan pengukuran berurutan di Bab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan atom |+z⟩ sebagai objek klasik yang sudah memiliki sifat nilai pasti S_x dan S_z secara bersamaan.</p>
  </details>
  <details>
  <summary><h3>D. Analisis ketidaksempurnaan eksperimen: presesi Larmor dan pelebaran berkas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi faktor praktis laboratorium yang membuat pemisahan bercak Stern-Gerlach tidak pernah berbentuk dua titik delta sempurna.</p>
  <h4>Poin bahasan</h4>
  <p>Distribusi kecepatan termal Maxwell-Boltzmann dari oven memicu sebaran sudut simpangan sehingga menghasilkan bentuk 'bibir' (lips pattern) khas foto asli 1922; selain itu komponen medan horizontal B_x, B_y memicu presesi Larmor cepat yang mengaburkan komponen spin [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Distribusi kecepatan f(v) ∝ v³ exp(−Mv²/2k_BT); frekuensi Larmor ω_L = g_s μ_B B_0 / ħ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan medan pemandu bias B_0 sepanjang z jauh lebih besar daripada variasi medan melintang (∇ · B = 0) agar komponen melintang hanya menyebabkan presesi rata-rata nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada oven perak bertemperatur T = 1.300 K (v_mp ≈ 540 m/s), atom lambat membelok jauh ke tepi sementara atom cepat jatuh di tengah, menjelaskan mengapa foto pelat kaca asli Stern-Gerlach memperlihatkan dua busur melengkung yang nyaris menyatu di ujung [S1]. Latihan: sebutkan mengapa penggunaan berkas atom dingin berkecepatan seragam (laser-cooled) menghasilkan dua puncak Gaussian tajam.</p>
  <h4>Batas Cakupan</h4>
  <p>Pelebaran mekanis dan suhu oven merupakan galat teknis klasik, bukan manifestasi keruntuhan kuantum.</p>
  <h4>Keterkaitan</h4>
  <p>Memisahkan batas instrumentasi nyata dari masalah konseptual fondasi kuantum.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua bercak pada foto asli Stern-Gerlach 1922 berbentuk dua lingkaran simetris terpisah sempurna.</p>
  </details>
  <details>
  <summary><h3>E. Perluasan Stern-Gerlach untuk partikel spin-1 dan sistem berdimensi lebih tinggi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperlihatkan generalisasi diskretisasi arah ruang ketika atom memiliki momentum sudut spin s = 1 (3 cabang) atau s = 3/2 (4 cabang).</p>
  <h4>Poin bahasan</h4>
  <p>Secara umum, eksperimen Stern-Gerlach memisahkan berkas menjadi (2s + 1) sub-berkas diskret sesuai nilai eigen m_s = −s, −s+1, ..., +s; untuk s = 1 (seperti atom orto-helium atau deuteron), tiga jalur |+1⟩, |0⟩, |−1⟩ memungkinkan demonstrasi pengukuran konteks dan ketidaksamaan Kochen-Specker [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Multiplisitas 2s + 1; proyektor tiga arah S_z ∈ {+ħ, 0, −ħ}; ruang Hilbert ℂ³ (qutrit).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah bercak yang diharapkan dari bilangan kuantum momentum sudut total J = L + S: jumlah berkas tepat 2J + 1 (2 untuk Ag dengan J = 1/2; 3 untuk J = 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada percobaan asli tahun 1922, teori atom Bohr lama (L = 1) memprediksi 3 bercak (atau 2 tanpa m=0), sedangkan pengamatan 2 bercak tegas pada perak akhirnya dijelaskan secara tepat oleh konsep spin elektron s = 1/2 (Uhlenbeck-Goudsmit 1925) [S1]. Latihan: hitung jumlah berkas keluaran untuk atom nitrogen keadaan dasar (⁴S_3/2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembelokan atom bernilai J tinggi pada medan kuat dapat masuk ke rezim Paschen-Back yang memutus kopling spin-orbit.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka jalan bagi pembahasan ketaksetaraan kontekstualitas Kochen-Specker di ruang berdimensi ≥ 3 (Bab 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan jumlah bercak Stern-Gerlach selalu genap; atom dengan momentum sudut total J bulat menghasilkan jumlah bercak ganjil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Model Pengukuran von Neumann, Pointer States, dan Regres Tak Terhingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara aljabar skema kopling impulsif sistem-aparat von Neumann serta memperlihatkan lahirnya masalah rantai Wigner dan batas Heisenberg cut.</p>
  <details>
  <summary><h3>A. Hamiltonian kopling impulsif sistem-aparat (Ĥ_int = g(t) Â ⊗ P̂_M)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan bagaimana interaksi singkat antara sistem kuantum dan jarum penunjuk makroskopis mentransfer informasi nilai eigen a_n.</p>
  <h4>Poin bahasan</h4>
  <p>Selama durasi ukur singkat τ dengan kopling kuat (∫ g(t) dt = λ), evolusi sistem dan aparat dikendalikan Ĥ_int = g(t) Â ⊗ P̂_M sehingga evolusi internal dapat diabaikan; operator uniter Û = exp(−i λ Â ⊗ P̂_M / ħ) menggeser posisi jarum q sejauh λ a_n [S3] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Observabel sistem Â; posisi jarum Q̂_M dan momentum kanoniknya P̂_M ([Q̂_M, P̂_M] = iħ); kekuatan kopling λ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan operator translasi exp(−i λ a_n P̂_M / ħ)|q₀⟩ = |q₀ + λ a_n⟩ pada setiap suku basis |ψ⟩ = Σ c_n |a_n⟩ sehingga terbentuk keadaan terbelit Σ c_n |a_n⟩|q₀ + λ a_n⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila sistem qubit berada di α|0⟩ + β|1⟩ dengan Â = |1⟩⟨1| dan jarum awal berbentuk Gaussian terpusat di q = 0, setelah interaksi kopling impulsif jarum untuk |1⟩ bergeser tepat ke q = λ sementara jarum untuk |0⟩ diam di q = 0 [S3]. Latihan: verifikasi bahwa Û bersifat uniter selama Â dan P̂_M Hermit.</p>
  <h4>Batas Cakupan</h4>
  <p>Aproksimasi impulsif sah hanya jika selang ukur τ jauh lebih singkat daripada skala waktu evolusi bebas sistem dan aparat.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan model matematis paling mendasar dari seluruh teori pengukuran kuantum modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap interaksi ukur hanya mengubah sistem tanpa mengubah keadaan fisis aparat penunjuk.</p>
  </details>
  <details>
  <summary><h3>B. Evolusi pra-pengukuran dan keterbelitan (entanglement) sistem dengan detektor</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan hilangnya keadaan murni sistem secara lokal ketika berkorelasi sempurna dengan jarum pengukur.</p>
  <h4>Poin bahasan</h4>
  <p>Keadaan gabungan |Ψ⟩ = Σ c_n |a_n⟩|φ_n⟩ tidak lagi dapat difaktorkan menjadi hasil kali tensor |ψ_S⟩ ⊗ |φ_M⟩ bila lebih dari satu c_n tak nol; akibatnya sistem saja berada dalam keadaan campuran tereduksi ρ_S = Tr_M(|Ψ⟩⟨Ψ|) [S3] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator jejak parsial Tr_M; keadaan campuran tereduksi ρ_S = Σ |c_n|² |a_n⟩⟨a_n| (ketika ⟨φ_m|φ_n⟩ = δ_mn).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ρ_S dengan menelusuri (trace out) basis aparat ortonormal {|φ_n⟩}. Elemen luar diagonal (koherensi) dikalikan dengan tumpang tindih aparat ⟨φ_m|φ_n⟩.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila sistem spin-½ (α|+⟩ + β|−⟩) terbelit sempurna dengan pointer ortogonal (⟨φ_+|φ_−⟩ = 0), matriks densitas sistem menjadi diagonal diag(|α|², |β|²) — identik secara lokal dengan campuran klasik [S4]. Latihan: hitung matriks densitas tereduksi ρ_S ketika tumpang tindih pointer belum sempurna (⟨φ_+|φ_−⟩ = 0,5).</p>
  <h4>Batas Cakupan</h4>
  <p>Meskipun ρ_S berbentuk diagonal, keadaan gabungan semesta |Ψ⟩ masih merupakan superposisi murni — inilah inti paradoks 'and vs or'!</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Bab 4.A menuju konsep ketidaksempurnaan visibilitas dan pengukuran lemah (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan matriks densitas diagonal ρ_S saja sudah membuktikan bahwa satu hasil tunggal telah terpilih secara ontologis.</p>
  </details>
  <details>
  <summary><h3>C. Masalah basis teristimewa (preferred basis problem) pada rantai von Neumann</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa dekomposisi Schmidt memungkinkan penulisan ulang keadaan terbelit sistem-aparat dalam basis lain yang tidak fisis.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk keadaan Bell |Ψ⟩ = (1/√2)(|+z⟩|↑⟩ + |−z⟩|↓⟩), kita dapat menulisnya ulang secara eksak dalam basis x menjadi (1/√2)(|+x⟩|→⟩ + |−x⟩|←⟩); formalisme von Neumann murni tidak menentukan apakah aparat sebenarnya mengukur σ_z atau σ_x [S3] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dekomposisi Schmidt |Ψ⟩ = Σ s_k |u_k⟩|v_k⟩; ambiguitas basis saat dua nilai Schmidt sama (s_1 = s_2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan |±z⟩ = (|+x⟩ ± |−x⟩)/√2 dan |↑/↓⟩ = (|→⟩ ± |←⟩)/√2 ke keadaan terbelit; periksa bahwa hasil algebra identik tanpa mengubah satu pun fakta matematis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pasangan spin terbelit singlet (s_1 = s_2 = 1/√2), dekomposisi Schmidt bersifat seragam di segala arah ruang 3-D sehingga tidak ada satu pun 'basis jarum teristimewa' yang ditentukan oleh keterbelitan dua benda saja [S4]. Latihan: tunjukkan bahwa bila c_1 ≠ c_2 (|c_1| = 0,8; |c_2| = 0,6), dekomposisi Schmidt menjadi unik secara matematis.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemilihan basis pointer makroskopis yang stabil di dunia nyata umumnya dijawab oleh interaksi lingkungan (decoherence, dibahas lengkap di Buku 04).</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan alasan utama mengapa teori pengukuran murni von Neumann tidak lengkap tanpa penjelasan lingkungan atau kolaps.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap aparat pengukur secara otomatis menetapkan basis |z⟩ hanya karena Hamiltonian tertulis dengan simbol σ_z.</p>
  </details>
  <details>
  <summary><h3>D. Rantai pengamat von Neumann dan regres tak terhingga (infinite regress)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melacak apa yang terjadi bila aparat pengukur pertama (M₁) diukur lagi oleh aparat kedua (M₂), mata manusia, dan otak pengamat.</p>
  <h4>Poin bahasan</h4>
  <p>Jika setiap instrumen fisis (M₁, M₂, ..., M_k) tunduk pada evolusi uniter Schrödinger (Proses 2), keterbelitan terus merambat ke seluruh rantai: Σ c_n |a_n⟩|M₁,n⟩|M₂,n⟩...|O_n⟩ tanpa pernah berhenti secara alami untuk menghasilkan satu angka tunggal [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rantai keterbelitan |Ψ_rantai⟩ = Σ c_n |s_n⟩ ⊗ |M₁,n⟩ ⊗ ... ⊗ |M_N,n⟩.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan sifat pemindahan (shift invariance) pemotongan: hasil statistik akhir di layar pengamat sama persis apakah keruntuhan diasumsikan terjadi di M₁, M₂, atau M_N (selama seluruhnya diperlakukan terisolasi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: von Neumann membuktikan secara matematis bahwa tidak masalah di mana 'pemotongan' diletakkan dalam rantai mikro-ke-makro — prediksi peluang Born di ujung rantai tetap identik, sehingga lokasi fisiknya menjadi misteri [S3]. Latihan: sebutkan syarat fisis agar pengamat eksternal bisa membedakan apakah keruntuhan terjadi di M₁ atau di M₂.</p>
  <h4>Batas Cakupan</h4>
  <p>Kesimpulan von Neumann tentang peran kesadaran manusia bersifat spekulatif filosofis dan tidak dianut mayoritas fisikawan modern.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung ke konsep Heisenberg cut (Bab 4.E) dan paradoks Teman Wigner (Bab 9).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menambahkan kamera digital otomatis menghentikan superposisi uniter tanpa teori tambahan.</p>
  </details>
  <details>
  <summary><h3>E. Pemotongan Heisenberg (Heisenberg cut) dan syarat batas klasik-kuantum</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengklarifikasi makna fisis batas pemisah antara sistem kuantum yang diukur dan instrumen klasik pengukur.</p>
  <h4>Poin bahasan</h4>
  <p>Pemotongan Heisenberg adalah garis konseptual yang membagi dunia menjadi subsistem kuantum (di bawah evolusi Schrödinger) dan aparat makroskopis (diasumsikan berperilaku klasik); pergeseran batas ini ke skala lebih besar tidak mengubah prediksi selama interferensi antar-cabang alat tak teramati [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis pemisah epistemik (Heisenberg cut); batas jumlah partikel N dan skala aksi S ≫ ħ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kebebasan pergeseran (movable cut): tempatkan aparat M₁ di sisi kuantum dan periksa apakah prediksi statistik pada M₂ identik dengan menempatkan M₁ di sisi klasik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada eksperimen pendeteksian foton di laboratorium optik kuantum, memindahkan batas potong dari permukaan cermin pemisah berkas (beam splitter) ke pelat fotodioda tidak mengubah probabilitas deteksi, tetapi memindahkannya sebelum beam splitter menghapus interferensi secara salah [S2]. Latihan: jelaskan mengapa batas potong tidak boleh diletakkan di tengah-tengah dua celah interferometer.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak adanya rumus universal yang menetapkan jumlah atom minimum (apakah 10³, 10¹⁰, atau 10²³) di mana batas potong wajib berada adalah wajah lain masalah pengukuran.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan analisis paradoks Schrödinger's Cat (Bab 8) dan batas skala eksperimen makroskopis (Bab 16).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan Heisenberg cut merupakan dinding fisis baru di alam, padahal dalam praktik Kopenhagen ia adalah pembagian metodologis.</p>
  </details>
  <details>
  <summary><h3>F. Perbedaan sensitivitas resolusi pointer terhadap ketidakpastian awal Δq₀</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan syarat kuantitatif nisbah sinyal terhadap derau (SNR) dalam skema pengukuran von Neumann.</p>
  <h4>Poin bahasan</h4>
  <p>Lebar awal fungsi gelombang pointer Δq₀ menentukan ketajaman pengukuran: bila geseran sinyal λ Δa ≫ Δq₀, pengukuran bersifat kuat/tajam (sharp/projective); bila λ Δa ≪ Δq₀, distribusi posisi pointer saling bertumpuk besar sehingga menghasilkan pengukuran lemah/tak tajam (unsharp/weak) [S4] [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nisbah ketajaman SNR = (λ |a_1 − a_2|) / Δq₀; variansi pointer akhir (Δq)² = Δq₀² + λ² (ΔA)².</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung variansi posisi jarum setelah interaksi: P(q) = Σ |c_n|² |φ₀(q − λ a_n)|². Jika jarak pusat λ|a_1 − a_2| lebih kecil daripada 2 Δq₀, tumpang tindih kedua puncak mencegah penentuan pasti nilai eigen dalam sekali ukur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk pointer Gaussian berlebar Δq₀ = 1 dan dua nilai eigen ±1 dengan kopling λ = 5, jarak puncak adalah 10 (5 kali lipat Δq₀ lebih besar sehingga galat salah identifikasi kurang dari 10⁻⁶); bila λ = 0,2, jarak puncak hanya 0,4 sehingga menjadi rezim pengukuran lemah [S5]. Latihan: hitung galat identifikasi jika jarak puncak tepat sama dengan 2 Δq₀.</p>
  <h4>Batas Cakupan</h4>
  <p>Penurunan Δq₀ demi pengukuran makin tajam otomatis memperbesar ketidakpastian momentum Δp₀ ≥ ħ/(2Δq₀), sehingga memperbesar gangguan balik pada sistem (Bab 6).</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan jembatan langsung antara pengukuran tajam von Neumann dan pengukuran lemah Aharonov (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kopling pengukuran kuat λ selalu menjamin hasil tajam tanpa memedulikan lebar posisi awal jarum pengukur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Matriks Densitas, Keadaan Campuran, dan Pengukuran Ensemble</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan secara tegas ketidakpastian kuantum (superposisi murni) dari ketidaktahuan statistik klasik (campuran tak tepat) menggunakan operator densitas ρ.</p>
  <details>
  <summary><h3>A. Konstruksi matriks densitas ρ, syarat jejak, dan positivitas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan operator densitas untuk menggambarkan keadaan murni maupun ensembel statistik probabilitas klasik p_i.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk ensembel {p_i, |ψ_i⟩} dengan p_i ≥ 0 dan Σ p_i = 1, operator densitas didefinisikan ρ̂ = Σ p_i |ψ_i⟩⟨ψ_i|; sifat wajibnya adalah Hermit (ρ̂† = ρ̂), jejak bernilai satu (Tr(ρ̂) = 1), dan semi-definit positif (⟨φ|ρ̂|φ⟩ ≥ 0) [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator densitas ρ̂; jejak Tr(ρ̂) = 1; kemurnian (purity) γ = Tr(ρ̂²) ∈ [1/d, 1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek kemurnian: Tr(ρ̂²) = 1 jika dan hanya jika keadaan murni; Tr(ρ̂²) lebih kecil daripada 1 menandakan keadaan campuran. Untuk sistem berdimensi d, campuran maksimal (ρ̂ = I/d) memiliki Tr(ρ̂²) = 1/d.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: keadaan terpolarisasi tak terarah (50% |+z⟩ dan 50% |−z⟩) memiliki ρ̂ = ½ I dengan Tr(ρ̂²) = 1/2, berbeda jauh dari superposisi murni |+x⟩ = (|+z⟩ + |−z⟩)/√2 yang memiliki Tr(ρ̂²) = 1 [S1]. Latihan: uji apakah matriks [[0,7, 0,5], [0,5, 0,3]] merupakan matriks densitas sah (periksa determinan dan nilai eigen).</p>
  <h4>Batas Cakupan</h4>
  <p>Matriks densitas membuang informasi tentang sejarah persiapan ensembel; dua ensembel berbeda dapat memiliki ρ̂ identik (Bab 5.C).</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam perumusan aturan Born umum (Bab 5.B) dan teorema ketiadaan pensinyalan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh elemen diagonal ρ̂ positif dan berjumlah 1 sudah cukup menjamin matriks tersebut semi-definit positif.</p>
  </details>
  <details>
  <summary><h3>B. Aturan Born, nilai harapan, dan pembaruan Lüders dalam bahasa ρ̂</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis ulang seluruh hukum pengukuran kuantum secara ringkas menggunakan operasi jejak (trace) terhadap matriks densitas.</p>
  <h4>Poin bahasan</h4>
  <p>Probabilitas hasil ukur P(a) = Tr(P̂_a ρ̂); nilai harapan ⟨Â⟩ = Tr(Â ρ̂); dan keadaan pasca-pengukuran Lüders (selektif) adalah ρ̂' = (P̂_a ρ̂ P̂_a) / Tr(P̂_a ρ̂), sedangkan pengukuran non-selektif menghasilkan ρ̂_ns = Σ P̂_a ρ̂ P̂_a [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus jejak: P(a) = Tr(P̂_a ρ̂), ⟨Â⟩ = Tr(Â ρ̂); pembaruan selektif vs non-selektif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan operator ρ̂ dengan proyektor P̂_a di kiri dan kanan, lalu normalisasi dengan jejaknya untuk hasil selektif. Untuk hasil tak diamati (non-selektif), jumlahkan atas semua a tanpa normalisasi ulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengukur σ_z secara non-selektif pada |+x⟩ (ρ̂ = ½[[1, 1], [1, 1]]) menghapus elemen luar diagonal sehingga menghasilkan ρ̂_ns = ½[[1, 0], [0, 1]] (campuran klasik murni) [S1]. Latihan: hitung Tr(σ_x ρ̂) sebelum dan sesudah pengukuran non-selektif σ_z tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran selektif mempertahankan sifat kemurnian untuk proyektor berperingkat-1, sedangkan pengukuran non-selektif selalu menurunkan atau mempertahankan kemurnian.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bahasa universal dalam teori POVM (Bab 11) dan tomografi keadaan (Bab 15).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi dengan faktor Tr(P̂_a ρ̂) pada rumus pembaruan selektif sehingga jejak ρ̂' tidak lagi bernilai 1.</p>
  </details>
  <details>
  <summary><h3>C. Ketidaktunggalan penguraian campuran (proper vs improper mixture)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan campuran statistik klasik (proper) dari keadaan tereduksi subsistem terbelit (improper) secara matematis dan konseptual.</p>
  <h4>Poin bahasan</h4>
  <p>Campuran proper berasal dari ketidaktahuan klasik mengenai keadaan murni mana yang disiapkan; campuran improper muncul saat menelusuri pasangan terbelit (ρ_A = Tr_B |Ψ_AB⟩⟨Ψ_AB|); teorema HJW membuktikan tidak ada pengukuran lokal pada A saja yang dapat membedakan keduanya atau membedakan dua penguraian ρ_A berbeda [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Campuran proper vs improper; dekomposisi tak unik: ½(|+z⟩⟨+z| + |−z⟩⟨−z|) = ½(|+x⟩⟨+x| + |−x⟩⟨−x|) = ½ I.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji matriks: hitung ρ_1 = ½(|+z⟩⟨+z| + |−z⟩⟨−z|) dan ρ_2 = ½(|+x⟩⟨+x| + |−x⟩⟨−x|); keduanya tepat sama dengan ½ I sehingga seluruh probabilitas lokal Tr(M ρ) identik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika Alice memegang satu qubit dari pasangan singlet Bell, seluruh pengukuran lokal yang dilakukannya tampak seperti campuran acak ½ I — ia tidak mungkin mengetahui apakah Bob menyiapkan campuran klasik 50/50 sumbu z atau 50/50 sumbu x tanpa komunikasi klasik [S4]. Latihan: buktikan bahwa ½(|0⟩⟨0| + |+⟩⟨+|) tidak sama dengan ½ I.</p>
  <h4>Batas Cakupan</h4>
  <p>Ketidaktunggalan ini menggagalkan klaim bahwa 'mengambil jejak parsial' saja sudah menyelesaikan masalah pengukuran (ignorance interpretation).</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan pilar utama pembuktian kegagalan interpretasi ketidaktahuan pada Bab 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua ensembel berbeda yang menghasilkan ρ̂ sama dapat dibedakan lewat pengukuran lokal berulang.</p>
  </details>
  <details>
  <summary><h3>D. Representasi bola Bloch untuk qubit dan geometri pengukuran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memvisualisasikan seluruh keadaan murni dan campuran sistem dua tingkat (qubit) sebagai titik-titik di dalam bola satuan tiga dimensi.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap matriks densitas 2×2 dapat ditulis unik sebagai ρ̂ = ½ (I + r · σ), dengan vektor Bloch r ∈ ℝ³ memenuhi |r| ≤ 1; keadaan murni tepat di kulit bola (|r| = 1), campuran di dalam bola (|r| lebih kecil dari 1), dan proyeksi pengukuran memetakan r ke kutub sumbu pengukuran [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor Bloch r = (Tr(ρσ_x), Tr(ρσ_y), Tr(ρσ_z)); panjang |r| terkait kemurnian Tr(ρ²) = ½(1 + |r|²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pengukuran proyektif arah satuan n̂, probabilitas hasil +1 adalah P(+1) = ½(1 + r · n̂), dan hasil −1 adalah P(−1) = ½(1 − r · n̂).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk keadaan dengan r = (0,6, 0, 0,8), |r| = 1 (murni); pengukuran di arah n̂ = (1, 0, 0) memberi P(+x) = ½(1 + 0,6) = 80% dan P(−x) = 20%; pengukuran non-selektif sumbu z memendekkan vektor menjadi (0, 0, 0,8) [S1]. Latihan: hitung kemurnian Tr(ρ²) untuk vektor Bloch r = (0, 0, 0,6).</p>
  <h4>Batas Cakupan</h4>
  <p>Representasi geometri bola sederhana hanya berlaku eksak untuk sistem 2-dimensi (qubit); sistem 3-dimensi (qutrit) memerlukan ruang 8-dimensi yang tidak berupa bola padat.</p>
  <h4>Keterkaitan</h4>
  <p>Mempermudah visualisasi gangguan balik dan keruntuhan non-selektif sebagai kontraksi vektor menuju sumbu ukur.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap titik di pusat bola Bloch (r = 0) adalah keadaan superposisi murni (0+1)/√2; pusat bola adalah campuran maksimal ½ I.</p>
  </details>
  <details>
  <summary><h3>E. Entropi von Neumann dan peningkatan entropi akibat pengukuran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur hilangnya informasi kuantum dan ketidakteraturan ketika sistem mengalami pengukuran proyektif non-selektif.</p>
  <h4>Poin bahasan</h4>
  <p>Entropi von Neumann didefinisikan S(ρ̂) = −Tr(ρ̂ ln ρ̂) = −Σ λ_i ln λ_i (dengan λ_i nilai eigen ρ̂); S(ρ̂) = 0 untuk keadaan murni dan mencapai maksimum ln d untuk campuran maksimal; pengukuran proyektif non-selektif tidak pernah menurunkan entropi: S(ρ̂_ns) ≥ S(ρ̂) [S3] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Entropi von Neumann S(ρ̂) (nat atau bit dengan log₂); teorema S(Σ P_a ρ P_a) ≥ S(ρ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Diagonalisasi ρ̂ untuk memperoleh nilai eigen λ_i, lalu jumlahkan −λ_i log₂ λ_i (dengan konvensi 0 log₂ 0 = 0). Bandingkan sebelum dan sesudah pengukuran non-selektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengukur σ_z secara non-selektif pada |+x⟩ menaikkan entropi dari S = 0 bit menjadi S = −½ log₂(½) − ½ log₂(½) = 1 bit penuh, menunjukkan proses ireversibel penambahan informasi ke alat ukur [S3]. Latihan: hitung entropi von Neumann (dalam bit) untuk ρ̂ = diag(0,75, 0,25).</p>
  <h4>Batas Cakupan</h4>
  <p>Entropi von Neumann berbeda dari entropi Shannon klasik karena tidak bergantung pada basis tertentu melainkan merupakan sifat intrinsik ρ̂.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori pengukuran von Neumann dengan batas termodinamika penghapusan memori Landauer (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pengukuran selektif satu hasil tertentu juga menaikkan entropi; pengukuran proyektif selektif peringkat-1 justru menurunkan entropi menjadi nol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Prinsip Ketidakpastian, Gangguan Balik, dan Batas Pengukuran</h2></summary>
<p><strong>Catatan:</strong> Bab ini memisahkan secara tegas ketidakpastian persiapan (Heisenberg-Robertson) dari hubungan galat-gangguan (error-disturbance) Ozawa saat pengukuran simultan.</p>
  <details>
  <summary><h3>A. Ketidakpastian persiapan Heisenberg-Robertson dan batas Schrödinger</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan batas bawah hasil kali simpangan baku dua observabel tak komutatif pada satu ensembel keadaan yang sama.</p>
  <h4>Poin bahasan</h4>
  <p>Melalui ketaksamaan Cauchy-Schwarz pada ruang Hilbert, setiap pasang observabel Hermit memenuhi ΔA · ΔB ≥ ½ |⟨[Â, B̂]⟩|; bentuk lebih ketat Schrödinger menambahkan suku kovarians antikomutator ½ |⟨{Â, B̂}⟩ − 2⟨Â⟩⟨B̂⟩| [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Simpangan baku persiapan ΔA, ΔB; batas Robertson ½ |⟨[Â, B̂]⟩|; batas Schrödinger.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung komutator [Â, B̂], evaluasi nilai harapannya pada keadaan |ψ⟩, ambil setengah modulusnya. Pastikan dipahami ini adalah statistik dua ensembel identik terpisah (satu diukur A, satu diukur B).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk posisi x̂ dan momentum p̂ ([x̂, p̂] = iħ), diperoleh batas terkenal Δx · Δp ≥ ħ/2 yang dicapai tepat oleh paket gelombang Gaussian; sedangkan untuk σ_x dan σ_y pada keadaan eigen |+z⟩, Δσ_x Δσ_y = 1 ≥ |⟨σ_z⟩| = 1 [S1]. Latihan: periksa batas Robertson untuk σ_x dan σ_y pada keadaan eigen |+x⟩ (sisi kanan nol!).</p>
  <h4>Batas Cakupan</h4>
  <p>Ketidakpastian Robertson tidak mengatakan 'pengukuran A merusak B dengan galat sebesar itu'; ia semata sifat dispersi intrinsik keadaan kuantum |ψ⟩.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan pembedaan tajam menuju relasi galat-gangguan Ozawa pada Bab 6.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan Δx · Δp ≥ ħ/2 sebagai ketidakakuratan teknis mikroskop optik belaka.</p>
  </details>
  <details>
  <summary><h3>B. Heisenberg's gamma-ray microscope: intuisi fisis vs ketepatan formal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi ulang argumen klasik mikroskop sinar-γ Heisenberg 1927 sebagai cikal bakal gagasan error-disturbance.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk melihat elektron dengan presisi posisi Δx ≈ λ / sin θ, foton harus menghambur ke sudut apertur θ sehingga memberi tendangan balik momentum Δp_x ≈ (h/λ) sin θ; perkaliannya memberi Δx · Δp_x ≈ h; meskipun secara heuristik kuat, argumen ini mencampuradukkan galat resolusi instrumen (ε_x) dengan gangguan balik (η_p) [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi posisi ε(x); gangguan balik momentum η(p); panjang gelombang foton λ dan sudut apertur θ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan satuan dan definisi operasional: ε(x) adalah selisih rata-rata kuadrat antara bacaan meter dan nilai awal sistem; η(p) adalah perubahan nilai p sebelum dan sesudah proses pengukuran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada eksperimen mikroskop difraksi klasik dengan λ = 0,05 nm dan sin θ = 0,5, resolusi posisi ≈ 0,1 nm dan transfer momentum foton ≈ 6,6 × 10⁻²⁴ kg·m/s (hasil kali ~h) [S2]. Latihan: jelaskan secara kualitatif mengapa memperbesar sudut θ menajamkan posisi tetapi memperburuk gangguan momentum.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan mikroskop klasik tidak memperhitungkan korelasi awal antara sistem dan alat ukur (seperti yang disoroti oleh Ozawa).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan historis penting dari Heisenberg (1927) menuju teori modern Ozawa (2003).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap formulasi naif ε(A) η(B) ≥ ½|⟨[Â, B̂]⟩| berlaku universal untuk semua jenis alat ukur kuantum.</p>
  </details>
  <details>
  <summary><h3>C. Relasi galat-gangguan Ozawa (error-disturbance) dan pengujian eksperimental</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan dan memverifikasi batas kuantitatif universal antara akurasi pengukuran A dan gangguan yang ditimbulkannya terhadap B.</p>
  <h4>Poin bahasan</h4>
  <p>Ozawa (2003) membuktikan bahwa formulasi naif ε(A) η(B) ≥ ½|⟨[Â, B̂]⟩| dapat dilanggar; relasi yang selalu sah secara universal adalah ε(A) η(B) + ε(A) ΔB + ΔA η(B) ≥ ½ |⟨[Â, B̂]⟩|, dengan dua suku tambahan yang bergantung pada ketidakpastian awal keadaan [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat pengukuran ε(A) (root-mean-square error); gangguan η(B); dua suku koreksi silang ε(A)ΔB dan ΔAη(B).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kasus ekstrem: jika pengukuran dilakukan sangat akurat (ε(A) = 0), maka batas masih terpenuhi asalkan η(B) ≥ |⟨[Â, B̂]⟩| / (2 ΔA) — namun pada ε(A) kecil tak nol dan ΔA besar, ε(A)η(B) sendiri boleh jatuh di bawah ½|⟨[Â, B̂]⟩|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: eksperimen neutron terpolarisasi (Erhart et al., 2012) dan foton tunggal (Rozema et al., 2012) mengukur pelanggaran jelas terhadap batas naif Heisenberg sambil tetap mematuhi batas Ozawa di seluruh rentang sudut ukur [S4]. Latihan: substitusikan ε(A) = 0 ke rumus Ozawa untuk memperoleh syarat gangguan balik minimum η(B).</p>
  <h4>Batas Cakupan</h4>
  <p>Perdebatan metodologis mengenai definisi terbaik galat (Ozawa berbasis lokal vs Branciard vs Busch-Lahti-Werner berbasis statistik terburuk) masih aktif di literatur fondasi kuantum.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kekeliruan lama pada buku teks pengantar mengenai beda dispersi vs gangguan balik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan bahwa eksperimen pelanggaran batas naif Heisenberg membatalkan prinsip ketidakpastian Robertson (keduanya berbeda definisi).</p>
  </details>
  <details>
  <summary><h3>D. Ketidakpastian energi-waktu (Mandelstam-Tamm) dan batas kecepatan kuantum</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan status khusus waktu t sebagai parameter evolusi (bukan operator Hermit) dalam hubungan ΔE · Δt ≥ ħ/2.</p>
  <h4>Poin bahasan</h4>
  <p>Karena tidak ada operator waktu self-adjoint bagi Hamiltonian terbatas bawah (teorema Pauli), ketidakpastian energi-waktu tidak diturunkan dari [Ĥ, t̂] melainkan dari laju evolusi keadaan: Δt_A = ΔA / |d⟨Â⟩/dt| sehingga ΔE · Δt_A ≥ ħ/2 (batas Mandelstam-Tamm) [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebaran energi ΔE; waktu karakteristik perubahan observabel τ_A; batas Margolus-Levitin (⟨E − E_0⟩).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung waktu ortogonalisasi minimum τ_⊥ (waktu agar ⟨ψ(0)|ψ(τ_⊥)⟩ = 0): τ_⊥ ≥ max(πħ / (2ΔE), πħ / (2⟨E − E_0⟩)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: keadaan eksitasi atom dengan waktu hidup τ = 10⁻⁸ s memiliki lebar energi alami ΔE ≥ ħ/(2τ) ≈ 3,3 × 10⁻⁸ eV (sesuai pelebaran Lorentzian garis spektrum optik) [S2]. Latihan: hitung waktu ortogonalisasi minimum sebuah qubit yang memiliki beda energi dua tingkat ΔE_12 = 1 GHz.</p>
  <h4>Batas Cakupan</h4>
  <p>Waktu yang dihabiskan dalam pengukuran proyeksi sendiri tidak diatur langsung oleh ΔE · Δt_ukur ≥ ħ/2 tanpa memodelkan energi interaksi alat ukur (argumen Aharonov-Bohm).</p>
  <h4>Keterkaitan</h4>
  <p>Sangat penting bagi diskusi durasi pengukuran cepat (Bab 6.E) dan efek Zeno kuantum (Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan [Ĥ, t̂] = iħ seolah-olah waktu t adalah observabel ruang Hilbert seperti posisi x̂.</p>
  </details>
  <details>
  <summary><h3>E. Ketidakpastian entropik (Maassen-Uffink) sebagai ukuran yang bebas nilai eigen</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggantikan variansi dengan entropi informasi Shannon agar batas ketidakpastian tidak menjadi trivial nol pada keadaan eigen.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk dua basis ortonormal {|a_i⟩} dan {|b_j⟩} dengan tumpang tindih maksimum c = max_{i,j} |⟨a_i|b_j⟩|, hubungan entropik Maassen-Uffink menjamin H(A) + H(B) ≥ −2 log₂ c; batas sisi kanan selalu positif ketat untuk basis tak kompatibel tanpa bergantung pada keadaan |ψ⟩ [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Entropi Shannon H(A) = −Σ P(a_i) log₂ P(a_i); konstanta ketidakselarasan c = max |⟨a_i|b_j⟩|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pasangan basis saling tak bias (MUB) pada qubit (seperti σ_z dan σ_x), c = 1/√2 sehingga −2 log₂(1/√2) = 1 bit: H(σ_z) + H(σ_x) ≥ 1 bit untuk segala keadaan |ψ⟩!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada keadaan eigen |+z⟩, batas Robertson gagal memberi informasi (Δσ_x Δσ_y ≥ 0), tetapi batas entropik Maassen-Uffink tetap tegas: H(σ_z) = 0 bit sehingga wajib H(σ_x) ≥ 1 bit (pasti acak 50/50) [S4]. Latihan: hitung konstanta −2 log₂ c untuk dua basis spin yang terpisah sudut θ = 30°.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada ruang berdimensi sangat tinggi atau observabel kontinu, diperlukan versi entropi diferensial (Białynicki-Birula &amp; Mycielski).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penting antara fondasi pengukuran dan ukuran keamanan kriptografi kuantum (hanya sebagai rujukan konteks).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira nilai nol pada sisi kanan Robertson |⟨[Â, B̂]⟩| = 0 berarti tidak ada ketidakpastian kuantum sama sekali pada keadaan tersebut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Efek Zeno Kuantum, Anti-Zeno, dan Pengukuran Berkelanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan dampak dramatis pengukuran proyektif berfrekuensi tinggi terhadap laju peluruhan keadaan tak stabil melalui sifat kuadratik waktu pendek.</p>
  <details>
  <summary><h3>A. Perilaku waktu pendek kuadratik versus peluruhan eksponensial Fermi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan mengapa probabilitas bertahan P_s(t) di waktu sangat singkat t → 0 berbentuk parabolik 1 − (t/τ_Z)² alih-alih linier 1 − Γt.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk keadaan awal |ψ_0⟩ di bawah evolusi Hamiltonian Ĥ, ekspansi Taylor amplitudo bertahan ⟨ψ_0|exp(−iĤt/ħ)|ψ_0⟩ menghasilkan P_s(t) = 1 − (ΔE/ħ)² t² + O(t⁴); laju peluruhan awal tepat nol (dP_s/dt|_{t=0} = 0), berbeda dari hukum peluruhan eksponensial e^(−Γt) yang berlaku pada waktu menengah [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu Zeno τ_Z = ħ / ΔE (dengan ΔE² = ⟨ψ_0|Ĥ²|ψ_0⟩ − ⟨ψ_0|Ĥ|ψ_0⟩²); laju Fermi Γ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung variansi energi ΔE pada keadaan awal |ψ_0⟩. Di bawah waktu Zeno t ≪ τ_Z, gunakan aproksimasi kuadratik P_s(t) ≈ 1 − t²/τ_Z².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada transisi atom dua tingkat bergetar Rabi dengan frekuensi Ω, P_s(t) = cos²(Ωt/2) ≈ 1 − (Ωt/2)² sehingga τ_Z = 2/Ω [S1]. Latihan: tunjukkan bahwa pada t sangat kecil, turunan pertama fungsi eksponensial e^(−Γt) adalah −Γ ≠ 0 sehingga melanggar dinamika unitaritas kuantum.</p>
  <h4>Batas Cakupan</h4>
  <p>Syarat keberlakuan waktu Zeno menuntut nilai ekspektasi energi kuadrat ⟨Ĥ²⟩ bernilai berhingga (terpotong pada skala energi UV).</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan dasar matematis tunggal pembekuan evolusi oleh pengukuran berulang di Bab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hukum peluruhan radioaktif eksponensial eksak sampai menuju t = 0 tanpa rezim awal kuadratik.</p>
  </details>
  <details>
  <summary><h3>B. Efek Zeno kuantum: pembekuan evolusi melalui N pengukuran proyektif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan secara aljabar bagaimana membagi waktu total T menjadi N interval ukur singkat membuat probabilitas bertahan mendekati 100%.</p>
  <h4>Poin bahasan</h4>
  <p>Dengan melakukan N pengukuran proyektif berulang setiap selang Δt = T/N, probabilitas sistem terus bertahan di keadaan awal menjadi P_s^(N)(T) ≈ [1 − (T / (N τ_Z))²]^N ≈ exp(−T² / (N τ_Z²)); saat N → ∞, peluang bertahan menuju 1 sehingga sistem membeku [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Interval ukur Δt = T/N; probabilitas bertahan berulang P_s^(N)(T); limit N → ∞.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi [cos²(Ω T / (2N))]^N untuk kasus osilasi Rabi atau [1 − (Δt/τ_Z)²]^N untuk sistem umum; bandingkan terhadap probabilitas tanpa pengukuran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sistem osilasi Rabi di mana pada t = T = π/Ω sistem seharusnya berpindah 100% ke keadaan tereksitasi (P_s = 0%), menerapkan N = 100 pengukuran proyektif menaikkan peluang tetap bertahan di keadaan awal menjadi cos²⁰⁰(π/200) ≈ 97,6% [S1]. Latihan: hitung berapa nilai N minimum agar peluang bertahan melampaui 99% pada T = π/Ω.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran berulang di dunia nyata memiliki durasi fisik terbatas sehingga N tidak pernah mencapai tak hingga mutlak.</p>
  <h4>Keterkaitan</h4>
  <p>Diperlihatkan pertama kali oleh Misra &amp; Sudarshan (1977) dan diverifikasi Itano et al. (1990) pada ion berilium terperangkap.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sistem membeku karena gaya mekanis tolak dari foton pengukur; penyebabnya adalah proyeksi berulang ke subruang awal.</p>
  </details>
  <details>
  <summary><h3>C. Efek anti-Zeno kuantum: percepatan peluruhan oleh pengukuran sedang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kondisi sebaliknya di mana laju pengukuran tepat di wilayah profil spektrum memicu percepatan peluruhan melewati laju alami Γ.</p>
  <h4>Poin bahasan</h4>
  <p>Jika selang ukur Δt tidak cukup pendek untuk jatuh di bawah batas ekor spektrum lingkungan, pelebaran energi akibat pengukuran membuka kanal transisi baru ke rapat keadaan reservoir yang lebih tinggi; akibatnya laju peluruhan efektif Γ_eff melampaui Γ bebas (anti-Zeno / efek Zeno terbalik) [S4] [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju peluruhan efektif Γ_eff = ∫ dω R(ω) F(ω, Δt); spektrum reservoir R(ω); fungsi filter pengukuran F(ω, Δt).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kurva profil energi filter sinc²((ω − ω₀)Δt/2) terhadap rapat keadaan reservoir R(ω): bila puncak R(ω) berada di tepi samping lebih tinggi dari R(ω₀), pengukuran mempercepat peluruhan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: eksperimen atom ultradingin dalam potensial optik terakselerasi (Fischer et al., 2001) berhasil mengamati secara langsung kedua rezim sekaligus: penekanan peluruhan (Zeno) pada Δt = 1 μs dan percepatan peluruhan (anti-Zeno) pada Δt = 5 μs [S4]. Latihan: gambarkan secara kualitatif mengapa spektrum reservoir datar tak terbatas tidak pernah menampilkan efek Zeno.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada sebagian besar sistem kimia/radioaktif makroskopis, efek anti-Zeno jauh lebih mudah terjadi dibandingkan efek Zeno sejati.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi gambaran dualitas peran pengamatan terhadap dinamika sistem terbuka.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa setiap pengukuran berulang tanpa memedulikan frekuensinya pasti memperlambat peluruhan.</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran tanpa interaksi (Elitzur-Vaidman bomb tester) dan Zeno</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan efek Zeno kuantum untuk meningkatkan efisiensi deteksi objek penyerap tanpa menyerap satu pun foton.</p>
  <h4>Poin bahasan</h4>
  <p>Dalam penguji bom Elitzur-Vaidman standar, peluang mendeteksi bom aktif tanpa meledakkannya dibatasi maksimal 25% (50% meledak, 25% tak pasti); dengan menyisipkan N putaran rotasi polarisasi kecil θ = π/(2N) yang dipadukan dengan efek Zeno berulang, efisiensi deteksi tanpa interaksi dapat mendekati 100% [S2] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut rotasi polarisasi θ = π/(2N); peluang bom tidak meledak P_aman = [cos²(θ)]^N → 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika bom aktif menghalangi satu cabang polarisasi (mengukur V secara destruktif), setiap putaran mengembalikan foton ke H dengan peluang cos²(π/(2N)); bila bom rusak, N rotasi terakumulasi memutar foton 90° penuh ke V.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan N = 50 putaran cermin dan polarisator, peluang bom aktif meledak turun drastis menjadi hanya sekitar 1 − cos¹⁰⁰(π/100) ≈ 4,9%, sedangkan peluang deteksi aman naik di atas 95% [S2]. Latihan: hitung efisiensi deteksi tanpa interaksi pada kasus N = 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Kehilangan optik praktis pada cermin dan detektor nyata tetap membatasi efisiensi eksperimental (biasanya tercapai ~70–85%).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara memukau interferometri Mach-Zehnder (Bab 2.E) dengan pembekuan Zeno (Bab 7.B).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap foton wajib menabrak dan memantul dari objek untuk mengetahui keberadaan objek tersebut.</p>
  </details>
  <details>
  <summary><h3>E. Dinamika Zeno kontinu dan batas pemetaan ruang sub-Hilbert</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan pengukuran diskret berfrekuensi tinggi dengan kopling kontinu kuat (watchdog effect) yang mengurung dinamika pada subruang.</p>
  <h4>Poin bahasan</h4>
  <p>Ketika sistem terikat secara kontinu ke detektor cepat dengan laju pelemahan γ, dinamika efektif terbatas pada subruang bebas-galat melalui Hamiltonian Zeno Ĥ_Z = P̂ Ĥ_S P̂; konsep ini tidak memerlukan 'pengamat sadar' melainkan cukup pelepasan informasi ireversibel ke kanal pengukur [S4] [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hamiltonian Zeno efektif Ĥ_Z = P̂ Ĥ_S P̂; proyektor subruang terjaga P̂; laju disipasi γ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan proyektor subruang P̂ pada kedua sisi Hamiltonian bebas Ĥ_S untuk memperoleh dinamika sisa yang tetap diizinkan berjalan di dalam subruang (dinamika Zeno).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengunci satu transisi atom lewat laser pemantau kuat hanya membekukan perpindahan keluar subruang yang dipantau, namun evolusi koheren antar-tingkat di dalam subruang lain (seperti osilasi dua tingkat ground-state) tetap bebas berlangsung [S5]. Latihan: jelaskan mengapa dinamika Zeno subruang menjadi fondasi metode pemurnian keadaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Perlu kehati-hatian membedakan 'pengukuran proyektif berulang' sejati dari pergeseran fasa dinamik AC Stark oleh medan laser pemantau kuat.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan kerangka pengukuran kontinu lemah (stochastic master equation) pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap efek Zeno selalu menghentikan seluruh gerakan dan evolusi internal sistem, padahal evolusi dalam subruang P̂ tetap berjalan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Paradoks Pengukuran Klasik: Kucing Schrödinger dan Masalah 'And vs Or'</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara presisi paradoks kucing Schrödinger tahun 1935 sebagai penguatan makroskopis atas masalah pengukuran von Neumann.</p>
  <details>
  <summary><h3>A. Skenario Kucing Schrödinger 1935 dan amplifikasi mikro-ke-makro</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis bagaimana sebuah peluruhan atom tunggal dikopelkan secara linier menuju keadaan hidup/mati objek makroskopis.</p>
  <h4>Poin bahasan</h4>
  <p>Schrödinger merancang kotak tertutup berisi atom radioaktif (peluang meluruh 50% dalam 1 jam), pencacah Geiger, palu, botol sianida, dan kucing; menurut evolusi linier Schrödinger, seluruh sistem berakhir dalam superposisi terbelit (1/√2)(|tak meluruh, hidup⟩ + |meluruh, mati⟩) [S2] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keadaan gabungan |Ψ_kucing⟩ = (1/√2)(|0⟩|hidup⟩ + |1⟩|mati⟩); amplifikasi satu foton → N ≈ 10²⁷ partikel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan linearitas persamaan Schrödinger Û(t)(c₁|0⟩ + c₂|1⟩)|hidup⟩ = c₁|0⟩|hidup⟩ + c₂|1⟩|mati⟩; tanpa penambahan Proses 1, superposisi tidak berhenti di ukuran atom.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pencacah Geiger sebenarnya mengamplifikasi energi satu partikel alfa (~5 MeV ≈ 8 × 10⁻¹³ J) melalui efek longsoran elektron (avalanche ~10⁸ elektron) menjadi pulsa tegangan makroskopis beberapa volt [S2]. Latihan: sebutkan mengapa eksperimen pikiran ini tidak dimaksudkan untuk menyiksa kucing melainkan menguji konsistensi formalisme kuantum.</p>
  <h4>Batas Cakupan</h4>
  <p>Keadaan kucing nyata di udara kotak tidak terisolasi sehingga kehilangan koherensi fase terhadap lingkungan dalam waktu jauh di bawah 10⁻³⁰ detik (decoherence, Buku 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi paradoks puncak dari rantai von Neumann (Bab 4.D).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap maksud Schrödinger adalah menyatakan bahwa kucing di dunia nyata benar-benar hidup dan mati sekaligus secara klasik.</p>
  </details>
  <details>
  <summary><h3>B. Masalah 'and' versus 'or' (superposisi vs campuran klasik)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan perbedaan logis dan matematis antara koherensi kuantum ('hidup DAN mati') dengan ketidaktahuan klasik ('hidup ATAU mati').</p>
  <h4>Poin bahasan</h4>
  <p>Superposisi murni |Ψ⟩ = (|H⟩ + |M⟩)/√2 mengandung suku silang interferensi |H⟩⟨M| + |M⟩⟨H| (konjungsi kuantum 'and'); sedangkan keadaan campuran klasik ρ = ½(|H⟩⟨H| + |M⟩⟨M|) tidak memiliki suku silang (disjungsi 'or'); kegagalan menjelaskan lenyapnya suku silang secara fisis menciptakan 'problem of definite outcomes' [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku interferensi ρ_HM = ⟨H|ρ|M⟩; pembeda nilai harap observabel koheren Â = |H⟩⟨M| + |M⟩⟨H|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai ekspektasi ⟨Â⟩: bernilai +1 pada keadaan superposisi 'and', tetapi tepat 0 pada campuran klasik 'or'. Masalah utama pengukuran ialah bagaimana satu keluaran 'or' terwujud dari persamaan linier 'and'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ion tunggal atau sirkuit superkonduktor (SQUID), superposisi 'kucing kecil' dua arah arus dapat diukur langsung nilai suku silangnya ρ_HM ≠ 0 melalui interferometri, membuktikan perbedaan nyata 'and' dari 'or' [S4]. Latihan: hitung matriks densitas 2×2 untuk |Ψ_kucing⟩ dan tandai elemen yang hilang bila berubah menjadi campuran 'or'.</p>
  <h4>Batas Cakupan</h4>
  <p>Hilangnya suku silang ρ_HM akibat lingkungan (decoherence) mengubah statistik menjadi tampak seperti 'or', namun secara ketat belum memilih satu cabang tunggal (definiteness problem).</p>
  <h4>Keterkaitan</h4>
  <p>Mempertajam ketidaksamaan antara campuran proper dan improper di Bab 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kucing hanya 'diam-diam sudah mati atau hidup' sejak awal tanpa melihat adanya implikasi penghapusan suku interferensi.</p>
  </details>
  <details>
  <summary><h3>C. Kucing Schrödinger di laboratorium: keadaan koheren foton dan ion</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Meninjau versi eksperimental terkendali dari superposisi mesoskopik ('cat states') pada optik kuantum dan ion terperangkap.</p>
  <h4>Poin bahasan</h4>
  <p>Dalam optik kuantum, 'kucing Schrödinger' didefinisikan sebagai superposisi dua keadaan koheren |α⟩ dan |−α⟩ berfasa berlawanan: |cat_±⟩ = N_± (|α⟩ ± |−α⟩), dengan jumlah foton rata-rata |α|²; pada ion terperangkap, satu ion berada di dua posisi terpisah puluhan nanometer [S4] [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keadaan koheren |α⟩ (⟨n̂⟩ = |α|²); fungsi Wigner dengan pinggiran negatif (tanda non-klasikalitas).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung tumpang tindih ⟨−α|α⟩ = exp(−2|α|²). Bila |α| ≥ 2, tumpang tindih kurang dari exp(−8) ≈ 3 × 10⁻⁴ sehingga kedua keadaan sudah hampir ortogonal penuh ('hidup' dan 'mati').</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: eksperimen rongga microwave superkonduktor (Haroche, Hadiah Nobel 2012) berhasil memotret keadaan kucing foton dengan rata-rata |α|² ≈ 3–10 foton dan menyaksikan langsung peluruhan pinggiran negatif fungsi Wigner akibat kebocoran foton tunggal [S5]. Latihan: hitung peluang bertahan koherensi jika kehilangan rata-rata 1 foton dari kucing berenergi |α|² = 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Skala ukuran 'kucing' laboratorium saat ini (~10–100 foton atau molekul beberapa puluh ribu sma) masih terpisah puluhan orde magnitudo dari makhluk hidup makroskopis.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan contoh konkret bagaimana batas skala makroskopis diuji pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keadaan koheren tunggal |α⟩ sudah merupakan kucing Schrödinger; diperlukan superposisi |α⟩ + |−α⟩.</p>
  </details>
  <details>
  <summary><h3>D. Asimetri ukuran dan batas kegagalan observabilitas makroskopis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa mengukur suku interferensi |H⟩⟨M| + |M⟩⟨H| pada objek 10²³ atom mustahil dilakukan secara praktis.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk membedakan superposisi |H⟩ + |M⟩ dari campuran klasik diperlukan pengukuran korelasi koheren seluruh N ≈ 10²³ derajat kebebasan secara serempak (seperti operator paritas N-partikel); kehilangan satu saja foton termal lingkungan seketika mengacak fasa relatif [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator paritas kolektif ∏_k σ_x^(k); laju kehilangan koherensi sebanding jumlah partikel N.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi sensitivitas fasa: gangguan kecil Δθ per partikel menghasilkan fasa kolektif N · Δθ sehingga koherensi global hancur secara eksponensial exp(−γ N t).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada benda berdiameter 1 mm di ruang hampa tinggi sekali pun, hamburan radiasi termal latar belakang kosmik (CMB 2,7 K) sudah cukup memutus koherensi superposisi posisi selebar diameter atom dalam hitungan mikrodetik [S4]. Latihan: hitung perbandingan waktu kehilangan koherensi untuk sistem N = 2 foton versus N = 10¹⁰ molekul.</p>
  <h4>Batas Cakupan</h4>
  <p>Ketidakmungkinan praktis mengukur interferensi makroskopis menjawab 'FAPP' (For All Practical Purposes), namun belum menjawab masalah ontologis murni.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan mengapa fisika kuantum dan mekanika klasik selalu tampak konsisten pada skala sehari-hari.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ketidakmungkinan praktis mengamati interferensi kucing otomatis membuktikan bahwa hukum superposisi berhenti di atas massa tertentu.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan singkat kategori solusi atas paradoks kucing (tanpa mengulang Buku 02)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan secara objektif tiga pintu keluar teoretis utama untuk menyelesaikan ketegangan kucing Schrödinger tanpa membahas rincian panjangnya.</p>
  <h4>Poin bahasan</h4>
  <p>Secara struktural terdapat tiga jalan keluar: (1) menerima evolusi uniter selalu benar (memodifikasi ontologi realitas, Buku 02); (2) menerima keruntuhan objektif fisis (memodifikasi persamaan Schrödinger, Bab 15); atau (3) menyangkal fungsi gelombang sebagai realitas fisis melainkan informasi epistemik (Buku 07) [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga kelas solusi (trilema Maudlin): (a) Ψ lengkap &amp; uniter gagal; (b) Ψ tak lengkap &amp; uniter sah; (c) Ψ lengkap &amp; uniter sah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan trilema logika Maudlin (1995): ketiga pernyataan — (1) deskripsi fungsi gelombang lengkap, (2) evolusi selalu mengikuti persamaan Schrödinger, dan (3) pengukuran selalu menghasilkan satu hasil pasti — bersifat saling kontradiktif secara logis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mekanisme keruntuhan objektif GRW (Bab 15) menolak pernyataan (2) dengan menambah suku pelompatan stokastik kecil; teori variabel tersembunyi Bohmian (Buku 02) menolak pernyataan (1); Banyak-Dunia (Buku 02) menolak pernyataan (3) [S4]. Latihan: identifikasi pernyataan mana dari trilema Maudlin yang ditolak oleh postulat proyeksi standar von Neumann.</p>
  <h4>Batas Cakupan</h4>
  <p>Buku ini berfokus khusus pada dinamika pengukuran dan batas empiris; pembahasan filosofis rinci tiap interpretasi diserahkan ke Buku 02 dan Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan peta navigasi konseptual sebelum melangkah ke Paradoks Teman Wigner (Bab 9).</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai salah satu interpretasi sebagai sudah terbukti secara eksperimental tunggal ketika seluruhnya masih setara pada statistik standar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Paradoks Teman Wigner dan Batas Konsistensi Pengamat Majemuk</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas eksperimen pikiran Teman Wigner (1961) dan perpanjangan modernnya (Frauchiger-Renner, Bong et al.) yang mengguncang asumsi objektivitas fakta tunggal.</p>
  <details>
  <summary><h3>A. Skenario Teman Wigner 1961: pengamat di dalam dan di luar laboratorium</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan konflik antara deskripsi uniter Wigner dari luar lab terhadap deskripsi keruntuhan Teman Wigner di dalam lab.</p>
  <h4>Poin bahasan</h4>
  <p>Teman Wigner (F) mengukur spin-½ di lab tertutup dan mencatat satu hasil pasti (mis. +z); namun dari sudut pandang Wigner (W) yang menganggap lab F sebagai sistem terisolasi, seluruh lab beserta F berada dalam superposisi terbelit (|0⟩|F_0⟩ + |1⟩|F_1⟩)/√2 [S3] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keadaan dalam lab (F): |0⟩|F_0⟩ atau |1⟩|F_1⟩; keadaan luar lab (W): superposisi (|0⟩|F_0⟩ + |1⟩|F_1⟩)/√2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan prediksi hasil pengukuran koheren oleh W terhadap seluruh lab: W memprediksi 100% hasil '+1' pada proyektor |Ψ_+⟩⟨Ψ_+|, sedangkan F (bila sudah runtuh) hanya memprediksi 50%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: eksperimen optik kuantum berskala kecil dengan 6 foton (Proietti et al., 2019) memodelkan 'teman' sebagai satu qubit detektor memori dan berhasil mengukur ketidaksetaraan Bell-Wigner yang menyingkirkan asumsi fakta absolut [S4]. Latihan: sebutkan syarat isolasi ekstrem yang dibutuhkan agar W dapat melakukan pengukuran interferensi atas seorang manusia.</p>
  <h4>Batas Cakupan</h4>
  <p>Eksperimen foton tidak mewakili 'pengamat sadar' makroskopis; interpretasi apakah qubit memori setara dengan 'pengamat' masih diperdebatkan tajam.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan kelanjutan langsung rantai von Neumann (Bab 4.D) dan Kucing Schrödinger (Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan konflik hanya disebabkan kesalahan perhitungan statistik; kedua pihak konsisten dalam kerangka masing-masing tetapi berbeda pada fakta ontologis.</p>
  </details>
  <details>
  <summary><h3>B. Eksperimen Frauchiger-Renner (2018): kontradiksi penalaran agen kuantum</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memaparkan argumen no-go terbaru yang memperluas skenario Wigner dengan dua pasangan teman-pengamat (F₁, F₂, W₁, W₂).</p>
  <h4>Poin bahasan</h4>
  <p>Frauchiger dan Renner (2018) membuktikan bahwa tiga asumsi intuitif — (Q) teori kuantum berlaku universal pada semua skala, (C) konsistensi logika antar-pengamat rasional, dan (S) setiap pengukuran hanya memiliki satu hasil tunggal — tidak dapat dipertahankan secara bersamaan tanpa menghasilkan kontradiksi (peluang 1/12) [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga asumsi: Universality (Q), Consistency (C), Single outcome (S); kejadian kontradiktif ok/fail dengan P = 1/12.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun rantai inferensi berurutan F₁ → F₂ → W₁ → W₂: jika F₁ melihat hasil tertentu ia menyimpulkan W₂ pasti mendapat hasil 'fail'; namun menurut evolusi uniter bersama, ada peluang 1/12 bahwa kedua W sekaligus mendapat hasil 'ok'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan merancang persiapan qubit awal √(1/3)|heads⟩ + √(2/3)|tails⟩ dan pengukuran spesifik basis Hardy-type, rantai deduksi menghasilkan implikasi silang 'ok' ⇒ 'fail' dengan probabilitas 1/12 pada satu ronde [S4]. Latihan: periksa apakah asumsi mana (Q, C, atau S) yang dilepaskan oleh mekanisme keruntuhan objektif.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi (C) tentang konsistensi agen mengandaikan agen F₁ dapat menggunakan informasi yang kemudian dihapus oleh pengukuran W₁ terhadap memori F₁.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa masalah pengukuran masih menghasilkan teorema no-go aktif hingga abad ke-21.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh kritik terhadap Frauchiger-Renner sudah menemukan satu kesalahan aljabar; perdebatan berpusat pada pilihan asumsi filosofis mana yang wajib dilepas.</p>
  </details>
  <details>
  <summary><h3>C. Ketaksamaan Local Friendliness (Bong et al., 2020) dan uji eksperimental</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan penguatan eksperimental atas Teman Wigner yang menggabungkan asumsi lokalitas dan objektivitas fakta pengamatan.</p>
  <h4>Poin bahasan</h4>
  <p>Bong et al. (2020) menggabungkan asumsi Absoluteness of Observed Events (AOE), Locality, dan No-Superdeterminism menjadi ketaksamaan Local Friendliness (LF) yang lebih lemah daripada Bell; bila dilanggar oleh eksperimen diperluas, setidaknya satu dari ketiga asumsi fondasi tersebut gugur [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga asumsi LF: AOE + Locality + No-Superdeterminism; politop batas LF lebih besar daripada politop Bell.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai korelasi eksperimental S_LF terhadap batas atas politop Local Friendliness (lebih longgar daripada batas Bell CHSH = 2); setiap pelanggaran menyingkirkan fakta pengamat absolut lokal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji foton terbelit oleh tim Griffith University (Bong et al., 2020) melaporkan pelanggaran statistik lebih dari 5 simpangan baku terhadap ketaksamaan LF, saat 'teman' diwakili oleh lintasan interferometer foton tunggal [S4]. Latihan: jelaskan perbedaan konseptual antara Local Friendliness dan ketidaksetaraan Bell klasik (Buku 03).</p>
  <h4>Batas Cakupan</h4>
  <p>Pelanggaran untuk 'teman' berupa qubit belum memaksa penolakan AOE bagi pengamat manusia makroskopis apabila nanti ditemukan mekanisme kolaps gravitasi/objektif.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas pengukuran kuantum ke batas nonlokalitas (Buku 03) tanpa mengulang derivasi Bell.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan politop Local Friendliness dengan batas Bell-CHSH; LF jauh lebih sulit dilanggar sehingga berimplikasi lebih tajam.</p>
  </details>
  <details>
  <summary><h3>D. Implikasi penghapusan memori (memory erasure) dan pembalikan pengukuran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan dampak dramatis apabila Wigner benar-benar mampu membalik evolusi uniter Teman Wigner (Û†).</p>
  <h4>Poin bahasan</h4>
  <p>Jika Wigner menerapkan operasi invers uniter Û† pada laboratorium tertutup tempat F sudah mencatat hasil, seluruh catatan memori dan ingatan F terhapus sempurna kembali ke keadaan awal siap ukur; hal ini menegaskan perbedaan ekstrem antara pengukuran ireversibel termodinamis vs pra-pengukuran reversibel [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator pembalik uniter Û†; waktu pemulihan reversibel (echo) vs entropi disipasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi sifat Û† Û = I: selama F terisolasi mutlak tanpa membuang panas ke luar, secara prinsip Û† mengembalikan seluruh informasi menuju keadaan murni awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada prosesor kuantum superkonduktor atau ion terperangkap, pembalikan gerbang ukur (uncomputation) atas qubit ansilla memori merupakan prosedur rutin yang memulihkan superposisi asli qubit data [S5]. Latihan: jelaskan mengapa uncomputation gagal bila satu saja foton informasi lolos keluar ke dinding laboratorium.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran makroskopis melibatkan penyebaran energi ke ~10²³ mode fonon/foton yang membuat pembalikan Û† secara praktis mustahil.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan konseptual eksperimen penghapus kuantum (quantum eraser) di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap operasi pembacaan data di dalam komputer kuantum selalu merusak superposisi meskipun belum dilepaskan ke lingkungan klasik.</p>
  </details>
  <details>
  <summary><h3>E. Peran pengamat: instrumen fisika versus kesadaran manusia</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi secara kritis klaim historis Wigner (1961) mengenai keterlibatan kesadaran manusia dalam meruntuhkan fungsi gelombang.</p>
  <h4>Poin bahasan</h4>
  <p>Awalnya Wigner menduga kesadaran manusia memiliki peran istimewa memutus rantai regres, namun ia sendiri menarik kembali pandangan tersebut di dekade 1970-an setelah menyadari masalah solipsisme dan perkembangan decoherence; fisika modern memandang 'pengamat' sebagai sistem pencatat informasi fisis ireversibel [S3] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria pencatatan ireversibel; penolakan solipsisme pengamat tunggal; peran catatan makroskopis permanen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan uji obyektivitas ilmiah: periksa apakah jejak peluruhan partikel pada batu mineral kuno berusia jutaan tahun membutuhkan mata manusia di masa lalu untuk memicu hasil fisika nyata.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jejak fisis radiasi (fission tracks) pada kristal zirkon berusia miliaran tahun membuktikan bahwa proses pencatatan irreversibel alamiah berjalan sempurna tanpa kehadiran satu pun makhluk sadar [S4]. Latihan: rumuskan dua kelemahan fisis utama dari hipotesis 'kesadaran menyebabkan keruntuhan'.</p>
  <h4>Batas Cakupan</h4>
  <p>Meskipun kesadaran tidak diperlukan dalam fisika laboratorium standar, asal pengalaman subjektif tunggal tetap menjadi kajian filsafat fisika (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kelompok bab paradoks pengukuran sebelum memasuki mekanisme modern (Bab 10–14).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebutkan bahwa hukum fisika kuantum modern mensyaratkan kehadiran kesadaran manusia untuk menghasilkan dunia nyata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pilihan Tertunda (Delayed Choice), Penghapus Kuantum, dan Informasi Jalur</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan eksperimen pikiran Wheeler dan quantum eraser untuk memisahkan korelasi kuantum murni dari salah kaprah retrokausalitas.</p>
  <details>
  <summary><h3>A. Eksperimen pilihan tertunda Wheeler pada interferometer Mach-Zehnder</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa keputusan mengukur sifat gelombang atau partikel dapat ditunda hingga setelah foton melewati pemisah berkas pertama.</p>
  <h4>Poin bahasan</h4>
  <p>Dalam rancangan Wheeler (1978), pemisah berkas kedua (BS2) baru dipasang atau dilepas ketika foton sudah berada di tengah lengan interferometer; bila BS2 dipasang, interferensi muncul penuh; bila dilepas, masing-masing detektor klik 50% secara acak (jejak jalur) [S2] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konfigurasi terbuka (tanpa BS2, sifat partikel) vs tertutup (dengan BS2, sifat gelombang); waktu tunda τ_tunda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi waktu terbang foton L/c dibandingkan waktu pensaklaran modulator elektro-optik (EOM) untuk memastikan pemisahan ruang-waktu (spacelike) antara keputusan BS2 dan lintasan BS1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: eksperimen Jacques et al. (2007) memakai lengan 48 m (waktu terbang 160 ns) dan generator angka acak kuantum untuk memutuskan pemasangan BS2 dalam 40 ns — hasil sesuai sempurna dengan mekanika kuantum tanpa sinyal masa lalu [S4]. Latihan: sebutkan mengapa eksperimen ini tetap tidak bisa dipakai mengirim pesan ke masa lalu.</p>
  <h4>Batas Cakupan</h4>
  <p>Foton bukanlah 'bola kecil' maupun 'gelombang air' klasik; sifatnya baru terdefinisi bersama konteks alat ukur keseluruhan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan interferensi Mach-Zehnder pada Bab 2.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap foton 'mengubah keputusannya di masa lalu' setelah melihat apakah BS2 dipasang atau dilepas.</p>
  </details>
  <details>
  <summary><h3>B. Dualitas gelombang-partikel kuantitatif: ketaksamaan Englert-Greenberger</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan batas komplementaritas kontinu antara pengetahuan jalur (distinguishability D) dan ketajaman pola interferensi (visibilitas V).</p>
  <h4>Poin bahasan</h4>
  <p>Pada interferometer dua jalur dengan detektor jalur tak sempurna, visibilitas pola V = (I_max − I_min)/(I_max + I_min) dan daya beda jalur D = 2P_tebak − 1 memenuhi batas universal V² + D² ≤ 1; untuk keadaan murni berlaku kesamaan V² + D² = 1 [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Visibilitas V ∈ [0, 1]; distinguishability D ∈ [0, 1]; batas Englert-Greenberger V² + D² ≤ 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai V dari tumpang tindih keadaan detektor |⟨d_1|d_2⟩| (untuk lengan seimbang, V = |⟨d_1|d_2⟩|), dan hitung D = √(1 − |⟨d_1|d_2⟩|²). Pastikan jumlah kuadratnya tepat 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika detektor jalur menghasilkan tumpang tindih keadaan |⟨d_1|d_2⟩| = 0,6, maka visibilitas interferensi V = 0,60 dan daya beda jalur D = √(1 − 0,36) = 0,80 — pengamatan sebagian dimungkinkan dengan mengorbankan sebagian interferensi [S4]. Latihan: hitung D bila visibilitas interferensi yang terukur adalah 0,90.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas komplementaritas V² + D² ≤ 1 muncul dari ortogonalitas keadaan detektor di ruang Hilbert, bukan dari prinsip ketidakpastian posisi-momentum ΔxΔp.</p>
  <h4>Keterkaitan</h4>
  <p>Memperumum dikotomi biner 'ada vs tidak ada detektor' di Bab 2.E menjadi skala kontinu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tumpang tindih detektor 0,5 mengurangi visibilitas menjadi nol; visibilitas tetap bernilai 0,5.</p>
  </details>
  <details>
  <summary><h3>C. Penghapus kuantum (quantum eraser) dan pemulihan frinji koinsidensi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa pola interferensi yang lenyap dapat muncul kembali hanya ketika data dikelompokkan berdasarkan hasil ukur detektor penanda.</p>
  <h4>Poin bahasan</h4>
  <p>Bila informasi jalur foton sinyal tersimpan pada polarisasi foton pendamping (idler), sinyal total tidak membentuk interferensi; namun dengan mengukur idler pada basis diagonal (|D⟩, |A⟩) yang menghapus informasi jalur, korelasi koinsidensi menampilkan dua pola frinji saling berlawanan fasa (π) [S2] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Foton sinyal vs idler; basis penghapus |D⟩, |A⟩; dua sub-pola frinji komplementer R_+ dan R_−.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan kedua sub-pola koinsidensi: P_total(x) = P(x, D) + P(x, A) = ½[1 + cos φ(x)] + ½[1 − cos φ(x)] = 1 (datar tanpa frinji!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada eksperimen Kim et al. (2000) menggunakan kristal konversi turun parametrik spontan (SPDC), detektor sinyal yang berada jauh lebih dekat menerima foton duluan; pengelompokan pasca-kejadian berdasarkan klik D₁/D₂ memunculkan frinji komplementer jernih tanpa melanggar kausalitas [S4]. Latihan: jelaskan mengapa tanpa melihat daftar klik idler, pola frinji sama sekali tidak tampak di layar sinyal.</p>
  <h4>Batas Cakupan</h4>
  <p>Penghapus kuantum tidak dapat digunakan untuk komunikasi lebih cepat dari cahaya maupun perubahan sejarah fisik di layar detektor sinyal.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan secara operasional perbedaan antara campuran tak terpisahkan dan sub-ensembel terbelit (Bab 5.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan bahwa penghapusan informasi jalur di kemudian hari 'mengubah kembali' titik jatuh foton yang sudah terekam.</p>
  </details>
  <details>
  <summary><h3>D. Pilihan tertunda keterbelitan (delayed-choice entanglement swapping)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis kasus ketika dua foton yang tidak pernah berinteraksi menjadi terbelit berdasarkan keputusan pengukuran pasangan mereka di kemudian hari.</p>
  <h4>Poin bahasan</h4>
  <p>Pada empat foton terbelit dua pasang (1–2 dan 3–4), melakukan pengukuran basis Bell pada foton 2 dan 3 memproyeksikan pasangan jauh 1–4 ke salah satu keadaan Bell; bila pengukuran Bell pada 2–3 dilakukan setelah foton 1–4 selesai terdeteksi, korelasi 1–4 tetap terbagi menjadi empat sub-ensembel Bell [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Proyektor basis Bell |Φ±⟩, |Ψ±⟩; empat sub-ensembel korelasi; larangan pensinyalan mundur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi bahwa rata-rata atas keempat hasil Bell (tanpa pengelompokan klasik) menghasilkan matriks densitas produk tak terbelit ρ_14 = ½I ⊗ ½I.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: eksperimen Ma et al. (2012) mengonfirmasi bahwa mengacak pilihan pengukuran terpisah vs Bell pada foton 2–3 setelah foton 1–4 terukur tetap menghasilkan korelasi tepat sesuai prediksi kuantum, sebab pengelompokan data bersifat retrospektif murni [S4]. Latihan: hitung berapa jumlah maksimum sub-ensembel korelasi terbelit yang muncul dari dua qubit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak ada perubahan kausal pada foton 1 dan 4; keterbelitan hanya mencerminkan korelasi statistik dalam himpunan data yang disaring.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup potensi salah tafsir atas hubungan antara waktu pengukuran dan keterbelitan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa dua foton tersebut 'saling memberi tahu masa lalu' setelah keputusan pengukuran Bell diambil.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria anti-retrokausalitas dan teorema no-signaling</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan secara matematis mengapa tidak ada operasi lokal pada satu subsistem yang mampu mengubah distribusi peluang marginal subsistem lain.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk sembarang keadaan gabungan ρ_AB dan sembarang pengukuran POVM lengkap {M_k} pada B (Σ M_k = I_B), probabilitas marginal pada A selalu tetap: P(a) = Tr_AB[(E_a ⊗ Σ M_k) ρ_AB] = Tr_A(E_a ρ_A), sehingga tidak bergantung pada kapan atau bagaimana B diukur [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema no-signaling: Tr_B[(I ⊗ M_k) ρ_AB] = tetap bila dijumlahkan atas k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan Σ M_k = I_B ke dalam perhitungan probabilitas marginal A; buktikan bahwa suku M_k menghilang seketika tanpa bergantung pada pilihan basis ukur Bob.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seberapa pun jauh Alice dan Bob terpisah di ruang-waktu, mengganti polarisator Bob dari sumbu z ke sumbu x (bahkan setelah Alice selesai mengukur) tidak menggeser satu persen pun distribusi marginal 50/50 di detektor Alice [S4]. Latihan: periksa apakah teorema no-signaling tetap berlaku jika seseorang memperbolehkan penyalinan kuantum sempurna (cloning).</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema no-signaling melarang pengiriman pesan instan, namun tidak melarang adanya korelasi nonlokal yang melanggar batas Bell (Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan matematis utama untuk membedakan korelasi kuantum dari komunikasi kausal.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira efek pengukuran pada satu partikel terbelit menciptakan sinyal yang bisa langsung dibaca oleh penerima tanpa kanal klasik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pengukuran Umum: POVM, Instrumen Kuantum, dan Teorema Naimark</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas pengukuran proyektif ideal (PVM) ke kerangka matematika paling umum dalam fisika kuantum modern: Positive Operator-Valued Measure (POVM).</p>
  <details>
  <summary><h3>A. Definisi POVM {Ê_k}, syarat positivitas, dan kelengkapan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan himpunan operator efek paling umum yang dapat menghasilkan distribusi probabilitas pengukuran yang sah.</p>
  <h4>Poin bahasan</h4>
  <p>Suatu POVM terdiri atas himpunan operator {Ê_k} yang memenuhi (1) Hermit dan semi-definit positif (Ê_k ≥ 0) serta (2) resolusi identitas Σ_k Ê_k = Î; berbeda dari PVM, elemen POVM tidak wajib saling ortogonal maupun berupa proyektor (Ê_k² ≠ Ê_k) [S4] [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator efek Ê_k; probabilitas P(k) = Tr(Ê_k ρ̂); jumlah elemen POVM dapat melebihi dimensi ruang Hilbert d.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kelayakan POVM: pastikan setiap nilai eigen dari tiap Ê_k tidak negatif (≥ 0) dan penjumlahan matriks Σ Ê_k tepat sama dengan matriks identitas Î.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: POVM trine di ruang qubit (d = 2) terdiri atas 3 vektor simetris terpisah 120° di bidang x-z dengan Ê_k = (2/3)|ψ_k⟩⟨ψ_k|; jumlah ketiganya tepat Î meskipun hanya ada 2 dimensi ruang [S4]. Latihan: buktikan bahwa tiap elemen trine tidak idempoten (Ê_k² ≠ Ê_k).</p>
  <h4>Batas Cakupan</h4>
  <p>POVM hanya mengatur statistik probabilitas hasil ukur P(k); untuk menentukan keadaan pasca-pengukuran diperlukan definisi operator Kraus (Bab 11.C).</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan generalisasi langsung aturan Born proyektif pada Bab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jumlah hasil pengukuran yang mungkin dari sebuah qubit maksimal hanya dua.</p>
  </details>
  <details>
  <summary><h3>B. Keunggulan operasional POVM: diskriminasi keadaan tak ortogonal (USD)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa pengukuran POVM mampu membedakan keadaan kuantum tak ortogonal secara pasti sesekali tanpa salah tebak.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk dua keadaan tak ortogonal |ψ₁⟩ dan |ψ₂⟩ (⟨ψ₁|ψ₂⟩ = s ≠ 0), tidak ada pengukuran proyektif yang dapat mengidentifikasi keduanya tanpa galat; namun POVM tiga hasil (1, 2, 'tak pasti') membolehkan diskriminasi tak ambigu (Unambiguous State Discrimination) dengan peluang sukses maksimum Ivanovic-Dieks-Peres P_sukses = 1 − |s| [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas Ivanovic-Dieks-Peres P_IDP = 1 − |⟨ψ₁|ψ₂⟩|; elemen ketiga Ê_0 untuk hasil 'tak pasti'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan Ê_1 ∝ (I − |ψ₂⟩⟨ψ₂|) sehingga ⟨ψ₂|Ê_1|ψ₂⟩ = 0 (mustahil salah tebak!), Ê_2 ∝ (I − |ψ₁⟩⟨ψ₁|), dan Ê_0 = I − Ê_1 − Ê_2 ≥ 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk |0⟩ dan |+⟩ = (|0⟩+|1⟩)/√2, tumpang tindih |s| = 1/√2 ≈ 0,707, sehingga batas maksimum identifikasi 100% pasti adalah P_sukses = 1 − 0,707 = 29,3% (dengan peluang tak pasti 70,7%) [S4]. Latihan: hitung peluang sukses USD maksimum bila kedua keadaan terpisah sudut 60° di bola Bloch (|s| = √3/2).</p>
  <h4>Batas Cakupan</h4>
  <p>Bila ingin meminimalkan rata-rata galat tanpa hasil 'tak pasti', batas optimal ditentukan oleh batas Helstrom (bukan IDP).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi praktis utama penggunaan POVM dalam optik kuantum dan komunikasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan dua keadaan tak ortogonal tidak pernah bisa diidentifikasi secara bebas galat pada satu salinan tunggal (sebetulnya bisa sesekali dengan mengorbankan hasil 'tak pasti').</p>
  </details>
  <details>
  <summary><h3>C. Instrumen kuantum, operator Kraus M̂_k, dan pembaruan keadaan umum</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan hukum perubahan matriks densitas ρ̂ setelah mendapatkan hasil k pada pengukuran umum yang menyertakan kehilangan atau derau.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap pengukuran umum dapat ditulis lewat operator Kraus {M̂_k} sedemikian sehingga Ê_k = M̂_k† M̂_k dan Σ M̂_k† M̂_k = Î; probabilitasnya P(k) = Tr(M̂_k ρ̂ M̂_k†), dan keadaan pasca-pengukuran selektif adalah ρ̂' = (M̂_k ρ̂ M̂_k†) / P(k) [S4] [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator Kraus M̂_k; peta positif lengkap (CPTP map) ε(ρ̂) = Σ M̂_k ρ̂ M̂_k†; dekomposisi polar M̂_k = U_k √Ê_k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa dekomposisi Kraus tidak unik: mengalikan {M̂_k} dengan operator uniter lokal U_k di kiri menghasilkan POVM Ê_k yang identik tetapi keadaan pasca-pengukuran ρ̂' berbeda (efek umpan balik).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada detektor foton ber-efisiensi η kurang dari 1, hasil 'tidak klik' memiliki dua operator Kraus: M̂_0 = |0⟩⟨0| + √(1−η)|1⟩⟨1| dan efek kehilangan tanpa mengubah peluang di |0⟩ [S5]. Latihan: buktikan bahwa jika M̂_k = P̂_k (proyektor ortogonal), maka pembaruan Kraus tepat tereduksi menjadi aturan Lüders (Bab 5.B).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk pengukuran dengan efisiensi tak sempurna (η lebih kecil dari 1), diperlukan penjumlahan atas hasil yang tak teramati sehingga keadaan murni dapat berubah menjadi campuran.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan alat komputasi utama untuk pelacakan lintasan kuantum kontinu pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap operator √Ê_k adalah satu-satunya kemungkinan operator Kraus yang sah bagi sebuah POVM.</p>
  </details>
  <details>
  <summary><h3>D. Teorema dilasi Naimark: realisasi POVM sebagai PVM di ruang lebih besar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap pengukuran POVM selalu dapat diwujudkan di laboratorium dengan memasangkan sistem ke sistem bantu (ancilla) lalu melakukan PVM biasa.</p>
  <h4>Poin bahasan</h4>
  <p>Teorema Naimark menjamin adanya ruang Hilbert tambahan H_A (ancilla) berkeadaan awal |0⟩_A dan interaksi uniter Û pada H_S ⊗ H_A sehingga melakukan pengukuran proyektif biasa P̂_k pada ancilla menghasilkan statistik persis Tr(Ê_k ρ_S) pada sistem utama [S4] [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang gabungan H_S ⊗ H_A; isometri V = Σ M̂_k ⊗ |k⟩_A; verifikasi V†V = Î_S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konstruksi matriks isometri blok-kolom dari {M̂_k} dan lengkapi menjadi matriks uniter penuh Û; evolusikan |ψ_S⟩|0⟩_A dengan Û lalu ukur ancilla pada basis ortonormal {|k⟩_A}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: POVM trine 3-hasil pada satu qubit dapat direalisasikan secara tepat di laboratorium optik dengan mengaitkan polarisasi foton ke satu qubit lintasan/ancilla (total ruang 4-D), lalu melakukan pengukuran proyektif 3-saluran pada ruang yang diperluas tersebut [S4]. Latihan: hitung dimensi minimum ruang ancilla untuk mewujudkan POVM 4-hasil pada qubit (d_S = 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Secara fisis, teorema Naimark menegaskan bahwa POVM bukanlah hukum kuantum baru melainkan manifestasi pengukuran proyektif tidak langsung pada subsistem terbuka.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara elegan model kopling von Neumann (Bab 4.A) dengan kerangka abstrak POVM.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira keberadaan elemen POVM non-ortogonal melanggar postulat Hermitisitas von Neumann.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran tak tajam (unsharp) dan trade-off informasi versus gangguan (Fuchs-Peres)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengkuantifikasi hubungan mendasar bahwa memperoleh sedikit informasi mengenai keadaan tak diketahui selalu menimbulkan gangguan minimum tertentu.</p>
  <h4>Poin bahasan</h4>
  <p>Dalam kerangka instrumen kuantum, kekuatan pengukuran dapat disetel kontinu antara nol (tanpa informasi, tanpa gangguan) hingga penuh (proyektif, informasi maksimal, gangguan maksimal); untuk himpunan keadaan acak pada bola Bloch, kenaikan perolehan informasi selalu dibarengi penurunan fidelitas pasca-pengukuran [S4] [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perolehan informasi (information gain) G; fidelitas gangguan F = ⟨ψ|ρ̂'|ψ⟩; parameter kekuatan pengukuran θ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pengukuran lemah Gaussian berparameter σ, informasi dan gangguan masing-masing berubah secara halus terhadap rasio λ/σ, memberi akses terhadap dinamika kuantum sebelum keruntuhan penuh terjadi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam pengukuran qubit ber-kekuatan variabel dengan M̂_+ = cos(θ)|0⟩⟨0| + sin(θ)|1⟩⟨1|, sudut θ = π/4 adalah tanpa pengukuran (F = 1, G = 0), sedangkan θ = 0 adalah pengukuran proyektif penuh (F terendah, G tertinggi) [S5]. Latihan: hitung probabilitas hasil + jika qubit awal berada di |+⟩ dan θ = π/6.</p>
  <h4>Batas Cakupan</h4>
  <p>Trade-off informasi-gangguan hanya berlaku bagi keadaan yang tidak diketahui; jika pengamat sudah mengetahui basis eigennya, pengukuran tak mengganggu selalu dimungkinkan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan langsung menuju teori pengukuran lemah Aharonov (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka dapat mengekstrak informasi penuh sebuah keadaan kuantum tunggal tanpa mengubah keadaannya sama sekali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pengukuran Lemah, Nilai Lemah Aharonov, dan Amplifikasi Sinyal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pengukuran lemah dengan pra- dan pasca-seleksi (AAV) yang menghasilkan nilai lemah anomali di luar spektrum eigen tanpa melanggar teori kuantum.</p>
  <details>
  <summary><h3>A. Definisi nilai lemah A_w = ⟨ψ_f|Â|ψ_i⟩ / ⟨ψ_f|ψ_i⟩ (Aharonov-Albert-Vaidman 1988)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan pergeseran rata-rata posisi jarum pengukur ketika kopling sangat lemah dan ensembel disaring berdasarkan keadaan awal dan akhir.</p>
  <h4>Poin bahasan</h4>
  <p>Ketika sistem disiapkan di |ψ_i⟩, berinteraksi sangat lemah dengan jarum Gaussian via Û ≈ 1 − i λ Â P̂_M / ħ, lalu dipasca-seleksi pada |ψ_f⟩ (hampir ortogonal terhadap |ψ_i⟩), jarum tetap berbentuk Gaussian tetapi bergeser sebesar λ Re(A_w) dalam posisi dan proportional Im(A_w) dalam momentum [S4] [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai lemah kompleks A_w = ⟨ψ_f|Â|ψ_i⟩ / ⟨ψ_f|ψ_i⟩; pra-seleksi |ψ_i⟩; pasca-seleksi |ψ_f⟩.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi bagian riil dan imajiner A_w: Re(A_w) menggeser posisi rata-rata jarum ⟨q⟩ = λ Re(A_w), sedangkan Im(A_w) menggeser momentum rata-rata jarum ⟨p⟩ = 2 λ Im(A_w) (Δp₀)² / ħ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada spin-½ dengan |ψ_i⟩ = cos(θ)|+x⟩ + sin(θ)|−x⟩, Â = σ_z, dan |ψ_f⟩ = |+x⟩, nilai lemah σ_x? Untuk Â = σ_z, |ψ_i⟩ = |+x⟩ dan |ψ_f⟩ = cos(ε)|−x⟩ + sin(ε)|+x⟩ (ε sangat kecil), maka (σ_x)_w = ⟨ψ_f|σ_x|ψ_i⟩/⟨ψ_f|ψ_i⟩ = 1; atau untuk |ψ_i⟩ = |+z⟩, |ψ_f⟩ = sin(α)|−z⟩ + cos(α)|+z⟩ dengan Â = σ_x memberi (σ_x)_w = tan(α), yang bernilai +100 saat α ≈ 89,4° [S4]. Latihan: hitung nilai lemah (σ_x)_w bila |ψ_i⟩ = |+z⟩ dan |ψ_f⟩ = |+x⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus linear AAV hanya sah pada rezim kopling sangat lemah di mana |λ A_w| lebih kecil daripada lebar awal pointer Δq₀; saat terlalu besar, jarum terpecah menjadi dua puncak.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan penerapan ekstrem rezim tak tajam dari Bab 4.F dan Bab 11.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai lemah anomali (mis. spin = 100) berarti sebuah partikel tunggal benar-benar memiliki nilai eigen spin 100.</p>
  </details>
  <details>
  <summary><h3>B. Interpretasi nilai lemah anomali: interferensi amplitudo vs realitas ontologis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengklarifikasi perdebatan tajam mengenai apakah nilai lemah mencerminkan sifat sejati sistem di antara dua waktu (two-state vector) atau sekadar trik interferensi statistik.</p>
  <h4>Poin bahasan</h4>
  <p>Kelompok TSVF (Aharonov-Vaidman) memandang A_w sebagai elemen fisik nyata dari pasangan vektor keadaan maju dan mundur; pandangan konservatif menunjukkan A_w muncul murni akibat superposisi dan interferensi destruktif puncak jarum pasca-seleksi yang membuang sebagian besar data (peluang pasca-seleksi P_post = |⟨ψ_f|ψ_i⟩|²) [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Formalisme Vektor Dua-Keadaan (TSVF); probabilitas pasca-seleksi P_post = |⟨ψ_f|ψ_i⟩|².</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kompensasi statistik: semakin besar nilai amplifikasi |A_w| ∝ 1/|⟨ψ_f|ψ_i⟩|, semakin kecil fraksi data yang lolos seleksi |⟨ψ_f|ψ_i⟩|² sehingga informasi Fisher total per foton awal tidak pernah melampaui batas kuantum standar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk mencapai (σ_x)_w = 10 pada spin-½, peluang pasca-seleksi jatuh menjadi sekitar sin²(5,7°) ≈ 1%, artinya 99% foton dibuang untuk membesarkan pergeseran 1% foton sisa [S4]. Latihan: tunjukkan secara aljabar mengapa rata-rata berbobot Σ P(f) Re(A_w) atas seluruh basis |ψ_f⟩ lengkap tepat kembali menjadi nilai harapan biasa ⟨ψ_i|Â|ψ_i⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Hingga saat ini kedua interpretasi (TSVF vs interferensi jarum) menghasilkan prediksi statistik identik 100% di seluruh eksperimen.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara elegan post-selection dengan aturan Bayes kuantum.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa 99% foton dibuang pada pasca-seleksi dan mengklaim amplifikasi lemah menciptakan informasi dari ketiadaan.</p>
  </details>
  <details>
  <summary><h3>C. Amplifikasi nilai lemah (Weak-Value Amplification / WVA) dalam metrologi optik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa membuang sebagian besar foton justru sangat menguntungkan secara praktis ketika detektor dibatasi derau teknis sistematis.</p>
  <h4>Poin bahasan</h4>
  <p>Meskipun tidak mengalahkan batas derau tembakan foton (shot noise) ideal, WVA memperbesar sinyal defleksi atau pergeseran fasa secara optik sebelum mengenai detektor sehingga meredam dampak derau teknis (seperti getaran cermin atau saturasi piksel CCD) [S4] [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran berkas teramplifikasi Δx_WVA = A_w Δx_0; batas saturasi detektor CCD; efek Spin Hall Cahaya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan konfigurasi polarisator hampir silang (sudut ε kecil) di sekitar kristal bias atau interferometer Sagnac; optimalkan ε agar pergeseran WVA berada di atas lantai derau teknis tanpa menghabiskan seluruh intensitas cahaya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hosten dan Kwiat (2008) memakai amplifikasi nilai lemah dengan faktor ~10.000 kali untuk mendeteksi Spin Hall Effect of Light sebesar ~0,1 nm (kurang dari diameter atom!) pada pantulan kaca-udara menggunakan berkas laser biasa [S4]. Latihan: jelaskan mengapa menaikkan daya laser tidak selalu menyelesaikan masalah jika detektor mengalami saturasi elektron.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada eksperimen ideal bebas derau teknis di mana setiap foton dihitung sempurna, pengukuran standar tanpa pasca-seleksi tetap memberi rasio SNR optimal.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan salah satu aplikasi teknologi nyata paling terkenal dari teori pengukuran kuantum modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim WVA menembus batas Heisenberg fundamental bagi sistem berenergi dan jumlah foton total tetap.</p>
  </details>
  <details>
  <summary><h3>D. Tomografi langsung fungsi gelombang (direct wavefunction measurement)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan metode Lundeen et al. (2011) untuk membaca langsung bagian riil dan imajiner ψ(x) lewat pengukuran lemah posisi diikuti pasca-seleksi momentum.</p>
  <h4>Poin bahasan</h4>
  <p>Dengan mengukur proyektor posisi |x⟩⟨x| secara lemah pada keadaan awal |ψ⟩ dan melakukan pasca-seleksi pada momentum p = 0 (|p=0⟩), nilai lemahnya tepat sebanding dengan fungsi gelombang: ⟨|x⟩⟨x|⟩_w = ψ(x) / ψ̃(0), sehingga amplitudo dan fasa terbaca langsung tanpa pemodelan balik tomografi berat [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai lemah proyektor posisi ⟨Π̂_x⟩_w = ⟨p=0|x⟩⟨x|ψ⟩ / ⟨p=0|ψ⟩ ∝ ψ(x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Atur detektor lemah posisi (rotasi polarisasi kecil pada celah x), saring foton yang jatuh di titik fokus lensa Fourier (p = 0), lalu ukur rata-rata komponen polarisasi linear (Re ψ) dan sirkular (Im ψ).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lundeen et al. (2011) mendemonstrasikan pembacaan langsung profil fasa dan amplitudo berkas foton tunggal sepanjang sumbu melintang x secara akurat dibandingkan model difraksi klasik [S4]. Latihan: sebutkan perbedaan konseptual metode ini dari tomografi matriks densitas standar (Bab 17.A).</p>
  <h4>Batas Cakupan</h4>
  <p>Metode ini sangat sensitif terhadap koreksi orde kedua apabila kekuatan kopling rotasi polarisasi terlalu besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara langsung nilai lemah abstrak (Bab 12.A) dengan pengukuran operasional fungsi gelombang (Bab 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap fungsi gelombang telah menjadi observabel Hermit klasik tunggal; pembacaan tetap memerlukan pengumpulan ensembel identik.</p>
  </details>
  <details>
  <summary><h3>E. Paradoks tiga kotak (Three-Box Paradox) dan konteks pra/pasca-seleksi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis paradoks Aharonov-Vaidman yang memprediksi partikel berada dengan peluang 100% di Kotak A DAN 100% di Kotak B saat diuji terpisah.</p>
  <h4>Poin bahasan</h4>
  <p>Partikel disiapkan di |ψ_i⟩ = (|A⟩ + |B⟩ + |C⟩)/√3 dan dipasca-seleksi di |ψ_f⟩ = (|A⟩ + |B⟩ − |C⟩)/√3; jika dibuka Kotak A saja (aturan ABL), partikel pasti di A (P = 100%); jika dibuka Kotak B saja, partikel pasti di B (P = 100%); namun bila kedua kotak A dan B dibuka serentak, salah satu kosong dan nilai lemah kotak C bernilai negatif (−1) [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan Aharonov-Bergmann-Lebowitz (ABL): P(a_k | i, f) = |⟨f|P_k|i⟩|² / Σ |⟨f|P_j|i⟩|²; nilai lemah N_C = −1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ⟨f|P_A|i⟩ = 1/3, sedangkan ⟨f|(P_B + P_C)|i⟩ = 1/3 − 1/3 = 0! Maka P(A | i, f) = (1/3)² / [(1/3)² + 0²] = 100%. Lakukan perhitungan simetris untuk Kotak B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada eksperimen foton tiga lintasan (Resch et al., 2004), pengukuran lemah mengonfirmasi nilai okupansi negatif P_C = −1 (dalam arti nilai lemah), selaras dengan ketiadaan paradoks logika asalkan tidak mencampuradukkan dua konteks pengukuran berbeda [S4]. Latihan: hitung nilai lemah jumlah partikel (P_A)_w, (P_B)_w, dan (P_C)_w serta verifikasi jumlah ketiganya tepat sama dengan +1.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai okupansi negatif pada kotak C hanya muncul pada pengukuran lemah pasca-seleksi; pengukuran kuat tunggal tidak pernah menemukan −1 foton.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan keterkaitan erat antara nilai lemah dan sifat kontekstualitas kuantum (Bab 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan aturan ABL sebagai klaim bahwa dua kotak yang diuji terpisah berada dalam satu realitas klasik serentak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pengukuran Kontinu, Lintasan Kuantum, dan Persamaan Master Stokastik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengganti keruntuhan seketika dengan evolusi pemantauan waktu-nyata (real-time quantum trajectories) yang digunakan di laboratorium qubit superkonduktor dan optik modern.</p>
  <details>
  <summary><h3>A. Dari pengukuran lemah diskret menuju batas pemantauan waktu kontinu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan evolusi keadaan kuantum saat sistem berinteraksi dengan rangkaian detektor lemah berdurasi infinitesimal dt → 0.</p>
  <h4>Poin bahasan</h4>
  <p>Dengan membagi waktu menjadi langkah sangat kecil dt dan menerapkan operator Kraus lemah berderau Gaussian pada setiap langkah, perubahan keadaan sistem menjadi persamaan diferensial stokastik (proses Wiener dW) yang bergerak mulus di ruang Hilbert alih-alih melompat kasar [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Langkah infinitesimal dt; inkremen proses Wiener dW (E[dW] = 0, dW² = dt); laju kekuatan ukur k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun operator Kraus lemah M̂(r) = (2k dt / π)^(1/4) exp[−k dt (r − Â)²]; perluas eksponensial hingga orde pertama dalam dt dan dW (aturan kalkulus Itô).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada qubit superkonduktor dalam rongga microwave (readout dispersif), arus foton bocor ke detektor homodin menghasilkan sinyal r(t) = ⟨σ_z⟩ + (1/√(4k)) ξ(t) secara kontinu dalam skala mikrodetik [S5]. Latihan: jelaskan mengapa rata-rata atas seluruh derau dW memulihkan persamaan Lindblad deterministik biasa.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan ini mengandaikan reservoir pengukur bersifat Markovian (tanpa memori waktu korelasi panjang).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara mulus pengukuran lemah Bab 12 dengan dinamika eksperimental qubit nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap lintasan stokastik individu tidak memenuhi fisika nyata; setiap lintasan terverifikasi langsung lewat tomografi real-time.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Master Stokastik (SME) untuk deteksi homodin dan heterodin</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan persamaan evolusi kondisional matriks densitas ρ_c(t) berdasarkan arus keluaran detektor yang terbaca di laboratorium.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk pengukuran homodin kontinu terhadap observabel Hermit Â dengan efisiensi η, SME berbentuk dρ_c = −(i/ħ)[Ĥ, ρ_c] dt + k D[Â]ρ_c dt + √(2ηk) H[Â]ρ_c dW, dengan superoperator disipasi D[Â] dan inovasi pengukuran H[Â]ρ = Âρ + ρÂ† − Tr[(Â+Â†)ρ]ρ [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Superoperator disipasi D[Â]; superoperator pembaruan Bayes H[Â]; efisiensi deteksi η ∈ [0, 1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila efisiensi η = 1 (detektor sempurna), keadaan murni tetap murni di sepanjang lintasan stokastik; bila η = 0 (sinyal dibuang), suku stokastik lenyap dan SME tepat menjadi persamaan master Lindblad biasa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam pengukuran dispersif qubit superkonduktor oleh Murch et al. (2013), melacak sinyal homodin dW secara real-time mampu memprediksi secara tepat posisi vektor Bloch pada setiap waktu dan membuktikan evolusi melengkung mulus menuju kutub |0⟩ atau |1⟩ [S5]. Latihan: hitung besar suku inovasi H[σ_z]ρ ketika qubit sudah berada tepat di keadaan eigen |0⟩ (harus bernilai nol!).</p>
  <h4>Batas Cakupan</h4>
  <p>Jika η kurang dari 1, sebagian informasi bocor ke lingkungan tak teramati sehingga kemurnian keadaan kondisional menurun seiring waktu.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan perumusan matematis paling ketat bagi 'jalannya keruntuhan' secara kontinu.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan aturan Itô (dW² = dt) saat melakukan ekspansi persamaan diferensial stokastik SME.</p>
  </details>
  <details>
  <summary><h3>C. Lompatan kuantum (quantum jumps) dan pelepasan foton tunggal (unraveling)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan dua penguraian berbeda dari persamaan Lindblad yang sama: difusi kontinu homodin vs lompatan diskret foton-hitung.</p>
  <h4>Poin bahasan</h4>
  <p>Saat atom berpendar dipantau oleh pencacah foton tunggal, keadaan kondisional berkembang mulus non-uniter di bawah Hamiltonian efektif Ĥ_eff = Ĥ − (iħγ/2) σ_+σ_- selama tidak ada klik, lalu seketika melompat ke keadaan dasar |g⟩ begitu satu foton terdeteksi (dN = 1) [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Inkremen Poisson dN ∈ {0, 1} (E[dN] = γ ⟨σ_+σ_-⟩ dt); Hamiltonian non-Hermit Ĥ_eff.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa normalisasi keadaan kondisional selama interval tanpa klik: norm menurun sebagai tanda berkurangnya peluang tidak ada foton, sehingga wajib dinormalisasi ulang di setiap langkah dt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: eksperimen Minev et al. (2019) di Yale memantau 'lompatan kuantum' pada atom buatan superkonduktor dengan laju tinggi dan berhasil menangkap proses naik dari keadaan dasar ke tereksitasi yang berlangsung mulus (~4 μs) — bahkan dapat dihentikan di tengah jalan lewat umpan balik [S5]. Latihan: sebutkan mengapa eksperimen tersebut tidak melanggar konsep proyeksi saat pengukuran berlangsung lebih cepat dari waktu evolusi.</p>
  <h4>Batas Cakupan</h4>
  <p>Berbeda dari difusi homodin, penguraian lompatan kuantum lebih cocok untuk deteksi langsung partikel (fotodioda/APD).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara langsung konsep lonjakan Bohr awal (1913) dengan fisika pengukuran modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap lompatan kuantum selalu bersifat instan tak teramati secara waktu; pada sistem tiga tingkat ia dapat ditangkap dan dibalik.</p>
  </details>
  <details>
  <summary><h3>D. Kontrol umpan balik kuantum (quantum feedback) dan pemantapan keadaan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan bagaimana informasi pengukuran kontinu digunakan secara waktu-nyata untuk mengoreksi galat atau menstabilkan superposisi.</p>
  <h4>Poin bahasan</h4>
  <p>Umpan balik kuantum (Wiseman-Milburn) menghubungkan sinyal detektor r(t) langsung ke parameter Hamiltonian pengendali Ĥ_fb = F̂ r(t); dengan rancangan tepat, gangguan acak akibat pengukuran balik (back-action) dapat dibatalkan sebagian sehingga mengunci qubit di keadaan sasaran [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hamiltonian umpan balik Ĥ_fb; keterlambatan loop (latency) τ_fb; target stabilisasi keadaan murni.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan keterlambatan elektronik loop umpan balik τ_fb jauh lebih singkat daripada waktu koherensi T₂ dan skala waktu pengukuran 1/k agar koreksi fasa tetap relevan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: eksperimen Vijay et al. (2012) berhasil menstabilkan osilasi Rabi qubit superkonduktor tanpa henti selama ratusan siklus dengan membaca lintasan pengukuran kontinu dan menyesuaikan amplitudo penggerak microwave secara instan [S5]. Latihan: jelaskan mengapa efisiensi deteksi η rendah menurunkan kualitas stabilisasi umpan balik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran kontinu tanpa henti juga menyuntikkan pemanasan derau bila umpan balik tidak disesuaikan dengan model sistem yang akurat.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup jembatan dari pengamatan pasif menuju kendali aktif (Bab 13.E).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira umpan balik kuantum dapat mengatasi segala tingkat kehilangan informasi lingkungan; ia tetap dibatasi efisiensi η.</p>
  </details>
  <details>
  <summary><h3>E. Pemisahan ontologi vs epistemologi pada lintasan kuantum stokastik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai apakah dua penguraian berbeda (diffusive vs jump) dari persamaan Lindblad yang sama berarti ada dua realitas fisis berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Dua skema pemantauan (detektor homodin vs detektor foton) pada lingkungan yang sama menghasilkan dua lintasan bersyarat berbeda di layar laboratorium, namun rata-rata ensembel tanpa seleksi selalu identik (persamaan Lindblad); ini menegaskan bahwa 'lintasan keruntuhan' terikat erat pada cara lingkungan/instrumen menginterogasi sistem [S4] [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekuivalensi ensembel E[ρ_homodin] = E[ρ_lompatan] = ρ_Lindblad.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai rata-rata dari 1.000 simulasi lompatan kuantum terhadap 1.000 simulasi difusi homodin pada parameter γ sama: kedua kurva ekspektasi ⟨σ_z(t)⟩ bertemu tepat di satu garis Lindblad.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah atom yang memancarkan foton ke ruang kosong tampak melompat jika ditangkap detektor APD, tetapi tampak berdifusi kontinu bila dicampur dengan osilator lokal di detektor homodin — keduanya sah karena keduanya adalah kondisi informasi pengamat berbeda [S5]. Latihan: diskusikan apakah hal ini mendukung atau menentang teori keruntuhan objektif mandiri (Bab 15).</p>
  <h4>Batas Cakupan</h4>
  <p>Debat ontologis ini menjadi titik pisah penting antara teori pengukuran instrumen standar dan model kolaps fisik GRW/CSL.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan teorema no-go ontologis pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan persamaan Lindblad memilih secara unik satu mekanisme lompatan atau difusi mikroskopis tanpa mengetahui jenis detektor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Kontekstualitas Kuantum (Kochen-Specker) dan Teorema PBR</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas dua teorema no-go fundamental pasca-von Neumann mengenai apakah nilai pengukuran sudah ada sebelumnya dan apakah fungsi gelombang bersifat nyata secara ontologis.</p>
  <details>
  <summary><h3>A. Teorema Gleason (1957): asal unik aturan Born dari non-kontekstualitas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa untuk ruang Hilbert berdimensi d ≥ 3, aturan probabilitas Born Tr(P̂ ρ̂) adalah satu-satunya fungsi peluang yang konsisten.</p>
  <h4>Poin bahasan</h4>
  <p>Teorema Gleason menyatakan bahwa setiap ukuran probabilitas non-kontekstual (tidak bergantung pada basis pengukuran lain yang komutatif) pada proyektor ruang Hilbert berdimensi d ≥ 3 wajib berbentuk μ(P̂) = Tr(P̂ ρ̂) untuk suatu operator densitas ρ̂ unik [S3] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat additivitas orthogonal Σ μ(P̂_i) = 1; syarat dimensi d ≥ 3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji mengapa bukti Gleason gagal di dimensi d = 2 (qubit): pada bola Bloch terdapat banyak pembobotan non-Born (seperti aturan tanda) yang tetap aditif pada pasangan ortogonal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: upaya merancang alternatif aturan Born seperti P = |c_n|^4 gagal karena tidak aditif pada jumlah proyektor ortogonal; untuk d ≥ 3, teorema Gleason menutup seluruh kemungkinan variasi fungsi peluang non-kontekstual [S4]. Latihan: sebutkan syarat fisis apa yang dilonggarkan oleh teorema Busch (generalization untuk POVM) agar berlaku pula bagi d = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Gleason mengandaikan non-kontekstualitas pengukuran; teori seperti QBism melemahkan syarat ini lewat aksioma POVM.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat fondasi aturan Born Bab 1.C dari sekadar postulat menjadi konsekuensi struktur geometri ruang Hilbert.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira teorema Gleason membuktikan ketidakmungkinan semua variabel tersembunyi tanpa asumsi non-kontekstualitas.</p>
  </details>
  <details>
  <summary><h3>B. Teorema Kochen-Specker (1967): mustahilnya pewarnaan nilai non-kontekstual</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa pada ruang dimensi d ≥ 3, tidak mungkin memberikan nilai pasti 0 atau 1 pada semua proyektor sebelum pengukuran dilakukan.</p>
  <h4>Poin bahasan</h4>
  <p>Dalam sistem qutrit (d = 3) atau dua qubit (d = 4), Kochen-Specker mengonstruksi himpunan berhingga sinar vektor (awalnya 117 vektor, kemudian disederhanakan menjadi 18 vektor di d = 4 oleh Cabello et al.) yang mustahil diberi warna pasti '1' (tepat satu per basis ortogonal) tanpa memicu kontradiksi aritmetika [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan Cabello 18-vektor (d = 4, 9 basis ortogonal); warna {0, 1} per proyektor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan argumen paritas Cabello 18-vektor: setiap vektor muncul tepat pada 2 basis ortogonal (sehingga total nilai '1' harus genap), tetapi ada 9 basis ortogonal (masing-masing wajib menyumbang satu nilai '1', total 9 — ganjil!). Genap ≠ Ganjil: kontradiksi!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: persegi ajaib Peres-Mermin (d = 4, matriks 3×3 dari operator Pauli dua qubit) membuktikan kontekstualitas dalam hanya 9 operator: hasil kali 3 baris masing-masing +I dan 2 kolom pertama +I, tetapi kolom ketiga −I — mustahil diisi angka klasik ±1 [S4]. Latihan: gambarkan tabel 3×3 Peres-Mermin dan hitung produk semua baris versus semua kolom.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Kochen-Specker melarang variabel tersembunyi non-kontekstual, namun tidak melarang variabel tersembunyi kontekstual seperti Mekanika Bohmian (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Berbeda dari Teorema Bell (Buku 03), kontekstualitas Kochen-Specker bahkan berlaku pada satu sistem tunggal tanpa keterbelitan spasial.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira hasil pengukuran kuantum hanya sekadar 'membaca sifat klasik yang sudah diam-diam tercatat sebelumnya di dalam partikel'.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan konseptual: Bell (nonlokalitas) vs Kochen-Specker (kontekstualitas)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memisahkan secara jernih domain aplikasi, syarat ruang-waktu, dan implikasi ontologis kedua teorema no-go terbesar mekanika kuantum.</p>
  <h4>Poin bahasan</h4>
  <p>Teorema Bell menuntut dua sistem terpisah ruang-waktu (asumsi lokalitas) untuk menggugurkan realisme lokal; Kochen-Specker berlaku pada satu sistem tunggal berdimensi d ≥ 3 (asumsi non-kontekstualitas) untuk menggugurkan nilai pra-ada independen konteks pengukuran [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas lokalitas ruang-waktu (Bell) vs independensi pasangan komutatif (KS); uji KCBS pada qutrit tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan syarat minimum dimensi: Bell membutuhkan minimal 2 qubit (total d = 4), sedangkan Kochen-Specker sudah muncul di 1 qutrit (d = 3) lewat ketaksamaan KCBS (5 observabel melingkar dengan batas klasik 2 vs kuantum √5 ≈ 2,236).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: eksperimen ion terperangkap tunggal (Kirchmair et al., 2009) menguji persegi ajaib Peres-Mermin dan memperoleh nilai korelasi ~5,46 (jauh melampaui batas klasik non-kontekstual 4), membuktikan kontekstualitas pada sistem individu [S4]. Latihan: identifikasi apakah ketaksamaan KCBS memerlukan kondisi pemisahan kausal relativistik (spacelike).</p>
  <h4>Batas Cakupan</h4>
  <p>Uji eksperimental kontekstualitas rentan terhadap celah 'ketidakcocokan pengukuran' (compatibility loophole) karena dua alat ukur berurutan tidak pernah 100% ideal komutatif.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas cakupan tegas antara buku ini dan Buku 03 (Teorema Bell dan Nonlokalitas Kuantum).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan kontekstualitas dengan pelanggaran kausalitas ruang-waktu; keduanya adalah properti berbeda.</p>
  </details>
  <details>
  <summary><h3>D. Teorema Pusey-Barrett-Rudolph (PBR 2012): ψ-ontik vs ψ-epistemik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan argumen matematis yang menantang pandangan bahwa fungsi gelombang |ψ⟩ hanyalah representasi pengetahuan pengamat belaka.</p>
  <h4>Poin bahasan</h4>
  <p>Dalam kerangka model ontologis Harrigan-Spekkens, jika |ψ⟩ bersifat epistemik (distribusi peluang tumpang tindih atas keadaan fisik λ yang sama), maka persiapan independen dua sistem |ψ₁⟩ ⊗ |ψ₂⟩ dapat memiliki irisan λ yang kemudian memicu hasil ukur dengan probabilitas terlarang menurut mekanika kuantum; teorema PBR menyimpulkan |ψ⟩ wajib bersifat ontik [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keadaan ontik λ; model ψ-ontik (tak tumpang tindih) vs ψ-epistemik (tumpang tindih); asumsi Preparation Independence.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji dua keadaan |0⟩ dan |+⟩: siapkan dua salinan bebas; dengan konstruksi pengukuran terbelit 4-hasil PBR, masing-masing dari 4 hasil memiliki probabilitas tepat nol untuk salah satu pasangan masukan — mustahil bila terdapat irisan λ bersama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: apabila seseorang menganggap dua distribusi probabilitas klasik bagi |0⟩ dan |+⟩ memiliki irisan λ dengan peluang q positif, maka pada pasangan bebas terdapat peluang q² terjadinya hasil ukur terlarang — bertentangan langsung dengan hukum Born [S4]. Latihan: sebutkan asumsi utama PBR (Preparation Independence) yang diserang oleh pendukung model ψ-epistemik.</p>
  <h4>Batas Cakupan</h4>
  <p>PBR mengandaikan bahwa dua perangkat laboratorium independen menyiapkan keadaan ontik λ secara tak berkorelasi (asumsi kemandirian persiapan).</p>
  <h4>Keterkaitan</h4>
  <p>Membawa kita menuju pembahasan apakah keruntuhan |ψ⟩ bersifat fisik nyata (Bab 15).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira teorema PBR membuktikan bahwa |ψ⟩ adalah objek tiga dimensi fisik seperti bola biliar; |ψ⟩ tinggal di ruang konfigurasi 3N-dimensi.</p>
  </details>
  <details>
  <summary><h3>E. Konsekuensi teorema no-go bagi arsitektur teori pengukuran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyintesis dampak gabungan Gleason, Kochen-Specker, dan PBR terhadap apa yang boleh dan tidak boleh diklaim dalam buku teks fisika.</p>
  <h4>Poin bahasan</h4>
  <p>Ketiga teorema mempersempit secara drastis ruang gerak teori alternatif: (1) aturan Born unik secara geometris; (2) hasil ukur diciptakan bersama konteks aparat; dan (3) bila persiapan independen berlaku, fungsi gelombang merepresentasikan entitas realitas, bukan ketidaktahuan klasik belaka [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta pembatasan: Non-kontekstualitas → gugur (KS); ψ-epistemik naif → gugur (PBR); Modifikasi Born → gugur (Gleason).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel keputusan 3×3: centang asumsi mana yang dikorbankan oleh setiap pendekatan (pengukuran standar, kolaps objektif, variabel tersembunyi, atau interpretasi informasional).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: teori keruntuhan objektif (Bab 15) selaras sepenuhnya dengan PBR (ψ-ontik) dan menerima penciptaan hasil kontekstual secara stokastik saat pengukuran berlangsung [S4]. Latihan: identifikasi satu asumsi yang dilepas oleh Mekanika Bohmian agar lolos dari teorema Kochen-Specker.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak ada satu pun teorema no-go yang sepenuhnya kebal dari pelepasan asumsi tersembunyi (seperti kebebasan memilih atau kemandirian persiapan).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kerangka matematis no-go sebelum membedah solusi modifikasi fisis di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu teorema no-go sebagai bukti tunggal mutlak yang melenyapkan seluruh perdebatan interpretatif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Model Keruntuhan Objektif: GRW, CSL, dan Hipotesis Gravitasi Diósi-Penrose</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pendekatan radikal yang memodifikasi persamaan Schrödinger dengan menambah mekanisme pelokalan stokastik nyata agar satu hasil tunggal muncul secara fisis.</p>
  <details>
  <summary><h3>A. Model GRW (Ghirardi-Rimini-Weber 1986): lompatan lokalisasi spontan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana melokalisasi satu partikel acak setiap ratusan juta tahun secara otomatis meruntuhkan objek makroskopis dalam hitungan nanodetik.</p>
  <h4>Poin bahasan</h4>
  <p>GRW mengusulkan bahwa setiap partikel secara independen mengalami peristiwa lokalisasi Gaussian acak (lebar r_C ≈ 10⁻⁷ m) dengan laju sangat kecil λ_GRW ≈ 10⁻¹⁶ s⁻¹ (satu kali per ~300 juta tahun); namun pada benda makroskopis dengan N ≈ 10²³ partikel terbelit posisi, satu lompatan pada satu partikel langsung meruntuhkan seluruh benda dengan laju efektif N · λ_GRW ≈ 10⁷ s⁻¹ [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju kolaps mikroskopis λ_GRW ≈ 10⁻¹⁶ s⁻¹; jari-jari lokalisasi r_C ≈ 10⁻⁷ m; laju makroskopis N λ_GRW.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung laju pelokalan total benda kaku bermassa makroskopis: τ_kolaps ≈ 1 / (N λ_GRW). Verifikasi bahwa sistem mikroskopis (N = 1) tetap bebas melompat dan mematuhi Schrödinger selama jutaan tahun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk partikel tunggal (N = 1), waktu rata-rata antar-kolaps adalah 10¹⁶ s (~300 juta tahun); untuk kucing atau jarum penunjuk makroskopis (N ≈ 10²³), kolaps terjadi dalam τ ≈ 10⁻⁷ detik (100 nanodetik) — menyelesaikan masalah pengukuran secara fisis! [S4]. Latihan: hitung perkiraan waktu kolaps spontan untuk molekul raksasa dengan N = 10⁶ nukleon.</p>
  <h4>Batas Cakupan</h4>
  <p>Model GRW asli tidak menjaga simetri pertukaran partikel identik (boson/fermion) dan memicu kenaikan energi kinetik sangat kecil (spontaneous heating).</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab langsung dilema Proses 1 vs Proses 2 von Neumann (Bab 1.E) melalui hukum alam baru.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap partikel GRW terus-menerus runtuh tiap detik di skala atom; laju mikroskopisnya sengaja sangat lambat.</p>
  </details>
  <details>
  <summary><h3>B. Model Continuous Spontaneous Localization (CSL)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggantikan lompatan diskret GRW dengan medan derau putih stokastik kontinu yang menjaga simetri fermion dan boson.</p>
  <h4>Poin bahasan</h4>
  <p>CSL memodifikasi persamaan Schrödinger menjadi persamaan diferensial stokastik non-linier yang digerakkan medan derau universal w(x, t) yang terikat pada kerapatan massa m(x); karena bergantung pada operator rapat massa, CSL otomatis mematuhi statistik kuantum partikel identik dan menghasilkan amplifikasi kuadratik untuk gumpalan padat [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua parameter bebas CSL: laju kolaps λ_CSL (s⁻¹) dan panjang korelasi r_C (m); medan derau putih w(x, t).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ketergantungan pada ukuran benda: saat jari-jari benda R lebih kecil dari r_C, seluruh nukleon bertindak koheren sehingga laju kolaps meningkat sebanding N² (bukan hanya N).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: parameter Adler mengusulkan nilai λ_CSL lebih tinggi (~10⁻⁸ s⁻¹ pada r_C = 10⁻⁷ m) agar proses kolaps sudah terjadi di skala bola mata/rodopsin (~10¹⁰ atom), sementara batas bawah GRW tetap di λ ≈ 10⁻¹⁶ s⁻¹ [S4]. Latihan: jelaskan mengapa CSL menghentikan penguapan superposisi tanpa harus memasukkan agen pengamat.</p>
  <h4>Batas Cakupan</h4>
  <p>Keberadaan derau CSL universal secara teoretis menimbulkan pemanasan termal ultra-kecil dan radiasi sinar-X spontan yang kini sedang dibatasi ketat oleh eksperimen bawah tanah (Bab 16.B).</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan versi modern dan paling banyak diuji secara eksperimental dari teori kolaps objektif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan model CSL dengan decoherence biasa; decoherence adalah evolusi uniter bersama lingkungan, sedangkan CSL memodifikasi hukum dasar gerak.</p>
  </details>
  <details>
  <summary><h3>C. Hipotesis keruntuhan gravitasi Diósi-Penrose (DP model)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan argumen Penrose bahwa konflik antara prinsip kesetaraan relativitas umum dan superposisi ruang-waktu memicu keruntuhan gravitasi.</p>
  <h4>Poin bahasan</h4>
  <p>Diósi dan Penrose mengusulkan bahwa superposisi dua distribusi massa berbeda menciptakan ketidakpastian energi-diri gravitasi E_G; menurut prinsip ketidakpastian waktu-energi, superposisi tersebut runtuh secara spontan dalam waktu τ_DP ≈ ħ / E_G tanpa memerlukan parameter bebas baru selain skala potong ukuran nukleus R₀ [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi-diri gravitasi E_G = −G ∫∫ [ρ₁(x)−ρ₂(x)][ρ₁(y)−ρ₂(y)] / |x−y| d³x d³y; waktu kolaps τ_DP = ħ / E_G.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk dua bola bermassa M dan berjari-jari R yang tergeser sedikit sebesar d, estimasi skala energi-diri gravitasi E_G dan hitung waktu kolaps τ_DP = ħ / E_G.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk proton tunggal dalam superposisi, τ_DP melampaui usia alam semesta; untuk butiran debu berdiameter 1 μm (M ≈ 10⁻¹⁵ kg) terpisah selebar diameternya, E_G ≈ 10⁻³² J sehingga τ_DP ≈ ħ/E_G ≈ 10⁻² detik (10 ms) — sangat cepat [S4]. Latihan: hitung perkiraan orde magnitudo τ_DP untuk bola silika bermassa 10⁻¹² kg jika E_G ≈ 10⁻²⁶ J.</p>
  <h4>Batas Cakupan</h4>
  <p>Parameter potong R₀ (radius distribusi massa nukleus) wajib disesuaikan: jika dipilih terlalu kecil (radius inti ~10⁻¹⁵ m), prediksi pemanasan spontan DP sudah disisihkan oleh detektor bawah tanah.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara unik masalah pengukuran dengan batas gravitasi kuantum (Buku 06).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira model Diósi-Penrose adalah teori gravitasi kuantum lengkap; ia hanyalah kriteria fenomenologis waktu keruntuhan.</p>
  </details>
  <details>
  <summary><h3>D. Masalah ekor (tails problem) dan pelanggaran kekekalan energi mikroskopis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi dua tantangan teoretis paling serius yang dihadapi seluruh keluarga model keruntuhan objektif.</p>
  <h4>Poin bahasan</h4>
  <p>Karena fungsi Gaussian lokalisasi GRW/CSL tidak pernah bernilai tepat nol di tak hingga, keadaan pasca-kolaps selalu menyisakan 'ekor' amplitudo sangat kecil pada posisi yang tidak terpilih (tails problem); selain itu, penyempitan paket gelombang terus-menerus menaikkan energi kinetik Δp²/2m (melanggar kekekalan energi ketat kecuali dimodifikasi versi disipatif) [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekor fungsi gelombang (tails) ψ(x) ≠ 0; laju pemanasan energi dE/dt = (3 ħ² λ) / (4 m r_C²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung laju kenaikan suhu akibat pemanasan GRW: untuk massa nukleon m ≈ 1,67 × 10⁻²⁷ kg, r_C = 10⁻⁷ m, dan λ = 10⁻¹⁶ s⁻¹, laju pemanasan hanya ~10⁻¹⁵ K/tahun (tak teramati pada gas biasa).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada eksperimen ultradingin atau kristal germanium kriogenik, versi non-disipatif DP dan CSL kuat mulai dibatasi oleh ketiadaan emisi sinar-X berlebih maupun kenaikan suhu anomali [S4]. Latihan: jelaskan mengapa penambahan suku disipasi (gesekan) pada dCSL menekan kenaikan energi tanpa menghentikan proses kolaps.</p>
  <h4>Batas Cakupan</h4>
  <p>Formulasi relativistik Lorentz-invarian dari model kolaps objektif masih menjadi persoalan terbuka yang sangat sulit dalam fisika teoretis.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan pandangan seimbang antara keberhasilan dan harga fisis model kolaps objektif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan laju pemanasan sangat kecil berarti kekekalan energi tidak perlu diuji di laboratorium.</p>
  </details>
  <details>
  <summary><h3>E. Prediksi pembeda model kolaps terhadap mekanika kuantum standar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan dengan tepat bagaimana model GRW/CSL dapat dibuktikan salah (falsifiable) oleh eksperimen interferometri dan spektroskopi modern.</p>
  <h4>Poin bahasan</h4>
  <p>Berbeda dari banyak interpretasi yang ekuivalen secara empiris, model kolaps objektif memprediksi deviasi terukur: (1) hilangnya visibilitas frinji interferensi pada molekul super berat tanpa adanya decoherence lingkungan; dan (2) munculnya derau getaran Brownian tambahan serta radiasi sinar-X spontan [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ambang massa uji M_uji ≥ 10⁶–10⁸ sma; radiasi spontan Bremsstrahlung dari muatan terakselerasi CSL.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot ruang parameter (λ_CSL, r_C): arsir wilayah yang sudah disisihkan oleh detektor bawah tanah (Gran Sasso), interferometer molekul, dan cantilever AFM; temukan celah parameter yang masih hidup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: eksperimen pemancaran radiasi spontan di bawah tanah Gran Sasso (Donadi et al., 2021) berhasil menyisihkan versi sederhana model Diósi-Penrose dengan parameter potong R₀ kurang dari 0,5 Å dengan keyakinan statistik tinggi [S4]. Latihan: sebutkan perbedaan utama efek hilangnya interferensi akibat kolaps objektif versus akibat tabrakan gas latar belakang.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyisihkan seluruh ruang parameter GRW asli membutuhkan lompatan sensitivitas beberapa orde magnitudo lagi di atas teknologi saat ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke Bab 16 mengenai eksperimen frontier interferometri makroskopis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh pembahasan masalah pengukuran bersifat filosofis murni tanpa konsekuensi eksperimen yang bisa diuji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pengujian Eksperimental Batas Keruntuhan dan Interferometri Makroskopis</h2></summary>
<p><strong>Catatan:</strong> Bab ini meninjau perkembangan laboratorium nyata yang terus mendorong batas massa superposisi kuantum lebih tinggi demi menguji batas sah persamaan Schrödinger.</p>
  <details>
  <summary><h3>A. Interferometri gelombang materi molekul berat (Talbot-Lau / Arndt group)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melacak kemajuan eksperimen interferensi molekul organik besar dari fulerena C₆₀ hingga oligomolekul bermassa lebih dari 25.000 sma.</p>
  <h4>Poin bahasan</h4>
  <p>Dengan menggunakan interferometer Talbot-Lau medan dekat (3 kisi dengan kisi cahaya berdiri), kelompok Markus Arndt di Wina berhasil memperlihatkan pola interferensi de Broglie untuk molekul beranggota ribuan atom meski panjang gelombangnya jauh lebih kecil dari diameter molekul itu sendiri [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang gelombang de Broglie λ_dB = h / (m v); waktu terbang Talbot T_T = d² / λ_dB; massa molekul m (sma).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung λ_dB molekul bermassa 25.000 sma (≈ 4,15 × 10⁻²³ kg) bergerak di kecepatan 100 m/s: λ_dB ≈ 1,6 × 10⁻¹³ m (160 fm — puluhan kali lebih kecil daripada jari-jari inti molekul!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tahun 2019, tim Arndt/Fein berhasil mengamati interferensi molekul oligoporfirin bermassa ~25.000 sma (~2.000 atom) dengan waktu koherensi hampir 10 ms, menaikkan batas pengujian mekanika kuantum makroskopis secara drastis [S4]. Latihan: jelaskan mengapa tekanan vakum ultra-tinggi wajib dipertahankan untuk memisahkan decoherence tabrakan gas dari kolaps CSL.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas massa 25.000 sma masih beberapa orde magnitudo di bawah wilayah sensitif prediksi GRW standar (~10⁸–10¹⁰ sma).</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan realisasi empiris langsung dari batas pemotongan Heisenberg (Bab 4.E).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sebuah molekul harus lebih kecil daripada panjang gelombang de Broglie-nya agar bisa menunjukkan interferensi.</p>
  </details>
  <details>
  <summary><h3>B. Uji non-interferometrik: detektor bawah tanah, cantilever, dan LISA Pathfinder</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memaparkan cara cerdas membatasi parameter kolaps CSL/DP tanpa harus membuat superposisi spasial melalui pengukuran derau gaya ultra-kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Bahkan tanpa superposisi, kolaps CSL menyuntikkan gaya difusi Brownian acak pada osilator mekanik dan menyebabkan elektron bebas memancarkan foton sinar-X; pengukuran lantai derau gaya pada LISA Pathfinder dan detektor germanium kriogenik memasang batas terketat atas laju λ_CSL [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Densitas spektral daya gaya derau S_FF (N²/Hz); pemantauan radiasi sinar-X bawah tanah; batas λ_CSL vs r_C.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan derau gaya termal klasik (4 k_B T γ) terhadap prediksi derau gaya ekstra CSL; setiap ketiadaan kelebihan derau langsung menetapkan batas atas nilai λ_CSL pada panjang korelasi r_C tertentu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: data misi antariksa LISA Pathfinder (2016–2017) pada massa uji emas-platina 2 kg bebas jatuh menghasilkan batas atas paling ketat pada λ_CSL di wilayah panjang korelasi makroskopis (r_C ≈ 10⁻⁶ hingga 10⁻⁴ m), mengesampingkan varian kuat model Adler [S4]. Latihan: sebutkan mengapa eksperimen bawah tanah Gran Sasso memerlukan perisai timbal murni dari radiasi kosmik.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji non-interferometrik tetap bergantung pada asumsi bahwa spektrum derau CSL bersifat putih hingga frekuensi pengukuran.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi batas yang diperoleh dari interferometri langsung (Bab 16.A).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pengujian model keruntuhan objektif hanya mungkin dilakukan dengan eksperimen celah ganda raksasa.</p>
  </details>
  <details>
  <summary><h3>C. Nanopartikel terlevitasi optik (optomekanika) dan pendinginan keadaan dasar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan peta jalan generasi berikutnya menuju superposisi spasial nanopartikel silika padat bermassa 10⁸–10¹⁰ sma.</p>
  <h4>Poin bahasan</h4>
  <p>Dengan mengurung bola kaca silika (diameter ~100–200 nm) di perangkap laser atau magnet dalam vakum ultra-tinggi, pendinginan umpan balik mampu membawa gerak pusat massa ke keadaan dasar kuantum (⟨n⟩ kurang dari 1); pelepasan perangkap sesaat memungkinkan ekspansi fungsi gelombang menuju skala interferensi makroskopis [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi perangkap Ω_m (~100 kHz); bilangan fonon rata-rata ⟨n⟩; waktu koherensi gerak pusat massa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mengamati frinji interferensi nanopartikel bermassa 10⁸ sma, tekan pemanasan rekoil foton laser (laser recoil heating) dengan mematikan perangkap optik selama fase ekspansi bebas (dark interferometry).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada 2020–2021, beberapa tim laboratorium (Delić et al., Magrini et al.) berhasil mendinginkan gerak pusat massa nanopartikel silika ~10⁸ sma di dalam rongga optik hingga bilangan okupansi fonon rata-rata ⟨n⟩ ≈ 0,5 — tonggak penting sebelum penciptaan superposisi spasial penuh [S4]. Latihan: sebutkan peran suhu kriogenik 4 K dalam menekan decoherence radiasi termal benda hitam nanopartikel.</p>
  <h4>Batas Cakupan</h4>
  <p>Pelepasan superposisi penuh untuk partikel 10⁸ sma dalam waktu jatuh bebas menuntut panjang ruang jatuh vakum sangat tinggi atau eksperimen di orbit/gravitasi mikro.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kandidat terkuat abad ke-21 untuk menguji wilayah parameter GRW dan Diósi-Penrose.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira mendinginkan partikel hingga suhu ruang hampa nol mutlak otomatis menghilangkan decoherence internal akibat emisi termal inframerah.</p>
  </details>
  <details>
  <summary><h3>D. Metrik makroskopisitas (ukuran 'kucing' Niven-Nimmrichter-Hornberger)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan ukuran kuantitatif objektif untuk membandingkan seberapa 'makroskopis' sebuah eksperimen superposisi dibandingkan eksperimen lain.</p>
  <h4>Poin bahasan</h4>
  <p>Karena membandingkan massa foton, arus SQUID, dan molekul tidak adil bila hanya memakai jumlah partikel, Nimmrichter dan Hornberger (2013) merumuskan indeks logaritmik makroskopisitas μ = log₁₀(τ / 1 s), yaitu lamanya waktu skala modifikasi kolaps minimal yang sudah berhasil disisihkan oleh eksperimen tersebut [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks makroskopisitas μ (semakin besar semakin menantang kuantum klasik); perbandingan antar-platform.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai μ dari faktor massa total kuadrat (m/m_e)², waktu koherensi t, dan jarak pemisahan superposisi d. Setiap kenaikan +1 pada μ berarti sepuluh kali lipat penguatan batas uji makroskopis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: interferometri fulerena C₆₀ mencapai μ ≈ 8, sedangkan interferometri molekul 25.000 sma mencapai μ ≈ 14; eksperimen superposisi nanopartikel yang direncanakan menargetkan μ ≥ 20 — jauh melampaui nilai atom tunggal [S4]. Latihan: jelaskan mengapa arus superkonduktor SQUID dengan 10⁹ elektron belum otomatis memiliki nilai μ jauh lebih tinggi dari molekul 25.000 sma (karena perpindahan massa efektifnya sangat kecil).</p>
  <h4>Batas Cakupan</h4>
  <p>Berbagai penulis mendefinisikan indeks makroskopisitas berbeda (seperti ukuran Fisher informasi vs Nimmrichter-Hornberger) sesuai sasaran uji.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari klaim sensasionalisme dalam membandingkan ukuran 'kucing Schrödinger' lintas laboratorium (Bab 8.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jumlah elektron yang bergerak pada kawat makroskopis langsung setara dengan jarak perpindahan pusat massa total.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan peran lingkungan (decoherence) vs keruntuhan baru di skala lab</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan protokol eksperimental wajib untuk membedakan secara tegas kegagalan interferensi akibat kebocoran lingkungan dari kolaps fundamental.</p>
  <h4>Poin bahasan</h4>
  <p>Decoherence lingkungan selalu memiliki ketergantungan terprediksi terhadap tekanan gas P, suhu radiasi benda hitam T_rad, dan jarak medan listrik dinding; sebaliknya kolaps objektif (GRW/CSL) bersifat universal, tidak dapat dihilangkan dengan memperbaik vakum, serta hanya bergantung pada massa/geometri internal sistem [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji ekstrapolasi P → 0 dan T → 0; tanda tangan ketergantungan skala massa m² vs m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot kebalikan waktu koherensi (1/τ_coh) sebagai fungsi tekanan gas latar P; titik potong sumbu-y saat P = 0 setelah dikurangi efek radiasi termal merupakan batas atas potensi laju kolaps baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada eksperimen interferometri molekul besar, menguji kurva peluruhan visibilitas terhadap tekanan gas argon pada 10⁻⁸–10⁻⁶ mbar memastikan bahwa seluruh kehilangan kontras yang ada masih terjelaskan sempurna oleh teori decoherence standar [S4]. Latihan: sebutkan minimal dua parameter lingkungan wajib yang dikontrol sebelum mengklaim penemuan kolaps baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Bila di masa depan ditemukan 'plateau' tak terjelaskan di P → 0, pembuktian kolaps baru tetap menuntut verifikasi independen pada platform eksperimen berbeda.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan standar metodologis ketat fisika eksperimental di perbatasan kuantum.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengklaim lenyapnya pola interferensi pada benda besar sebagai bukti runtuhnya mekanika kuantum tanpa mengaudit decoherence lingkungan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Tomografi Keadaan, Estimasi Parameter, dan Presisi Detektor Nyata</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana fisikawan eksperimental merekonstruksi keadaan kuantum dan menghitung batas ketidakpastian fundamental detektor laboratorium nyata.</p>
  <details>
  <summary><h3>A. Tomografi keadaan kuantum (QST) dan syarat kelengkapan informasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prosedur merekonstruksi matriks densitas ρ̂ yang tidak diketahui dari serangkaian pengukuran pada ensembel identik.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk sistem berdimensi d, matriks densitas ρ̂ memiliki d² − 1 parameter riil independen; dengan mengukur himpunan POVM lengkap-informasi (IC-POVM) atau 3 basis Pauli lengkap (X, Y, Z untuk qubit), seluruh komponen vektor Bloch dan matriks ρ̂ dapat dihitung balik secara unik [S4] [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah parameter bebas d² − 1 (3 untuk qubit, 15 untuk 2-qubit); ketidakpastian statistik frekuensi f_k ≈ P(k).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk qubit tunggal: ukur rata-rata ⟨σ_x⟩, ⟨σ_y⟩, dan ⟨σ_z⟩ masing-masing pada N salinan identik; susun langsung ρ̂ = ½ (I + ⟨σ_x⟩σ_x + ⟨σ_y⟩σ_y + ⟨σ_z⟩σ_z).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika pengukuran pada 3.000 salinan qubit menghasilkan ⟨σ_x⟩ = 0,02, ⟨σ_y⟩ = −0,01, dan ⟨σ_z⟩ = 0,99, matriks densitas rekonstruksi adalah keadaan mendekati |0⟩; namun akibat derau statistik, kadang panjang vektor |r| sedikit melebihi 1 sehingga wajib dikoreksi metode Maximum Likelihood Estimation (MLE) [S5]. Latihan: hitung jumlah parameter riil independen untuk sistem 3 qubit (d = 8).</p>
  <h4>Batas Cakupan</h4>
  <p>Skala eksponensial d² = 4^n membuat tomografi penuh mustahil dilakukan di atas ~10–12 qubit tanpa teknik compressed sensing atau classical shadows.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan realisasi praktis pengukuran ensembel Bab 5.A–5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap satu salinan tunggal dari keadaan kuantum tak diketahui dapat diukur untuk mengetahui matriks densitasnya.</p>
  </details>
  <details>
  <summary><h3>B. Ketidaksamaan Cramér-Rao kuantum dan informasi Fisher (QFI)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan batas presisi terbaik yang dimungkinkan oleh alam dalam mengestimasi sebuah parameter fisika θ yang tertanam dalam keadaan |ψ_θ⟩.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk estimasi parameter θ dari N pengulangan identik, variansi galat tak terhindarkan dibatasi oleh batas Cramér-Rao kuantum: (Δθ)² ≥ 1 / (N F_Q), dengan Informasi Fisher Kuantum F_Q = 4 (⟨∂_θ ψ|∂_θ ψ⟩ − |⟨ψ|∂_θ ψ⟩|²) untuk keadaan murni [S4] [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Informasi Fisher Kuantum F_Q; batas SQL (Standard Quantum Limit, Δθ ∝ 1/√N); batas Heisenberg (Δθ ∝ 1/N).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi F_Q dari turunan keadaan terhadap parameter θ; untuk interferometri menggunakan N foton tak terbelit, F_Q = N (SQL); untuk keadaan GHZ terbelit sempurna, F_Q = N² (batas Heisenberg!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam pengukuran fasa interferometer Mach-Zehnder dengan N = 100 foton bebas, galat minimum adalah Δφ = 1/√100 = 0,1 rad; menggunakan keadaan NOON/GHZ terbelit ideal menurunkan batas minimum menjadi Δφ = 1/100 = 0,01 rad [S5]. Latihan: hitung informasi Fisher kuantum F_Q untuk keadaan qubit |ψ_θ⟩ = cos(θ/2)|0⟩ + sin(θ/2)|1⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Keadaan terbelit ekstrem seperti NOON sangat rapuh terhadap kehilangan satu saja foton sehingga keunggulan Heisenberg cepat lenyap pada detektor nyata.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas ketidakpastian Bab 6 dengan aplikasi presisi tinggi deteksi gelombang gravitasi (LIGO).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap batas Heisenberg 1/N selalu dapat dicapai hanya dengan memperbanyak foton tanpa memanfaatkan keterbelitan atau squeezing.</p>
  </details>
  <details>
  <summary><h3>C. Efisiensi kuantum detektor, dark counts, dan model matriks kebingungan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung dampak keterbatasan perangkat keras laboratorium nyata terhadap statistik hasil pengukuran dan fidelitas.</p>
  <h4>Poin bahasan</h4>
  <p>Detektor nyata (seperti APD atau detektor superkonduktor SNSPD) dicirikan oleh efisiensi kuantum η lebih kecil dari 1 (foton gagal terdeteksi), laju hitungan gelap (dark count rate, klik palsu tanpa foton), dan waktu mati (dead time); kesalahan bacaan dimodelkan sebagai matriks kebingungan klasik P_baca = C · P_ideal [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi kuantum η; dark count rate R_dark (Hz); waktu mati τ_dead (ns); fidelitas pembacaan F_read.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Koreksi data mentah dengan membalik matriks kebingungan (readout error mitigation): P_estimasi ≈ C⁻¹ P_terukur (pastikan angka peluang tetap non-negatif dan dinormalisasi ulang).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada detektor foton SNSPD mutakhir, efisiensi kuantum melampaui 95% dengan dark count kurang dari 10 klik/detik dan waktu mati ~20 ns, jauh unggul dibanding APD silikon klasik (~65%, ~100 klik/detik) [S5]. Latihan: jika sebuah qubit ideal memiliki P(0) = 0,80 dan matriks salah baca adalah 5% untuk kedua sisi (0↔1), hitung peluang terukur P_ukur(0).</p>
  <h4>Batas Cakupan</h4>
  <p>Mitigasi galat matriks kebingungan bersifat pasca-pemrosesan klasik dan tidak menggantikan perbaikan kualitas fisis perangkat keras.</p>
  <h4>Keterkaitan</h4>
  <p>Memisahkan derau teknis detektor dari ketidakpastian intrinsik hukum Born.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan pelanggaran nilai harapan ideal berarti teori kuantum gagal sebelum mengkalibrasi efisiensi dan dark counts detektor.</p>
  </details>
  <details>
  <summary><h3>D. Pemrosesan amplifikasi klasik dan batas derau tembakan (shot noise)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan rantai amplifikasi elektronik dari satu klik kuantum hingga menjadi tegangan digital yang terbaca di osiloskop.</p>
  <h4>Poin bahasan</h4>
  <p>Sinyal mikroskopis (mis. muatan satu foton di PMT atau pergeseran fasa rongga microwave qubit) wajib melewati penguat rendah-derau (HEMT/JPA); menurut teorema Caves (1982), setiap penguat linier tak sensitif-fasa berpenguatan G besar pasti menambahkan derau kuantum vakum minimal setara setengah foton pada masukan [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penguatan daya G; batas derau kuantum tambahan penguat A_amp ≥ ½ |1 − 1/G|; penguat parametrik Josephson (JPA).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk meminimalkan kerusakan SNR oleh penguat pertama, tempatkan penguat kuantum-terbatas (seperti JPA atau TWPA pada suhu ~10 mK) tepat sebelum penguat elektronik HEMT bertemperatur 4 K.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada eksperimen pembacaan qubit superkonduktor, penggunaan penguat parametrik Josephson (JPA) menekan derau tambahan mendekati batas kuantum Caves, menaikkan fidelitas pembacaan sekali tembak (single-shot) melampaui 99% dalam waktu ~200 ns [S5]. Latihan: jelaskan mengapa derau dari penguat tahap kedua memiliki dampak jauh lebih kecil daripada penguat tahap pertama (rumus Friis).</p>
  <h4>Batas Cakupan</h4>
  <p>Amplifikasi sensitif-fasa (phase-sensitive) dapat beroperasi bebas derau tambahan pada satu kuadratur dengan mengorbankan pelebaran derau pada kuadratur ortogonalnya.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman fisik tentang bagaimana keadaan mikroskopis mencapai tingkat makroskopis (Bab 4.D).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap penguat elektronik ideal mampu memperbesar sinyal kuantum tunggal sebesar apa pun tanpa menyuntikkan derau fluktuasi vakum.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan efisiensi berbagai jenis detektor kuantum modern</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan panduan perbandingan terukur antara platform deteksi optik, ion, dan superkonduktor berdasarkan kebutuhan eksperimen.</p>
  <h4>Poin bahasan</h4>
  <p>Detektor dipilih berdasarkan kompromi kecepatan, resolusi jumlah foton (PNR), efisiensi, dan suhu kerja: APD silikon (murah, suhu ruang, tak bisa PNR), SNSPD (efisiensi ≥ 95%, jitter ps, butuh kriogenik ~1–4 K), TES (mampu resolusi PNR sejati di suhu ~100 mK), dan pembacaan dispersif QND (untuk qubit superkonduktor/ion) [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu jitter (ps); kemampuan photon-number-resolving (PNR); suhu operasi (K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi tiga kriteria sebelum memilih detektor: (1) rentang panjang gelombang/frekuensi sinyal; (2) apakah perlu membedakan 1 foton dari 2 foton (PNR); dan (3) anggaran kriogenik laboratorium.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji ketaksamaan Bell bebas celah deteksi (loophole-free Bell test, 2015) menuntut efisiensi total jalur lebih besar dari ~67%–83%, sehingga hanya berhasil dicapai dengan memakai detektor TES/SNSPD ultra-efisien alih-alih APD konvensional [S4] [S5]. Latihan: pilih jenis detektor terbaik untuk mengukur distribusi foton keadaan kucing Schrödinger (Bab 8.C).</p>
  <h4>Batas Cakupan</h4>
  <p>Angka efisiensi kuantum puncak biasanya menurun di luar rentang pita panjang gelombang desain lapisan anti-pantul detektor.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh teori pengukuran ideal Bab 1–13 dengan realitas teknologi laboratorium.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai performa detektor hanya dari efisiensi puncak tanpa memeriksa laju dark counts, jitter waktu, dan waktu mati.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Masalah Pengukuran, Termodinamika Catatan, dan Agenda Riset Terbuka</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menyatukan batas termodinamika pencatatan informasi, matriks pemetaan posisi seluruh kerangka teori, serta pertanyaan riset mutakhir fisika fondasi.</p>
  <details>
  <summary><h3>A. Termodinamika pengukuran kuantum dan prinsip penghapusan Landauer</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengkuantifikasi biaya energi minimum yang wajib dibuang ke lingkungan untuk menghapus catatan memori alat ukur dan memulai siklus baru.</p>
  <h4>Poin bahasan</h4>
  <p>Berdasarkan prinsip Landauer (1961), penyimpanan catatan hasil pengukuran itu sendiri tidak wajib membuang panas secara fundamental, tetapi menghapus 1 bit informasi memori klasik untuk mereset detektor ke keadaan siap ukur menuntut disipasi panas minimum Q_min = k_B T ln 2 [S4] [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas disipasi Landauer Q_min = k_B T ln 2; kerja bebas informasi mutual; paradoks Maxwell's demon kuantum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung batas energi minimum penghapusan 1 bit pada suhu T: pada suhu kamar T = 300 K, Q_min ≈ 2,87 × 10⁻²¹ J (~18 meV); pada suhu kriogenik 10 mK, turun menjadi ~9,6 × 10⁻²⁶ J.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: eksperimen pendinginan umpan balik kuantum (demon Maxwell kuantum) berhasil mengekstrak kerja ekstra dari pengukuran posisi/spin namun tetap mematuhi hukum kedua termodinamika begitu biaya disipasi reset memori pengukur diperhitungkan [S4]. Latihan: jelaskan keterkaitan antara kenaikan entropi von Neumann pengukuran non-selektif (Bab 5.E) dengan batas Landauer.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada perangkat elektronik CMOS modern, energi disipasi per gerbang logika masih ratusan hingga ribuan kali lipat lebih tinggi dari batas termodinamika Landauer.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan secara elegan fisika informasi, pengukuran von Neumann, dan termodinamika statistik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hukum kedua termodinamika dilanggar oleh proses pengukuran selektif atau demon Maxwell kuantum.</p>
  </details>
  <details>
  <summary><h3>B. Tabel sintesis perbandingan empat kerangka teori pengukuran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan peta keputusan jernih yang membandingkan Standar (von Neumann/POVM), Decoherence, Kolaps Objektif (GRW/CSL), dan Mekanika Relasional/Alternatif.</p>
  <h4>Poin bahasan</h4>
  <p>Keempat kerangka menyelesaikan bagian berbeda dari masalah pengukuran: formalisme standar memberi aturan hitung eksak; decoherence menjelaskan lenyapnya interferensi makroskopis lokal; GRW/CSL menawarkan satu keluaran pasti dengan modifikasi fisis; sedangkan interpretasi ontologis alternatif (Buku 02/07) memodifikasi konsep realitas tunggal atau universalitas [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Empat sumbu evaluasi: (1) prediksi standar, (2) status Proses 1, (3) status fungsi gelombang, (4) kemampuan uji beda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum memilih kerangka dalam riset atau pengajaran, cek apakah tujuan kita bersifat operasional laboratorium (pakai POVM/SME), menjelaskan stabilitas klasik (tambah decoherence), atau menguji batas hukum dasar (pakai GRW/CSL).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketika menganalisis pembacaan dispersif qubit superkonduktor di laboratorium, penggunaan SME + decoherence (Bab 13) memprediksi seluruh data hingga ketelitian 99% tanpa perlu menetapkan apakah alam semesta bercabang atau runtuh [S5]. Latihan: tentukan kerangka mana yang memprediksi deviasi terukur dari persamaan Schrödinger pada massa 10⁹ sma.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak ada konsensus mutlak di kalangan fisikawan fondasi mengenai satu kerangka tunggal yang 'final'; masing-masing menanggung biaya konseptual berbeda.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum keseluruhan arsitektur Buku 01 (Bab 1–17) ke dalam satu peta pandangan utuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan penjelasan operasional 'for all practical purposes' (FAPP) dengan klaim penyelesaian ontologis penuh.</p>
  </details>
  <details>
  <summary><h3>C. Daftar audit kesalahan klasik mahasiswa mengenai keruntuhan fungsi gelombang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan daftar cek mandiri untuk menghindari tujuh kesalahpahaman paling sering muncul dalam literatur populer dan kelas pengantar.</p>
  <h4>Poin bahasan</h4>
  <p>Tujuh miskonsepsi utama meliputi: (1) kesadaran manusia wajib untuk meruntuhkan gelombang; (2) ketidakpastian Robertson adalah gangguan alat ukur; (3) penghapus kuantum mengubah masa lalu; (4) decoherence otomatis memilih satu cabang tunggal; (5) pengukuran merusak selalu bermakna benturan mekanis; (6) nilai lemah 100 berarti eigenstate 100; dan (7) keterbelitan mengirim sinyal instan [S1] [S2] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tujuh kategori miskonsepsi vs koreksi formalnya berbasis bab terkait (Bab 1, 5, 6, 9, 10, 12).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa setiap klaim populer menggunakan dua filter cepat: apakah melanggar teorema no-signaling (Bab 10.E)? Dan apakah mencampuradukkan statistik campuran klasik 'or' dengan superposisi 'and' (Bab 8.B)?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pernyataan populer 'foton tahu kita sedang mengawasinya di celah ganda sehingga mengubah perilakunya mundur dalam waktu' langsung terpatahkan oleh teori korelasi informasi jalur dan teorema no-signaling [S2] [S4]. Latihan: pilih dua miskonsepsi dari daftar dan tulis koreksi singkatnya dalam dua kalimat baku.</p>
  <h4>Batas Cakupan</h4>
  <p>Bahasa populer sering meminjam metafora sehari-hari yang tidak memiliki padanan tepat pada ruang Hilbert kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi setiap bagian 'Kesalahan umum' di seluruh 18 bab menjadi satu panduan tinjauan akhir.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan istilah ambigu seperti 'pengamatan sadar' masuk ke dalam penjelasan fisis tanpa pendefinisian operasional detektor.</p>
  </details>
  <details>
  <summary><h3>D. Implikasi pengukuran kuantum bagi teknologi generasi mendatang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menautkan penguasaan formalisme pengukuran dengan kemajuan kriptografi, sensor presisi, dan pembacaan komputer kuantum (sekadar batas konteks).</p>
  <h4>Poin bahasan</h4>
  <p>Hampir seluruh terobosan teknologi kuantum modern memanfaatkan langsung fenomena pengukuran: QND untuk pembacaan ulang qubit tanpa hancur, pengukuran lemah untuk metrologi sub-nanometer, squeezing/NOON untuk menekan batas SQL pada LIGO, serta ketidakpastian entropik bagi keamanan distribusi kunci [S4] [S5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengukuran QND; amplifikasi WVA; batas SQL vs Heisenberg; keamanan entropik Maassen-Uffink.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Petakan satu perangkat teknologi nyata (mis. detektor gelombang gravitasi LIGO atau jam atom optik) terhadap konsep pengukuran dasar mana dari Buku 01 yang memampukannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peningkatan sensitivitas interferometer LIGO menggunakan keadaan cahaya teremas (squeezed vacuum) menekan fluktuasi vakum pada port gelap — memperpanjang jangkauan deteksi penggabungan lubang hitam tanpa menaikkan daya laser secara berbahaya [S5]. Latihan: sebutkan mengapa komputasi kuantum berbasis pengukuran (MBQC) membuktikan pengukuran mampu menggerakkan komputasi universal.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian algoritma komputasi kuantum, protokol QKD, dan koreksi galat diserahkan sepenuhnya kepada cabang Informasi Kuantum dan Komputasi Kuantum.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan nilai guna langsung pemahaman fondasi pengukuran bagi rekayasa presisi modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap teori pengukuran kuantum hanyalah perdebatan filsafat abstrak tanpa manfaat rekayasa praktis.</p>
  </details>
  <details>
  <summary><h3>E. Agenda riset terbuka: gravitasi-kuantum terbelit (BMV), pengukuran relativistik, dan pengamat kosmik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan pertanyaan perbatasan yang belum terjawab oleh fisika abad ke-21 di persimpangan pengukuran kuantum, relativitas, dan kosmologi.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga agenda riset aktif utama mencakup: (1) uji keterbelitan dua nanopartikel melalui gravitasi murni (usulan Bose-Marletto-Vedral / BMV) untuk melihat apakah medan gravitasi bersifat kuantum; (2) perumusan keruntuhan kovarian Lorentz yang konsisten dalam teori medan kuantum (QFT); dan (3) masalah pengukuran dalam kosmologi kuantum ketika tidak ada pengamat di luar alam semesta [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Eksperimen BMV (keterbelitan gravitasi); teori pengukuran kovarian QFT (Fewster-Verch); fungsi gelombang alam semesta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumuskan satu pertanyaan eksperimental terbuka (mis. apakah gravitasi mampu menginduksi keterbelitan tanpa mediator klasik) lalu tentukan prasyarat vakum, massa, dan protokol verifikasi koherensi dari Bab 16.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: usulan BMV (2017) memprediksi bahwa bila dua massa mikro (~10⁻¹⁴ kg) ditempatkan pada superposisi berdampingan selama ~2 detik, munculnya keterbelitan yang diukur lewat uji spin membuktikan bahwa gravitasi bukan medan klasik yang sekadar meruntuhkan fungsi gelombang (menantang hipotesis Penrose!) [S4]. Latihan: jelaskan mengapa masalah pengukuran menjadi jauh lebih tajam dalam kosmologi kuantum dibandingkan di meja laboratorium.</p>
  <h4>Batas Cakupan</h4>
  <p>Berbagai rancangan uji BMV dan pengukuran kovarian QFT masih berada pada tahap pengembangan teoretis dan rekayasa laboratorium awal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Buku 01 dengan keterbukaan ilmiah menuju buku lanjutan di rumpun Fondasi dan Interpretasi Kuantum (Buku 02–07).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tidak ada lagi eksperimen baru yang relevan untuk menguji fondasi pengukuran kuantum.</p>
  </details>
</details>

<h2>Daftar Pustaka Kunci</h2>
<ul>
  <li><strong>[S1]</strong> Sakurai, J. J., &amp; Napolitano, J. (2020). <em>Modern Quantum Mechanics</em> (3rd ed.). Cambridge University Press.</li>
  <li><strong>[S2]</strong> Griffiths, D. J., &amp; Schroeter, D. F. (2018). <em>Introduction to Quantum Mechanics</em> (3rd ed.). Cambridge University Press.</li>
  <li><strong>[S3]</strong> von Neumann, J. (2018; orig. 1932). <em>Mathematical Foundations of Quantum Mechanics</em> (New ed.). Princeton University Press.</li>
  <li><strong>[S4]</strong> Busch, P., Lahti, P., Pellonpää, J.-P., &amp; Ylinen, K. (2016). <em>Quantum Measurement</em>. Springer.</li>
  <li><strong>[S5]</strong> Wiseman, H. M., &amp; Milburn, G. J. (2009). <em>Quantum Measurement and Control</em>. Cambridge University Press.</li>
</ul>

<h1>Renormalisasi dan Group Renormalisasi (RG)</h1>

<h2>Daftar Bab Buku 40</h2>

<p><strong>Batas Cakupan:</strong> Divergensi UV di loop; regularisasi Pauli-Villars dan dim reg; renormalisasi charge dan mass; RG flow dan fixed points. TIDAK membahas lattice QCD (belum dialokasikan — kandidat buku baru).</p>

<details>
<summary><h2>Bab 1: Divergensi Ultraviolet (UV) dan Analisis Derajat Divergensi</h2></summary>

<p><strong>Catatan:</strong> Membedah asal divergensi loop pada momentum tinggi, menurunkan derajat divergensi dangkal D dari aturan Feynman, dan menerapkan teorema Weinberg serta pengurangan hutan Zimmermann.</p>

  <details>
  <summary><h3>A. Integral Loop Momentum dan Kemunculan Divergensi UV</h3></summary>

  <p><strong>Catatan:</strong> Membuka pembahasan divergensi loop melalui perilaku asimptotik propagator di momentum besar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi orde divergensi logaritmik, linear, dan kuadratik dari integral loop 4-dimensi dengan menghitung pangkat momentum pembilang dan penyebut pada batas |k| mendekati tak hingga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konservasi momentum 4-vektor pada tiap verteks meninggalkan satu momentum loop bebas k untuk setiap lintasan tertutup.</li>
    <li>Ekspansi asimptotik propagator skalar 1/(k^2 - m^2) dan propagator fermion (k_slash + m)/(k^2 - m^2) untuk |k| jauh melampaui massa.</li>
    <li>Perhitungan jumlah volume fase d^4k ~ k^3 dk untuk membedakan divergensi logaritmik, linear, kuadratik, dan konvergen.</li>
    <li>Makna fisik divergensi ultraviolet sebagai ketidaktahuan teori efektif atas derajat kebebasan berjarak sangat pendek.</li>
    <li>Perbandingan perilaku UV integral satu-loop tadpole pada phi^4, bubble skalar, dan self-energy fermion QED.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>k adalah momentum loop 4-vektor; m adalah massa partikel internal; Lambda adalah batas atas integrasi radial Euclidean; p adalah momentum eksternal; I_n(Lambda) adalah integral satu-loop terpotong dengan n propagator skalar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) Tulis integrand loop dari aturan Feynman. (2) Lakukan aproksimasi |k| &gt;&gt; m, |p| sehingga faktor 1/(k^2 - m^2)^n ~ k^(-2n). (3) Gabungkan dengan elemen volume d^4k ~ k^3 dk sehingga integrand radial menjadi k^(3-2n) dk. (4) Jika 3 - 2n &gt;= -1, integral divergen di UV (n=1 kuadratik, n=2 logaritmik); jika 3 - 2n &lt;= -2 (n&gt;=3), integral konvergen di UV.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau integral Euclidean I_2 = int_{|k|&lt;=Lambda} d^4k / (k^2 + m^2)^2 dengan m = 1 GeV dan Lambda = 100 GeV. Menggunakan luas bola 3-satuan Omega_3 = 2 pi^2, diperoleh I_2 = 2 pi^2 int_0^{Lambda} k^3 dk / (k^2 + m^2)^2. Substitusi u = k^2 + m^2 (du = 2k dk) memberi I_2 = pi^2 [ln(Lambda^2/m^2 + 1) - Lambda^2/(Lambda^2 + m^2)]. Untuk Lambda = 100 m: ln(10001) - 10000/10001 = 9,2104 - 0,9999 = 8,2105, sehingga I_2 = 8,2105 pi^2 ≈ 81,03. Latihan: Hitung I_3 = int d^4k/(k^2+m^2)^3 untuk Lambda -&gt; tak hingga dan tunjukkan nilainya pi^2/(2 m^2).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada analisis asimptotik UV integral satu-loop skalar dan fermion dasar; divergensi inframerah (IR) untuk partikel tak bermassa di luar cakupan subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan awal seluruh Buku 40 dan langsung diperumum menjadi aturan hitung topologi pada Bab 1/B (Derajat Divergensi Dangkal D). Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Bab Integral Loop).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan faktor Jacobian k^3 dari elemen volume 4-dimensi sehingga salah mengklasifikasikan integral d^4k/(k^2+m^2)^2 sebagai konvergen.</p>

  </details>

  <details>
  <summary><h3>B. Derajat Divergensi Dangkal (Superficial Degree) D pada QED dan phi^4</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan rumus topologi D agar divergensi suatu diagram dapat dideteksi tanpa mengevaluasi integralnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rumus derajat divergensi dangkal D untuk teori phi^4 dan QED langsung dari jumlah loop L, propagator internal P, verteks V, serta jumlah kaki eksternal E.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi derajat divergensi dangkal D sebagai pangkat maksimum momentum loop pada pembilang dikurangi penyebut.</li>
    <li>Relasi topologi Euler untuk diagram terhubung: L = P - V + 1.</li>
    <li>Eliminasi jumlah verteks V dan propagator internal P menggunakan penghitungan ujung kaki eksternal E pada teori phi^4.</li>
    <li>Penurunan rumus QED D = 4 - (3/2) E_f - E_gamma dari propagator foton (~k^-2) dan propagator fermion (~k^-1).</li>
    <li>Identifikasi seluruh diagram primitif divergen di phi^4 (E = 2, 4) dan QED (E_f=2, E_gamma=0; E_f=0, E_gamma=2,3,4; E_f=2, E_gamma=1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>L adalah jumlah loop independen; P_b, P_f, P_gamma adalah jumlah propagator internal boson, fermion, dan foton; V adalah jumlah verteks interaksi; E_b, E_f, E_gamma adalah jumlah garis eksternal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk QED di d=4: D = 4L - 2P_gamma - P_f. Gunakan L = P_gamma + P_f - V + 1 serta relasi verteks 2P_gamma + E_gamma = V dan 2P_f + E_f = 2V. Substitusi menghasilkan D = 4(P_gamma + P_f - V + 1) - 2P_gamma - P_f = 4 + 2P_gamma + 3P_f - 4V = 4 - E_gamma - (3/2) E_f. Untuk teori skalar phi^4: 4V = E + 2P dan D = 4L - 2P menghasilkan D = 4 - E.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan D untuk tiga diagram QED. (a) Polarisasi vakum foton (E_gamma=2, E_f=0): D = 4 - 2 - 0 = 2 (divergen kuadratik secara dangkal, lalu simetri gauge menurunkannya ke logaritmik). (b) Self-energy elektron (E_gamma=0, E_f=2): D = 4 - 0 - (3/2)(2) = 1 (divergen linear secara dangkal). (c) Hamburan foton-foton (E_gamma=4, E_f=0): D = 4 - 4 = 0 (secara dangkal logaritmik, tetapi identitas Ward membatalkan divergensi). Latihan: Hitung D untuk teori Yukawa dengan interaksi g psi_bar psi phi dan verifikasi D = 4 - (3/2)E_f - E_phi.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas derajat divergensi dangkal secara topologis di d=4; pembatalan divergensi akibat simetri gauge dibahas pada Bab 5/D.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan analisis integral tunggal dari Bab 1/A dan menjadi dasar klasifikasi renormalisabilitas teori pada Bab 1/C. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Power Counting).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira D &lt; 0 otomatis menjamin seluruh diagram konvergen; padahal subdiagram dengan D_sub &gt;= 0 tetap dapat menimbulkan divergensi.</p>

  </details>

  <details>
  <summary><h3>C. Klasifikasi Teori: Super-Renormalisabel, Renormalisabel, Non-Renormalisabel</h3></summary>

  <p><strong>Catatan:</strong> Mengaitkan dimensi massa konstanta kopling dengan jumlah tipe counterterm yang dibutuhkan teori.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dimensi massa medan dan konstanta kopling dari analisis dimensional aksi S dalam d dimensi, lalu mengklasifikasikan teori ke dalam tiga kelas renormalisabilitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi satuan natural (hbar = c = 1) sehingga aksi S = int d^d x L tidak berdimensi ([S] = 0).</li>
    <li>Dimensi massa medan skalar [phi] = (d-2)/2, medan gauge [A_mu] = (d-2)/2, dan medan fermion [psi] = (d-1)/2.</li>
    <li>Hubungan linear antara derajat divergensi D, dimensi kopling [g], dan orde verteks V: D = d - sum_i E_i [Phi_i] - V [g].</li>
    <li>Kriteria kelas: super-renormalisabel ([g] &gt; 0), renormalisabel ([g] = 0), dan non-renormalisabel ([g] &lt; 0).</li>
    <li>Interpretasi modern teori non-renormalisabel (seperti interaksi Fermi 4-fermion) sebagai teori efektif yang prediktif pada E &lt;&lt; Lambda.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>[X] menyatakan dimensi massa besaran X dalam satuan GeV; d adalah dimensi ruang-waktu; g adalah konstanta kopling pada operator interaksi; V adalah jumlah verteks diagram.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dimensional: (1) Tetapkan [L] = d dari [d^d x] = -d dan [S] = 0. (2) Dari suku kinetik (partial phi)^2 dan psi_bar partial psi, peroleh [phi] = (d-2)/2 dan [psi] = (d-1)/2. (3) Untuk operator interaksi g prod_i Phi_i, hitung [g] = d - sum_i [Phi_i]. (4) Jika [g] &gt; 0, penambahan verteks V menurunkan D (hanya sejumlah hingga diagram divergen). Jika [g] = 0, D tidak bergantung pada V (jumlah hingga tipe counterterm). Jika [g] &lt; 0, V tinggi menaikkan D tanpa batas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Klasifikasikan interaksi Fermi L_F = G_F (psi_bar psi)^2 dan interaksi phi^3 di d=4. Untuk Fermi: [psi] = (4-1)/2 = 3/2, sehingga [(psi_bar psi)^2] = 6 dan [G_F] = 4 - 6 = -2 &lt; 0 -&gt; non-renormalisabel. Untuk phi^3 di d=4: [phi] = 1, sehingga [phi^3] = 3 dan [g_3] = 4 - 3 = +1 &gt; 0 -&gt; super-renormalisabel. Latihan: Tentukan dimensi massa kopling lambda phi^4 di d=3, d=4, dan d=6.</p>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi berbasis power counting perturbatif di sekitar titik tetap Gaussian; renormalisabilitas non-perturbatif dibahas di Bab 15/C.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun langsung dari rumus D pada Bab 1/B dan mengantarkan kebutuhan syarat konvergensi menyeluruh pada Bab 1/D. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT (Dimensional Analysis).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan parameterisasi Feynman untuk menentukan dimensi massa kopling, padahal [g] murni ditentukan oleh analisis dimensional Lagrangian.</p>

  </details>

  <details>
  <summary><h3>D. Batas Kuat Teorema Weinberg tentang Konvergensi Integral Feynman</h3></summary>

  <p><strong>Catatan:</strong> Menjamin konvergensi absolut integral Feynman Euclidean melalui pemeriksaan setiap subdiagram.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan Teorema Weinberg dengan mendaftar seluruh subdiagram 1PI pada sebuah diagram Feynman dan menguji apakah setiap derajat divergensi subdiagram bernilai negatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan mengapa D(Gamma) &lt; 0 tidak cukup: sebuah subdiagram dengan omega(gamma) &gt;= 0 tetap divergen saat momentum sub-loop membesar.</li>
    <li>Pernyataan formal Teorema Weinberg (1960) setelah rotasi Wick ke ruang Euclidean.</li>
    <li>Pengertian himpunan subdiagram tak-terpisahkan satu-partikel (1PI) termasuk diagram induk itu sendiri.</li>
    <li>Ilustrasi diagram dengan D(Gamma) &lt; 0 tetapi memiliki subdiagram tadpole atau bubble yang divergen.</li>
    <li>Implikasi bagi bukti bahwa counterterm lokal mencukupi untuk merenormalisasi teori di seluruh orde perturbasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gamma adalah diagram Feynman 1PI induk; gamma adalah subdiagram 1PI yang terkandung di dalam Gamma (gamma &lt;= Gamma); omega(gamma) adalah derajat divergensi dangkal milik subdiagram gamma.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji Weinberg: (1) Lakukan rotasi Wick ke ruang Euclidean sehingga tidak ada singularitas pole di sepanjang sumbu integrasi UV. (2) Identifikasi seluruh subdiagram 1PI gamma &lt;= Gamma (termasuk gamma = Gamma). (3) Hitung omega(gamma) untuk masing-masing subdiagram. (4) Integral Feynman Gamma konvergen absolut di UV jika dan hanya jika omega(gamma) &lt; 0 untuk semua gamma &lt;= Gamma.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau diagram hamburan 6-titik pada phi^4 di d=4 yang dibentuk dengan menyisipkan satu loop bubble 4-titik ke salah satu kaki internal. Untuk diagram induk: E = 6 sehingga D(Gamma) = 4 - 6 = -2 &lt; 0. Namun untuk subdiagram bubble gamma: E_sub = 4 sehingga omega(gamma) = 4 - 4 = 0 &gt;= 0. Menurut Teorema Weinberg, karena terdapat satu subdiagram dengan omega &gt;= 0, integral Gamma tetap divergen di UV akibat sub-divergensi bubble tersebut. Latihan: Periksa konvergensi diagram dua-loop phi^4 dengan E=8 yang memuat satu koreksi massa tadpole.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk konvergensi UV integral Euclidean; persoalan divergensi inframerah dan singularitas on-shell Minkowski berada di luar cakupan teorema ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan kriteria D dari Bab 1/B–1/C dan menjadi dasar motivasi pengurangan subdiagram bertingkat pada Bab 1/E. Sumber: https://arxiv.org/pdf/hep-th/9402117 | Pengantar Renormalisasi &amp; Teorema Weinberg.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa D(Gamma) diagram terluar dan lupa memeriksa seluruh subdiagram gamma ketika menyatakan sebuah integral dua-loop konvergen.</p>

  </details>

  <details>
  <summary><h3>E. Divergensi Tumpang-Tindih (Overlapping) dan Hutan Zimmermann</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan pengurangan sub-divergensi yang berbagi propagator internal melalui formula hutan BPHZ.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan subdiagram bersarang (nested), terpisah (disjoint), dan tumpang-tindih (overlapping), lalu menerapkan resep pengurangan BPHZ menggunakan hutan Zimmermann untuk menghasilkan integrand dua-loop yang berhingga secara lokal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Klasifikasi topologi subdiagram 1PI yang berbagi propagator internal pada diagram multi-loop.</li>
    <li>Definisi formal hutan (forest) sebagai himpunan subdiagram tak-saling-tumpang-tindih beserta hutan normal dan hutan penuh.</li>
    <li>Konstruksi operator Taylor t_gamma sesuai derajat divergensi dangkal omega(gamma) untuk setiap subdiagram.</li>
    <li>Urutan pengurangan rekursif Bogoliubov-Parasiuk-Hepp-Zimmermann (operasi R-bar dan R) tanpa menghitung ulang potongan tumpang-tindih.</li>
    <li>Penghapusan suku logaritma non-lokal pada koreksi diri-energi dua-loop skalar phi^4 dan fermion QED.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gamma menyatakan diagram 1PI induk; gamma_i adalah subdiagram divergen dengan omega(gamma_i) &gt;= 0; F(Gamma) adalah keluarga seluruh hutan Zimmermann; t_gamma adalah operator proyeksi Taylor momentum eksternal hingga orde omega(gamma); R_Gamma adalah integrand terkurangkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis R_Gamma = sum_{U in F(Gamma)} prod_{gamma in U} (-t_gamma) I_Gamma dengan pengurutan inklusi dari subdiagram terdalam ke terluar. Pertama, daftarkan semua gamma dengan omega(gamma) &gt;= 0. Kedua, bentuk seluruh hutan termasuk hutan kosong. Ketiga, evaluasi tanda (-1)^{|U|} dan terapkan t_gamma secara berurutan. Keempat, periksa pembatalan divergensi sub-loop dengan teorema Weinberg.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau diagram dua-loop phi^4 yang memiliki dua subdiagram bubble 4-titik tumpang-tindih gamma_1 dan gamma_2 (masing-masing omega = 0) di dalam diagram induk Gamma (E=4, omega = 0). Karena gamma_1 dan gamma_2 saling tumpang-tindih, keduanya tidak boleh berada dalam satu hutan yang sama. Hutan Zimmermann yang sah ada 6 buah: U_0={}, U_1={gamma_1}, U_2={gamma_2}, U_3={Gamma}, U_4={gamma_1, Gamma}, U_5={gamma_2, Gamma}. Maka R_Gamma = (1 - t_Gamma)(1 - t_{gamma_1} - t_{gamma_2}) I_Gamma. Saat k_1 -&gt; tak hingga dengan k_2 tetap, suku t_{gamma_1} menghapus logaritma non-lokal ln(k_2^2/Lambda^2) sehingga sisa divergensi murni lokal dan diserap t_Gamma. Latihan: Daftar seluruh hutan Zimmermann untuk diagram self-energy fermion dua-loop QED.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada teorema konvergensi BPHZ dan pengurangan topologi tumpang-tindih dalam ruang momentum kontinu Euclidean maupun Minkowski; formalisme kisi berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan uji konvergensi Teorema Weinberg pada Bab 1/D dan mengantar kebutuhan metode regularisasi eksplisit pada Bab 2/A. Sumber: https://arxiv.org/pdf/hep-th/9402117 | Pengantar BPHZ dan Renormalisasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan pasangan subdiagram tumpang-tindih ke dalam satu hutan yang sama, atau melupakan urutan aplikasi operator t_gamma dari subdiagram kecil menuju diagram induk.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Regularisasi Cutoff dan Pauli-Villars</h2></summary>

<p><strong>Catatan:</strong> Memperkenalkan regulator paling intuitif—cutoff momentum Euclidean dan medan hantu Pauli-Villars—beserta keterbatasan fundamentalnya terhadap simetri gauge.</p>

  <details>
  <summary><h3>A. Rotasi Wick dan Cutoff Momentum Euclidean Lambda</h3></summary>

  <p><strong>Catatan:</strong> Mengubah ruang Minkowski menjadi Euclidean agar integrasi radial hingga jari-jari Lambda terdefinisi tegas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memutar kontur integrasi energi k^0 ke sumbu imajiner tanpa melintasi kutub propagator Feynman lalu mengevaluasi integral loop terpotong Lambda secara analitik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Letak kutub Feynman propagator 1/(k^2 - m^2 + i epsilon) pada kuadran II dan IV bidang kompleks k^0.</li>
    <li>Keabsahan rotasi kontur berlawanan arah jarum jam k^0 = i k_E^0 tanpa menyentuh kutub.</li>
    <li>Transformasi elemen volume d^4k = i d^4k_E dan kuadrat momentum k^2 = -k_E^2.</li>
    <li>Integrasi bola 4-dimensi menggunakan Omega_3 = 2 pi^2 dan batas atas radial k_E &lt;= Lambda.</li>
    <li>Evaluasi batas besar Lambda &gt;&gt; m untuk memisahkan bagian divergen dari bagian berhingga.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>k^0 adalah komponen energi Minkowski; k_E adalah momentum 4-vektor Euclidean; Lambda adalah cutoff UV radial dalam GeV; Delta adalah massa efektif hasil parameterisasi Feynman; Omega_3 = 2 pi^2 adalah luas permukaan bola S^3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) Tulis kutub k^0 = +/- (sqrt(|vec k|^2 + m^2) - i epsilon). (2) Putar sumbu real ke sumbu imajiner k^0 = i k_E^0 sehingga d^4k = i d^4k_E dan (k^2 - Delta)^(-n) = (-1)^n (k_E^2 + Delta)^(-n). (3) Ubah ke koordinat bola 4D: int d^4k_E f(k_E^2) = 2 pi^2 int_0^Lambda k_E^3 f(k_E^2) dk_E. (4) Selesaikan integral radial elementer.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Evaluasi integral tadpole I_1 = int d^4k / (k^2 - m^2 + i epsilon). Rotasi Wick memberi I_1 = -i int_{|k_E|&lt;=Lambda} d^4k_E / (k_E^2 + m^2) = -i pi^2 int_0^{Lambda^2} u du / (u + m^2) dengan u = k_E^2. Karena u/(u+m^2) = 1 - m^2/(u+m^2), diperoleh I_1 = -i pi^2 [Lambda^2 - m^2 ln(1 + Lambda^2/m^2)]. Untuk Lambda = 100 GeV, m = 1 GeV: I_1 ≈ -i pi^2 (10000 - 9,210) ≈ -9,86 × 10^4 i GeV^2. Latihan: Evaluasi integral int d^4k / (k^2 - Delta + i epsilon)^2 menggunakan metode yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk diagram satu-loop sederhana yang tidak menuntut preservasi simetri gauge lokal; regularisasi ber-simetri dibahas di Bab 2/C dan Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan alat komputasi langsung setelah analisis topologi Bab 1/E dan langsung menguji kelemahan cutoff tajam pada Bab 2/B. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Wick Rotation &amp; Cutoff).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda saat mengubah d^4k = i d^4k_E dan k^2 = -k_E^2 sehingga tanda divergensi kuadratik menjadi terbalik.</p>

  </details>

  <details>
  <summary><h3>B. Masalah Pelanggaran Invariansi Gauge oleh Cutoff Tajam</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan secara eksplisit bagaimana batas tajam |k_E| &lt;= Lambda memicu suku massa foton tak-transversal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa cutoff momentum tajam merusak simetri pergeseran momentum loop dan memunculkan suku g_{mu nu} Lambda^2 pada polarisasi vakum QED.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat transversalitas polarisasi vakum dari identitas Ward: q^mu Pi_{mu nu}(q) = 0.</li>
    <li>Dampak batas integrasi tajam |k_E| &lt;= Lambda saat dilakukan pergeseran variabel loop k -&gt; k + a.</li>
    <li>Munculnya suku permukaan 3-dimensi berbanding lurus dengan Lambda^2 pada batas bola momentum.</li>
    <li>Evaluasi integral polarisasi vakum QED pada q = 0 yang menghasilkan Pi_{mu nu}(0) ~ g_{mu nu} Lambda^2 != 0.</li>
    <li>Konsekuensi fisis palsu: foton memperoleh massa kuadrat sebesar O(alpha Lambda^2) jika tidak dikoreksi counterterm pelanggar gauge.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pi_{mu nu}(q) adalah tensor polarisasi vakum foton; q adalah momentum eksternal foton; g_{mu nu} adalah metrik Minkowski diag(1,-1,-1,-1); Lambda adalah batas cutoff Euclidean.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi pada q = 0: Pi^{mu nu}(0) = -4 e^2 int_{|k_E|&lt;=Lambda} d^4k_E / (2 pi)^4 [2 k_E^mu k_E^nu - delta^{mu nu}(k_E^2 + m^2)] / (k_E^2 + m^2)^2. Gunakan simetri bola 4D k_E^mu k_E^nu -&gt; (1/4) delta^{mu nu} k_E^2 sehingga pembilang menjadi -(1/2) delta^{mu nu} k_E^2 - delta^{mu nu} m^2. Integrasi radial tidak nol dan menghasilkan suku kuadratik sebanding dengan Lambda^2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Substitusikan k_E^mu k_E^nu -&gt; (1/4) delta^{mu nu} k_E^2 ke Pi^{mu nu}(0) dalam d=4 pada batas Lambda &gt;&gt; m. Integrand menjadi -[(1/2)u + m^2] u du / (u + m^2)^2 dalam faktor 4 e^2 / (16 pi^2) = alpha / pi. Bagian terdepan untuk u &gt;&gt; m^2 adalah -(1/2) int_0^{Lambda^2} du = -(1/2) Lambda^2. Jadi Pi^{mu nu}(0) ≈ - (alpha / (2 pi)) delta^{mu nu} Lambda^2 != 0 (dalam konvensi metrik Euclidean), yang melanggar transversalitas q_mu Pi^{mu nu} = 0. Latihan: Tunjukkan pergeseran variabel int d^4k [f(k+a) - f(k)] bernilai tak nol untuk integral divergen linear.</p>

  <h4>Batas Cakupan</h4>
  <p>Dikhususkan untuk mendiagnosis kegagalan cutoff tajam pada QED; solusi pertama dengan medan regulator disajikan di Bab 2/C.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti evaluasi cutoff Bab 2/A dan menjadi motivasi langsung perancangan regulator Pauli-Villars pada Bab 2/C. Sumber: http://fma.if.usp.br/~burdman/QFT2/lecture_3.pdf | USP QFT2 Lecture 3 (Gauge Invariance &amp; Cutoff).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeser variabel momentum k -&gt; k - x q di dalam integral divergen kuadratik ber-cutoff tajam tanpa menambahkan suku permukaan batas bola.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme Medan Pengatur Pauli-Villars</h3></summary>

  <p><strong>Catatan:</strong> Menyisipkan propagator fiktif bermassa sangat besar M untuk membatalkan perilaku UV sambil menjaga invariansi Lorentz dan pergeseran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan modifikasi propagator Pauli-Villars, memilih koefisien bobot c_i dan massa regulator M_i, serta membuktikan pergeseran momentum loop kembali sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ide dasar: mengurangkan propagator partikel fiktif bermassa M &gt;&gt; m dari propagator fisik.</li>
    <li>Ekspansi selisih 1/(k^2 - m^2) - 1/(k^2 - M^2) = (m^2 - M^2) / [(k^2 - m^2)(k^2 - M^2)] ~ k^(-4).</li>
    <li>Syarat umum multi-regulator sum_i c_i = 0 dan sum_i c_i M_i^2 = 0 untuk memadamkan divergensi kuadratik.</li>
    <li>Interpretasi fisik limit M -&gt; tak hingga sebagai penghapusan medan hantu dari spektrum observabel.</li>
    <li>Mengapa medan regulator bosonik dengan tanda salah melanggar unitaritas pada skala E ~ M sehingga hanya sah sebagai alat antara.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M_i adalah massa medan regulator Pauli-Villars; c_i adalah koefisien bobot real (dengan c_0 = 1 untuk partikel fisik bermassa m_0 = m); Delta_PV adalah propagator terregulasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis Delta_PV(k) = sum_{i=0}^N c_i / (k^2 - M_i^2 + i epsilon). Untuk menghilangkan divergensi logaritmik cukup N=1 dengan c_0=1, c_1=-1. Untuk menghilangkan divergensi kuadratik sekaligus logaritmik diperlukan N=2 dengan sistem linear: c_0 + c_1 + c_2 = 0 dan c_0 m^2 + c_1 M_1^2 + c_2 M_2^2 = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan koefisien c_1 dan c_2 untuk c_0=1, m=1 GeV, M_1=100 GeV, dan M_2=200 GeV agar divergensi kuadratik dan logaritmik hilang. Dari 1 + c_1 + c_2 = 0 didapat c_2 = -1 - c_1. Substitusi ke 1 + 10000 c_1 + 40000(-1 - c_1) = 0 memberi -39999 - 30000 c_1 = 0 =&gt; c_1 = -39999/30000 = -1,3333 dan c_2 = +0,3333. Cek: 1 - 1,3333 + 0,3333 = 0 dan 1 - 13333 + 13332 = 0. Latihan: Tunjukkan bahwa pada |k| &gt;&gt; M_2, propagator terregulasi ini meluruh sebagai k^(-6).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas perancangan regulator skalar dan fermion Abelian; implementasi penuh pada polarisasi vakum QED dibahas di Bab 2/D.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan kelemahan pelanggaran pergeseran dari Bab 2/B dan langsung diaplikasikan ke polarisasi vakum foton pada Bab 2/D. Sumber: http://fma.if.usp.br/~burdman/QFT2/lecture_3.pdf | USP QFT2 Lecture 3 (Pauli-Villars).</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan hanya satu medan regulator c_1 = -1 pada integral divergen kuadratik sehingga divergensi logaritmik yang tersisa masih salah koefisien.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan Pauli-Villars pada Polarisasi Vakum QED</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan secara eksplisit bahwa regulator Pauli-Villars mengembalikan transversalitas foton pada QED satu-loop.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung fungsi polarisasi vakum skalar Pi(q^2) pada QED satu-loop menggunakan satu medan fermion regulator bermassa M dan menunjukkan pembatalan suku massa foton.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengurangan loop fermion fisik bermassa m oleh loop fermion pengatur bermassa M.</li>
    <li>Keabsahan pergeseran momentum l = k + x q setelah pengurangan sehingga penyebut simetris l^2 - Delta.</li>
    <li>Evaluasi integral ln(Delta(M)/Delta(m)) menggunakan selisih dua integral parameterisasi Feynman.</li>
    <li>Munculnya struktur transversal eksak Pi_{mu nu}(q) = (q^2 g_{mu nu} - q_mu q_nu) Pi(q^2).</li>
    <li>Ekstraksi bagian divergen logaritmik -(alpha / (3 pi)) ln(M^2 / m^2) yang menghasilkan renormalisasi muatan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Delta(m) = m^2 - x(1-x) q^2; Delta(M) = M^2 - x(1-x) q^2; x in [0,1] adalah parameter Feynman; Pi(q^2) adalah fungsi polarisasi vakum skalar tak-berdimensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis i Pi^{mu nu}_PV(q) = i Pi^{mu nu}(q; m) - i Pi^{mu nu}(q; M). Karena integral terregulasi konvergen saat |l| -&gt; tak hingga, kita dapat menggeser l = k + x q. Setelah menyingkirkan suku ganjil l^mu dan memproyeksikan l^mu l^nu -&gt; (1/4) g^{mu nu} l^2, bagian non-transversal saling meniadakan tepat dan tersisa Pi(q^2) = -(2 alpha / pi) int_0^1 dx x(1-x) ln[Delta(M) / Delta(m)].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung Pi(0) untuk m = 0,511 MeV (elektron) dan M = 100 GeV = 10^5 MeV. Pada q^2 = 0, Delta(M)/Delta(m) = M^2/m^2. Integral int_0^1 x(1-x) dx = 1/6. Maka Pi(0) = -(2 alpha / pi) (1/6) ln(M^2/m^2) = -(alpha / (3 pi)) × 2 ln(10^5 / 0,511). Dengan alpha ≈ 1/137,036 dan ln(1,957×10^5) ≈ 12,184, diperoleh Pi(0) = -(2 × 12,184) / (3 pi × 137,036) ≈ -0,01887. Latihan: Tunjukkan bahwa untuk |q^2| &gt;&gt; m^2 (tetapi &lt;&lt; M^2), koreksi bergantung-q^2 memberikan -(alpha/(3 pi))[ln(-q^2/m^2) - 5/3].</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada QED satu-loop Abelian; bukti umum untuk seluruh orde QED dan teori non-Abelian disajikan lewat regularisasi dimensi pada Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan resep Pauli-Villars dari Bab 2/C dan mempersiapkan diskusi keterbatasannya pada teori Yang-Mills di Bab 2/E. Sumber: http://fma.if.usp.br/~burdman/QFT2/lecture_3.pdf | USP QFT2 Lecture 3 (QED Vacuum Polarization).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa identitas Ward mengikat suku m^2 pada pembilang sehingga mengira integral konvergen tanpa mensyaratkan pengurangan loop bermassa M.</p>

  </details>

  <details>
  <summary><h3>E. Keterbatasan Pauli-Villars untuk Teori Gauge Non-Abelian</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan alasan historis mengapa komunitas fisika beralih dari Pauli-Villars ke regularisasi dimensi untuk QCD dan Model Standar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa penambahan massa regulator M pada medan gauge non-Abelian merusak simetri BRST dan identitas Slavnov-Taylor sehingga menyulitkan renormalisasi multi-loop.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keberadaan interaksi diri 3-gluon dan 4-gluon yang mewajibkan regulator ikut berinteraksi dengan gluon fisik.</li>
    <li>Suku massa M^2 A_mu^a A^{a,mu} secara eksplisit mematahkan transformasi gauge non-Abelian delta A_mu^a = D_mu^{ab} theta^b.</li>
    <li>Pelanggaran identitas Slavnov-Taylor dan keharusan menambah counterterm non-invarian pada setiap orde loop.</li>
    <li>Kerumitan luar biasa saat menghitung diagram dua-loop dan tiga-loop QCD dengan puluhan medan hantu Pauli-Villars.</li>
    <li>Perbandingan transisi ke metode regularisasi dimensi ('t Hooft dan Veltman, 1972) yang menjaga simetri gauge lokal secara otomatis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>A_mu^a adalah medan gluon SU(N); D_mu^{ab} = delta^{ab} partial_mu + g f^{abc} A_mu^c adalah turunan kovarian; f^{abc} adalah konstanta struktur Lie; theta^b(x) adalah parameter transformasi gauge lokal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji invariansi massa gluon: Di bawah delta A_mu^a = D_mu^{ab} theta^b, variasi suku massa adalah delta[(1/2) M^2 A_mu^a A^{a,mu}] = M^2 A_mu^a partial^mu theta^a != 0 (suku f^{abc} A^a A^c theta hilang karena antisimetri, tetapi suku turunan partial^mu theta^a tetap merusak simetri gauge).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung jumlah komponen medan hantu tambahan jika mencoba meregulasi loop gluon SU(3) (N_c^2 - 1 = 8 gluon) beserta ghost Faddeev-Popov menggunakan skema dua-regulator (Bab 2/C) agar divergensi kuadratik dan logaritmik terhapus. Setiap gluon (4 komponen Lorentz × 8 warna = 32) dan ghost (8 komponen) membutuhkan 2 salinan regulator: total 2 × (32 + 8) = 80 komponen medan fiktif baru dengan bobot c_1, c_2 tak-unitari yang masih merusak simetri gauge. Bandingkan dengan regularisasi dimensi yang menambah 0 medan baru. Latihan: Tunjukkan bahwa suku f^{abc} A_mu^a A^{c,mu} theta^b bernilai nol identik.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan bersifat diagnostik untuk menunjukkan batas kegunaan Pauli-Villars; formalisme BRST penuh berada di luar cakupan buku ini dan dirujuk pada studi lanjut Yang-Mills.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup evaluasi metode regulator klasik dari Bab 2/D dan menjadi jembatan motivasi langsung menuju Regularisasi Dimensi pada Bab 3/A. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Non-Abelian Regularization).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira satu medan pengatur bermassa M dapat digunakan pada gluon sama mudahnya seperti pada foton QED, padahal gluon bermuatan warna sendiri.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Regularisasi Dimensi (Dimensional Regularization)</h2></summary>

<p><strong>Catatan:</strong> Mengembangkan perangkat baku perhitungan QFT modern: lanjutan analitik ke d = 4 - 2 epsilon dimensi, parameterisasi Feynman, integral master Euler, aljabar Dirac d-dimensi, dan invariansi gauge.</p>

  <details>
  <summary><h3>A. Lanjutan Analitik ke d = 4 - 2 epsilon Dimensi</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan parameter regulator kontinu epsilon dan skala massa mu untuk menjaga aksi tetap tak-berdimensi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan ulang Lagrangian QED dan phi^4 dalam d = 4 - 2 epsilon dimensi dengan menyisipkan skala massa mu secara tepat sehingga kopling ter-renormalisasi tetap tak-berdimensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi d = 4 - 2 epsilon (dibedakan dengan tegas dari konvensi alternatif d = 4 - epsilon).</li>
    <li>Perubahan dimensi massa medan skalar [phi] = (d-2)/2 = 1 - epsilon dan fermion [psi] = (d-1)/2 = 3/2 - epsilon.</li>
    <li>Kebutuhan menyisipkan skala mu agar kopling g_0 = mu^epsilon g (QED) dan lambda_0 = mu^{2 epsilon} lambda (phi^4) memiliki dimensi tepat.</li>
    <li>Pergeseran ukuran integral momentum d^4k -&gt; mu^{2 epsilon} d^d k (atau menjaga ukuran d^d k dan menaruh mu pada verteks).</li>
    <li>Keunggulan konseptual: divergensi UV muncul sebagai kutub analitik 1/epsilon saat epsilon -&gt; 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>d = 4 - 2 epsilon adalah dimensi ruang-waktu analitik; epsilon adalah parameter regulator kecil; mu adalah skala massa sembarang (skala renormalisasi) dalam GeV; g_0 dan lambda_0 adalah kopling telanjang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penyesuaian dimensi: (1) Tetapkan [S] = 0 =&gt; [L] = d = 4 - 2 epsilon. (2) Hitung [phi] = 1 - epsilon, sehingga [phi^4] = 4 - 4 epsilon. (3) Agar [lambda_0 phi^4] = 4 - 2 epsilon, haruslah [lambda_0] = 2 epsilon =&gt; tulis lambda_0 = mu^{2 epsilon} Z_lambda lambda. (4) Untuk QED, [A_mu] = 1 - epsilon dan [psi_bar gamma^mu psi] = 3 - 2 epsilon, sehingga [e_0] = (4 - 2 epsilon) - (4 - 3 epsilon) = epsilon =&gt; tulis e_0 = mu^epsilon Z_e e.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan dimensi massa kopling Yukawa y_0 dalam operator L_Y = -y_0 psi_bar psi phi pada d = 4 - 2 epsilon. Kita peroleh [psi_bar psi phi] = 2(3/2 - epsilon) + (1 - epsilon) = 4 - 3 epsilon. Karena [L_Y] = 4 - 2 epsilon, maka [y_0] = (4 - 2 epsilon) - (4 - 3 epsilon) = +epsilon. Dengan demikian kita wajib menulis y_0 = mu^epsilon y. Latihan: Tentukan pangkat mu yang dibutuhkan bagi kopling interaksi trilinear skalar g_3 phi^3 dalam d = 6 - 2 epsilon.</p>

  <h4>Batas Cakupan</h4>
  <p>Menekankan konvensi d = 4 - 2 epsilon secara konsisten di seluruh Buku 40; penulisan alternatif d = 4 - epsilon hanya disinggung sebagai catatan perbandingan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jawaban atas kelemahan Pauli-Villars di Bab 2/E dan menyiapkan tahap manipulasi integrand pada Bab 3/B (Parameterisasi Feynman). Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Dimensional Regularization).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampurkan faktor mu^{2 epsilon} untuk QED (yang seharusnya mu^epsilon) atau menukar konvensi d = 4 - epsilon dan d = 4 - 2 epsilon yang mengubah faktor 2 pada fungsi beta.</p>

  </details>

  <details>
  <summary><h3>B. Parameterisasi Feynman dan Pergeseran Momentum Loop</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan beberapa propagator berbeda menjadi satu penyebut kuadratik simetris untuk diintegralkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan rumus parameterisasi Feynman untuk dua dan n propagator, melengkapi kuadrat momentum loop l = k + sum x_i q_i, dan menentukan massa efektif Delta.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas dasar Feynman 1/(AB) = int_0^1 dx / [x A + (1-x) B]^2.</li>
    <li>Generalisasi ke n propagator dengan kendala delta(sum x_i - 1) dan faktor (n-1)!.</li>
    <li>Melengkapi kuadrat pada penyebut untuk menemukan pergeseran momentum l = k + x p.</li>
    <li>Keabsahan mutlak pergeseran momentum l dalam regularisasi dimensi karena tidak ada batas bola tajam.</li>
    <li>Penghapusan suku ganjil l^mu pada pembilang serta proyeksi l^mu l^nu -&gt; (1/d) g^{mu nu} l^2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>A, B adalah faktor penyebut propagator; x_i in [0,1] adalah parameter Feynman; l adalah momentum loop tergeser; Delta adalah fungsi massa dan momentum eksternal bebas-l.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk 2 propagator: 1/[(k^2 - m_1^2)((k+p)^2 - m_2^2)] = int_0^1 dx / [l^2 - Delta]^2, dengan l = k + x p dan Delta = (1-x) m_1^2 + x m_2^2 - x(1-x) p^2. Untuk n propagator: prod_i A_i^(-1) = (n-1)! int_0^1 prod dx_i delta(sum x_i - 1) [sum x_i A_i]^(-n).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan Delta untuk bubble skalar bermassa sama m_1 = m_2 = m = 2 GeV pada momentum eksternal Euclidean p_E^2 = 4 GeV^2 (yaitu p^2 = -4 GeV^2) pada titik tengah x = 1/2. Substitusikan: Delta = m^2 - x(1-x) p^2 = 4 - (1/4)(-4) = 4 + 1 = 5 GeV^2. Nilai Delta &gt; 0 menjamin tidak ada ambang produksi partikel nyata. Latihan: Cari titik minimum Delta(x) untuk p^2 = 16 GeV^2 dan m_1 = m_2 = 2 GeV (ambang produksi pasangan).</p>

  <h4>Batas Cakupan</h4>
  <p>Dikhususkan bagi diagram satu-loop dan penyebut propagator skalar; penyatuan penyebut multi-loop memerlukan parameterisasi Schwinger lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan penetapan dimensi d = 4 - 2 epsilon dari Bab 3/A dan langsung memasok integrand ke rumus master Euler di Bab 3/C. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Feynman Parameters).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan proyeksi l^mu l^nu -&gt; (1/4) g^{mu nu} l^2 alih-alih (1/d) g^{mu nu} l^2, sehingga kehilangan bagian berhingga yang muncul dari perkalian (1/epsilon) × epsilon.</p>

  </details>

  <details>
  <summary><h3>C. Integral Master d-Dimensi dan Fungsi Gamma Euler</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan integral momentum Euclidean d-dimensi secara eksak dan mengekspansi kutub 1/epsilon dengan fungsi Gamma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan rumus master Euler untuk n propagator, mengekspansi Gamma(epsilon) di sekitar epsilon = 0, serta memisahkan kutub UV 1/epsilon beserta konstanta Euler-Mascheroni gamma_E.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Luas permukaan bola satuan (d-1)-dimensi Omega_{d-1} = 2 pi^{d/2} / Gamma(d/2).</li>
    <li>Integral Beta Euler untuk mengintegralkan koordinat radial Euclidean 0 hingga tak hingga.</li>
    <li>Rumus master Minkowski untuk int d^d l / (l^2 - Delta + i epsilon)^n dan versi berpangkat l^2.</li>
    <li>Sifat rekursi Gamma(z+1) = z Gamma(z) dan ekspansi kutub Gamma(epsilon) = 1/epsilon - gamma_E + O(epsilon).</li>
    <li>Asal mula kombinasi standar 1/epsilon - gamma_E + ln(4 pi) yang melatarbelakangi skema MS-bar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gamma(z) adalah fungsi Gamma Euler; gamma_E ≈ 0,5772156649 adalah konstanta Euler-Mascheroni; Delta &gt; 0 adalah parameter skala kuadratik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Integral master Minkowski: int d^d l / (2 pi)^d [1 / (l^2 - Delta + i epsilon)^n] = [i (-1)^n / (4 pi)^{d/2}] [Gamma(n - d/2) / Gamma(n)] Delta^{d/2 - n}. Untuk n = 2 dan d = 4 - 2 epsilon, substitusikan Gamma(epsilon) = 1/epsilon - gamma_E + O(epsilon) dan (4 pi mu^2 / Delta)^epsilon = 1 + epsilon ln(4 pi mu^2 / Delta) + O(epsilon^2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ekspansi I_2 = mu^{2 epsilon} int d^d l / (2 pi)^d [1 / (l^2 - Delta)^2] hingga orde O(epsilon^0). Dari rumus master dengan n=2: I_2 = [i / (4 pi)^2] Gamma(epsilon) (4 pi mu^2 / Delta)^epsilon = [i / (16 pi^2)] (1/epsilon - gamma_E + O(epsilon))(1 + epsilon ln(4 pi mu^2 / Delta) + O(epsilon^2)) = [i / (16 pi^2)] [1/epsilon - gamma_E + ln(4 pi) + ln(mu^2 / Delta) + O(epsilon)]. Numerik konstanta: ln(4 pi) - gamma_E ≈ 2,5310 - 0,5772 = 1,9538. Latihan: Turunkan ekspansi yang sama untuk integral berpangkat l^2 di pembilang (n = 2).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada integral master satu-loop dengan Delta &gt; 0; kelanjutan analitik untuk Delta &lt; 0 (bagian imajiner amplitudo) menggunakan Delta - i epsilon.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan integrand dari Bab 3/B dan mendampingi perluasan aljabar spinor pada Bab 3/D. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Master Integrals).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan suku perkalian silang antara kutub 1/epsilon dengan ekspansi epsilon ln(4 pi mu^2 / Delta) sehingga kehilangan ketergantungan skala logaritmik mu.</p>

  </details>

  <details>
  <summary><h3>D. Aljabar Matriks Dirac dalam d Dimensi</h3></summary>

  <p><strong>Catatan:</strong> Memperluas identitas kontraksi dan trace matriks gamma dari 4 dimensi ke dimensi kontinu d.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan seluruh identitas kontraksi matriks Dirac d-dimensi dari antikomutator Clifford dan menerapkannya pada trace diagram QED satu-loop.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Antikomutator fundamental {gamma^mu, gamma^nu} = 2 g^{mu nu} dengan kontraksi metrik g^mu_mu = d.</li>
    <li>Identitas kontraksi tunggal gamma^mu gamma_mu = d dan kontraksi bersarang gamma^mu gamma^nu gamma_mu = (2 - d) gamma^nu.</li>
    <li>Identitas dua dan tiga matriks gamma terjepit: gamma^mu gamma^alpha gamma^beta gamma_mu = 4 g^{alpha beta} - (4 - d) gamma^alpha gamma^beta.</li>
    <li>Konvensi trace identitas tr(1) = 4 pada regularisasi dimensi standar ('t Hooft-Veltman).</li>
    <li>Suku ekstra proporsional (d-4) = -2 epsilon yang berinteraksi dengan kutub 1/epsilon menghasilkan bagian berhingga baru.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>gamma^mu adalah matriks Dirac d-dimensi; g^{mu nu} adalah tensor metrik d-dimensi dengan tr(g) = g^mu_mu = d; epsilon = (4 - d)/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur kontraksi: (1) Gunakan gamma^mu gamma^nu = 2 g^{mu nu} - gamma^nu gamma^mu untuk memindahkan gamma^mu mendekati gamma_mu. (2) Ganti gamma^mu gamma_mu dengan d = 4 - 2 epsilon. Contoh: gamma^mu gamma^nu gamma_mu = (2 g^{mu nu} - gamma^nu gamma^mu) gamma_mu = 2 gamma^nu - d gamma^nu = (2 - d) gamma^nu = (-2 + 2 epsilon) gamma^nu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Sederhanakan gamma^mu gamma^alpha gamma^beta gamma^rho gamma_mu di d = 4 - 2 epsilon dan hitung koefisien epsilon-nya. Geser gamma^mu melewati gamma^alpha, gamma^beta, gamma^rho: hasil baku adalah -2 gamma^rho gamma^beta gamma^alpha + (4 - d) gamma^alpha gamma^beta gamma^rho. Substitusi d = 4 - 2 epsilon menghasilkan -2 gamma^rho gamma^beta gamma^alpha + 2 epsilon gamma^alpha gamma^beta gamma^rho. Saat dikalikan dengan kutub 1/epsilon dari integral loop, suku kedua menghasilkan kontribusi berhingga +2 gamma^alpha gamma^beta gamma^rho yang wajib dipertahankan. Latihan: Buktikan bahwa tr(gamma^mu gamma^nu) = 4 g^{mu nu} dan evaluasi kontraksinya g_{mu nu} tr(gamma^mu gamma^nu) = 4d.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada matriks gamma vektor bebas-gamma^5; perlakuan khusus matriks kiral gamma^5 dijelaskan secara terpisah di Bab 3/E.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi alat integral Bab 3/C untuk perhitungan diagram ber-fermion dan mengantarkan anomali dimensi gamma^5 pada Bab 3/E. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Dirac Algebra in d Dimensions).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai identitas 4-dimensi gamma^mu gamma^nu gamma_mu = -2 gamma^nu di dalam integral divergen sehingga menghilangkan bagian berhingga dari (-2 epsilon) × (1/epsilon).</p>

  </details>

  <details>
  <summary><h3>E. Masalah gamma^5 di Dimensi Kontinu</h3></summary>

  <p><strong>Catatan:</strong> Membedah inkonsistensi aljabar antara antikomutasi gamma^5 dengan sifat siklik trace di d != 4.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara aljabar mengapa gamma^5 tidak dapat sekaligus bersifat antikomutatif di semua d dimensi dan memiliki trace siklik tak nol, serta memahami prinsip pemisahan subruang HVBM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi gamma^5 = i gamma^0 gamma^1 gamma^2 gamma^3 yang terikat secara intrinsik pada 4 dimensi.</li>
    <li>Bukti kontradiksi aljabar bahwa {gamma^5, gamma^mu} = 0 untuk semua mu mengakibatkan tr(gamma^5 gamma^alpha gamma^beta gamma^rho gamma^sigma) = 0 pada d != 4.</li>
    <li>Konvensi 't Hooft-Veltman-Breitenlohner-Maison (HVBM): memecah ruang d menjadi subruang 4D dan subruang (d-4)D.</li>
    <li>Aturan antikomutasi {gamma^5, gamma^mu_4D} = 0 dan komutasi [gamma^5, gamma^mu_{d-4}] = 0 pada skema HVBM.</li>
    <li>Pengenalan ringkas skema alternatif naive dimensional regularization (NDR) yang aman pada diagram bebas anomali kiral.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>gamma^5 adalah matriks kiral; g_bar^{mu nu} adalah metrik subruang 4D (trace = 4); g_hat^{mu nu} adalah metrik subruang evanescent (d-4)D (trace = d - 4 = -2 epsilon).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur HVBM: (1) Pecah setiap indeks Lorentz dan momentum menjadi bagian 4D (bergaris atas) dan bagian (d-4)D (bertopi): gamma^mu = gamma_bar^mu + gamma_hat^mu. (2) Terapkan {gamma^5, gamma_bar^mu} = 0 dan [gamma^5, gamma_hat^mu] = 0. (3) Pertahankan sifat siklik trace agar tr(gamma^5 gamma^alpha gamma^beta gamma^rho gamma^sigma) = -4 i epsilon^{alpha beta rho sigma} tetap hidup di subruang 4D.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tunjukkan kontradiksi antikomutasi penuh di d != 4. Misalkan T = tr(gamma^5 gamma^mu gamma^nu gamma^rho gamma^sigma). Sisipkan (1/d) gamma^alpha gamma_alpha = 1 ke dalam trace: T = (1/d) tr(gamma^alpha gamma_alpha gamma^5 gamma^mu gamma^nu gamma^rho gamma^sigma). Jika gamma^5 antikomutasi dengan seluruh d matriks gamma, memindahkan gamma_alpha memutari trace memberi T = (1/d)(-1)(8 - d) T = [(d - 8)/d] T, yaitu (d - 4) T = 0 (dengan memperhitungkan tanda kontraksi standar). Akibatnya untuk d != 4, haruslah T = 0 identik! Latihan: Cek nilai antikomutator dan komutator gamma^5 dengan gamma_mu gamma^mu di skema HVBM.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas prinsip konsistensi gamma^5 untuk perhitungan satu-loop; penerapan presisi tinggi pada anomali segitiga ABJ dibahas dalam topik lanjutan QFT.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan pembahasan aljabar Dirac Bab 3/D dan mengantar bukti keunggulan simetri gauge regularisasi dimensi pada Bab 3/F. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (gamma5 Problem).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan sifat siklik trace, antikomutasi {gamma^5, gamma^mu} = 0, dan trace tak-nol tr(gamma^5 gamma^a gamma^b gamma^c gamma^d) = -4i eps^{abcd} secara serentak pada d != 4.</p>

  </details>

  <details>
  <summary><h3>F. Keunggulan Invariansi Gauge pada Dimensional Regularization</h3></summary>

  <p><strong>Catatan:</strong> Merangkum alasan mengapa regularisasi dimensi menjadi standar emas untuk QED, QCD, dan teori elektrolemah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi secara langsung bahwa regularisasi dimensi melenyapkan integral tadpole tak-bermassa dan menghasilkan polarisasi vakum QED transversal secara otomatis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelestarian penuh invariansi Lorentz d-dimensi dan simetri pergeseran variabel loop k -&gt; k + a.</li>
    <li>Aturan integral tanpa skala (scaleless integral): int d^d k / (k^2)^n = 0 secara analitik.</li>
    <li>Hilangnya suku massa foton palsu g_{mu nu} Lambda^2 tanpa perlu menambah medan fiktif Pauli-Villars.</li>
    <li>Pelestarian otomatis identitas Ward-Takahashi (QED) dan identitas Slavnov-Taylor (Yang-Mills/QCD).</li>
    <li>Kelemahan praktis: regularisasi dimensi menukar divergensi daya (kuadratik) menjadi kutub 1/epsilon sehingga menyembunyikan informasi sensitivitas cutoff fisik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pi^{mu nu}(q) adalah polarisasi vakum foton d-dimensi; I_scaleless = int d^d k (k^2)^{-n} adalah integral tanpa skala massa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti transversalitas: Dalam d dimensi, evaluasi polarisasi vakum QED menghasilkan suku m^2 g^{mu nu} proportional terhadap Gamma(1 - d/2) Delta^{d/2 - 1} + (d/2 - 1) Gamma(1 - d/2) Delta^{d/2 - 1} yang tepat saling meniadakan melalui identitas (d/2 - 1) Gamma(1 - d/2) = -Gamma(2 - d/2). Tersisa tepat (q^2 g^{mu nu} - q^mu q^nu) Pi(q^2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Evaluasi selisih koefisien non-transversal q = 0 dalam d = 4 - 2 epsilon untuk polarisasi vakum QED. Suku pertama dari l^2 menghasilkan [2(2/d - 1)] int d^d l l^2 / (l^2 - m^2)^2. Dengan rumus master, int d^d l l^2 / (l^2 - m^2)^2 = (d/2) [Gamma(1 - d/2) / Gamma(2 - d/2)] m^2 int d^d l / (l^2 - m^2)^2. Substitusi Gamma(1 - d/2) = Gamma(2 - d/2) / (1 - d/2) menghasilkan faktor (2/d - 1) × (d/2) / (1 - d/2) = -1, yang tepat membatalkan suku +m^2 dari pembilang sehingga Pi^{mu nu}(0) = 0 identik untuk semua epsilon! Latihan: Buktikan bahwa int d^d k / k^4 = 0 dengan memisahkan wilayah UV dan IR (1/epsilon_UV - 1/epsilon_IR).</p>

  <h4>Batas Cakupan</h4>
  <p>Menyimpulkan kekuatan regularisasi dimensi sebagai regulator perturbatif; analisis sensitivitas cutoff fisik dibahas lewat RG Wilsonian di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup perangkat regularisasi Bab 3 dan membuka penerapannya pada teori counterterm skalar phi^4 di Bab 4/A. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Gauge Invariance in Dim Reg).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap int d^d k / k^4 = 0 berarti tidak ada divergensi sama sekali, padahal sebenarnya terjadi pembatalan antara divergensi UV dan IR.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Teori Perturbasi Ber-Counterterm pada phi^4</h2></summary>

<p><strong>Catatan:</strong> Mengaplikasikan regularisasi dimensi ke model skalar paling sederhana—teori phi^4—dari definisi counterterm hingga skema renormalisasi MS-bar.</p>

  <details>
  <summary><h3>A. Hubungan Medan dan Parameter Telanjang vs Ter-renormalisasi</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan ulang Lagrangian phi^4 ke dalam suku fisik terukur ditambah suku counterterm untuk menyerap kutub 1/epsilon.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan Lagrangian telanjang phi^4 menjadi Lagrangian ter-renormalisasi dan tiga counterterm delta_Z, delta_m, delta_lambda beserta aturan Feynman masing-masing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi penskalaan ulang medan phi_0 = sqrt(Z) phi untuk menormalkan residu pole propagator.</li>
    <li>Dekomposisi faktor renormalisasi Z = 1 + delta_Z, m_0^2 Z = m^2 + delta_m, dan lambda_0 Z^2 = mu^{2 epsilon}(lambda + delta_lambda).</li>
    <li>Aturan Feynman baru: verteks 2-titik i(p^2 delta_Z - delta_m) dan verteks 4-titik -i mu^{2 epsilon} delta_lambda.</li>
    <li>Sifat berhingga setiap fungsi Green ter-renormalisasi saat epsilon -&gt; 0.</li>
    <li>Perbedaan konvensi antara menulis delta_m^2 vs delta_m (di mana delta_m memiliki dimensi massa kuadrat).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>phi_0, m_0, lambda_0 adalah medan, massa, dan kopling telanjang; Z adalah faktor renormalisasi fungsi gelombang; delta_Z, delta_m, delta_lambda adalah counterterm orde O(lambda) dan lebih tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari L = (1/2)(partial phi_0)^2 - (1/2) m_0^2 phi_0^2 - (lambda_0/4!) phi_0^4. Substitusi phi_0 = Z^{1/2} phi, definisikan delta_Z = Z - 1, delta_m = m_0^2 Z - m^2, dan mu^{2 epsilon} delta_lambda = lambda_0 Z^2 - mu^{2 epsilon} lambda. Maka L = L_ren + L_ct dengan L_ct = (1/2) delta_Z (partial phi)^2 - (1/2) delta_m phi^2 - (mu^{2 epsilon} delta_lambda / 4!) phi^4.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika pada orde satu-loop diperoleh Z = 1, m_0^2 = m^2 [1 - lambda/(32 pi^2 epsilon)], hitung delta_Z dan delta_m. Karena Z = 1, maka delta_Z = 0. Lalu delta_m = m_0^2 Z - m^2 = -lambda m^2 / (32 pi^2 epsilon). Nilai numerik untuk lambda = 0,1, m = 100 GeV, dan epsilon = 0,01 adalah delta_m ≈ -0,1 × 10000 / (315,83 × 0,01) ≈ -316,6 GeV^2. Latihan: Tunjukkan aturan Feynman untuk verteks counterterm 2-titik di ruang momentum.</p>

  <h4>Batas Cakupan</h4>
  <p>Dikhususkan untuk teori skalar real Z_2-simetris tanpa suku phi^3; teori gauge dengan faktor Z_1, Z_2, Z_3 dibahas di Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani teknik regularisasi dimensi Bab 3/F menuju evaluasi eksplisit diagram tadpole pada Bab 4/B. Sumber: https://users.jyu.fi/~kainulai/Sites/QFT-2_2024/harj/QFT-2_2024_5.pdf | Jyvaskyla QFT-2 (Counterterms).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan faktor mu^{2 epsilon} pada suku counterterm 4-titik sehingga dimensi massa delta_lambda tidak cocok dengan lambda.</p>

  </details>

  <details>
  <summary><h3>B. Koreksi Satu-Loop Massa (Tadpole) dan Counterterm delta_m^2</h3></summary>

  <p><strong>Catatan:</strong> Menghitung diagram satu-loop pertama yang benar-benar divergen pada teori medan kuantum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung diagram tadpole satu-loop pada teori phi^4 menggunakan regularisasi dimensi dan menentukan counterterm delta_m untuk membatalkan kutub 1/epsilon.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor simetri S = 2 untuk diagram tadpole phi^4.</li>
    <li>Independensi diagram tadpole terhadap momentum eksternal p sehingga delta_Z^(1) = 0.</li>
    <li>Evaluasi integral master n = 1 dalam d = 4 - 2 epsilon.</li>
    <li>Pemisahan kutub -i lambda m^2 / (32 pi^2 epsilon) dan logaritma ln(mu^2/m^2).</li>
    <li>Konfirmasi bahwa dalam teori skalar tak bermassa (m=0), tadpole lenyap identik di regularisasi dimensi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>S = 2 adalah faktor simetri loop tadpole; M^2(p^2) adalah koreksi diri-energi 1PI; delta_m^(1) adalah counterterm massa orde satu-loop.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kontribusi tadpole: -i Sigma_tad = (1/2) (-i lambda mu^{2 epsilon}) int d^d k / (2 pi)^d [i / (k^2 - m^2 + i epsilon)]. Menggunakan rumus master n=1: int = [i / (16 pi^2)] (-m^2) [1/epsilon - gamma_E + ln(4 pi) + 1 + ln(mu^2/m^2)]. Hasil: -i Sigma_tad = -i [lambda m^2 / (32 pi^2)] [1/epsilon - gamma_E + ln(4 pi) + 1 + ln(mu^2/m^2)]. Tambahkan counterterm -i delta_m^(1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan delta_m^(1) dalam skema On-Shell (syarat Sigma_ren(m^2) = 0) dan skema MS. Dalam skema MS, hanya kutub 1/epsilon yang dibuang: delta_m^(MS) = -lambda m^2 / (32 pi^2 epsilon). Dalam skema On-Shell: delta_m^(OS) = -[lambda m^2 / (32 pi^2)] [1/epsilon - gamma_E + ln(4 pi) + 1 + ln(mu^2/m^2)]. Untuk mu = m, selisih massa kuadrat antara kedua skema adalah m_OS^2 - m_MSbar^2 = (lambda m^2 / (32 pi^2)) × 1. Jika lambda = 0,5 dan m = 100 GeV, pergeseran numerik massa adalah delta(m^2) ≈ 15,83 GeV^2 (pergeseran massa sekitar +0,079 GeV). Latihan: Verifikasi bahwa pada d = 4 - 2 epsilon, faktor simetri S = 2 muncul dari 4 × 3 / 4! = 1/2.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas koreksi massa satu-loop saja; koreksi gelombang Z pada dua-loop disajikan di Bab 4/D.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Lagrangian counterterm Bab 4/A dan dilanjutkan oleh koreksi verteks 4-titik pada Bab 4/C. Sumber: https://users.jyu.fi/~kainulai/Sites/QFT-2_2024/harj/QFT-2_2024_5.pdf | Jyvaskyla QFT-2 (phi4 Tadpole).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah memasukkan faktor simetri (memakai 1/4! alih-alih 1/2) sehingga koefisien pole delta_m meleset sebesar faktor 12.</p>

  </details>

  <details>
  <summary><h3>C. Koreksi Satu-Loop Verteks 4-Titik (Saluran s, t, u)</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi tiga diagram bubble Mandelstam yang melahirkan lari kopling lambda pada teori phi^4.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjumlahkan kontribusi saluran s, t, dan u pada verteks 4-titik satu-loop, mengekstrak koefisien pole 1/epsilon, serta menentukan counterterm delta_lambda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur topologi tiga saluran Mandelstam: s = (p_1+p_2)^2, t = (p_1-p_3)^2, dan u = (p_1-p_4)^2.</li>
    <li>Faktor simetri S = 2 pada setiap saluran sehingga total faktor penjumlahan pole adalah 3/2.</li>
    <li>Evaluasi integral bubble V(p^2) = int_0^1 dx [1/epsilon - gamma_E + ln(4 pi) + ln(mu^2/Delta(p^2))].</li>
    <li>Ekstraksi kutub total: +3 i lambda^2 / (32 pi^2 epsilon) sehingga delta_lambda^(MS) = +3 lambda^2 / (32 pi^2 epsilon).</li>
    <li>Pembentukan amplitudo berhingga dengan menggabungkan suku logaritmik ketiga saluran.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>s, t, u adalah invarian Mandelstam; Delta(p^2) = m^2 - x(1-x) p^2; V(p^2) adalah fungsi loop bubble 1PI; delta_lambda^(1) adalah counterterm kopling satu-loop.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Amplitudo 4-titik hingga satu-loop: i M = -i lambda mu^{2 epsilon} + (-i lambda mu^{2 epsilon})^2 [i V(s) + i V(t) + i V(u)] - i mu^{2 epsilon} delta_lambda, dengan i V(p^2) = [i / (32 pi^2)] [1/epsilon - gamma_E + ln(4 pi) + int_0^1 dx ln(mu^2/Delta(p^2))]. Menuntut bagian pole hilang memberikan delta_lambda^(MS) = +3 lambda^2 / (32 pi^2 epsilon).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan koefisien pole dan bagian berhingga i M pada titik simetris s = t = u = 0 (batas momentum rendah) dalam skema MS-bar pada mu = m. Untuk tiap saluran pada p^2 = 0, Delta = m^2 sehingga ln(mu^2/Delta) = 0. Jumlah tiga saluran: i M = -i lambda + i lambda^2 [3 / (32 pi^2)] [1/epsilon - gamma_E + ln(4 pi)] - i delta_lambda^(MS-bar). Karena delta_lambda^(MS-bar) = [3 lambda^2 / (32 pi^2)] [1/epsilon - gamma_E + ln(4 pi)], hasilnya tepat i M = -i lambda. Jika mu = 2m, ln(mu^2/m^2) = ln 4 ≈ 1,3863 dan koreksi satu-loop menjadi +3 lambda^2 (1,3863) / (32 pi^2) ≈ +0,01317 lambda^2. Latihan: Cek kembali faktor 3 di depan 1/(32 pi^2 epsilon) dan hubungkan dengan beta(lambda) di Bab 7/C.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada orde satu-loop dan hamburan elastis 2-&gt;2; kontribusi dua-loop untuk Z dibahas pada Bab 4/D.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi koreksi massa Bab 4/B dan mengantarkan renormalisasi kuat medan dua-loop di Bab 4/D. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (phi4 Four-Point Vertex).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung saluran s dan melupakan saluran t dan u sehingga koefisien beta(lambda) salah sebesar faktor 3.</p>

  </details>

  <details>
  <summary><h3>D. Renormalisasi Kuat Medan Z pada Dua-Loop (Sunset Diagram)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan mengapa koreksi gelombang medan phi^4 baru muncul pertama kali pada orde dua-loop.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa diagram sunset adalah kontribusi pertama yang bergantung pada p^2 dan mengekstrak pole 1/epsilon penentu delta_Z^(2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan delta_Z^(1) = 0 di phi^4: diagram tadpole tidak membawa aliran momentum eksternal p.</li>
    <li>Topologi diagram matahari terbit (sunset): dua verteks phi^4 dihubungkan oleh tiga propagator internal.</li>
    <li>Faktor simetri S = 3! = 6 pada ketiga garis internal yang identik.</li>
    <li>Pemisahan divergensi kuadratik (diserap massa) dan divergensi logaritmik p^2 / epsilon (diserap delta_Z).</li>
    <li>Hasil klasik pole dua-loop delta_Z^(2) = -lambda^2 / [12 (16 pi^2)^2 epsilon].</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sigma_sunset(p^2) adalah diri-energi dua-loop; d Sigma / dp^2 adalah turunan terhadap momentum eksternal; delta_Z^(2) adalah counterterm gelombang orde lambda^2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kontribusi dua-loop pada diri-energi: i Sigma_sunset(p^2) = [(-i lambda mu^{2 epsilon})^2 / 6] int [d^d k_1 d^d k_2 / (2 pi)^{2d}] i^3 / [(k_1^2 - m^2)(k_2^2 - m^2)((p - k_1 - k_2)^2 - m^2)]. Untuk mengambil koefisien p^2, diferensiasi terhadap p^2 lalu evaluasi bagian divergen 1/epsilon: diperoleh pole pada p^2 sebesar +i p^2 lambda^2 / [12 (16 pi^2)^2 epsilon]. Menuntut pembatalan dengan i p^2 delta_Z menghasilkan delta_Z^(2) = -lambda^2 / [12 (16 pi^2)^2 epsilon].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung nilai numerik koefisien dimensi anomali medan gamma_phi = (1/2) mu d ln Z / d mu dari delta_Z^(2) = -lambda^2 / [12 (16 pi^2)^2 epsilon]. Dengan d = 4 - 2 epsilon dan lambda_0 = mu^{2 epsilon} lambda, diperoleh gamma_phi = 2 epsilon × (-1) × [lambda^2 / (12 (16 pi^2)^2 epsilon)] = lambda^2 / [12 (16 pi^2)^2]. Evaluasi koefisien numerik: 1 / [12 × (157,9137)^2] = 1 / 299240,8 ≈ 3,342 × 10^(-6). Untuk lambda = 1, gamma_phi ≈ 3,342 × 10^(-6). Latihan: Bandingkan koefisien gamma_phi ini dengan eta = 2 gamma_phi(lambda*) = epsilon^2 / 54 pada Bab 11/D.</p>

  <h4>Batas Cakupan</h4>
  <p>Menampilkan hasil pole dua-loop dan penurunan cepat ke gamma_phi; evaluasi lengkap integral Mellin-Barnes dua-loop berada di luar cakupan bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan daftar counterterm satu- dan dua-loop phi^4 dari Bab 4/B–4/C serta menyiapkan perbandingan skema renormalisasi di Bab 4/E. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Two-Loop Wavefunction).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah membagi faktor 1/2 dari definisi gamma_phi atau melupakan faktor 3! = 6 pada simetri tiga propagator internal.</p>

  </details>

  <details>
  <summary><h3>E. Skema On-Shell vs MS vs MS-bar</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan tiga aturan baku dalam menentukan bagian berhingga dari counterterm renormalisasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan syarat definisi counterterm pada skema On-Shell, MS (Minimal Subtraction), dan MS-bar, serta menghitung konversi parameter antar skema secara kuantitatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebebasan memilih bagian berhingga counterterm tanpa mengubah observabel fisik di orde tak hingga.</li>
    <li>Skema On-Shell: massa fisik tepat pada kutub propagator dan residu tepat sama dengan 1.</li>
    <li>Skema MS ('t Hooft, 1973): counterterm hanya memuat kutub murni 1/epsilon^k.</li>
    <li>Skema MS-bar (Bardeen et al., 1978): menyerap kombinasi universal S_epsilon = 1/epsilon - gamma_E + ln(4 pi).</li>
    <li>Hubungan skala efektif antara MS dan MS-bar: mu_MSbar^2 = 4 pi exp(-gamma_E) mu_MS^2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>mu_MS dan mu_MSbar adalah skala renormalisasi pada masing-masing skema; gamma_E ≈ 0,5772 adalah konstanta Euler-Mascheroni; c_fin adalah bagian berhingga counterterm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan konversi skala: Karena hasil integral satu-loop memuat [1/epsilon - gamma_E + ln(4 pi) + ln(mu_MS^2 / Delta)], tulis konstanta sebagai ln(4 pi e^{-gamma_E}). Maka ln(4 pi e^{-gamma_E} mu_MS^2 / Delta) = ln(mu_MSbar^2 / Delta) dengan definisi mu_MSbar = sqrt(4 pi) e^{-gamma_E / 2} mu_MS.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung rasio numerik mu_MSbar / mu_MS dan selisih logaritma ln(mu_MSbar^2 / mu_MS^2). Kita hitung ln(4 pi) - gamma_E = 2,531024 - 0,577216 = 1,953808. Maka mu_MSbar / mu_MS = exp(1,953808 / 2) = exp(0,976904) ≈ 2,6562. Artinya, jika suatu perhitungan MS memakai mu_MS = 100 GeV, skala setara pada skema MS-bar adalah mu_MSbar ≈ 265,6 GeV. Latihan: Tunjukkan bahwa perbedaan kopling antara dua skema hanya berawal pada orde O(lambda^2) dan tidak memengaruhi koefisien beta_0.</p>

  <h4>Batas Cakupan</h4>
  <p>Diterapkan pada model skalar phi^4 sebagai prototipe umum; penggunaan skema MS-bar pada QED dan QCD dilanjutkan di Bab 5 dan Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup studi kasus phi^4 Bab 4 dan menjadi fondasi pemilihan skema pada renormalisasi QED satu-loop di Bab 5/A. Sumber: https://users.jyu.fi/~kainulai/Sites/QFT-2_2024/harj/QFT-2_2024_5.pdf | Jyvaskyla QFT-2 (MS vs MS-bar).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira parameter massa dan kopling MS-bar adalah nilai fisik yang langsung terbaca di detektor eksperimen.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Renormalisasi Elektrodinamika Kuantum (QED) Satu-Loop</h2></summary>

<p><strong>Catatan:</strong> Menerapkan seluruh perangkat Bab 3–4 ke teori gauge fisik pertama: polarisasi vakum, energi diri elektron, momen magnetik anomali Schwinger, identitas Ward, dan pergeseran Lamb.</p>

  <details>
  <summary><h3>A. Polarisasi Vakum Foton dan Renormalisasi Muatan Z_3</h3></summary>

  <p><strong>Catatan:</strong> Menghitung koreksi satu-loop propagator foton untuk menemukan faktor Z_3 dan penyaringan muatan listrik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi diagram loop fermion pada propagator foton menggunakan regularisasi dimensi, membuktikan struktur transversal, dan mengekstrak Z_3.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda minus ekstra akibat satu loop fermion tertutup dan trace 4 matriks gamma.</li>
    <li>Penerapan identitas aljabar Dirac d-dimensi pada pembilang trace Tr[gamma^mu (l_slash + m) gamma^nu (l_slash - q_slash + m)].</li>
    <li>Pembentukan struktur transversal eksak (q^2 g^{mu nu} - q^mu q^nu) Pi(q^2).</li>
    <li>Ekstraksi kutub UV Pi(q^2) = -(e^2 / (12 pi^2)) [1/epsilon - gamma_E + ln(4 pi)] + bagian berhingga.</li>
    <li>Hubungan renormalisasi muatan e = sqrt(Z_3) e_0 (berkat Z_1 = Z_2 pada Bab 5/D).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Z_3 = 1 + delta_3 adalah faktor renormalisasi medan foton; Pi(q^2) adalah fungsi polarisasi vakum skalar; alpha = e^2 / (4 pi) adalah konstanta struktur halus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) Tulis i Pi^{mu nu}(q) = (-1) (-i e mu^epsilon)^2 int d^d k / (2 pi)^d Tr[gamma^mu i(k_slash+m) gamma^nu i(k_slash+q_slash+m)] / [(k^2-m^2)((k+q)^2-m^2)]. (2) Gunakan parameterisasi Feynman dengan Delta = m^2 - x(1-x)q^2. (3) Integralkan dalam d = 4 - 2 epsilon dan pakai int_0^1 x(1-x) dx = 1/6. (4) Diperoleh delta_3^(MS-bar) = -e^2 / (12 pi^2 epsilon_bar) = -alpha / (3 pi epsilon_bar).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung koefisien pole delta_3^(MS) dan nilai numerik koefisien di depan 1/epsilon untuk satu rasa fermion bermuatan Q = 1 (elektron). Dengan alpha = 1/137,036, alpha / (3 pi) = 1 / (3 × 3,141593 × 137,036) = 7,742 × 10^(-4). Maka Z_3^(MS) = 1 - 7,742 × 10^(-4) / epsilon. Cek batas on-shell: pada |q^2| &gt;&gt; m^2, bagian berhingga adalah -(alpha/(3 pi))[ln(-q^2/m^2) - 5/3]. Latihan: Hitung ulang delta_3 jika terdapat N_f fermion bermuatan Q_i.</p>

  <h4>Batas Cakupan</h4>
  <p>Dihitung untuk satu-loop fermion bermuatan Q=1 di QED murni; kontribusi quark dan lepton penuh pada skala elektrolemah dibahas pada Bab 7/D dan Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan aturan regularisasi dimensi Bab 3/F dan skema MS-bar Bab 4/E; diteruskan oleh energi diri elektron pada Bab 5/B. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (QED Vacuum Polarization).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda minus dari loop fermion tertutup sehingga tanda fungsi beta QED terbalik menjadi negatif.</p>

  </details>

  <details>
  <summary><h3>B. Energi Diri Elektron (Self-Energy) dan Renormalisasi Massa Z_m</h3></summary>

  <p><strong>Catatan:</strong> Menghitung koreksi satu-loop propagator elektron di gauge Feynman untuk mendapatkan delta_2 dan delta_m.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi diagram self-energy elektron satu-loop dalam gauge Feynman (xi = 1), memisahkan suku sebanding p_slash dan m, serta menentukan Z_2 dan delta_m.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur propagator foton gauge Feynman -i g_{mu nu} / k^2.</li>
    <li>Penerapan kontraksi gamma^mu (l_slash + m) gamma_mu = (2 - d) l_slash + d m di d dimensi.</li>
    <li>Parameterisasi Feynman menghasilkan Delta = (1-x)^2 m^2 - x(1-x) p^2 + x lambda^2 (lambda adalah pengatur IR foton).</li>
    <li>Pemisahan koefisien p_slash (untuk Z_2) dan koefisien m (untuk Z_m).</li>
    <li>Ketergantungan Z_2 pada pilihan gauge xi dibandingkan invariansi gauge pada massa fisik m.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sigma(p_slash) adalah energi diri elektron 1PI; Z_2 = 1 + delta_2 adalah faktor renormalisasi medan elektron; delta_m adalah counterterm massa; xi adalah parameter gauge R_xi (xi=1 adalah gauge Feynman).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis -i Sigma(p) = (-i e mu^epsilon)^2 int d^d k / (2 pi)^d gamma^mu [i(k_slash + m)/(k^2 - m^2)] gamma_mu [-i / (p - k)^2]. Dengan parameter Feynman dan l = k - x p, pembilang menjadi (2 - d) x p_slash + d m. Integrasi d = 4 - 2 epsilon memberi pole: Sigma(p_slash) = [e^2 / (16 pi^2 epsilon)] (-p_slash + 4 m) + berhingga. Maka delta_2^(MS) = -e^2 / (16 pi^2 epsilon) dan Z_m^(MS) = 1 - 3 e^2 / (16 pi^2 epsilon).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Verifikasi koefisien -3 pada Z_m = 1 - 3 alpha / (4 pi epsilon) dari Z_2 m_0 = m + delta_m. Dari pembatalan pole -p_slash + 4 m di propagator (p_slash - m - Sigma(p_slash) + delta_2 p_slash - delta_m), haruslah delta_2 = -alpha/(4 pi epsilon) dan delta_m = -4 m alpha/(4 pi epsilon). Maka m_0 = (m + delta_m)/Z_2 ≈ m [1 + (-4 + 1) alpha/(4 pi epsilon)] = m [1 - 3 alpha/(4 pi epsilon)]. Numerik koefisien 3 alpha / (4 pi) = 3 / (4 pi × 137,036) ≈ 1,742 × 10^(-3). Latihan: Tunjukkan bahwa koreksi massa on-shell relatif di gauge Feynman bernilai berhingga (3 alpha / 4 pi) [ln(mu^2/m^2) + 4/3] saat mu -&gt; m.</p>

  <h4>Batas Cakupan</h4>
  <p>Dihitung di gauge Feynman (xi = 1); pembuktian bahwa Z_m bebas dari xi dibahas lewat identitas RGE di Bab 12/B.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan renormalisasi foton Bab 5/A dan mengantarkan perhitungan koreksi verteks pada Bab 5/C. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Electron Self-Energy).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menyamakan pole delta_m dengan Z_m - 1 tanpa membagi dengan faktor renormalisasi medan Z_2 (kehilangan selisih +1 sehingga mendapat -4 bukan -3).</p>

  </details>

  <details>
  <summary><h3>C. Koreksi Verteks Gamma^{mu} dan Momen Magnetik Anomali Schwinger</h3></summary>

  <p><strong>Catatan:</strong> Membedah verteks QED satu-loop untuk memisahkan faktor bentuk Dirac F_1 (divergen UV) dan Pauli F_2 (konvergen UV, prediksi Schwinger).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendekomposisi verteks QED satu-loop menjadi faktor bentuk F_1(q^2) dan F_2(q^2) melalui identitas Gordon, membuktikan F_2(0) bebas divergensi UV, dan menghitung nilai numerik momen magnetik anomali elektron.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dekomposisi Lorentz umum verteks on-shell: Gamma^mu(p',p) = F_1(q^2) gamma^mu + [i sigma^{mu nu} q_nu / (2m)] F_2(q^2).</li>
    <li>Penggunaan tiga parameter Feynman x + y + z = 1 untuk loop segitiga elektron-foton-elektron.</li>
    <li>Identitas Gordon: u_bar(p') gamma^mu u(p) = u_bar(p') [(p'+p)^mu / (2m) + i sigma^{mu nu} q_nu / (2m)] u(p).</li>
    <li>Faktor bentuk F_1(0) menyerap divergensi UV (menghasilkan Z_1 = 1 - alpha/(4 pi epsilon)) dan divergensi IR.</li>
    <li>Faktor bentuk F_2(0) konvergen mutlak tanpa regulator UV maupun IR, menghasilkan prediksi terkenal Schwinger (1948).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>F_1(q^2) adalah faktor bentuk Dirac; F_2(q^2) adalah faktor bentuk Pauli; sigma^{mu nu} = (i/2)[gamma^mu, gamma^nu]; a_e = (g - 2)/2 = F_2(0) adalah momen magnetik anomali elektron.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur F_2(0): (1) Tulis diagram segitiga satu-loop dengan x+y+z=1 dan Delta = (1-z)^2 m^2 - x y q^2. (2) Pisahkan suku (p'+p)^mu dari pembilang lalu terapkan identitas Gordon untuk mengubahnya menjadi -i sigma^{mu nu} q_nu. (3) Di q^2 = 0, integralkan momentum loop d=4: F_2(0) = [alpha / pi] int_0^1 dx dy dz delta(x+y+z-1) [z(1-z)] / (1-z)^2 = [alpha / pi] int_0^1 dz z = alpha / (2 pi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung nilai numerik momen magnetik anomali Schwinger a_e = F_2(0) = alpha / (2 pi) untuk konstanta struktur halus alpha = 1 / 137,035999. Substitusi: a_e = 1 / (2 × 3,14159265 × 137,035999) = 1 / 861,02257 ≈ 0,00116141 (sehingga g - 2 = alpha / pi ≈ 0,00232282). Bandingkan dengan nilai eksperimen presisi tinggi a_e ≈ 0,00115965: koreksi satu-loop Schwinger saja sudah akurat hingga ~0,15%! Latihan: Evaluasi integral parameter Feynman int_0^1 dx int_0^{1-x} dy [z/(1-z)] dengan z = 1-x-y dan buktikan hasilnya 1/2.</p>

  <h4>Batas Cakupan</h4>
  <p>Dihitung hingga orde satu-loop O(alpha); koreksi dua-loop hingga lima-loop (QED presisi) berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan Z_2 dari Bab 5/B dan menjadi bahan pembuktian kesamaan Z_1 = Z_2 pada Bab 5/D. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (QED Vertex &amp; Anomalous Magnetic Moment).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menuliskan a_e = alpha / pi (yang seharusnya nilai g - 2, sedangkan a_e = (g-2)/2 = alpha / (2 pi)) atau lupa identitas Gordon saat memisahkan F_1 dan F_2.</p>

  </details>

  <details>
  <summary><h3>D. Identitas Ward-Takahashi dan Pembuktian Z_1 = Z_2</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan konsekuensi langsung simetri gauge Abelian: renormalisasi muatan listrik hanya berasal dari polarisasi vakum foton.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan identitas Ward diferensial dari identitas Ward-Takahashi dan membuktikan bahwa counterterm verteks Z_1 tepat sama dengan renormalisasi medan elektron Z_2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas Ward-Takahashi: q_mu Gamma^mu(p+q, p) = S^(-1)(p+q) - S^(-1)(p).</li>
    <li>Limit q -&gt; 0 menghasilkan identitas Ward diferensial: Gamma^mu(p, p) = partial S^(-1)(p) / partial p_mu.</li>
    <li>Dekomposisi propagator penuh S^(-1)(p) = p_slash - m - Sigma(p) dan verteks penuh Gamma^mu = gamma^mu + Lambda^mu.</li>
    <li>Hubungan langsung antar fungsi satu-loop: Lambda^mu(p,p) = -partial Sigma(p) / partial p_mu.</li>
    <li>Konsekuensi fundamental universalitas muatan: e = Z_2 Z_3^{1/2} Z_1^{-1} e_0 = Z_3^{1/2} e_0 (tidak bergantung pada jenis partikel).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gamma^mu(p', p) adalah fungsi verteks 1PI penuh; S(p) adalah propagator elektron penuh; Lambda^mu adalah koreksi loop verteks; Z_1 adalah faktor renormalisasi verteks.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti Z_1 = Z_2: Tulis identitas Ward bagi besaran ter-renormalisasi: Z_1 Gamma^mu_R(p,p) = partial [Z_2 S_R^(-1)(p)] / partial p_mu. Pada syarat normalisasi on-shell (p_slash = m), ruas kiri adalah Z_1 gamma^mu dan ruas kanan adalah Z_2 gamma^mu. Karena itu Z_1 / Z_2 = 1 =&gt; Z_1 = Z_2 eksak di seluruh orde perturbasi QED.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Verifikasi secara eksplisit pada orde satu-loop MS (Bab 5/B dan 5/C) bahwa pole 1/epsilon pada delta_1 dan delta_2 identik. Dari Bab 5/B, bagian p_slash pada Sigma(p) adalah -[alpha/(4 pi epsilon)] p_slash, sehingga -partial Sigma/partial p_mu = +[alpha/(4 pi epsilon)] gamma^mu. Agar verteks renormalisasi gamma^mu + Lambda^mu + delta_1 gamma^mu berhingga, haruslah delta_1 = -alpha/(4 pi epsilon), yang persis sama dengan delta_2 = -alpha/(4 pi epsilon) dari Bab 5/B! Numerik keduanya: -alpha/(4 pi) ≈ -5,807 × 10^(-4) / epsilon. Latihan: Turunkan identitas aljabar 1/(k_slash - m) q_slash 1/(k_slash + q_slash - m) = 1/(k_slash - m) - 1/(k_slash + q_slash - m).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk simetri gauge Abelian U(1); pada teori non-Abelian SU(N), identitas Ward digantikan oleh identitas Slavnov-Taylor sehingga Z_1 != Z_2.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara eksak Bab 5/B dan Bab 5/C serta menjadi dasar perhitungan efek fisik terukur pada Bab 5/E. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Ward-Takahashi Identity).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Z_1 = Z_2 tetap berlaku pada teori Yang-Mills non-Abelian sehingga keliru menghitung fungsi beta QCD.</p>

  </details>

  <details>
  <summary><h3>E. Pergeseran Lamb (Lamb Shift) dan Potensial Uehling</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan polarisasi vakum QED yang abstrak dengan koreksi energi nyata pada spektrum atom hidrogen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan potensial Uehling dari limit non-relativistik polarisasi vakum QED dan mengestimasi kontribusinya terhadap pergeseran tingkat energi 2S_{1/2} - 2P_{1/2} atom hidrogen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Limit non-relativistik polarisasi vakum: V(q) = -(e^2 / |vec q|^2) [1 - Pi(-|vec q|^2)].</li>
    <li>Transformasi Fourier ke ruang posisi menghasilkan koreksi jarak pendek potensial Uehling delta V_Ueh(r).</li>
    <li>Taksiran asimptotik jarak pendek (r &lt;&lt; 1/m_e) dan peluruhan eksponensial exp(-2 m_e r) pada jarak jauh (r &gt;&gt; 1/m_e).</li>
    <li>Evaluasi gangguan orde pertama &lt;2S| delta V_Ueh |2S&gt; menggunakan fakta |psi_{2S}(0)|^2 != 0 sedangkan |psi_{2P}(0)|^2 = 0.</li>
    <li>Kontribusi polarisasi vakum (-27 MHz) terhadap total pergeseran Lamb (+1057 MHz) bersama self-energy elektron (+1084 MHz).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>delta V_Ueh(r) adalah potensial koreksi Uehling; a_0 = 1/(alpha m_e) adalah jari-jari Bohr; m_e = 0,511 MeV adalah massa elektron; |psi_{2S}(0)|^2 = 1/(8 pi a_0^3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aproksimasi lokal potensial Uehling untuk r &lt;&lt; a_0: delta V_Ueh(r) ≈ -[4 alpha^2 / (15 m_e^2)] delta^3(vec r). Pergeseran energi orde pertama pada orbital 2S adalah Delta E_VP = &lt;2S| delta V_Ueh |2S&gt; = -[4 alpha^2 / (15 m_e^2)] × [1 / (8 pi a_0^3)] = -alpha^5 m_e / (30 pi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung nilai numerik kontribusi polarisasi vakum Delta E_VP = -alpha^5 m_e / (30 pi) pada tingkat 2S atom hidrogen (dalam satuan frekuensi Delta nu = Delta E / h, di mana 1 eV = 2,418 × 10^8 MHz). Dengan alpha = 1/137,036 (alpha^5 = 2,069 × 10^(-11)) dan m_e = 5,110 × 10^5 eV: Delta E_VP = -(2,069 × 10^(-11) × 5,110 × 10^5) / (30 × 3,14159) = -1,122 × 10^(-7) eV. Dikonversi ke frekuensi: -1,122 × 10^(-7) × 2,418 × 10^8 MHz ≈ -27,1 MHz (tanda negatif berarti tingkat 2S lebih terikat karena menembus awan penyaringan muatan). Latihan: Jelaskan secara fisis mengapa tingkat 2P_{1/2} hampir tidak mengalami pergeseran Uehling.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas kontribusi polarisasi vakum murni pada tingkat 2S hidrogen; perhitungan lengkap bagian self-energy (+1084 MHz) memerlukan pemisahan energi rendah Bethe.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup studi kasus QED satu-loop dari Bab 5/A–5/D dan mengantar formalisme umum aliran skala pada Bab 6/A (Persamaan Callan-Symanzik). Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Uehling Potential &amp; Lamb Shift).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda pada koreksi potensial Uehling (menulis +27 MHz alih-alih -27 MHz), padahal mendekati inti atom muatan efektif terasa lebih kuat sehingga energi potensial lebih negatif.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Persamaan Callan-Symanzik dan Fungsi Beta</h2></summary>

<p><strong>Catatan:</strong> Menurunkan persamaan diferensial aliran skala dari kebebasan fungsi Green telanjang terhadap skala renormalisasi mu, mengekstrak fungsi beta dari kutub 1/epsilon, dan membuktikan independensi skema pada orde dua-loop.</p>

  <details>
  <summary><h3>A. Kebebasan Fungsi Green Telanjang dari Skala Renormalisasi mu</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan prinsip dasar bahwa besaran telanjang sama sekali tidak mengetahui pilihan skala renormalisasi mu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan diferensial Callan-Symanzik untuk fungsi korelasi n-titik ter-renormalisasi dari identitas mu d G_0^{(n)} / d mu = 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan perkalian antara fungsi Green telanjang dan ter-renormalisasi: G_0^{(n)} = Z^{n/2} G_R^{(n)}.</li>
    <li>Turunan total terhadap ln mu pada parameter telanjang (g_0, m_0, epsilon) tetap menghasilkan nol.</li>
    <li>Penerapan aturan rantai terhadap variabel ter-renormalisasi (mu, g(mu), m(mu)).</li>
    <li>Kemunculan suku tambahan n gamma(g) akibat perubahan normalisasi medan Z(mu).</li>
    <li>Bentuk simetris persamaan Callan-Symanzik untuk fungsi 1PI Gamma^{(n)} dengan tanda -n gamma(g).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>G_0^{(n)} dan G_R^{(n)} adalah fungsi Green n-titik telanjang dan ter-renormalisasi; Z adalah faktor renormalisasi medan; mu adalah skala renormalisasi; gamma = (1/2) mu d ln Z / d mu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari mu d/dmu [Z^{n/2} G_R^{(n)}(p_i; g, m, mu)] = 0 pada g_0, m_0 tetap. Bagi dengan Z^{n/2}: [mu partial/partial mu + (mu dg/dmu) partial/partial g + (mu dm/dmu) partial/partial m + n (1/2 mu d ln Z/dmu)] G_R^{(n)} = 0. Definisikan beta(g) = mu dg/dmu, gamma_m(g) = (mu/m) dm/dmu, dan gamma(g) = (1/2) mu d ln Z/dmu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Terapkan persamaan Callan-Symanzik pada propagator skalar tak bermassa G_R^{(2)}(p) = i / [p^2 (1 + c g ln(mu^2/(-p^2)))] dengan Z = 1 (gamma = 0) dan m = 0. Hitung mu partial G_R^{(2)} / partial mu ≈ -i (2 c g) / p^2. Agar persamaan [mu partial/partial mu + beta(g) partial/partial g] G_R^{(2)} = 0 terpenuhi hingga orde g, turunan beta(g) partial G_R^{(2)}/partial g juga harus sama dengan +i (2 c g)/p^2 (yang baru aktif pada orde berikutnya bila terdapat faktor g di depan). Pada fungsi 4-titik V = g [1 - b g ln(mu^2/(-p^2))], syarat mu dV/dmu = -2 b g^2 + beta(g) = 0 langsung memberi beta(g) = +2 b g^2. Latihan: Turunkan persamaan Callan-Symanzik untuk fungsi verteks 1PI Gamma_R^{(n)} = Z^{n/2} Gamma_0^{(n)}.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas bentuk homogen skema MS/MS-bar bebas-massa; persamaan Callan-Symanzik tak-homogen pada skema momentum-substraction di luar fokus subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi hasil QED satu-loop Bab 5/E menjadi hukum diferensial umum dan dilanjutkan oleh definisi formal beta dan gamma pada Bab 6/B. Sumber: https://users.jyu.fi/~kainulai/Sites/QFT-2_2024/harj/QFT-2_2024_5.pdf | Jyvaskyla QFT-2 (Callan-Symanzik).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda antara n gamma untuk fungsi Green terhubung G^{(n)} dan -n gamma untuk fungsi verteks amputasi 1PI Gamma^{(n)}.</p>

  </details>

  <details>
  <summary><h3>B. Definisi Fungsi Beta beta(g) = mu dg/dmu dan Dimensi Anomali gamma(g)</h3></summary>

  <p><strong>Catatan:</strong> Menafsirkan fungsi beta dan dimensi anomali sebagai generator perubahan kopling dan skala medan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan tanda fisis fungsi beta dan memahami mengapa dimensi skala total medan kuantum berubah dari Delta_0 menjadi Delta_0 + gamma(g).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi baku fungsi beta beta(g) = mu dg/dmu dan koefisien ekspansi loop beta(g) = beta_0 g^3/(16 pi^2) + ....</li>
    <li>Tafsiran fisis tanda: beta &gt; 0 berarti kopling menguat di UV (screening), beta &lt; 0 berarti kopling melemah di UV (anti-screening).</li>
    <li>Definisi dimensi anomali medan gamma(g) = (1/2) mu d ln Z / d mu (waspada faktor 1/2 dan perbedaan tanda antar buku teks).</li>
    <li>Perilaku hukum pangkat propagator di sekitar titik tetap: G^{(2)}(p) ~ (p^2)^{-1 + gamma*}.</li>
    <li>Definisi dimensi anomali massa gamma_m(g) = -(mu/m) dm/dmu (atau + sesuai konvensi buku yang dikunci di Bab 12/B).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t = ln(mu/mu_0) adalah parameter waktu aliran RG; beta(g) = dg/dt; gamma(g) adalah dimensi anomali medan; Delta_0 = (d-2)/2 adalah dimensi kanonik skalar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk teori skalar tak bermassa di titik tetap g* dengan beta(g*) = 0, persamaan Callan-Symanzik menjadi [mu partial/partial mu + 2 gamma(g*)] G^{(2)}(p; mu) = 0. Analisis dimensional mensyaratkan G^{(2)}(p; mu) = (1/p^2) F(p/mu), sehingga [-p partial/partial p + 2 gamma*] F(p/mu) = 0, yang solusinya adalah F(p/mu) = C (p/mu)^{2 gamma*}. Jadi G^{(2)}(p) ~ p^{-2 + 2 gamma*}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika sebuah teori skalar pada d=4 memiliki titik tetap dengan dimensi anomali medan gamma* = 0,05, hitung dimensi skala total medan phi dan eksponen peluruhan propagator G^{(2)}(p) serta G^{(2)}(x). Dimensi total medan adalah Delta_phi = Delta_0 + gamma* = 1 + 0,05 = 1,05. Di ruang momentum, G^{(2)}(p) ~ p^{-2 + 2(0,05)} = p^{-1,90}. Di ruang posisi, G^{(2)}(x) ~ |x|^{-2 Delta_phi} = |x|^{-2,10} (meluruh lebih cepat dari perilaku medan bebas |x|^{-2}). Latihan: Periksa konsistensi hubungan eta = 2 gamma* pada model Ising 3D di mana eta ≈ 0,036.</p>

  <h4>Batas Cakupan</h4>
  <p>Menetapkan definisi standar gamma(g) dan beta(g) di seluruh Buku 40; hubungan kuantitatif dengan kutub 1/epsilon diturunkan pada Bab 6/C.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti penurunan Callan-Symanzik Bab 6/A dan menyediakan definisi yang langsung diekstrak dari MS pada Bab 6/C. Sumber: https://users.jyu.fi/~kainulai/Sites/QFT-2_2024/harj/QFT-2_2024_5.pdf | Jyvaskyla QFT-2 (Beta &amp; Anomalous Dimension).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan konvensi tanda gamma = +(1/2) mu d ln Z/dmu dengan -(1/2) mu d ln Z/dmu antar rujukan berbeda sehingga nilai eta menjadi negatif.</p>

  </details>

  <details>
  <summary><h3>C. Ekstraksi Fungsi Beta dari Koefisien Pole 1/epsilon di Skema MS</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan rumus sakti 't Hooft yang memungkinkan pembacaan beta(g) dan gamma(g) murni dari residu pole 1/epsilon.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rumus ekstraksi fungsi beta dan dimensi anomali dari g_0 = mu^{a epsilon} Z_g g dalam konvensi d = 4 - 2 epsilon dan mengujinya pada phi^4 serta QED.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi Laurent faktor renormalisasi MS: Z_g = 1 + sum_{k=1}^infty z_k(g) / epsilon^k.</li>
    <li>Diferensiasi mu d g_0 / d mu = 0 pada d = 4 - 2 epsilon dengan eksponen dimensi a (a=1 untuk e, y, g_YM; a=2 untuk lambda).</li>
    <li>Pemisahan koefisien orde O(epsilon^1), O(epsilon^0), dan O(epsilon^{-k}) (syarat kutub 't Hooft).</li>
    <li>Rumus akhir fungsi beta 4D: beta(g) = a g^2 d z_1(g) / d g.</li>
    <li>Konfirmasi bahwa kutub tingkat tinggi 1/epsilon^2, 1/epsilon^3 dikendalikan sepenuhnya oleh kutub tunggal 1/epsilon.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>a adalah eksponen dimensi kopling dalam g_0 = mu^{a epsilon} Z_g g (a=1 untuk gauge/Yukawa, a=2 untuk phi^4); z_1(g) adalah koefisien pole tunggal 1/epsilon pada Z_g.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ln g_0 = a epsilon ln mu + ln Z_g(g) + ln g. Turunkan terhadap ln mu: 0 = a epsilon + [d ln Z_g/dg + 1/g] beta(g, epsilon). Substitusi beta(g, epsilon) = -a epsilon g + beta(g) dan Z_g = 1 + z_1/epsilon + O(epsilon^{-2}). Samakan koefisien orde epsilon^0: 0 = -a g (d z_1/dg) + beta(g)/g =&gt; beta(g) = a g^2 d z_1(g) / d g. Dengan cara sama, gamma(g) = -(1/2) a g d z_{phi,1} / d g.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ekstrak fungsi beta phi^4 dan QED menggunakan rumus beta(g) = a g^2 d z_1 / dg. (a) Pada phi^4 (Bab 4/C): lambda_0 = mu^{2 epsilon} (lambda + delta_lambda) sehingga a = 2 dan Z_lambda = 1 + 3 lambda / (32 pi^2 epsilon), artinya z_1(lambda) = 3 lambda / (32 pi^2). Maka beta(lambda) = 2 lambda^2 × [3 / (32 pi^2)] = 3 lambda^2 / (16 pi^2). (b) Pada QED (Bab 5/A): e_0 = Z_3^{-1/2} mu^epsilon e sehingga a = 1 dan Z_e = Z_3^{-1/2} = 1 + e^2 / (24 pi^2 epsilon), artinya z_1(e) = e^2 / (24 pi^2). Maka beta(e) = 1 × e^2 × [2e / (24 pi^2)] = +e^3 / (12 pi^2). Latihan: Buktikan syarat kutub 't Hooft untuk orde 1/epsilon pada Z_g: beta(g) dz_1/dg = a g dz_2/dg.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku khusus pada skema pengurangan minimal (MS dan MS-bar) di mana z_k tidak bergantung secara eksplisit pada mu atau m.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan jembatan komputasi langsung dari counterterm Bab 4–5 menuju penyelesaian aliran skala pada Bab 6/D. Sumber: https://users.jyu.fi/~kainulai/Sites/QFT-2_2024/harj/QFT-2_2024_5.pdf | Jyvaskyla QFT-2 (MS Beta Extraction).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan a = 1 untuk phi^4 pada konvensi d = 4 - 2 epsilon sehingga fungsi beta lambda meleset faktor 2.</p>

  </details>

  <details>
  <summary><h3>D. Penyelesaian Persamaan Callan-Symanzik dengan Running Coupling</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan metode karakteristik untuk menyerap logaritma besar ln(Q/mu) ke dalam kopling berlari g_bar(Q).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan persamaan Callan-Symanzik untuk fungsi korelasi tak bermassa dengan metode karakteristik dan mengidentifikasi solusi integral kopling berlari.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebutuhan meresum logaritma besar ln(Q/mu) yang merusak ekspansi perturbatif naif saat Q &gt;&gt; mu.</li>
    <li>Pemisahan persamaan diferensial parsial menjadi sistem ODE karakteristik terhadap s = ln(Q/mu).</li>
    <li>Persamaan aliran kopling berlari: d g_bar(s) / ds = beta(g_bar(s)) dengan syarat awal g_bar(0) = g.</li>
    <li>Faktor eksponensial dimensi anomali: exp(int_0^s ds' n gamma(g_bar(s'))).</li>
    <li>Interpretasi fisis: teori di skala Q identik dengan teori yang dievaluasi pada mu = Q menggunakan kopling g_bar(Q).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>s = ln(Q/mu) adalah parameter skala; g_bar(s) atau g(Q) adalah kopling berlari; D adalah dimensi massa kanonik fungsi Green.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk fungsi 1PI teramputasi tak bermassa Gamma^{(n)}(s p_i; mu, g), gabungkan analisis dimensional dengan Callan-Symanzik: [-partial/partial s + beta(g) partial/partial g - n gamma(g)] Gamma^{(n)}(s p_i) = (D - n gamma) -&gt; solusi umum: Gamma^{(n)}(Q) = Q^D Gamma^{(n)}(mu; g_bar(Q)) exp(-n int_g^{g_bar(Q)} [gamma(g') / beta(g')] dg').</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Selesaikan persamaan kopling berlari satu-loop dg/d(ln mu) = c g^3 dengan c = +1/(12 pi^2) (QED). Pisahkan variabel: dg/g^3 = c d(ln mu). Integral dari (mu_0, g_0) ke (mu, g) memberi -1/(2 g^2) + 1/(2 g_0^2) = c ln(mu/mu_0). Maka g^2(mu) = g_0^2 / [1 - 2 c g_0^2 ln(mu/mu_0)]. Cek numerik untuk e_0^2 = 4 pi / 137,036 ≈ 0,09170 dan mu/mu_0 = 100 (ln 100 = 4,6052): 2 c e_0^2 ln 100 = [2/(12 pi^2)] × 0,09170 × 4,6052 ≈ 0,00713, sehingga e^2(mu) ≈ 0,09170 / (1 - 0,00713) ≈ 0,09236. Latihan: Ulangi integrasi untuk beta(g) = -b_0 g^3 (asymptotically free).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada rezim energi jauh melampaui massa partikel (Q &gt;&gt; m) atau di dalam teori tak bermassa; efek ambang massa dibahas di Bab 7/D dan Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan fungsi beta dari Bab 6/C dan diuji sifat invariansi skemanya pada Bab 6/E. Sumber: https://users.jyu.fi/~kainulai/Sites/QFT-2_2024/harj/QFT-2_2024_5.pdf | Jyvaskyla QFT-2 (Method of Characteristics).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan ln(Q/mu) berharga besar ke dalam kopling tetap g(mu) alih-alih mengevaluasi ekspansi pada mu = Q dengan g(Q).</p>

  </details>

  <details>
  <summary><h3>E. Sifat Independen Skema pada Koefisien beta_0 dan beta_1</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan secara aljabar mengapa dua kopling dari skema berbeda tetap menghasilkan beta_0 dan beta_1 yang identik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa transformasi redefinisi kopling perturbasi g' = g + c_1 g^3 + c_2 g^5 + ... meninggalkan koefisien beta_0 dan beta_1 tak berubah, sementara beta_2 bergantung skema.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk transformasi redefinisi kopling umum antar dua skema renormalisasi (mis. MS-bar dan MOM).</li>
    <li>Aturan rantai untuk fungsi beta baru: beta'(g') = (dg'/dg) beta(g).</li>
    <li>Ekspansi Taylor kedua ruas hingga orde g^7 untuk membandingkan beta_0, beta_1, dan beta_2.</li>
    <li>Pembatalan eksak koefisien c_1 pada orde g^3 (beta_0) dan g^5 (beta_1).</li>
    <li>Kemunculan ketergantungan skema pertama kali pada orde tiga-loop beta_2' = beta_2 + c_1 beta_1 + (c_2 - c_1^2) beta_0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>g dan g' adalah kopling dalam dua skema berbeda; c_1, c_2 adalah konstanta berhingga redefinisi skema; beta_0, beta_1, beta_2 adalah koefisien satu-, dua-, dan tiga-loop.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Misalkan beta(g) = -beta_0 g^3 - beta_1 g^5 - beta_2 g^7 dan g' = g + c_1 g^3 + c_2 g^5. Hitung dg'/dg = 1 + 3 c_1 g^2 + 5 c_2 g^4. Maka beta'(g') = (1 + 3 c_1 g^2 + 5 c_2 g^4)(-beta_0 g^3 - beta_1 g^5 - beta_2 g^7). Substitusi balik g = g' - c_1 g'^3 + (3 c_1^2 - c_2) g'^5 ke dalam -beta_0' g'^3 - beta_1' g'^5 - beta_2' g'^7 dan samakan tiap pangkat g'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Verifikasi secara eksplisit koefisien g'^3, g'^5, dan g'^7 dari ekspansi di atas. Ruas kiri: -beta_0' g'^3 - beta_1' g'^5 - beta_2' g'^7 = -beta_0' (g^3 + 3 c_1 g^5 + (3 c_1^2 + 3 c_2) g^7) - beta_1' (g^5 + 5 c_1 g^7) - beta_2' g^7. Ruas kanan: -beta_0 g^3 - (beta_1 + 3 c_1 beta_0) g^5 - (beta_2 + 3 c_1 beta_1 + 5 c_2 beta_0) g^7. Pada orde g^3: beta_0' = beta_0. Pada orde g^5: beta_1' + 3 c_1 beta_0 = beta_1 + 3 c_1 beta_0 =&gt; beta_1' = beta_1! Pada orde g^7: beta_2' = beta_2 + c_1 beta_1 + (2 c_2 - 3 c_1^2) beta_0 (bergantung skema). Latihan: Tunjukkan hasil serupa untuk teori phi^4 dengan g' = g + c_1 g^2 + c_2 g^3.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk teori ber-kopling tunggal; pada teori multi-kopling seperti Model Standar, beta_1 pun harus diuji terhadap pencampuran skema.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup teori umum Callan-Symanzik Bab 6 dan langsung diaplikasikan pada model nyata QED, phi^4, dan QCD di Bab 7–8. Sumber: https://users.jyu.fi/~kainulai/Sites/QFT-2_2024/harj/QFT-2_2024_5.pdf | Jyvaskyla QFT-2 (Scheme Independence).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira nilai beta_2 pada skema MS-bar bersifat universal sebagaimana beta_0 dan beta_1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Running Coupling pada phi^4, QED, dan Kutub Landau</h2></summary>

<p><strong>Catatan:</strong> Mempelajari perilaku kopling berlari bertanda positif (charge screening), munculnya kutub Landau di UV, efek ambang massa Appelquist-Carazzone, dan peran dimensi d = 4 - epsilon.</p>

  <details>
  <summary><h3>A. Lari Kopling QED: beta(e) = +e^3 / (12 pi^2)</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan lari konstanta struktur halus alpha(mu) dari penyaringan muatan listrik di vakum kuantum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan aliran alpha(mu) dari faktor Z_3 QED satu-loop, menghitung nilai alpha(M_Z) dari alpha(m_e), dan menafsirkan fenomena charge screening.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekstraksi beta(e) = +e^3 / (12 pi^2) dari Z_3 = 1 - e^2 / (12 pi^2 epsilon).</li>
    <li>Konversi ke konstanta struktur halus alpha = e^2 / (4 pi): mu d alpha / d mu = +2 alpha^2 / (3 pi).</li>
    <li>Penyelesaian analitik alpha(mu) = alpha(mu_0) / [1 - (2 alpha(mu_0) / (3 pi)) ln(mu / mu_0)].</li>
    <li>Penjelasan fisis charge screening: pasangan e+e- virtual memolarisasi vakum sehingga muatan inti terasa lebih besar pada jarak pendek.</li>
    <li>Evaluasi pergeseran alpha^(-1) dari skala elektron (~137) menuju skala boson Z (~128 dengan seluruh fermion bermuatan).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>alpha(mu) = e^2(mu) / (4 pi) adalah konstanta struktur halus berlari; m_e = 0,511 MeV; M_Z = 91,19 GeV; Q_f adalah muatan listrik fermion dalam satuan e.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dari Z_3 = 1 - e^2/(12 pi^2 epsilon) dan e_0 = Z_3^{-1/2} mu^epsilon e, diperoleh beta(e) = +e^3/(12 pi^2). Untuk alpha = e^2/(4 pi), d alpha/d(ln mu) = [2e/(4 pi)] beta(e) = +2 alpha^2/(3 pi). Pisahkan variabel: d(1/alpha) / d(ln mu) = -2/(3 pi) =&gt; 1/alpha(mu) = 1/alpha(mu_0) - [2/(3 pi)] ln(mu/mu_0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung 1/alpha(M_Z) dari kontribusi murni loop elektron saja (m_e = 0,511 MeV ke M_Z = 91.188 MeV) mulai dari 1/alpha(m_e) = 137,036. Pertama, hitung ln(M_Z / m_e) = ln(91188 / 0,511) = ln(1,7845 × 10^5) = 12,092. Selanjutnya, [2 / (3 pi)] × 12,092 = 0,21221 × 12,092 = 2,566. Jadi kontribusi elektron saja menurunkan 1/alpha dari 137,036 menjadi 137,036 - 2,566 = 134,47 (penambahan muon, tau, dan lima rasa quark menurunkan lagi menuju nilai terukur ~127,95). Latihan: Verifikasi koefisien -2/(3 pi) berubah menjadi -(2/3 pi) sum_f N_c Q_f^2 bila menyertakan banyak fermion.</p>

  <h4>Batas Cakupan</h4>
  <p>Dihitung untuk rezim satu-loop QED murni; penyatuan skala tinggi elektrolemah-kuat disajikan pada Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan rumus ekstraksi beta Bab 6/C ke hasil Z_3 Bab 5/A dan langsung mengantar paradoks energi ekstrem pada Bab 7/B. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Running of QED Coupling).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah memakai istilah anti-screening untuk QED, padahal tanda beta(e) &gt; 0 menunjukkan charge screening (penyaringan muatan).</p>

  </details>

  <details>
  <summary><h3>B. Kutub Landau (Landau Pole) dan Trivialitas Kuantum</h3></summary>

  <p><strong>Catatan:</strong> Menghitung skala energi raksasa tempat kopling QED satu-loop secara formal meledak menuju tak hingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung skala kutub Landau Lambda_L untuk QED dan teori phi^4 serta menjelaskan konsekuensi fisis trivialitas kuantum dalam batas kontinum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kutub Landau sebagai skala energi mu = Lambda_L ketika penyebut 1/alpha(Lambda_L) = 0.</li>
    <li>Evaluasi eksponensial Lambda_L = m_e exp[3 pi / (2 alpha(m_e))] ≈ 10^{286} GeV pada QED satu-loop.</li>
    <li>Perbandingan dengan skala Planck M_Pl ≈ 1,22 × 10^{19} GeV yang jauh lebih rendah dari Lambda_L QED.</li>
    <li>Paradoks trivialitas kuantum: memaksakan Lambda_L -&gt; tak hingga memaksa kopling energi rendah alpha(m_e) -&gt; 0.</li>
    <li>Penyelesaian modern melalui paradigma EFT: QED dan phi^4 adalah teori efektif di bawah skala fisika baru.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lambda_L adalah skala kutub Landau dalam GeV; M_Pl ≈ 1,22 × 10^{19} GeV adalah massa Planck; alpha(m_e) ≈ 1/137,036.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan 1/alpha(Lambda_L) = 0 pada 1/alpha(Lambda_L) = 1/alpha(m_e) - [2/(3 pi)] ln(Lambda_L / m_e). Selesaikan logaritma: ln(Lambda_L / m_e) = 3 pi / [2 alpha(m_e)], sehingga Lambda_L = m_e exp(3 pi / [2 alpha(m_e)]).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung orde besar skala kutub Landau Lambda_L untuk QED murni (hanya 1 elektron, alpha^{-1} = 137,036, m_e = 5,11 × 10^{-4} GeV). Eksponen: (3 pi / 2) × 137,036 = 4,71239 × 137,036 = 645,77. Konversi ke basis 10: 645,77 / ln(10) = 645,77 / 2,30259 = 280,45. Kalikan dengan m_e (~5 × 10^{-4} GeV ≈ 10^{-3,29} GeV): Lambda_L ≈ 10^{277} GeV (dengan seluruh fermion Model Standar yang mempercepat lari alpha, Lambda_L turun tajam namun tetap jauh di atas skala Planck). Latihan: Hitung Lambda_L untuk QED dengan 10 spesies elektron identik dan bandingkan dengan M_Pl.</p>

  <h4>Batas Cakupan</h4>
  <p>Merupakan analisis ekstrapolasi satu-loop; di dekat kutub Landau teori perturbasi sendiri tidak lagi sah sehingga hanya menandakan perlunya teori baru di UV.</p>

  <h4>Keterkaitan</h4>
  <p>Menyimpulkan konsekuensi ekstrem Bab 7/A dan dilanjutkan oleh studi kasus serupa pada teori skalar phi^4 di Bab 7/C. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Landau Pole).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan alam semesta benar-benar memiliki muatan tak hingga di Lambda_L, padahal pendekatan satu-loop gagal saat alpha(mu) &gt;= 1.</p>

  </details>

  <details>
  <summary><h3>C. Lari Kopling pada Teori Skalar phi^4: beta(lambda) = 3 lambda^2 / (16 pi^2)</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan persamaan aliran kopling kuartik skalar dan mengaplikasikannya pada batas atas massa Higgs perturbatif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengintegrasikan persamaan beta(lambda) = 3 lambda^2 / (16 pi^2), menemukan kutub Landau teori phi^4, dan menghubungkannya dengan batas trivialitas massa Higgs.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konfirmasi beta(lambda) = +3 lambda^2 / (16 pi^2) dari hasil pole saluran s, t, u Bab 4/C.</li>
    <li>Integrasi ODE memberi lambda(mu) = lambda_0 / [1 - (3 lambda_0 / (16 pi^2)) ln(mu/mu_0)].</li>
    <li>Letak kutub Landau skalar Lambda_L = mu_0 exp[16 pi^2 / (3 lambda_0)].</li>
    <li>Sensitivitas dramatis Lambda_L terhadap nilai lambda_0 karena faktor 1/lambda_0 di dalam eksponen.</li>
    <li>Kaitan langsung dengan batas trivialitas kuartik Higgs di Model Standar murni.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>lambda(mu) adalah kopling kuartik berlari pada skala mu; mu_0 adalah skala referensi (mis. v = 246 GeV); Lambda_L adalah skala kutub Landau phi^4.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dari d lambda / d(ln mu) = 3 lambda^2 / (16 pi^2), pisahkan d lambda / lambda^2 = [3 / (16 pi^2)] d(ln mu). Integrasi memberi -1/lambda(mu) + 1/lambda_0 = [3 / (16 pi^2)] ln(mu/mu_0), atau lambda(mu) = lambda_0 / [1 - (3 lambda_0 / (16 pi^2)) ln(mu/mu_0)].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk mu_0 = 246 GeV dan kopling kuartik awal lambda_0 = 1,0, hitung skala kutub Landau Lambda_L. Eksponen: 16 pi^2 / (3 × 1,0) = 157,9137 / 3 = 52,638. Konversi ke basis 10: 52,638 / 2,30259 = 22,860. Jadi Lambda_L ≈ 246 × 10^{22,86} GeV ≈ 1,78 × 10^{25} GeV. Namun jika lambda_0 = 2,0, eksponen terpotong setengah menjadi 26,319 (~10^{11,43}), sehingga Lambda_L anjlok menjadi ≈ 6,6 × 10^{13} GeV (jauh di bawah skala Planck!). Latihan: Hitung lambda(mu) pada mu = 10^4 GeV untuk lambda_0(100 GeV) = 0,5.</p>

  <h4>Batas Cakupan</h4>
  <p>Dihitung untuk teori skalar real tunggal satu-loop; efek kopling top-quark dan gauge terhadap stabilitas Higgs dibahas pada Bab 13/D.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi keluarga teori bertanda beta positif setelah Bab 7/A–7/B dan diteruskan oleh perlakuan ambang massa pada Bab 7/D. Sumber: https://users.jyu.fi/~kainulai/Sites/QFT-2_2024/harj/QFT-2_2024_5.pdf | Jyvaskyla QFT-2 (phi4 Running Coupling).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menyalin penyebut sebagai 32 pi^2 (lupa faktor a = 2 dari d = 4 - 2 epsilon) sehingga Lambda_L meleset secara eksponensial.</p>

  </details>

  <details>
  <summary><h3>D. Efek Ambang (Threshold Effects) dan Decoupling Appelquist-Carazzone</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana partikel bermassa berat M berhenti berkontribusi pada lari kopling ketika energi turun di bawah M.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan perilaku polarisasi vakum QED di bawah dan di atas ambang massa fermion M serta menerapkan teorema decoupling Appelquist-Carazzone.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelemahan skema MS-bar naif: koefisien fungsi beta tidak otomatis mati saat mu &lt; M.</li>
    <li>Limit asimptotik polarisasi vakum QED pada |q^2| &lt;&lt; M^2: Pi(q^2) - Pi(0) ≈ -(alpha / (15 pi)) (q^2 / M^2) -&gt; 0.</li>
    <li>Pernyataan Teorema Appelquist-Carazzone (1975): partikel berat terdekopel secara daya O(E^2/M^2) pada teori efektif energi rendah.</li>
    <li>Solusi praktis dalam MS-bar: jalankan RGE dengan n_f aktif lalu lakukan matching di ambang mu = M.</li>
    <li>Pengecualian teorema decoupling pada teori pemecahan simetri spontan (mis. quark top berat melalui kopling Yukawa).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M adalah massa partikel berat; E = sqrt(|q^2|) adalah skala energi proses; n_f adalah jumlah spesies fermion aktif dengan massa m_i &lt; mu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ekspansi limit momentum rendah |q^2| &lt;&lt; M^2 dari fungsi polarisasi vakum on-shell: Pi_ren(q^2) = -(2 alpha / pi) int_0^1 dx x(1-x) ln[1 - x(1-x) q^2 / M^2] ≈ +(2 alpha / pi) (q^2 / M^2) int_0^1 dx x^2 (1-x)^2 = +(alpha / (15 pi)) (q^2 / M^2), karena int_0^1 x^2 (1-x)^2 dx = 1/30.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Bandingkan besar kontribusi loop muon (M_mu = 105,7 MeV) pada polarisasi vakum QED di energi atom hidrogen (q_E = 1 MeV) terhadap energi LEP (q_E = 91,2 GeV). Di q_E = 1 MeV (&lt;&lt; M_mu): |Delta alpha / alpha| ≈ [alpha / (15 pi)] (1 / 105,7)^2 = 1,55 × 10^(-4) × 8,95 × 10^(-5) ≈ 1,39 × 10^(-8) (sangat tertekan dan dapat diabaikan!). Di q_E = 91,2 GeV (&gt;&gt; M_mu): |Delta alpha / alpha| ≈ [alpha / (3 pi)] [2 ln(91200 / 105,7) - 5/3] = 7,74 × 10^(-4) × 11,85 ≈ 9,17 × 10^(-3) (hampir 1%!). Latihan: Verifikasi nilai integral Beta int_0^1 x^2 (1-x)^2 dx = Gamma(3) Gamma(3) / Gamma(6) = 1/30.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas decoupling QED/QCD pada skema on-shell dan motivasi matching; rincian prosedur matching MS-bar berjenjang disajikan di Bab 14/B.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan rumus lari kopling tanpa massa Bab 7/A–7/C dan dilanjutkan analisis sensitivitas dimensi di Bab 7/E. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Decoupling Theorem).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan kontribusi loop quark top ke dalam perhitungan lari kopling QCD pada energi 5 GeV tanpa menerapkan decoupling di ambang mu = m_t.</p>

  </details>

  <details>
  <summary><h3>E. Perbedaan Tanda beta(lambda) pada d = 4 - epsilon vs d = 4</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan peran suku pohon klasik -epsilon lambda dalam melahirkan titik tetap baru di luar d = 4.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan aliran RG kopling tak-berdimensi lambda_tilde pada d = 4 dan d = 4 - epsilon dimensi serta menemukan munculnya titik tetap non-trivial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan kopling berdimensi lambda dengan kopling tak-berdimensi lambda_tilde = mu^{-2 epsilon} lambda pada d = 4 - 2 epsilon (atau mu^{-epsilon} pada d = 4 - epsilon).</li>
    <li>Konvensi d = 4 - epsilon: beta(lambda) = -epsilon lambda + 3 lambda^2 / (16 pi^2).</li>
    <li>Keberadaan dua akar beta(lambda) = 0 pada epsilon &gt; 0: titik tetap Gaussian lambda* = 0 dan Wilson-Fisher lambda* = (16 pi^2 / 3) epsilon.</li>
    <li>Perubahan stabilitas IR: pada d = 4, lambda* = 0 stabil di IR (menuju nol secara logaritmik); pada d &lt; 4, lambda* = 0 tidak stabil di IR dan aliran tertarik ke Wilson-Fisher.</li>
    <li>Mengapa tanda negatif -epsilon lambda bukan berasal dari loop kuantum melainkan dari dimensi massa kanonik kopling.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>epsilon = 4 - d adalah penyimpangan dimensi ruang-waktu (konvensi Wilson-Fisher di bab ini dan Bab 11); lambda* adalah akar fungsi beta.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam d = 4 - epsilon dimensi, [lambda] = epsilon, sehingga untuk kopling tak-berdimensi g = mu^{-epsilon} lambda: beta(g) = mu dg/dmu = -epsilon g + mu^{-epsilon} (mu d lambda/dmu) = -epsilon g + 3 g^2 / (16 pi^2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Cari kedua titik tetap dan turunan kestabilan beta'(g*) untuk epsilon = 0,1 (d = 3,9). Dari -0,1 g + [3 / (16 pi^2)] g^2 = 0: akar pertama g_1* = 0 dan akar kedua g_2* = (16 pi^2 / 3) × 0,1 = 52,638 × 0,1 = 5,264. Turunan beta'(g) = -epsilon + [6 / (16 pi^2)] g. Di g_1* = 0: beta'(0) = -0,1 &lt; 0 (tak stabil di IR). Di g_2* = 5,264: beta'(g_2*) = -0,1 + 0,2 = +0,1 &gt; 0 (stabil di IR!). Latihan: Cek apa yang terjadi saat epsilon = -0,1 (d = 4,1 &gt; 4).</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan konvensi d = 4 - epsilon standar sastra fenomena kritis (selaras dengan Bab 11/C); beda faktor 2 dengan d = 4 - 2 epsilon selalu dicatat eksplisit.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup dinamika beta positif Bab 7 dan menyiapkan perbandingan dengan kebebasan asimptotik Yang-Mills pada Bab 8/A. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT (Epsilon Expansion &amp; Fixed Points).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menukar konvensi d = 4 - 2 epsilon dan d = 4 - epsilon sehingga nilai lambda* meleset sebesar faktor 2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Kebebasan Asimptotik pada Teori Yang-Mills Non-Abelian</h2></summary>

<p><strong>Catatan:</strong> Membahas terobosan terbesar QFT modern: tanda negatif fungsi beta teori gauge non-Abelian, batas rasa quark, transmutasi dimensional Lambda_QCD, dan sifat independen skema pada dua-loop.</p>

  <details>
  <summary><h3>A. Fungsi Beta Satu-Loop Yang-Mills: beta_0 = (11 C_A - 4 T_F n_f)/3</h3></summary>

  <p><strong>Catatan:</strong> Mengunci konvensi tanda beta(g) = -beta_0 g^3 / (16 pi^2) agar konsisten di Bab 8, Bab 17, dan Bab 18.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koefisien beta_0 satu-loop untuk grup gauge SU(N_c) dengan n_f rasa fermion pada representasi fundamental menggunakan konstanta Casimir grup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi tanda baku yang dikunci di Bab 8, 17, dan 18: beta(g) = -beta_0 g^3 / (16 pi^2) - beta_1 g^5 / (16 pi^2)^2.</li>
    <li>Dekomposisi kontribusi satu-loop: gluon + ghost (+11 C_A / 3) melawan fermion (-4 T_F n_f / 3).</li>
    <li>Konstanta grup SU(N_c): C_A = N_c, C_F = (N_c^2 - 1)/(2 N_c), dan indeks Dynkin fundamental T_F = 1/2.</li>
    <li>Kondisi kebebasan asimptotik: beta_0 &gt; 0 (sehingga beta(g) &lt; 0 di energi tinggi).</li>
    <li>Evaluasi khusus untuk QCD (N_c = 3): beta_0 = 11 - (2/3) n_f.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>C_A = N_c adalah Casimir kuadratik adjoin; T_F = 1/2 adalah normalisasi generator representasi fundamental Tr(T^a T^b) = T_F delta^{ab}; n_f adalah jumlah rasa quark Dirac; beta_0 &gt; 0 menandakan kebebasan asimptotik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis beta(g) = mu dg/dmu = -beta_0 g^3 / (16 pi^2) dengan beta_0 = (11/3) C_A - (4/3) T_F n_f. Dalam satuan alpha_s = g^2/(4 pi), persamaan menjadi mu^2 d alpha_s / d mu^2 = -[beta_0 / (4 pi)] alpha_s^2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung nilai numerik beta_0 untuk SU(3)_C QCD pada n_f = 3, 4, 5, dan 6 rasa quark, serta untuk SU(2)_L murni tanpa fermion. Untuk SU(3)_C (C_A = 3, T_F = 1/2): beta_0 = 11 - (2/3) n_f. Diperoleh beta_0(n_f=3) = 9; beta_0(n_f=4) = 25/3 ≈ 8,333; beta_0(n_f=5) = 23/3 ≈ 7,667; beta_0(n_f=6) = 7. Untuk SU(2)_L murni (C_A = 2, n_f = 0): beta_0 = 22/3 ≈ 7,333. Semua bernilai beta_0 &gt; 0 sehingga beta(g) &lt; 0 (bebas asimptotik). Latihan: Hitung beta_0 untuk QED Abelian dengan menyetel C_A = 0, T_F = 1, n_f = 1 dan verifikasi kecocokan tanda dengan Bab 7/A.</p>

  <h4>Batas Cakupan</h4>
  <p>Dihitung pada representasi fundamental fermion; skalar kompleks dalam representasi R menambah suku -(1/3) T_R ke dalam beta_0.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kontras langsung terhadap teori beta positif Bab 7 dan langsung menentukan batas jumlah rasa quark pada Bab 8/B. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Non-Abelian Beta Function).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan konvensi tanda beta_0 positif dan negatif antar rumus tanpa mengecek tanda minus di depan beta_0 g^3 / (16 pi^2).</p>

  </details>

  <details>
  <summary><h3>B. Batas Jumlah Rasa Quark n_f &lt; 16,5 untuk Kebebasan Asimptotik SU(3)</h3></summary>

  <p><strong>Catatan:</strong> Menentukan berapa banyak spesies quark maksimum yang masih memungkinkan QCD bebas asimptotik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan syarat batas atas jumlah rasa fermion n_f^(max) untuk grup gauge SU(N_c) umum dan mengevaluasinya pada QCD (SU(3)).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persaingan antara efek anti-screening gluon (+11 N_c / 3) dan efek screening quark (-2 n_f / 3).</li>
    <li>Kondisi hilangnya kebebasan asimptotik ketika beta_0 = 0 =&gt; n_f^(max) = (11/2) N_c.</li>
    <li>Evaluasi untuk SU(3): n_f &lt; 16,5 sehingga maksimum 16 rasa quark Dirac.</li>
    <li>Kesesuaian dengan Model Standar yang hanya memiliki 6 rasa quark teramati (u, d, s, c, b, t).</li>
    <li>Catatan fisis: di dekat n_f = 16 (n_f = 15 atau 16), beta_0 sangat kecil dan teori menuju titik tetap Banks-Zaks (Bab 15/D).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>n_f^(max) adalah batas atas jumlah rasa fermion Dirac fundamental agar beta_0 &gt; 0; N_c adalah jumlah warna SU(N_c).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setel beta_0 = (11/3) N_c - (4/3)(1/2) n_f &gt; 0. Sederhanakan: (11/3) N_c &gt; (2/3) n_f =&gt; n_f &lt; (11/2) N_c.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung n_f^(max) dan jumlah bilangan bulat rasa fermion maksimum untuk SU(2), SU(3), dan SU(5). Untuk SU(2): n_f &lt; 11 -&gt; maksimum 10 rasa. Untuk SU(3): n_f &lt; 16,5 -&gt; maksimum 16 rasa. Untuk SU(5): n_f &lt; 27,5 -&gt; maksimum 27 rasa. Pada SU(3) dengan 6 quark fisik, persentase dominasi gluon terhadap batas kritis adalah (16,5 - 6) / 16,5 ≈ 63,6%. Latihan: Tentukan batas jumlah fermion Weyl (bukan Dirac) pada SU(3) agar kebebasan asimptotik tetap terjaga.</p>

  <h4>Batas Cakupan</h4>
  <p>Berdasarkan syarat satu-loop beta_0 &gt; 0; batas bawah jendela konformal (conformal window) memerlukan analisis non-perturbatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan rumus beta_0 Bab 8/A dan langsung melangkah ke konsekuensi dinamik skala energi QCD pada Bab 8/C. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Asymptotic Freedom Bound).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa 1 rasa fermion Dirac setara dengan 2 fermion Weyl sehingga salah menulis batas sebagai 33 alih-alih 16,5.</p>

  </details>

  <details>
  <summary><h3>C. Transmutasi Dimensional dan Munculnya Skala Lambda_QCD</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana QCD tak-bermassa melahirkan skala massa intrinsik sekitar 200 MeV murni dari koreksi kuantum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan definisi skala invarian RG Lambda_QCD dari persamaan alpha_s satu-loop dan menghitung perubahan nilai alpha_s antara dua skala energi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep transmutasi dimensional (Coleman-Weinberg): parameter tak-berdimensi g(mu) ditukar dengan satu skala massa tetap Lambda_QCD.</li>
    <li>Integrasi ODE satu-loop mu^2 d alpha_s / d mu^2 = -[beta_0 / (4 pi)] alpha_s^2 dengan beta_0 &gt; 0.</li>
    <li>Bentuk tertutup populer: alpha_s(Q^2) = 4 pi / [beta_0 ln(Q^2 / Lambda_QCD^2)].</li>
    <li>Tafsiran ganda Lambda_QCD: batas UV di mana alpha_s -&gt; 0 dan batas IR di mana perturbasi gagal (alpha_s -&gt; tak hingga).</li>
    <li>Kebebasan Lambda_QCD terhadap perubahan skala referensi mu pada orde satu-loop (d Lambda_QCD / d mu = 0).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lambda_QCD adalah skala massa intrinsik QCD (dalam skema tertentu dan jumlah rasa n_f tertentu); beta_0 = 11 - (2/3) n_f &gt; 0; Q adalah transfer momentum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan konvensi beta_0 &gt; 0 dari Bab 8/A: d(1/alpha_s) / d(ln Q^2) = +beta_0 / (4 pi). Integrasi memberi 1/alpha_s(Q^2) = [beta_0 / (4 pi)] ln(Q^2 / Lambda_QCD^2), dengan Lambda_QCD = mu exp[-2 pi / (beta_0 alpha_s(mu))].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Gunakan Lambda_QCD = 210 MeV dan n_f = 5 (beta_0 = 23/3 ≈ 7,667) untuk menghitung nilai alpha_s pada skala Q = M_Z = 91,19 GeV dan Q = 10 GeV. (a) Pada Q = 91,19 GeV: ln(Q^2 / Lambda^2) = 2 ln(91,19 / 0,210) = 2 × 6,0736 = 12,147. Maka alpha_s(M_Z) = 4 pi / (7,667 × 12,147) = 12,5664 / 93,131 ≈ 0,1349 (nilai satu-loop murni; dua-loop menurunkannya ke ~0,118). (b) Pada Q = 10 GeV: ln(Q^2 / Lambda^2) = 2 ln(10 / 0,210) = 7,726 -&gt; alpha_s(10 GeV) = 12,5664 / (7,667 × 7,726) ≈ 0,2122. Latihan: Buktikan secara langsung bahwa mu d Lambda_QCD / d mu = 0 menggunakan d alpha_s / d(ln mu) = -[beta_0/(2 pi)] alpha_s^2.</p>

  <h4>Batas Cakupan</h4>
  <p>Dihitung pada rezim perturbatif Q &gt;&gt; Lambda_QCD; di sekitar Q ~ Lambda_QCD, fenomena pengurungan warna (confinement) bersifat non-perturbatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan persamaan aliran dari Bab 8/A–8/B dan menyiapkan tafsiran fisisnya pada Bab 8/D. Sumber: https://users.jyu.fi/~kainulai/Sites/QFT-2_2024/harj/QFT-2_2024_5.pdf | Jyvaskyla QFT-2 (Dimensional Transmutation).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan faktor 2 pi alih-alih 4 pi di pembilang karena tertukar antara ln(Q/Lambda) dan ln(Q^2/Lambda^2).</p>

  </details>

  <details>
  <summary><h3>D. Tinjauan Konseptual: Anti-Screening Gluon di Ruang Vakum</h3></summary>

  <p><strong>Catatan:</strong> Membedah asal fisis tanda positif +11 C_A / 3 dalam beta_0 melalui dekomposisi diamagnetisme vs paramagnetisme vakum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara kualitatif dan kuantitatif mengapa polarisasi vakum Yang-Mills bersifat paramagnetik (anti-screening) sehingga menghasilkan koefisien +11/3.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tafsiran vakum sebagai medium polarisabel: mu_mag * epsilon_dielectric = 1 akibat invariansi Lorentz.</li>
    <li>Dekomposisi koefisien +11/3 dalam gauge latar belakang (background field gauge): (-1/3) diamagnetik + (+4) paramagnetik.</li>
    <li>Suku (-1/3) berasal dari interaksi orbital muatan gluon (analog skalar bermuatan yang menyaring muatan).</li>
    <li>Suku (+4) berasal dari kopling langsung spin gluon S=1 terhadap medan kromomagnetik eksternal.</li>
    <li>Mengapa elektron (S=1/2) tidak cukup kuat mengalahkan penyaringan orbitalnya: koefisien QED tetap bernilai negatif (-4/3) untuk muatan tunggal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>epsilon_d adalah konstanta dielektrik warna; mu_m adalah permeabilitas magnetik warna; S adalah spin partikel dalam loop; g_gyr = 2 adalah rasio giromagnetik Yang-Mills.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus pemisahan spin-orbital Nielsen-Hughes untuk partikel dalam loop: beta_0 = sum_i (-1)^{2 S_i} C(R_i) [1/3 - (2 S_i)^2] dengan rincian untuk gluon (S=1, boson): -1/3 + 4 = +11/3; untuk quark Dirac (S=1/2, fermion): -(1/3) × 4 = -4/3 (dikalikan T_F = 1/2 menjadi -2/3); untuk skalar kompleks (S=0, boson): -1/3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Cek penjumlahan numerik dari rumus pemisahan Nielsen-Hughes untuk satu gluon (C_A = 3), satu skalar adjoin kompleks (C_A = 3), dan n_f quark fundamental (T_F = 1/2). (a) Gluon: orbital (-1/3) + spin (+4) = +11/3; dikali C_A=3 -&gt; +11. (b) Quark: per rasa Dirac = -4/3 × (1/2) = -2/3. (c) Untuk memeriksa kesetimbangan, jika kita tambahkan skalar adjoin (S=0), tiap skalar kompleks hanya memberi kontribusi penyaringan (-1/3) × 3 = -1 (sehingga teori SYM N=4 dengan 1 gluon + 4 fermion Weyl adjoin + 6 skalar real adjoin memberi beta_0 = 11 - 8 - 3 = 0 eksak!). Latihan: Verifikasi penjumlahan beta_0 = 0 pada N=4 Super-Yang-Mills tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Menyajikan intuisi fisik gauge latar belakang Nielsen-Hughes; penurunan formal background field method berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan makna fisik di balik rumus Bab 8/A–8/C dan dilanjutkan dengan perluasan ke orde dua-loop di Bab 8/E. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Physical Picture of Asymptotic Freedom).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira gluon selalu anti-screening di semua dimensi atau untuk semua medan spin, padahal kopling spin-kromomagnetik (+4) adalah kunci utamanya.</p>

  </details>

  <details>
  <summary><h3>E. Fungsi Beta Dua-Loop Yang-Mills dan Sifat Independen Skema</h3></summary>

  <p><strong>Catatan:</strong> Melengkapi persamaan lari kopling QCD dengan koefisien dua-loop beta_1 yang juga bebas skema renormalisasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan koefisien beta_1 dua-loop SU(N_c) dan menghitung peningkatan akurasi lari kopling alpha_s(Q^2) dari orde satu-loop ke orde dua-loop.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi konsisten: mu^2 d alpha_s / d mu^2 = -[beta_0 / (4 pi)] alpha_s^2 - [beta_1 / (4 pi)^2] alpha_s^3.</li>
    <li>Rumus eksak Caswell-Jones (1974): beta_1 = (34/3) C_A^2 - (20/3) C_A T_F n_f - 4 C_F T_F n_f.</li>
    <li>Evaluasi untuk SU(3)_C QCD: beta_1 = 102 - (38/3) n_f.</li>
    <li>Nilai n_f di mana beta_1 berganti tanda menjadi negatif (n_f &gt; 8,05 untuk SU(3)), membuka kemungkinan titik tetap Banks-Zaks.</li>
    <li>Solusi iteratif dua-loop alpha_s(Q^2) menggunakan logaritma ganda ln(ln(Q^2/Lambda^2)).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>beta_1 adalah koefisien dua-loop independen-skema; C_A = 3, C_F = 4/3, T_F = 1/2 untuk QCD; L = ln(Q^2 / Lambda_QCD^2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Solusi asimptotik dua-loop: alpha_s(Q^2) ≈ [4 pi / (beta_0 L)] [1 - (beta_1 / beta_0^2) (ln L / L)].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung beta_1 dan rasio koreksi dua-loop terhadap satu-loop untuk QCD pada n_f = 5 dan Q = M_Z = 91,19 GeV (Lambda^(5) = 210 MeV, sehingga L = 12,147 dan ln L = 2,497). Dari rumus: beta_0 = 23/3 = 7,667 dan beta_1 = 102 - (38 × 5)/3 = 102 - 63,333 = 38,667. Hitung faktor koreksi: (beta_1 / beta_0^2) (ln L / L) = (38,667 / 58,778) × (2,497 / 12,147) = 0,6578 × 0,2056 = 0,1352. Maka alpha_s^(2-loop)(M_Z) ≈ 0,1349 × (1 - 0,1352) ≈ 0,1167, jauh lebih dekat ke nilai eksperimen PDG 0,118! Latihan: Tentukan nilai n_f terkecil pada SU(3) sehingga beta_1 menjadi negatif.</p>

  <h4>Batas Cakupan</h4>
  <p>Dihitung hingga orde dua-loop independen skema; ekspansi tiga-loop hingga lima-loop MS-bar berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup dinamika kebebasan asimptotik Bab 8 dengan presisi dua-loop dan menjadi pembuka perspektif non-perturbatif Wilsonian pada Bab 9/A. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Two-Loop QCD Running).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai Lambda_QCD satu-loop secara langsung ke dalam formula dua-loop tanpa mengkalibrasi ulang di skala M_Z.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Group Renormalisasi Wilsonian dan Integrasi Keluar Mode Tinggi</h2></summary>

<p><strong>Catatan:</strong> Mengubah sudut pandang secara radikal dari penghapusan ketakhinggaan menuju penyusunan teori efektif skala demi skala dengan mengintegrasikan keluar mode momentum tinggi.</p>

  <details>
  <summary><h3>A. Pemisahan Medan Rendah phi dan Medan Tinggi chi pada Integral Lintasan</h3></summary>

  <p><strong>Catatan:</strong> Memecah medan skalar Euclidean ke dalam mode panjang dan cangkang momentum tinggi b^{-1} Lambda &lt; |k| &lt;= Lambda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan fungsi partisi Euclidean ke dalam integral medan momentum rendah dan momentum tinggi serta mendefinisikan aksi efektif Wilsonian S_eff.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi cutoff UV fisik Lambda dalam ruang momentum Euclidean.</li>
    <li>Dekomposisi Fourier ortogonal: phi(k) = phi_L(k) untuk |k| &lt;= b^{-1} Lambda dan chi(k) untuk b^{-1} Lambda &lt; |k| &lt;= Lambda (b &gt; 1).</li>
    <li>Faktorisasi ukuran integral lintasan D phi = D phi_L D chi dan aksi S[phi_L + chi] = S_0[phi_L] + S_0[chi] + S_int[phi_L, chi].</li>
    <li>Definisi aksi efektif Wilsonian: exp(-S_eff[phi_L]) = int D chi exp(-S[phi_L + chi]).</li>
    <li>Interpretasi fisik: fluktuasi jarak pendek chi telah diserap ke dalam kopling baru bagi mode jarak panjang phi_L.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>b &gt; 1 adalah faktor penskalaan (coarse-graining); phi_L adalah medan mode rendah; chi adalah medan mode tinggi dalam cangkang momentum; S_eff adalah aksi efektif Wilsonian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ekspansi kumulan: exp(-S_eff[phi_L]) = exp(-S_0[phi_L]) &lt;exp(-S_int[phi_L, chi])&gt;_chi = exp(-S_0[phi_L] - &lt;S_int&gt;_chi + (1/2)(&lt;S_int^2&gt;_chi - &lt;S_int&gt;_chi^2) - ...), di mana &lt;O&gt;_chi adalah rata-rata Gaussian terhadap S_0[chi].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada teori skalar murni S_int = (lambda/4!) int phi^4, ekspansi (phi_L + chi)^4 menghasilkan suku silang (lambda / 4) phi_L^2 chi^2 (koefisien binomial C(4,2) = 6, sehingga 6/4! = 1/4). Ambil nilai harap Gaussian &lt;S_int&gt;_chi untuk cangkang momentum k in [Lambda/b, Lambda] dengan b = e = 2,7183 dan m = 0 di d=4: koreksi massa satu-loop adalah delta m^2 = (lambda/2) int_{Lambda/b}^{Lambda} d^4k / [(2 pi)^4 k^2] = [lambda / (16 pi^2)] int_{Lambda/b}^{Lambda} k dk = [lambda Lambda^2 / (32 pi^2)] (1 - b^{-2}). Numerik untuk b=e: 1 - e^{-2} = 0,8647, sehingga delta m^2 ≈ 0,00547 lambda Lambda^2. Latihan: Hitung delta m^2 jika faktor penskalaan diambil b = 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Diformulasikan dalam teori skalar Euclidean ber-cutoff tajam; penerapan pada teori gauge memerlukan perlakuan cermat karena cutoff melanggar simetri gauge lokal.</p>

  <h4>Keterkaitan</h4>
  <p>Menawarkan paradigma alternatif terhadap regularisasi perturbatif Bab 6–8 dan langsung masuk ke langkah kedua dan ketiga RG Wilson pada Bab 9/B. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT (Wilsonian Integration).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan batas cangkang momentum b^{-1} Lambda &lt; |k| &lt;= Lambda dengan batas integral penuh 0 &lt; |k| &lt;= Lambda.</p>

  </details>

  <details>
  <summary><h3>B. Tiga Langkah Transformasi RG Wilson: Integrasi, Penskalaan, Normalisasi</h3></summary>

  <p><strong>Catatan:</strong> Mengembalikan cutoff baru Lambda/b kembali ke cutoff semula Lambda agar aksi efektif dapat dibandingkan secara langsung dengan aksi awal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan ketiga langkah baku transformasi RG Wilson dan menurunkan persamaan aliran parameter massa m^2(b) dan kopling lambda(b) satu-loop.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1 (Integrasi): integrasikan keluar mode cangkang chi untuk memperoleh S_eff[phi_L] dengan cutoff baru Lambda/b.</li>
    <li>Langkah 2 (Penskalaan/Rescaling): definisikan ulang momentum k' = b k dan koordinat x' = x / b sehingga cutoff kembali ke Lambda.</li>
    <li>Langkah 3 (Normalisasi Medan): definisikan ulang medan phi'(k') = zeta^{-1} phi_L(k) agar koefisien suku kinetik (partial phi')^2 tetap bernilai 1/2.</li>
    <li>Nilai klasik faktor normalisasi medan pada d dimensi: zeta = b^{(d+2)/2} di ruang momentum (atau b^{-(d-2)/2} di ruang posisi).</li>
    <li>Pembacaan langsung pergeseran parameter: m'^2 = b^2 (m^2 + delta m^2) dan lambda' = b^{4-d} (lambda + delta lambda).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>b &gt; 1 adalah faktor penskalaan; x' = x/b; k' = b k; zeta adalah faktor renormalisasi fungsi gelombang (termasuk dimensi kanonik dan anomali eta).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk medan di ruang posisi phi_L(x) = b^{-(d-2+eta)/2} phi'(x'), substitusi ke suku massa (1/2) (m^2 + delta m^2) int d^d x phi_L^2(x) dengan d^d x = b^d d^d x' menghasilkan kopling massa baru m'^2 = b^{2 - eta} (m^2 + delta m^2). Pada orde satu-loop phi^4 (eta = 0): m'^2 = b^2 [m^2 + (lambda / (32 pi^2)) Lambda^2 (1 - b^{-2})].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Terapkan tiga langkah RG Wilson pada teori phi^4 di d = 4 dengan parameter awal m^2/Lambda^2 = 0,01, lambda = 0,5, dan faktor penskalaan b = 2 (sehingga b^2 = 4 dan 1 - b^{-2} = 0,75). Dari Bab 9/A, delta m^2 / Lambda^2 = [0,5 / (32 pi^2)] × 0,75 = 0,375 / 315,827 = 0,001187. Maka parameter massa baru setelah satu langkah RG adalah m'^2 / Lambda^2 = 4 × (0,01 + 0,001187) = 0,04475 (bertumbuh lebih dari 4 kali lipat akibat dimensi relevan m^2!). Latihan: Hitung faktor b^p yang mengalikan operator phi^6 setelah langkah rescaling di d = 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas penskalaan di sekitar suku kinetik Gaussian; koreksi anomali eta dari dua-loop baru masuk pada Bab 11/D.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan pemisahan mode Bab 9/A dan mengantar geometri ruang teori pada Bab 9/C. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT (Three Steps of Wilsonian RG).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan langkah rescaling koordinat dan medan sehingga mengira massa tak mengalami pertumbuhan pangkat b^2.</p>

  </details>

  <details>
  <summary><h3>C. Aliran Kopling di Ruang Teori Tak-Terhingga</h3></summary>

  <p><strong>Catatan:</strong> Menggambarkan dinamika seluruh operator yang diizinkan simetri sebagai lintasan (trayektori) di ruang parameter.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan diagram aliran RG di ruang parameter (m^2, lambda, g_6, ...), membedakan permukaan kritis, dan mengidentifikasi sifat universalitas makroskopis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip bahwa integrasi keluar mode tinggi menghasilkan semua operator yang konsisten dengan simetri Lagrangian awal (mis. Z_2: phi^6, phi^8, (partial phi)^4).</li>
    <li>Representasi vektor kopling g(b) = (m^2(b), lambda(b), g_6(b), ...) di ruang teori berdimensi tak hingga.</li>
    <li>Keberadaan permukaan kritis (critical surface) tempat aliran tertarik menuju titik tetap kritis.</li>
    <li>Arah aliran menuju IR (b meningkat) dan sifat semigrup: informasi mikroskopis berjarak pendek hilang irreversibel.</li>
    <li>Mengapa hanya sedikit koordinat (operator relevan) yang mengendalikan fisika makroskopis di energi rendah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>g(b) adalah vektor seluruh kopling tak-berdimensi pada skala b; S* adalah aksi titik tetap (RG S* = S*); permukaan kritis adalah himpunan teori dengan panjang korelasi xi = tak hingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sifat semigrup transformasi RG: R_{b_1} R_{b_2} = R_{b_1 b_2} untuk b_1, b_2 &gt;= 1. Untuk perubahan infinitesimal b = 1 + dl (l = ln b), aliran memenuhi persamaan diferensial otonom dg_i / dl = -beta_i(g) (tanda minus karena l meningkat menuju energi rendah IR).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau sistem linier dua kopling di sekitar titik tetap Gaussian d=4: m_tilde^2(l) dan g_6_tilde(l) dengan persamaan aliran dm_tilde^2/dl = +2 m_tilde^2 dan dg_6_tilde/dl = -2 g_6_tilde. Jika kondisi awal di cutoff UV (l=0) adalah m_tilde^2(0) = 10^{-4} dan g_6_tilde(0) = 10, hitung nilainya saat kita mengalir ke energi rendah dengan b = 100 (l = ln 100 = 4,6052). Diperoleh m_tilde^2(l) = 10^{-4} × 100^2 = 1,0 (tumbuh 10.000 kali!), sedangkan g_6_tilde(l) = 10 × 100^{-2} = 10^{-3} (menyusut 10.000 kali!). Pada energi rendah, rincian nilai awal g_6 hampir tak terdeteksi. Latihan: Gambarkan secara skematis kurva aliran di bidang (m^2, g_6) untuk nilai awal m^2(0) = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Menyajikan geometri konseptual ruang teori tanpa meninjau struktur eksak non-perturbatif di Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti transformasi tiga langkah Bab 9/B dan menghubungkannya dengan formalisme Callan-Symanzik di Bab 9/D. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT (Flow in Theory Space).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira transformasi RG Wilson membentuk grup matematis yang selalu memiliki invers, padahal karena hilangnya informasi UV sifatnya adalah semigrup.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan Antara Wilsonian RG dan Callan-Symanzik Perturbatif</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan kesetaraan antara dua bahasa renormalisasi paling berpengaruh dalam fisika teori.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan definisi kopling, peran cutoff vs skala mu, dan pembuktian bahwa kedua pendekatan menghasilkan koefisien fungsi beta universal yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan filosofis: Wilson menurunkan cutoff UV (Lambda -&gt; Lambda/b), sedangkan Callan-Symanzik memvariasikan skala pengukuran mu dengan Lambda -&gt; tak hingga.</li>
    <li>Dalam kedua kasus, hanya rasio tak-berdimensi E/Lambda atau E/mu yang mengatur logaritma fisika.</li>
    <li>Untuk teori tanpa operator relevan yang mengaburkan aliran, kopling Wilsonian pada b = Lambda/mu mengikuti persamaan ODE yang sama dengan g(mu) Callan-Symanzik.</li>
    <li>Mengapa koefisien satu-loop dan dua-loop beta_0, beta_1 identik di kedua metode (sifat independen skema Bab 6/E).</li>
    <li>Keunggulan praktis masing-masing: Wilsonian unggul untuk intuisi fisika statistik/EFT; Callan-Symanzik MS-bar unggul untuk perhitungan presisi tinggi LHC.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lambda adalah cutoff fisik Wilsonian; mu adalah skala renormalisasi MS-bar; E adalah skala momentum proses fisik; l = ln(Lambda/E) = -ln(E/Lambda).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena pada kopling marjinal tak-berdimensi g(E/Lambda), turunan terhadap skala proses memenuhi E d g / dE = -Lambda d g / d Lambda = +mu d g / d mu = beta(g). Jadi mengganti variabel aliran Wilson l = ln(Lambda / mu) memberi dg/dl = -beta(g).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Verifikasi kesetaraan koefisien satu-loop beta(lambda) pada teori phi^4 d=4 dari integrasi cangkang Wilsonian (Bab 9/A) dibandingkan MS-bar (Bab 7/C). Di cangkang k in [Lambda/b, Lambda], tiga saluran bubble satu-loop menghasilkan delta lambda = -[3 lambda^2 / (16 pi^2)] int_{Lambda/b}^{Lambda} dk / k = -[3 lambda^2 / (16 pi^2)] ln b. Ambil turunan terhadap l = ln b: d lambda / dl = -3 lambda^2 / (16 pi^2). Maka beta(lambda) = -d lambda / dl = +3 lambda^2 / (16 pi^2), tepat identik dengan hasil MS-bar Bab 7/C! Latihan: Tunjukkan bahwa untuk QED, koefisien beta(e) = +e^3/(12 pi^2) juga muncul dari integral cangkang satu-loop.</p>

  <h4>Batas Cakupan</h4>
  <p>Menyajikan kesetaraan untuk kopling marjinal (seperti lambda dan e); untuk operator relevan m^2, skema MS-bar memisahkan ketergantungan kuadratik Lambda^2.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 6 (Callan-Symanzik) dengan Bab 9/A–9/C dan mengantar perumusan eksak non-perturbatif di Bab 9/E. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT (Wilsonian vs Perturbative RG).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda saat menyamakan dg/d(ln b) dengan dg/d(ln mu), padahal b besar berarti energi rendah (mu kecil).</p>

  </details>

  <details>
  <summary><h3>E. Persamaan Aliran Eksak (ERGE) Polchinski dan Wetterich</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan versi diferensial kontinu dari RG Wilsonian yang tidak lagi bergantung pada ekspansi kopling kecil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan bentuk konseptual persamaan aliran eksak Polchinski dan Wetterich serta membedakan fungsi regulator halus R_k pada keduanya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggantian cutoff tajam menjadi regulator momentum halus K(k^2/Lambda^2) untuk menghindari singularitas non-lokal.</li>
    <li>Persamaan Polchinski (1984): persamaan diferensial fungsional tepat bagi aksi efektif Wilsonian S_eff[phi; Lambda].</li>
    <li>Persamaan Wetterich (1993): persamaan satu-loop eksak bagi aksi efektif rata-rata Gamma_k[phi] dengan regulator inframerah R_k(p^2).</li>
    <li>Keunggulan struktur Wetterich: bentuk supertrace eksak k partial_k Gamma_k = (1/2) STr[(Gamma_k^{(2)} + R_k)^{-1} k partial_k R_k] yang dapat dipotong secara non-perturbatif.</li>
    <li>Aplikasi modern ERGE dalam fisika benda terkondensasi, QCD inframerah, dan gravitasi asymptotic safety.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>K(p^2/Lambda^2) adalah fungsi pemotong halus UV (1 di p &lt;&lt; Lambda, 0 di p &gt;&gt; Lambda); R_k(p^2) adalah fungsi pengatur IR pada skala k; Gamma_k adalah aksi efektif rata-rata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan Wetterich: partial_t Gamma_k[phi] = (1/2) Tr[ (Gamma_k^{(2)}[phi] + R_k)^{-1} partial_t R_k ] dengan t = ln(k/Lambda_UV). Dalam aproksimasi potensial lokal (LPA) tanpa anomali dimensi, Gamma_k = int d^d x [(1/2)(partial phi)^2 + U_k(phi)], dan memakai regulator Litim R_k(q) = (k^2 - q^2) theta(k^2 - q^2) menghasilkan aliran ODE tertutup bagi potensial efektif U_k(phi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Evaluasi integral momentum di ruas kanan persamaan Wetterich menggunakan regulator Litim R_k(q) = (k^2 - q^2) theta(k^2 - q^2) pada LPA teori skalar tunggal d=4. Untuk q^2 &lt; k^2, q^2 + R_k(q) = k^2 dan partial_t R_k = 2 k^2. Maka partial_t U_k(phi) = (1/2) int_{q&lt;=k} d^4q / (2 pi)^4 [2 k^2 / (k^2 + U_k''(phi))]. Menggunakan volume bola 4D V_4(k) = (pi^2 / 2) k^4, diperoleh partial_t U_k(phi) = [k^6 / (32 pi^2)] / [k^2 + U_k''(phi)]. Cek tanda: saat U_k'' = 0, konstanta vakum mengalir sebagai k^4/(32 pi^2). Latihan: Turunkan bentuk yang sama untuk dimensi umum d menggunakan volume bola d-dimensi V_d(k).</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada pengenalan struktur dasar Polchinski dan Wetterich serta LPA satu-komponen; solusi numerik non-perturbatif tingkat lanjut berada di luar cakupan bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup formulasi Wilsonian Bab 9 dan mengantar klasifikasi sistematis operator berdasarkan dimensinya pada Bab 10/A. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT (Exact RG Equations).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bentuk satu-loop pada persamaan Wetterich adalah aproksimasi satu-loop perturbatif, padahal karena memakai propagator penuh Gamma_k^{(2)} persamaan ini eksak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Operator Relevan, Marjinal, dan Tidak Relevan</h2></summary>

<p><strong>Catatan:</strong> Mengklasifikasikan seluruh operator lokal yang mungkin ada dalam teori medan kuantum berdasarkan bagaimana koplingnya tumbuh atau menyusut saat energi diturunkan menuju inframerah.</p>

  <details>
  <summary><h3>A. Dimensi Massa Operator phi^n dan (partial phi)^2 pada d Dimensi</h3></summary>

  <p><strong>Catatan:</strong> Menghitung dimensi skala kanonik Delta_O operator lokal dan menentukan tanda dimensi kopling [g_O] = d - Delta_O.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dimensi skala operator skalar, fermion, dan gauge beserta turunannya dalam dimensi ruang-waktu d sembarang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan dimensi dasar dalam satuan natural: [x] = -1, [partial_mu] = +1, [phi] = (d-2)/2, [psi] = (d-1)/2.</li>
    <li>Rumus dimensi massa operator komposit skalar murni: [phi^n] = n(d - 2)/2.</li>
    <li>Penambahan turunan menaikkan dimensi sebesar +1 per turunan: [(partial phi)^2] = d.</li>
    <li>Hubungan langsung ke dimensi kopling pada L = sum g_O O: [g_O] = d - Delta_O (gunakan notasi [g_O], bukan simbol cutoff Lambda).</li>
    <li>Tiga kelas operator berdasarkan nilai Delta_O dibandingkan d: relevan (&lt; d), marjinal (= d), dan tidak relevan (&gt; d).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Delta_O adalah dimensi massa (skala) operator lokal O; [g_O] = d - Delta_O adalah dimensi massa kopling pendamping O; d adalah dimensi ruang-waktu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk operator O = (partial)^{2k} phi^n pada d dimensi: Delta_O = 2k + n(d-2)/2, sehingga dimensi koplingnya adalah [g_O] = d - Delta_O = d - 2k - n(d-2)/2. Saat mengalir menuju IR dengan skala b &gt; 1, kopling tak-berdimensi berkembang sebagai g_tilde(b) = b^{d - Delta_O} g_tilde(1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung Delta_O dan [g_O] untuk operator phi^2, phi^4, phi^6, dan (partial phi)^2 phi^2 dalam d = 4 dan d = 3. Di d = 4: [phi] = 1, maka [phi^2] = 2 ([g_2]=+2, relevan), [phi^4] = 4 ([g_4]=0, marjinal), [phi^6] = 6 ([g_6]=-2, tidak relevan), [(partial phi)^2 phi^2] = 6 ([g]=-2, tidak relevan). Di d = 3: [phi] = 1/2, maka [phi^2] = 1 ([g_2]=+2, relevan), [phi^4] = 2 ([g_4]=+1, relevan!), [phi^6] = 3 ([g_6]=0, marjinal!). Latihan: Tentukan nilai n tertinggi agar operator phi^n masih marjinal atau relevan di d = 2,5.</p>

  <h4>Batas Cakupan</h4>
  <p>Menghitung dimensi kanonik di sekitar titik tetap Gaussian; pergeseran dimensi anomali gamma_O dibahas pada Bab 12/A.</p>

  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi analisis dimensional Bab 1/C dalam bahasa Wilsonian Bab 9 dan langsung membedah operator relevan pada Bab 10/B. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT (Operator Scaling Dimensions).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai simbol cutoff Lambda_O untuk dimensi kopling sehingga rancu dengan cutoff UV; selalu tulis [g_O] = d - Delta_O.</p>

  </details>

  <details>
  <summary><h3>B. Operator Relevan (Delta &lt; d): Penentu Fase Makroskopis</h3></summary>

  <p><strong>Catatan:</strong> Membahas mengapa hanya sedikit parameter relevan—seperti massa dan suhu—yang menentukan fase materi di energi rendah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan pertumbuhan eksponensial kopling relevan di IR, menghitung fine-tuning menuju permukaan kritis, dan mengaitkannya dengan masalah hierarki Higgs.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi operator relevan: Delta_O &lt; d sehingga [g_O] &gt; 0 dan g_tilde(b) = b^{d - Delta_O} g_tilde(1) tumbuh tajam di IR.</li>
    <li>Contoh klasik: suku massa (1/2) m^2 phi^2 (Delta = 2 di d=4) dan suhu tereduksi t = (T - T_c)/T_c pada model Ising.</li>
    <li>Kaitan dengan pemisahan fase: tanda m^2 menentukan apakah sistem berada di fase simetris atau fase pemecahan simetri spontan.</li>
    <li>Masalah naturalness/fine-tuning: agar m_tilde(b) tetap O(1) di skala IR jauh, parameter awal m_tilde(0) di cutoff UV harus disetel sangat kecil.</li>
    <li>Contoh nyata fisika partikel: parameter massa Higgs mu_H^2 H^dagger H yang sensitif kuadratik terhadap skala fisika baru Lambda.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>g_rel adalah kopling operator relevan; y_O = d - Delta_O &gt; 0 adalah eksponen pertumbuhan relevan; t = (T - T_c)/T_c adalah jarak ke titik kritis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evolusi kopling relevan: g_rel(E) = (Lambda / E)^{d - Delta_O} g_rel(Lambda). Untuk mencapai g_rel(E) ~ O(1) pada skala energi rendah E &lt;&lt; Lambda, diperlukan nilai awal g_rel(Lambda) ~ (E / Lambda)^{d - Delta_O}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika Model Standar adalah teori efektif hingga skala Planck Lambda = 1,22 × 10^{19} GeV, hitung tingkat penyesuaian (fine-tuning) yang dibutuhkan untuk parameter massa Higgs kuadrat tak-berdimensi m_H^2 / Lambda^2 agar menghasilkan m_H = 125 GeV di energi rendah. Karena Delta(H^dagger H) = 2 dan d = 4, maka [m_H^2] = 2. Rasio (m_H / Lambda)^2 = (125 / 1,22 × 10^{19})^2 = (1,025 × 10^{-17})^2 ≈ 1,05 × 10^{-34}. Artinya, tanpa simetri pelindung baru, parameter awal m_H^2 di skala Planck harus dibatalkan tepat hingga 34 digit desimal! Latihan: Hitung fine-tuning serupa untuk operator relevan phi^2 bila cutoff hanya berada pada skala TeV (Lambda = 10 TeV).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas sensitivitas dimensi relevan di sekitar titik tetap Gaussian; penyelesaian masalah hierarki melalui supersimetri atau komposit berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan rumus dimensi Bab 10/A dan dikontraskan langsung dengan perilaku kebalikan operator tidak relevan di Bab 10/C. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT (Relevant Operators).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira operator relevan menjadi kuat di UV; justru sebaliknya, kopling tak-berdimensinya kecil di UV dan membesar secara daya di energi rendah IR.</p>

  </details>

  <details>
  <summary><h3>C. Operator Tidak Relevan (Delta &gt; d) dan Prinsip Universalitas</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa detail mikroskopis yang sangat berbeda tetap menghasilkan perilaku makroskopis yang identik di energi rendah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penekanan daya (E / Lambda)^{Delta - d} operator tidak relevan pada skala rendah dan menjelaskan prinsip universalitas fisika statistik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi operator tidak relevan: Delta_O &gt; d sehingga [g_O] &lt; 0 dan g_tilde(b) = b^{-(Delta_O - d)} g_tilde(1) meluruh cepat di IR.</li>
    <li>Ilustrasi menekan detail mikroskopis: semua interaksi tinggi (phi^6, phi^8, suku turunan tinggi) lenyap saat b &gt;&gt; 1.</li>
    <li>Mengapa teori dengan kisi kubik, heksagonal, dan fluida cair-gas tetap berbagi eksponen kritis Ising yang persis sama.</li>
    <li>Catatan penting: 'tidak relevan' berarti tidak menentukan struktur fisis di energi sangat rendah, tetapi sangat berguna sebagai koreksi daya (E/Lambda)^n pada presisi tinggi (seperti peluruhan beta Fermi).</li>
    <li>Contoh dalam fisika partikel: operator dimensi-6 Weinberg/SMEFT yang ditekan oleh 1/Lambda^2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Delta_O - d &gt; 0 adalah kelebihan dimensi operator tidak relevan; Lambda adalah skala cutoff atau massa partikel berat; c_O adalah koefisien Wilson tak-berdimensi O(1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kontribusi relatif operator tidak relevan O pada proses berenergi E &lt;&lt; Lambda: delta M / M_0 ~ c_O (E / Lambda)^{Delta_O - d}. Semakin tinggi dimensi Delta_O, semakin kuat penekanan daya menuju nol di IR.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Taksir rasio koreksi amplitudo dari operator tidak relevan dimensi-6 (mis. interaksi 4-fermion Fermi dengan Lambda ~ 246 GeV) terhadap interaksi skala rendah pada dua energi berbeda: (a) peluruhan muon di E = 0,1 GeV dan (b) eksperimen energi E = 20 GeV. Untuk Delta = 6, d = 4, penekanan berbanding lurus dengan (E / Lambda)^2. Di E = 0,1 GeV: (0,1 / 246)^2 ≈ 1,65 × 10^{-7} (sangat kecil -&gt; menjelaskan mengapa waktu hidup muon sangat panjang!). Di E = 20 GeV: (20 / 246)^2 ≈ 6,61 × 10^{-3} (mulai teramati pada orde persen!). Latihan: Hitung penekanan daya relatif antara operator dimensi-5 Weinberg (massa neutrino) dan dimensi-6 jika Lambda = 10^{14} GeV pada E = 100 GeV.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada operator lokal yang ditekan pada E &lt;&lt; Lambda; pada energi E ~ Lambda seluruh menara operator tidak relevan bangkit serentak dan EFT runtuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan kebalikan Bab 10/B dan mendampingi kasus batas khusus operator marjinal pada Bab 10/D. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT (Irrelevant Operators &amp; Universality).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan operator tidak relevan tidak pernah dapat diukur di laboratorium; peluruhan beta Fermi dan osilasi neutrino justru merupakan manifestasi nyata operator tidak relevan.</p>

  </details>

  <details>
  <summary><h3>D. Operator Marjinal (Delta = d): Marjinal Relevan vs Tak Relevan</h3></summary>

  <p><strong>Catatan:</strong> Membedah operator perbatasan di mana analisis dimensional berhenti dan efek loop kuantum mengambil alih penentuan nasibnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan operator marjinal relevan dan marjinal tidak relevan menggunakan tanda fungsi beta kuantum pertama yang tak nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi operator marjinal: Delta_O = d sehingga [g_O] = 0 (tidak berubah pada level pohon/klasik).</li>
    <li>Karena suku pohon - (d - Delta_O) g_O hilang, nasib aliran di IR ditentukan murni oleh koreksi loop kuantum beta(g).</li>
    <li>Marjinal relevan (beta &lt; 0, mis. QCD F_{mu nu}^a F^{a,mu nu}): kopling kecil di UV dan tumbuh logaritmik menjadi kuat di IR.</li>
    <li>Marjinal tak relevan (beta &gt; 0, mis. phi^4 dan QED di d=4): kopling menyusut secara logaritmik menuju nol di IR.</li>
    <li>Marjinal eksak (beta = 0 identik di semua orde, mis. teori N=4 Super-Yang-Mills): mendefinisikan keluarga garis titik tetap.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>g_m adalah kopling operator marjinal; beta(g_m) = beta_0 g_m^k + ... adalah koreksi kuantum pertama; IR adalah batas energi rendah (mu -&gt; 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk dg/d(ln mu) = c g^k (dengan k=2 untuk phi^4, k=3 untuk QED/QCD): saat mu diturunkan (ln(mu/Lambda) &lt; 0), jika c &gt; 0 maka g(mu) meluruh ke nol sebagai 1/[ln(Lambda/mu)]^{1/(k-1)} (marjinal tak relevan). Jika c &lt; 0 maka g(mu) tumbuh membesar di IR (marjinal relevan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Bandingkan peluruhan/pertumbuhan logaritmik dua kopling marjinal di d=4 dari skala awal mu_0 = 100 GeV (dengan nilai awal masing-masing g^2 = 0,2) saat energi diturunkan 1000 kali ke mu = 0,1 GeV (ln(mu/mu_0) = -6,908). (a) Teori skalar phi^4 (beta = +3 lambda^2/(16 pi^2), marjinal tak relevan): untuk lambda_0 = 0,5, lambda(0,1 GeV) = 0,5 / [1 - (3×0,5/(16 pi^2))(-6,908)] = 0,5 / (1 + 0,0656) ≈ 0,469 (menyusut pelan). (b) Teori QCD n_f=3 (beta_0 = 9, marjinal relevan): untuk alpha_s(100 GeV) = 0,118, 1/alpha_s(1 GeV) = 1/0,118 - [9/(2 pi)] ln(100) = 8,475 - 6,596 = 1,879 =&gt; alpha_s(1 GeV) ≈ 0,532 (tumbuh pesat!). Latihan: Jelaskan mengapa operator yang tidak berubah di level klasik tetap disebut 'relevan' jika beta &lt; 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengkategorikan operator marjinal berdasarkan suku loop terdepan; contoh marjinal eksak seperti N=4 SYM hanya dibahas konseptual.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan trikotomi operator Bab 10/A–10/C dan langsung menjawab keajaiban renormalisabilitas Model Standar di Bab 10/E. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT (Marginal Operators).</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan sifat marjinal relevan vs tak relevan hanya dari nilai tanda di UV tanpa memeriksa arah aliran energi rendah (IR).</p>

  </details>

  <details>
  <summary><h3>E. Mengapa Model Standar Terlihat Renormalisabel di Energi Rendah</h3></summary>

  <p><strong>Catatan:</strong> Menyatukan seluruh pelajaran Bab 9–10 untuk menjawab misteri terbesar QFT modern: mengapa hukum fisika energi rendah begitu sederhana.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara kuantitatif mengapa teori fundamental apa pun di skala sangat tinggi Lambda hanya menyisakan operator berdimensi &lt;= 4 (Model Standar) di energi rendah E &lt;&lt; Lambda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergeseran paradigma bersejarah: renormalisabilitas bukan lagi syarat estetika mutlak, melainkan konsekuensi otomatis aliran RG Wilsonian.</li>
    <li>Semua operator tak-renormalisabel (Delta &gt;= 5) di skala Planck atau GUT secara otomatis ditekan sebesar (E / Lambda)^{Delta - 4}.</li>
    <li>Daftar singkat operator Model Standar berdimensi &lt;= 4 yang bertahan di IR (gauge, kinetik fermion, Yukawa, Higgs).</li>
    <li>Fakta mengagumkan bahwa operator pertama berdimensi 5 yang diizinkan simetri gauge Model Standar adalah operator Weinberg (LH)(LH)/Lambda yang tepat memberi massa kecil bagi neutrino!</li>
    <li>Operator berdimensi 6 (seperti QQQ L / Lambda^2) memicu peluruhan proton yang sangat lambat, selaras dengan batas eksperimen saat ini.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lambda adalah skala fisika baru (mis. M_GUT ~ 10^{16} GeV atau M_Pl ~ 10^{19} GeV); E ~ v = 246 GeV adalah skala elektrolemah; L_SM adalah Lagrangian Model Standar (dimensi &lt;= 4).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis Lagrangian efektif umum di bawah skala Lambda: L_eff = L_{dim&lt;=4} + (c_5 / Lambda) O_5 + sum (c_6^i / Lambda^2) O_6^i + .... Pada skala v = 246 GeV, efek relatif suku O_5 adalah O(v/Lambda) dan suku O_6 adalah O(v^2/Lambda^2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung prediksi kasar massa neutrino m_nu ~ v^2 / Lambda dari operator dimensi-5 Weinberg L_5 = (1/Lambda)(L H)(L H) dengan v = 246 GeV dan skala seesaw Lambda = 10^{15} GeV. Substitusi: m_nu ≈ (246 GeV)^2 / 10^{15} GeV = 6,05 × 10^4 / 10^{15} GeV = 6,05 × 10^{-11} GeV = 0,0605 eV! Hasil ini persis berada di orde massa neutrino terukur dari eksperimen osilasi (sekitar 0,05 eV). Sementara untuk peluruhan proton oleh operator dimensi-6, rasio penekanannya adalah (m_p / M_GUT)^4 ~ (1 / 10^{16})^4 = 10^{-64}, menghasilkan waktu hidup &gt; 10^{34} tahun! Latihan: Tunjukkan mengapa tidak ada operator dimensi-5 yang melanggar bilangan lepton atau barion di luar operator Weinberg pada kandungan medan Model Standar.</p>

  <h4>Batas Cakupan</h4>
  <p>Menyajikan perspektif EFT Wilsonian bagi Model Standar; kalkulasi rinci SMEFT dan pencocokan ambang multi-skala dibahas lebih lanjut di Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup sintesis Bab 10 dan membuka studi kuantitatif titik tetap dan eksponen kritis pada Bab 11/A. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT (Why the SM Appears Renormalizable).</p>

  <h4>Kesalahan umum</h4>
  <p>Masih memandang Model Standar sebagai teori final mutlak bebas cutoff semata-mata karena seluruh sukunya berdimensi &lt;= 4.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Titik Tetap (Fixed Points) RG dan Eksponen Kritis</h2></summary>

<p><strong>Catatan:</strong> Menganalisis titik keseimbangan aliran RG tempat teori menjadi invarian skala, melakukan linearisasi matriks stabilitas, dan menghitung eksponen kritis Wilson-Fisher secara analitik.</p>

  <details>
  <summary><h3>A. Syarat Titik Tetap beta_i(g*) = 0 dan Invariansi Skala</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan hilangnya fungsi beta dengan kemunculan simetri skala penuh dan panjang korelasi tak hingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan seluruh titik tetap dari sistem persamaan aljabar beta_i(g*) = 0 dan menjelaskan mengapa panjang korelasi xi menjadi nol atau tak hingga di titik tetap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi titik tetap g*: seluruh fungsi beta lenyap serentak, beta_i(g*) = 0 untuk setiap kopling i.</li>
    <li>Transformasi panjang korelasi di bawah coarse-graining b: xi(g') = xi(g) / b.</li>
    <li>Pada titik tetap g' = g*, persamaan xi = xi / b hanya memiliki dua solusi: xi = 0 (titik tetap trivial/masif) atau xi = tak hingga (titik tetap kritis).</li>
    <li>Perilaku hukum pangkat fungsi korelasi dua-titik di titik tetap: &lt;phi(x) phi(0)&gt; ~ |x|^{-(d - 2 + eta)}.</li>
    <li>Contoh jenis titik tetap: titik tetap UV (asymptotic freedom), titik tetap IR (Wilson-Fisher), dan titik tetap Gaussian.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>g* adalah vektor kopling titik tetap; xi adalah panjang korelasi; b &gt; 1 adalah faktor penskalaan; eta adalah eksponen kritis dimensi anomali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pencarian titik tetap: (1) Susun seluruh fungsi beta tak-berdimensi beta_i(g_1, ..., g_k). (2) Selesaikan sistem persamaan non-linear simultan beta_i(g*) = 0. (3) Periksa apakah solusi berada di domain fisik (mis. lambda* &gt;= 0 untuk kestabilan potensial skalar) dan uji batas xi -&gt; tak hingga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Cari seluruh titik tetap dari sistem satu-kopling dengan beta(g) = -0,2 g + 0,5 g^2 - 0,25 g^3 (g &gt;= 0). Faktorkan g(-0,2 + 0,5 g - 0,25 g^2) = 0. Akar pertama adalah g_1* = 0 (titik tetap Gaussian). Untuk faktor kuadratik, kalikan -4: g^2 - 2 g + 0,8 = 0 =&gt; g = [2 +/- sqrt(4 - 3,2)] / 2 = 1 +/- sqrt(0,2) = 1 +/- 0,4472. Diperoleh dua titik tetap non-trivial: g_2* = 0,5528 (titik tetap IR) dan g_3* = 1,4472 (titik tetap UV). Latihan: Verifikasi tanda beta(g) pada ketiga interval (0, g_2*), (g_2*, g_3*), dan (g_3*, tak hingga).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas titik tetap riil invarian skala pada teori Euclidean/Minkowski kontinu; titik tetap kompleks (complex CFT) berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mengimplementasikan gambaran geometris Bab 10 ke dalam hitungan aljabar dan langsung dilanjutkan oleh uji kestabilan linier pada Bab 11/B. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT (Fixed Points &amp; Scale Invariance).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan titik tetap dengan titik minimum potensial klasik V'(phi) = 0; titik tetap adalah akar beta(g) = 0 di ruang kopling.</p>

  </details>

  <details>
  <summary><h3>B. Linearisasi Aliran di Sekitar Titik Tetap dan Matriks Stabilitas</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan ekspansi Taylor orde pertama untuk mengklasifikasikan arah aliran tertarik (IR-stabil) dan tertolak (UV-stabil).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun matriks stabilitas M_{ij} = partial beta_i / partial g_j di titik tetap g*, menghitung nilai eigennya, dan menghubungkan eksponen korelasi nu dengan nilai eigen relevan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi linier perpindahan kecil delta g_i = g_i - g_i* di sekitar g*.</li>
    <li>Definisi matriks stabilitas M_{ij} = (partial beta_i / partial g_j)|_{g=g*} (mengingat dg/dl = -beta(g) dengan l = ln b menuju IR).</li>
    <li>Aturan tanda nilai eigen lambda_a dari M: lambda_a &lt; 0 berarti relevan (menjauh dari g* di IR); lambda_a &gt; 0 berarti tidak relevan (tertarik ke g* di IR); lambda_a = 0 berarti marjinal.</li>
    <li>Kombinasi linier vektor eigen mendefinisikan operator skala sejati (scaling fields) u_a(l) = u_a(0) exp(-lambda_a l).</li>
    <li>Rumus universal eksponen kritis panjang korelasi: nu = 1 / y_t = -1 / lambda_t.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M_{ij} adalah matriks Jacobian fungsi beta di g*; lambda_a adalah nilai eigen M; y_a = -lambda_a adalah eksponen penskalaan Wilson; nu adalah eksponen panjang korelasi xi ~ |t|^{-nu}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis dg_i / dl = -beta_i(g* + delta g) ≈ -sum_j M_{ij} delta g_j. Diagonalisasi M menghasilkan d u_a / dl = -lambda_a u_a =&gt; u_a(b) = b^{-lambda_a} u_a(1). Jika terdapat tepat satu arah relevan (seperti suhu tereduksi t dengan lambda_t &lt; 0), maka xi(t) = b xi(b^{y_t} t) =&gt; memilih b = |t|^{-1/y_t} memberi xi ~ |t|^{-1/y_t} sehingga nu = 1 / y_t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Diberikan matriks stabilitas dua-kopling M = [[-1,5, 0,5], [0, 0,8]] di suatu titik tetap non-trivial. Karena matriks berbentuk segitiga atas, nilai eigennya langsung terbaca dari diagonal: lambda_1 = -1,5 &lt; 0 (arah relevan) dan lambda_2 = +0,8 &gt; 0 (arah tidak relevan/IR-stabil). Maka eksponen penskalaan relevan adalah y_1 = -(-1,5) = +1,5, sehingga eksponen panjang korelasi kritisnya adalah nu = 1 / 1,5 = 2/3 ≈ 0,667! Latihan: Cari vektor eigen yang bersesuaian dengan lambda_1 dan lambda_2 pada matriks M tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya valid di lingkungan kecil di sekitar titik tetap di mana suku kuadratik O((delta g)^2) dapat diabaikan; aliran global dibahas lewat solusi ODE penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menganalisis kestabilan akar dari Bab 11/A dan langsung dipakai untuk menurunkan eksponen Wilson-Fisher pada Bab 11/C. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT (Linearized RG Flow).</p>

  <h4>Kesalahan umum</h4>
  <p>Terbalik membaca tanda nilai eigen akibat tidak membedakan konvensi aliran menuju UV (dg/d(ln mu) = +beta) dengan aliran menuju IR (dg/d(ln b) = -beta).</p>

  </details>

  <details>
  <summary><h3>C. Titik Tetap Wilson-Fisher pada d = 4 - epsilon Dimensi</h3></summary>

  <p><strong>Catatan:</strong> Menghitung titik tetap non-perturbatif model Ising 3D secara analitik melalui ekspansi kecil epsilon = 4 - d.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan akar beta(lambda*) = 0 pada model phi^4 dalam d = 4 - epsilon dimensi, melinierkan aliran massa m^2 di sekitar lambda*, dan menghitung eksponen kritis nu hingga orde O(epsilon).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi baku ekspansi epsilon fenomena kritis: d = 4 - epsilon (bukan 4 - 2 epsilon).</li>
    <li>Fungsi beta satu-loop untuk model O(N): beta(lambda) = -epsilon lambda + [(N + 8) / (48 pi^2)] lambda^2.</li>
    <li>Solusi titik tetap Wilson-Fisher dengan mencari akar beta(lambda*) = 0: lambda* = [48 pi^2 / (N + 8)] epsilon.</li>
    <li>Evaluasi pergeseran dimensi anomali operator massa phi^2 di lambda*: gamma_m(lambda*) = [(N + 2) / (N + 8)] epsilon.</li>
    <li>Prediksi terkenal eksponen panjang korelasi: nu = 1/2 + [(N + 2) / (4(N + 8))] epsilon + O(epsilon^2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>epsilon = 4 - d; N adalah jumlah komponen medan skalar (N=1 Ising, N=2 XY, N=3 Heisenberg); lambda* adalah titik tetap Wilson-Fisher; nu adalah eksponen panjang korelasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) Selesaikan akar beta(lambda*) = -epsilon lambda* + [(N+8)/(48 pi^2)] (lambda*)^2 = 0 =&gt; lambda* = 48 pi^2 epsilon / (N+8). (2) Evaluasi fungsi aliran massa ter-renormalisasi dm_tilde^2/dl = [2 - ((N+2)/(48 pi^2)) lambda*] m_tilde^2 = [2 - ((N+2)/(N+8)) epsilon] m_tilde^2. (3) Gunakan rumus nu = 1 / y_t dan ekspansi Taylor 1/(2 - a epsilon) ≈ 1/2 + (a/4) epsilon.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung nilai lambda* dan eksponen kritis nu hingga orde O(epsilon) untuk model Ising (N = 1) saat diekstrapolasikan ke d = 3 (epsilon = 1). Substitusi N = 1: N + 8 = 9 dan N + 2 = 3. Pertama, lambda* = (48 pi^2 / 9) × 1 = (16 pi^2 / 3) ≈ 52,64. Kedua, y_t = 2 - (3/9)(1) = 2 - 1/3 = 5/3 = 1,667. Dengan ekspansi orde pertama: nu ≈ 1/2 + [3 / (4 × 9)] × 1 = 0,5 + 0,0833 = 0,5833 (bandingkan dengan nilai medan rata-rata 0,500 dan nilai eksak 3D modern ~0,630!). Latihan: Ulangi perhitungan nu orde O(epsilon) untuk model Heisenberg (N = 3, epsilon = 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Ekspansi epsilon bersifat asimptotik; untuk epsilon = 1 diperlukan penjumlahan Borel-Pade orde tinggi agar mencapai presisi 4–5 digit.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan uji stabilitas Bab 11/B dan dilanjutkan perhitungan koreksi dua-loop dimensi anomali eta pada Bab 11/D. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT (Wilson-Fisher Fixed Point).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari titik tetap Wilson-Fisher menggunakan metode karakteristik, padahal lambda* diperoleh langsung dari akar aljabar beta(lambda*) = 0.</p>

  </details>

  <details>
  <summary><h3>D. Dimensi Anomali eta pada Titik Tetap Wilson-Fisher</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan eksponen kritis eta pertama yang tak nol pada orde dua-loop dari diagram sunset model O(N).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan eta dengan dimensi anomali medan dua-loop gamma_phi(lambda*) dari renormalisasi fungsi gelombang Z_phi dan mengevaluasinya pada titik tetap Wilson-Fisher.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan eta = 0 pada orde satu-loop O(epsilon): diagram tadpole tidak bergantung pada momentum eksternal sehingga Z_phi^(1) = 1.</li>
    <li>Sumber pertama dimensi anomali medan: diagram dua-loop sunset yang telah dibahas di Bab 4/D.</li>
    <li>Generalisasi koefisien Z_phi^(2) untuk model O(N) dalam konvensi d = 4 - epsilon.</li>
    <li>Substitusi nilai titik tetap lambda* = [48 pi^2 / (N + 8)] epsilon ke dalam eta = 2 gamma_phi(lambda*).</li>
    <li>Rumus universal Wilson-Fisher: eta = [(N + 2) / (2 (N + 8)^2)] epsilon^2 + O(epsilon^3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>eta adalah eksponen kritis Fisher pada G(p) ~ p^{-2 + eta}; gamma_phi = (1/2) mu d ln Z_phi / d mu adalah dimensi anomali medan; N adalah dimensi grup simetri O(N).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) Dari diagram sunset dua-loop model O(N) (Bab 4/D diperumum faktor simetri (N+2)/3), diperoleh gamma_phi(lambda) = [(N + 2) / 36] [lambda / (16 pi^2)]^2. (2) Ingat eta = 2 gamma_phi(lambda*). (3) Substitusikan lambda* / (16 pi^2) = [3 / (N + 8)] epsilon. (4) Hasil: eta = 2 [(N+2)/36] [9 / (N+8)^2] epsilon^2 = [(N + 2) / (2 (N + 8)^2)] epsilon^2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Evaluasi eta orde O(epsilon^2) untuk model Ising (N = 1), XY (N = 2), dan Heisenberg (N = 3) pada d = 3 (epsilon = 1). (a) N = 1: eta = 3 / (2 × 81) = 1/54 ≈ 0,0185 (bandingkan nilai eksak bootstrap konformal 3D: 0,0363). (b) N = 2: eta = 4 / (2 × 100) = 1/50 = 0,0200 (nilai eksak ~0,0381). (c) N = 3: eta = 5 / (2 × 121) = 5/242 ≈ 0,0207 (nilai eksak ~0,0378). Semua bernilai positif kecil dan patuh pada batas unitaritas eta &gt;= 0! Latihan: Buktikan bahwa pada batas N -&gt; tak hingga, eta meluruh sebagai 1/(2N) menuju nilai nol.</p>

  <h4>Batas Cakupan</h4>
  <p>Dihitung hingga orde O(epsilon^2); koreksi orde O(epsilon^3) dan O(epsilon^4) memerlukan integral tiga-loop dan empat-loop.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan hasil orde satu-loop Bab 11/C dengan memakai diagram sunset Bab 4/D dan mengantar bukti universalitas lintas sistem pada Bab 11/E. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT (Anomalous Dimension eta).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira eta berasal dari substitusi pole 1/epsilon ke dalam beta(lambda), padahal eta = 2 gamma_phi(lambda*) murni berasal dari renormalisasi kuat medan Z_phi dua-loop.</p>

  </details>

  <details>
  <summary><h3>E. Kelas Universalitas: Dari Cairan-Gas hingga Feromagnet Ising</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan hasil QFT titik tetap Wilson-Fisher dengan kesamaan eksponen kritis pada sistem alam yang tampak sangat berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan dua sistem fisik berbeda ke dalam satu kelas universalitas berdasarkan dimensi ruang d dan simetri parameter orde, serta menguji hubungan penskalaan hyperscaling.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua penentu utama kelas universalitas: dimensi ruang-waktu d dan grup simetri internal parameter orde (mis. Z_2, O(2), O(3)).</li>
    <li>Pemetaan titik kritis cairan-gas (parameter orde delta rho = rho - rho_c, simetri Z_2) ke model Ising 3D.</li>
    <li>Keempat hubungan penskalaan universal: alpha + 2 beta + gamma = 2 (Rushbrooke), gamma = beta(delta - 1) (Widom), gamma = (2 - eta) nu (Fisher), dan d nu = 2 - alpha (Josephson/hyperscaling).</li>
    <li>Konsekuensi praktis: dari hanya dua eksponen independen (nu dan eta), keempat eksponen termodinamika lainnya dapat dihitung langsung.</li>
    <li>Daftar contoh kelas universalitas populer di d = 3: Z_2 (Ising/cairan-gas), O(2) (superfluida He-4), dan O(3) (feromagnet isotropik).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>alpha (kalor jenis), beta (magnetisasi), gamma (suseptibilitas), delta (isoterma kritis), nu (panjang korelasi), dan eta (anomali korelasi) adalah enam eksponen kritis baku.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus konversi dari (nu, eta, d) ke eksponen lainnya: alpha = 2 - d nu; gamma = (2 - eta) nu; beta = (nu / 2)(d - 2 + eta); delta = (d + 2 - eta) / (d - 2 + eta).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Gunakan nilai presisi model Ising 3D (d = 3, nu = 0,630, eta = 0,036) untuk menghitung alpha, beta, gamma, dan delta, lalu verifikasi identitas Rushbrooke alpha + 2 beta + gamma = 2. Diperoleh: alpha = 2 - 3(0,630) = +0,110; gamma = (2 - 0,036)(0,630) = 1,237; beta = (0,630/2)(3 - 2 + 0,036) = 0,326; delta = (5 - 0,036)/(1 + 0,036) = 4,792. Uji Rushbrooke: 0,110 + 2(0,326) + 1,237 = 0,110 + 0,652 + 1,237 = 1,999 ≈ 2,000! Latihan: Cek kembali identitas Widom gamma = beta(delta - 1) menggunakan angka di atas.</p>

  <h4>Batas Cakupan</h4>
  <p>Hukum hyperscaling d nu = 2 - alpha hanya berlaku di bawah dimensi kritis atas (d &lt;= 4 untuk model phi^4).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup studi titik tetap Bab 11 dan mengantar perluasan renormalisasi ke operator komposit dan massa berlari pada Bab 12/A. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT (Universality Classes).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan hukum hyperscaling d nu = 2 - alpha pada dimensi d &gt; 4 di mana nilai eksponen tetap terkunci pada prediksi medan rata-rata (alpha=0, nu=1/2).</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Renormalisasi Operator Komposit dan Massa Berlari (Running Mass)</h2></summary>

<p><strong>Catatan:</strong> Memperluas renormalisasi ke produk medan di titik ruang-waktu yang sama, menurunkan dimensi anomali massa quark, dan membedah pencampuran operator dalam matriks dimensi anomali.</p>

  <details>
  <summary><h3>A. Penyisipan Operator Komposit dan Kebutuhan Z_O</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa perkalian dua medan pada titik x yang sama melahirkan divergensi UV baru yang tak terserap oleh Z_phi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan faktor renormalisasi operator komposit Z_O dari penyisipan operator O(x) ke dalam fungsi Green dan mengekstrak dimensi anomali gamma_O.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal divergensi baru: limit jarak pendek x_1 -&gt; x_2 pada produk medan phi(x_1) phi(x_2) bersifat singular.</li>
    <li>Definisi operator komposit ter-renormalisasi: O_R = Z_O^{-1} O_0 (atau konvensi Z_O O_0 sesuai pilihan buku; kunci satu konvensi).</li>
    <li>Contoh prototipe paling penting: operator massa skalar (1/2) phi^2 dan operator bilineer fermion psi_bar psi.</li>
    <li>Persamaan Callan-Symanzik dengan penyisipan satu operator komposit: munculnya suku tambahan -gamma_O.</li>
    <li>Sifat berhingga muatan Noether arus terkonservasi J^mu = psi_bar gamma^mu psi sehingga gamma_J = 0 eksak di seluruh orde.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>O_0 dan O_R adalah operator komposit telanjang dan ter-renormalisasi; Z_O adalah faktor renormalisasi operator komposit; gamma_O = mu d ln Z_O / d mu adalah dimensi anomali operator.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk fungsi Green dengan satu penyisipan operator O_0: G_{0,O}^{(n)} = Z^{n/2} Z_O G_{R,O}^{(n)}. Terapkan mu d / d mu = 0 pada parameter telanjang untuk memperoleh [mu partial/partial mu + beta partial/partial g + n gamma + gamma_O] G_{R,O}^{(n)} = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan Z_{phi^2} dan gamma_{phi^2} satu-loop pada teori phi^4 (d = 4 - 2 epsilon). Satu penyisipan operator phi^2 pada verteks 2-titik satu-loop memberi satu loop bubble (faktor simetri S=2) dengan pole -[lambda / (32 pi^2 epsilon)]. Untuk menghilangkan pole ini pada O_R = Z_{phi^2}^{-1} O_0, diperlukan Z_{phi^2} = 1 + lambda / (32 pi^2 epsilon) (sesuaikan konvensi tanda). Dengan a = 2 (dari lambda_0 = mu^{2 epsilon} lambda), rumus gamma = -2 lambda d z_1/d lambda memberi |gamma_{phi^2}| = lambda / (16 pi^2). Untuk lambda = 1: |gamma_{phi^2}| = 1 / 157,91 ≈ 0,00633. Latihan: Jelaskan mengapa operator arus elektromagnetik psi_bar gamma^mu psi tidak memerlukan counterterm Z_J != 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas penyisipan operator tunggal terpisah tanpa pencampuran dengan operator berdimensi sama; kasus pencampuran dibahas di Bab 12/E.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti dimensi kanonik Bab 10/A dan langsung diaplikasikan pada operator massa fermion di Bab 12/B. Sumber: https://users.jyu.fi/~kainulai/Sites/QFT-2_2024/harj/QFT-2_2024_5.pdf | Jyvaskyla QFT-2 (Composite Operators).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira merenormalisasi medan phi -&gt; Z^{1/2} phi otomatis merenormalisasi produk lokal phi^2(x) -&gt; Z phi^2(x).</p>

  </details>

  <details>
  <summary><h3>B. Dimensi Anomali Massa gamma_m dan Persamaan RGE Massa</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan persamaan aliran massa fermion QCD/QED satu-loop dan sifat bebas-gauge pada gamma_m.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan persamaan RGE massa mu dm/dmu = -gamma_m(g) m, menghitung nilai gamma_m satu-loop QCD dari Z_m, dan mengintegrasikan lari massa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi baku PDG untuk dimensi anomali massa: mu dm/dmu = -gamma_m(alpha_s) m dengan gamma_m &gt; 0.</li>
    <li>Hubungan langsung ke faktor renormalisasi massa m_0 = Z_m m: gamma_m = mu d ln Z_m / d mu.</li>
    <li>Invariansi gauge eksak Z_m dan gamma_m di skema MS-bar (berbeda dengan Z_2 yang bergantung parameter gauge xi).</li>
    <li>Koefisien satu-loop QCD: gamma_0 = 6 C_F = 8 (dengan ekspansi gamma_m = (gamma_0 / (4 pi)) alpha_s = 2 alpha_s / pi).</li>
    <li>Solusi analitik satu-loop massa berlari: m(mu) / m(mu_0) = [alpha_s(mu) / alpha_s(mu_0)]^{gamma_0 / (2 beta_0)}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>gamma_m adalah dimensi anomali massa; C_F = (N_c^2 - 1)/(2 N_c) = 4/3 untuk QCD; d_m = gamma_0 / (2 beta_0) = 4 / beta_0 = 12 / (33 - 2 n_f).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungkan (1/m) dm/d(ln mu) = -gamma_0 [alpha_s/(4 pi)] dan d alpha_s/d(ln mu) = -2 beta_0 [alpha_s^2 / (4 pi)]. Bagi kedua persamaan: dm / m = [gamma_0 / (2 beta_0)] d alpha_s / alpha_s. Integrasi langsung memberi m(mu) / m(mu_0) = [alpha_s(mu) / alpha_s(mu_0)]^{12 / (33 - 2 n_f)}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung eksponen d_m = 12 / (33 - 2 n_f) untuk n_f = 5 (antara m_b dan M_Z) dan rasio m_b(M_Z) / m_b(m_b) jika alpha_s(m_b) = 0,220 dan alpha_s(M_Z) = 0,118. Untuk n_f = 5: 33 - 10 = 23, sehingga d_m = 12 / 23 ≈ 0,5217. Rasio alpha_s: 0,118 / 0,220 = 0,5364. Maka m_b(M_Z) / m_b(m_b) = (0,5364)^{0,5217} = 0,7225! Jika m_b(m_b) = 4,18 GeV, maka m_b(M_Z) ≈ 3,02 GeV (turun hampir 28%!). Latihan: Hitung eksponen d_m untuk n_f = 4 dan n_f = 6.</p>

  <h4>Batas Cakupan</h4>
  <p>Dihitung pada orde satu-loop bebas skema; koreksi presisi hingga empat-loop QCD digunakan untuk penentuan m_b dan m_t di eksperimen.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan formalisme operator komposit Bab 12/A ke massa fermion dan langsung dihitung untuk quark nyata pada Bab 12/C. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Running Quark Mass).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menyimpulkan massa quark bertambah besar saat energi dinaikkan; karena gamma_m &gt; 0 dan alpha_s mengecil di UV, massa quark MS-bar justru mengecil di energi tinggi.</p>

  </details>

  <details>
  <summary><h3>C. Lari Massa Quark pada Skema MS-bar (m_b, m_t, m_c)</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan definisi massa kutub (pole mass) dan massa MS-bar m_q(m_q) untuk ketiga quark berat Model Standar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi massa kutub M_q menjadi massa berlari MS-bar m_q(m_q) pada orde satu-loop QCD dan memahami dampaknya terhadap peluruhan Higgs ke bb-bar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan satu-loop QCD antara massa kutub (on-shell) dan massa MS-bar: M_q = m_q(m_q) [1 + (4/3) alpha_s(m_q) / pi].</li>
    <li>Nilai acuan PDG massa quark berat: m_c(m_c) ≈ 1,27 GeV, m_b(m_b) ≈ 4,18 GeV, dan m_t(m_t) ≈ 162,5 GeV (M_t ≈ 172,7 GeV).</li>
    <li>Dampak fisik besar pada laju peluruhan Higgs H -&gt; b b_bar yang berbanding lurus dengan m_b(m_H)^2.</li>
    <li>Keunggulan massa MS-bar terhadap ambiguitas renormalon inframerah (~Lambda_QCD) yang membayangi pole mass.</li>
    <li>Penggunaan efek matching di ambang m_b dan m_t ketika menjalankan massa antar rezim n_f = 4, 5, 6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M_q adalah massa kutub (pole mass); m_q(mu) adalah massa berlari MS-bar; C_F = 4/3 adalah faktor Casimir fundamental QCD.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus konversi satu-loop: m_q(m_q) = M_q / [1 + (C_F alpha_s(m_q) / pi)] = M_q / [1 + (4/3) alpha_s(m_q) / pi].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung massa MS-bar quark top m_t(m_t) dari massa kutub M_t = 172,7 GeV menggunakan alpha_s(m_t) = 0,108, serta taksir seberapa besar reduksi laju peluruhan H -&gt; b b_bar bila memakai m_b(m_H) ≈ 2,8 GeV alih-alih M_b ≈ 4,78 GeV. (a) Quark top: (4/3)(0,108)/pi = 0,04584 -&gt; m_t(m_t) = 172,7 / 1,04584 ≈ 165,1 GeV (koreksi dua- dan tiga-loop menurunkannya lebih jauh ke ~162,5 GeV). (b) Peluruhan H -&gt; b b_bar: rasio laju [m_b(m_H) / M_b]^2 = (2,8 / 4,78)^2 = (0,5858)^2 ≈ 0,343 (menyusut hingga sekitar sepertiga dari estimasi naif pole mass!). Latihan: Hitung massa kutub satu-loop quark bottom dari m_b(m_b) = 4,18 GeV dan alpha_s(m_b) = 0,225.</p>

  <h4>Batas Cakupan</h4>
  <p>Dihitung dengan koreksi satu-loop QCD; efek elektrolemah pada massa top di luar fokus subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyajikan aplikasi eksperimental langsung dari persamaan RGE Bab 12/B dan dilanjutkan oleh bukti invariansi RG kondensat quark pada Bab 12/D. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Quark Mass Conversion).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai massa kutub M_b ≈ 4,8 GeV ke dalam perhitungan kopling Yukawa Higgs pada skala m_H = 125 GeV tanpa menjalankannya dengan RGE.</p>

  </details>

  <details>
  <summary><h3>D. Independensi Invarian Skala: m_0 psi_bar_0 psi_0 = m_R psi_bar_R psi_R</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan mengapa dimensi anomali operator komposit psi_bar psi tepat berlawanan tanda dengan dimensi anomali massa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa operator massa m_q psi_bar psi bersifat invarian terhadap skala renormalisasi mu sehingga memiliki dimensi anomali total nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keberadaan suku massa m_0 psi_bar_0 psi_0 di dalam Lagrangian QCD yang tidak bergantung pada skala mu.</li>
    <li>Hubungan renormalisasi: m_0 = Z_m m_R dan (psi_bar psi)_R = Z_m (psi_bar psi)_0 (sehingga Z_{psi_bar psi} = Z_m^{-1}).</li>
    <li>Pembuktian gamma_{psi_bar psi} = -gamma_m di seluruh orde perturbasi QCD.</li>
    <li>Konsekuensi fisis pada kondensat quark QCD &lt;0| psi_bar psi |0&gt; yang berjalan berlawanan arah dengan massa berlari m_q(mu).</li>
    <li>Contoh besaran invarian RG lainnya: hubungan Gell-Mann-Oakes-Renner m_pi^2 f_pi^2 = -2 m_q &lt;psi_bar psi&gt;.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>&lt;psi_bar psi&gt;_R(mu) adalah kondensat quark ter-renormalisasi pada skala mu; m_q(mu) adalah massa berlari; m_pi = 139,6 MeV; f_pi ≈ 92,2 MeV.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena m_q(mu) &lt;psi_bar psi&gt;(mu) = konstan (bebas mu), maka evolusi kondensat quark memenuhi &lt;psi_bar psi&gt;(mu) / &lt;psi_bar psi&gt;(mu_0) = m_q(mu_0) / m_q(mu) = [alpha_s(mu) / alpha_s(mu_0)]^{-12 / (33 - 2 n_f)}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Gunakan hubungan Gell-Mann-Oakes-Renner m_pi^2 f_pi^2 = -(m_u + m_d) &lt;psi_bar psi&gt; dengan m_pi = 139,6 MeV, f_pi = 92,2 MeV, dan rata-rata massa quark ringan (m_u + m_d)/2 = 3,4 MeV pada skala mu = 2 GeV untuk menghitung besar nilai absolut kondensat quark |&lt;psi_bar psi&gt;(2 GeV)|^(1/3). Pertama: m_pi^2 f_pi^2 = (139,6)^2 × (92,2)^2 = 1,949×10^4 × 8,501×10^3 = 1,657×10^8 MeV^4. Bagi dengan 2 × 3,4 = 6,8 MeV: |&lt;psi_bar psi&gt;| = 1,657×10^8 / 6,8 = 2,437×10^7 MeV^3. Akar pangkat tiga: (2,437×10^7)^{1/3} ≈ 290 MeV (tepat di orde Lambda_QCD!). Latihan: Hitung |&lt;psi_bar psi&gt;| pada mu = 1 GeV jika m_q(1 GeV) / m_q(2 GeV) ≈ 1,35.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengulas invariansi skala operator massa tunggal; kombinasi operator berdimensi lebih tinggi yang saling bercampur dibahas pada Bab 12/E.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan kesimetrian RG massa quark Bab 12/B–12/C dan menjadi penghantar pencampuran operator umum di Bab 12/E. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (RG-Invariant Mass Operator).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kondensat quark &lt;psi_bar psi&gt; tidak bergantung skala renormalisasi mu, padahal hanya perkaliannya dengan m_q yang invarian RG.</p>

  </details>

  <details>
  <summary><h3>E. Pencampuran Operator (Operator Mixing) dalam Matriks Dimensi Anomali</h3></summary>

  <p><strong>Catatan:</strong> Memperluas skalar gamma_O menjadi matriks gamma_{ij} ketika beberapa operator berbagi dimensi dan bilangan kuantum yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan persamaan RGE matriks untuk pencampuran operator, mendiagonalisasi matriks dimensi anomali gamma_{ij}, dan mengidentifikasi operator eigen dengan penskalaan murni.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat pencampuran operator: kesamaan dimensi kanonik, simetri Lorentz, simetri gauge, dan simetri global.</li>
    <li>Definisi matriks renormalisasi: O_i^0 = sum_j Z_{ij} O_j^R dan matriks dimensi anomali gamma = Z^{-1} mu dZ / d mu.</li>
    <li>Contoh klasik fisika rasa (flavor physics): pencampuran operator arus 4-quark Q_1 dan Q_2 dalam Hamiltonian efektif peluruhan lemah.</li>
    <li>Diagonalisasi gamma untuk menemukan kombinasi linier eigen O_+ = (Q_1 + Q_2)/2 dan O_- = (Q_1 - Q_2)/2.</li>
    <li>Pertumbuhan dan penekanan eksponensial koefisien Wilson C_+ dan C_- (peningkatan aturan Delta I = 1/2 dalam peluruhan kaon).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Q_i adalah basis operator lokal berdimensi sama; C_i(mu) adalah koefisien Wilson; gamma_{ij} adalah matriks dimensi anomali; lambda_+/- adalah nilai eigen matriks.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan RGE untuk vektor koefisien Wilson: mu d C_i / d mu = sum_j gamma_{ji}(alpha_s) C_j. Pada orde satu-loop gamma = (gamma^(0) / (4 pi)) alpha_s, diagonalisasi gamma^(0) = P diag(lambda_1, ..., lambda_k) P^{-1} memberi evolusi masing-masing komponen eigen: C_a(mu) = [alpha_s(mu) / alpha_s(M_W)]^{lambda_a / (2 beta_0)} C_a(M_W).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk operator arus 4-quark standar QCD (Q_1 = warna tak terhubung, Q_2 = warna terhubung) di SU(3), matriks dimensi anomali satu-loop adalah gamma^(0) = [[-2, 6], [6, -2]]. Hitung nilai eigennya dan faktor evolusi C_+(mu) serta C_-(mu) dari M_W = 80,4 GeV (alpha_s = 0,120) ke mu = 1,5 GeV (alpha_s = 0,350) dengan n_f = 4 (beta_0 = 25/3 ≈ 8,333). Nilai eigen dari (-2 - lambda)^2 - 36 = 0 adalah lambda_+ = +4 dan lambda_- = -8. Rasio alpha_s: 0,350 / 0,120 = 2,917. Untuk C_+: eksponen 4 / (2×8,333) = +0,24 -&gt; C_+ = (2,917)^{+0,24} ≈ 1,293? Tunggu, cek tanda RGE koefisien Wilson (dC/d(ln mu) = +gamma^T C =&gt; C(mu)/C(M_W) = [alpha_s(M_W)/alpha_s(mu)]^{lambda/(2 beta_0)}): maka untuk lambda_+ = +4, C_+ = (0,120/0,350)^{0,24} ≈ 0,773 (ditekan!), dan untuk lambda_- = -8, C_- = (0,120/0,350)^{-0,48} ≈ 1,674 (diperkuat kuat!). Latihan: Verifikasi vektor eigen untuk lambda_+ = +4 dan lambda_- = -8.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada pencampuran satu-loop dua operator berdimensi sama (Q_1, Q_2); pencampuran penuh 10 operator penguin QCD berada di luar fokus bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan operator komposit Bab 12 dan membuka konstruksi potensial efektif radiatif Coleman-Weinberg pada Bab 13/A. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Operator Mixing &amp; RGE).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa melakukan transpos matriks gamma^T saat berpindah dari persamaan RGE operator O_i menuju persamaan RGE koefisien Wilson C_i.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Potensial Efektif Coleman-Weinberg dan Perbaikan RG</h2></summary>

<p><strong>Catatan:</strong> Mempelajari potensial kuantum penuh V_eff(phi) yang memuat seluruh koreksi loop, pemecahan simetri radiatif, perbaikan RG, serta isu stabilitas vakum Higgs Model Standar.</p>

  <details>
  <summary><h3>A. Konstruksi Potensial Efektif Satu-Loop V_eff(phi)</h3></summary>

  <p><strong>Catatan:</strong> Menjumlahkan seluruh diagram satu-loop ber-momentum eksternal nol untuk memperoleh energi vakum sebagai fungsi medan latar phi_c.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rumus satu-loop Coleman-Weinberg V_1(phi_c) dalam skema MS-bar dari jejak logaritma fungsional determinan fluktuasi kuantum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi aksi efektif Gamma[phi_c] sebagai transformasi Legendre dari fungsi pembangkit terhubung W[J].</li>
    <li>Ekspansi gradien pada medan konstan phi_c: Gamma[phi_c] = -int d^4x V_eff(phi_c).</li>
    <li>Kontribusi satu-loop dari jejak determinan Gaussian: V_1 = (1/2) int [d^4k_E / (2 pi)^4] ln(k_E^2 + M^2(phi_c)).</li>
    <li>Evaluasi dalam regularisasi dimensi dan skema MS-bar menghasilkan rumus universal Coleman-Weinberg.</li>
    <li>Faktor bobot derajat kebebasan dan tanda: n_i (+1 skalar real, +3 boson gauge masif, -4 fermion Dirac) dan konstanta c_i (3/2 skalar/fermion, 5/6 vektor).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>phi_c adalah medan latar klasik konstan; M_i^2(phi_c) adalah massa kuadrat bergantung-medan; mu adalah skala renormalisasi MS-bar; n_i dan c_i adalah faktor spin/statistik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus universal Coleman-Weinberg dalam skema MS-bar: V_1(phi_c) = sum_i [(-1)^{2 s_i} n_i / (64 pi^2)] M_i^4(phi_c) [ln(M_i^2(phi_c) / mu^2) - c_i], dengan c_i = 3/2 untuk skalar/fermion dan c_i = 5/6 untuk boson vektor gauge masif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tulis dan evaluasi V_eff(phi_c) satu-loop untuk teori skalar real phi^4 (m=0, lambda = 0,2) pada phi_c = 100 GeV dan mu = 50 GeV. Massa efektif: M^2(phi_c) = (1/2) lambda phi_c^2 = 0,5 × 0,2 × 10000 = 1000 GeV^2. Rasio M^2/mu^2 = 1000 / 2500 = 0,4 -&gt; ln(0,4) = -0,9163. Maka V_1 = [1 / (64 pi^2)] (1000)^2 [-0,9163 - 1,5] = (10^6 / 631,655) × (-2,4163) ≈ -3,825 × 10^3 GeV^4. Bandingkan dengan potensial pohon V_0 = (lambda/4!) phi_c^4 = (0,2/24) × 10^8 = 8,333 × 10^5 GeV^4: koreksi satu-loop hanya ~0,46%. Latihan: Verifikasi nilai tanda dan faktor n_i = 12 untuk quark top (3 warna × 4 komponen Dirac).</p>

  <h4>Batas Cakupan</h4>
  <p>Dihitung hingga orde satu-loop di sekitar medan konstan; perbaikan terhadap logaritma besar ln(phi_c/mu) ditangani di Bab 13/C.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan alat potensial kuantum penuh yang langsung digunakan untuk menemukan vakum baru radiatif pada Bab 13/B. Sumber: https://users.jyu.fi/~kainulai/Sites/QFT-2_2024/harj/QFT-2_2024_5.pdf | Jyvaskyla QFT-2 (Effective Potential).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda minus pada kontribusi loop fermion (quark top), padahal justru tanda minus inilah yang mengancam kestabilan vakum Higgs!</p>

  </details>

  <details>
  <summary><h3>B. Pemecahan Simetri Radiatif Coleman-Weinberg (QED Skalar)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan mekanisme menakjubkan ketika koreksi kuantum menciptakan minimum vakum tak nol pada teori yang awalnya tak bermassa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu meminimalkan potensial Coleman-Weinberg QED skalar tak bermassa dan membuktikan munculnya rasio massa hierarkis m_S / m_A ~ sqrt(e^2 / pi^2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelemahan teori phi^4 murni: minimum baru muncul pada lambda ln(phi_c/mu) ~ O(1) sehingga melampaui batas perturbasi.</li>
    <li>Solusi Coleman-Weinberg (1973) pada QED skalar: kopling gauge e menjaga minimum tetap berada di wilayah perturbatif lambda ~ e^4.</li>
    <li>Bentuk potensial efektif QED skalar: V_eff(phi_c) = [lambda / 4!] phi_c^4 + [3 e^4 / (64 pi^2)] phi_c^4 [ln(phi_c^2 / mu^2) - 5/6].</li>
    <li>Syarat minimum V_eff'(v) = 0 memaksa hubungan lambda(v) = (11 / 16 pi^2) e^4(v) (transmutasi dimensional!).</li>
    <li>Prediksi rasio massa skalar terhadap boson gauge masif: m_S^2 / m_A^2 = 3 e^2 / (8 pi^2) &lt;&lt; 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>v = &lt;phi&gt; adalah nilai harap vakum radiatif; m_A = e v adalah massa boson gauge; m_S^2 = V_eff''(v) adalah massa skalar pseudo-dilaton.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis V_eff(phi_c) = [3 e^4 / (64 pi^2)] phi_c^4 [ln(phi_c^2 / v^2) - 1/2] (setelah memilih skala mu = v dan memasukkan syarat minimum lambda(v) = (3 e^4 / (8 pi^2)) × (1/2) -&gt; menyesuaikan konvensi lambda phi^4 / 4!). Turunan kedua di phi_c = v memberi m_S^2 = V_eff''(v) = [3 e^4 / (8 pi^2)] v^2 = [3 e^2 / (8 pi^2)] m_A^2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung rasio massa m_S / m_A pada QED skalar Coleman-Weinberg jika kopling gauge e = 0,65. Substitusi: m_S^2 / m_A^2 = 3 × (0,65)^2 / (8 pi^2) = 3 × 0,4225 / 78,957 = 1,2675 / 78,957 = 0,01605. Akar kuadrat: m_S / m_A = sqrt(0,01605) ≈ 0,1267! Jadi partikel skalar yang terbentuk sekitar 8 kali lebih ringan dari boson gauge masifnya. Latihan: Buktikan bahwa V_eff(v) &lt; V_eff(0) = 0 sehingga vakum pemecahan simetri benar-benar lebih stabil secara energetik.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas model prototipe Abelian QED skalar; penerapan untuk stabilitas vakum Higgs Model Standar dilanjutkan pada Bab 13/D.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan rumus potensial satu-loop Bab 13/A dan langsung diperkuat ke medan sangat besar phi_c &gt;&gt; v pada Bab 13/C. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Coleman-Weinberg Mechanism).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menerapkan mekanisme Coleman-Weinberg pada teori skalar murni tanpa medan gauge, padahal logaritma besarnya merusak validitas satu-loop.</p>

  </details>

  <details>
  <summary><h3>C. Peningkatan Group Renormalisasi (RG-Improved Effective Potential)</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan persamaan Callan-Symanzik pada V_eff(phi_c) untuk meresum logaritma besar saat phi_c berubah puluhan orde besar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan persamaan Callan-Symanzik untuk potensial efektif dan memilih skala optimal mu = phi_c agar koreksi logaritma tetap kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketidakabsahan potensial satu-loop tetap saat phi_c &gt;&gt; mu (mis. phi_c ~ 10^{11} GeV) akibat ln(phi_c/mu) yang besar.</li>
    <li>Persamaan RGE untuk potensial efektif: [mu partial/partial mu + beta(g) partial/partial g - gamma(g) phi_c partial/partial phi_c] V_eff = 0.</li>
    <li>Penyelesaian metode karakteristik dengan parameterisasi medan berlari phi_bar(mu) = xi(mu) phi_c.</li>
    <li>Pilihan cerdas skala adaptif mu* = phi_c sehingga seluruh logaritma ln(phi_c/mu*) lenyap di setiap titik medan.</li>
    <li>Bentuk praktis sangat berguna pada medan tinggi: V_eff^(RG)(phi_c) ≈ [lambda_eff(phi_c) / 4] phi_c^4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>lambda_eff(phi_c) adalah kopling kuartik efektif berlari yang dievaluasi pada mu = phi_c; gamma(g) adalah dimensi anomali medan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk teori tak bermassa dengan V_eff(phi_c) = [lambda(mu)/4] phi_c^4 + ..., solusi RGE memberi V_eff(phi_c) = [1/4] lambda_bar(t) exp(-4 int_0^t gamma(t') dt') phi_c^4 dengan t = ln(phi_c / mu_0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Bandingkan keakuratan potensial satu-loop naif vs RG-improved untuk teori phi^4 (konvensi V = lambda phi^4 / 4! dengan lambda(mu_0) = 0,8) pada phi_c / mu_0 = 10^6 (ln(phi_c/mu_0) = 13,816). Dengan satu-loop naif, kopling efektifnya menjadi lambda_naif = 0,8 + [3(0,8)^2 / (16 pi^2)](13,816) = 0,8 + 0,1680 = 0,9680. Dengan RG-improved (Bab 7/C), lambda_RG = 0,8 / [1 - (3×0,8/(16 pi^2))(13,816)] = 0,8 / (1 - 0,2100) = 0,8 / 0,7900 = 1,0127! Perbedaannya sudah ~4,6% dan akan membesar dramatis mendekati kutub Landau. Latihan: Tunjukkan bahwa kopling satu-loop naif adalah dua suku pertama ekspansi Taylor dari lambda_RG.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan satu skala medan latar dominan phi_c; sistem multi-skala (mis. banyak medan skalar dengan massa jauh berbeda) memerlukan teknik matching tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 6/D dengan Bab 13/A–13/B dan langsung digunakan untuk analisis stabilitas Higgs Model Standar di Bab 13/D. Sumber: https://users.jyu.fi/~kainulai/Sites/QFT-2_2024/harj/QFT-2_2024_5.pdf | Jyvaskyla QFT-2 (RG-Improved Potential).</p>

  <h4>Kesalahan umum</h4>
  <p>Menahan skala mu tetap sama dengan massa Higgs (125 GeV) saat memplot potensial efektif hingga skala Planck (10^{19} GeV).</p>

  </details>

  <details>
  <summary><h3>D. Stabilitas Vakum Higgs Model Standar pada Skala Tinggi</h3></summary>

  <p><strong>Catatan:</strong> Membedah persaingan antara loop quark top (menarik lambda_H negatif) melawan loop boson gauge (menahan lambda_H positif).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan fungsi beta satu-loop kopling kuartik Higgs lambda_H, menjelaskan sensitivitas ekstremnya terhadap massa top m_t, dan menafsirkan status vakum metastabil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi potensial Higgs Model Standar: V(H) = -mu_H^2 H^dagger H + lambda_H (H^dagger H)^2 dengan m_H = sqrt(2 lambda_H) v.</li>
    <li>Suku utama fungsi beta satu-loop: 16 pi^2 beta(lambda_H) = 24 lambda_H^2 + 12 lambda_H y_t^2 - 6 y_t^4 - 9 lambda_H g_2^2 - 3 lambda_H g_1^2 + (9/8) g_2^4 + (3/4) g_2^2 g_1^2 + (3/8) g_1^4.</li>
    <li>Dominasi suku negatif -6 y_t^4 dari quark top berat (y_t ≈ 0,94) yang menyeret lambda_H(mu) menembus nol di skala Lambda_I ≈ 10^{10} - 10^{11} GeV.</li>
    <li>Perbedaan status vakum: stabil (lambda_H &gt; 0 selalu), metastabil (waktu hidup penerowongan kuantum &gt;&gt; usia alam semesta ~13,8 miliar tahun), dan tidak stabil.</li>
    <li>Pengukuran LHC (m_H = 125,25 GeV, m_t = 172,7 GeV) menempatkan Model Standar di wilayah metastabil yang sangat dekat dengan batas stabilitas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>lambda_H(mu) adalah kopling kuartik Higgs; y_t = sqrt(2) m_t / v adalah kopling Yukawa top; v = 246 GeV; Lambda_I adalah skala ketidakstabilan ketika lambda_H(Lambda_I) = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aproksimasi cepat tanda beta(lambda_H) di skala elektrolemah: karena g_1, g_2 lebih kecil dari y_t ≈ 1, hitung laju awal d lambda_H / d(ln mu) ≈ [1 / (16 pi^2)] [24 lambda_H^2 + 12 lambda_H y_t^2 - 6 y_t^4 + (9/8) g_2^4].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung nilai numerik awal beta(lambda_H) pada skala elektrolemah menggunakan lambda_H = m_H^2 / (2 v^2) = (125,25)^2 / (2 × 246,2^2) ≈ 0,1294, y_t ≈ 0,935 (dari m_t MS-bar ≈ 163 GeV), g_2 ≈ 0,65, dan g_1 ≈ 0,36. Substitusi tiap suku di dalam kurung: 24(0,1294)^2 = +0,402; +12(0,1294)(0,874) = +1,358; -6(0,874)^2 = -4,583; -9(0,1294)(0,423) = -0,493; +(9/8)(0,423)^2 = +0,201; sisa suku g_1 kecil ≈ +0,01. Jumlah total ≈ -3,105. Jadi beta(lambda_H) ≈ -3,105 / 157,91 ≈ -0,0197 &lt; 0! Artinya lambda_H turun sekitar 0,045 setiap naik 1 orde besar (dekade) energi -&gt; menuju nol sekitar 10^{10}-10^{11} GeV! Latihan: Hitung seberapa besar nilai lambda_H yang dibutuhkan agar beta(lambda_H) = 0 pada nilai y_t tetap.</p>

  <h4>Batas Cakupan</h4>
  <p>Dihitung dengan taksiran satu-loop di skala elektrolemah; penentuan presisi skala Lambda_I ≈ 10^{10} GeV membutuhkan RGE NNLO (tiga-loop) lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung potensial RG-improved Bab 13/C pada data LHC dan dilanjutkan bahasan batas konveksitas potensial efektif pada Bab 13/E. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Effective Potential &amp; Vacuum Stability).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan massa kutub top 172,7 GeV (bukan massa MS-bar ~163 GeV) ke rumus y_t satu-loop sehingga melebih-lebihkan kemiringan negatif lambda_H.</p>

  </details>

  <details>
  <summary><h3>E. Keterbatasan Potensial Efektif di Sekitar Minimum Tak-Konveks</h3></summary>

  <p><strong>Catatan:</strong> Membedah paradoks bagian imajiner V_eff(phi_c) saat massa kuadrat efektif M^2(phi_c) menjadi negatif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara fisis mengapa potensial efektif sejati harus konveks melalui konstruksi Maxwell dan apa makna bagian imajiner Im(V_eff) pada ekspansi loop.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat matematis transformasi Legendre W[J] -&gt; Gamma[phi_c]: potensial efektif eksak wajib bersifat konveks (V_eff'' &gt;= 0 di semua titik).</li>
    <li>Munculnya M^2(phi_c) = V_0''(phi_c) = -mu^2 + (lambda/2) phi_c^2 &lt; 0 di daerah antara -v/sqrt(3) dan +v/sqrt(3) pada potensial topi Meksiko.</li>
    <li>Suku ln(M^2 / mu^2) menghasilkan bagian imajiner tak nol Im(V_1) = -i pi M^4 / (64 pi^2) saat M^2 &lt; 0.</li>
    <li>Tafsiran fisis Weinberg-Wu (1987): bagian imajiner sebanding dengan laju peluruhan keadaan vakum homogen tak-stabil per satuan volume.</li>
    <li>Penyelesaian sejati: konstruksi Maxwell menghasilkan garis datar (koeksistensi dua fase) antara kedua minimum -v dan +v.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>phi_inf = v / sqrt(3) adalah titik belok potensial topi Meksiko; Im(V_eff) adalah bagian imajiner potensial satu-loop; Gamma/V adalah laju peluruhan keadaan tak-stabil per volume.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk V_0(phi) = -(1/2) mu^2 phi^2 + (lambda/4) phi^4 (minimum di v = mu/sqrt(lambda)), massa kuadrat bergantung medan adalah M^2(phi_c) = lambda(3 phi_c^2 - v^2) / 2? (cek turunan kedua: V_0'' = -mu^2 + 3 lambda phi_c^2 = lambda(3 phi_c^2 - v^2)). M^2 &lt; 0 saat |phi_c| &lt; v / sqrt(3). Maka Im(V_1) = -[1 / (64 pi)] [M^2(phi_c)]^2 untuk M^2 &lt; 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung titik belok phi_inf dan nilai Im(V_1) di puncak potensial phi_c = 0 untuk mu = 100 GeV dan lambda = 0,2. Pertama, v = 100 / sqrt(0,2) = 223,6 GeV, sehingga titik beloknya adalah phi_inf = 223,6 / sqrt(3) = 129,1 GeV. Di phi_c = 0, M^2(0) = -mu^2 = -10^4 GeV^2. Maka besar bagian imajinernya adalah |Im(V_1(0))| = (10^4)^2 / (64 pi) = 10^8 / 201,06 ≈ 4,97 × 10^5 GeV^4, memberikan laju peluruhan Gamma/V = 2 |Im(V_1(0))| ≈ 9,95 × 10^5 GeV^4 (keadaan di puncak segera meluruh!). Latihan: Tunjukkan bahwa pada |phi_c| &gt; phi_inf, V_1 bersifat murni real.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas interpretasi konseptual dan laju peluruhan lokal; metode bounce Coleman-De Luccia untuk penerowongan vakum penuh berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan potensial efektif Bab 13 dan membuka metodologi teori medan efektif (EFT) dan matching ambang pada Bab 14/A. Sumber: https://users.jyu.fi/~kainulai/Sites/QFT-2_2024/harj/QFT-2_2024_5.pdf | Jyvaskyla QFT-2 (Convexity of Effective Potential).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bagian imajiner V_1 menandakan kerusakan teori, padahal hal itu adalah tanda fisis yang tepat atas ketidakstabilan keadaan homogen yang dipilih.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Teori Medan Efektif (EFT) dan Pencocokan Ambang (Matching)</h2></summary>

<p><strong>Catatan:</strong> Merumuskan resep sistematis bekerja pada sistem dengan banyak skala energi terpisah: mengintegrasikan medan berat, mencocokkan koefisien Wilson, dan mengestimasi galat pemotongan.</p>

  <details>
  <summary><h3>A. Prinsip Pemisahan Skala dan Integrasi Medan Berat M</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan secara eksplisit bagaimana menghilangkan medan bermassa berat M di level pohon untuk melahirkan operator efektif berdimensi tinggi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengintegrasikan keluar medan berat M melalui persamaan gerak klasiknya (limit E &lt;&lt; M) dan mengidentifikasi koefisien Wilson lokal yang terbentuk.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan skala jelas: energi observasi E &lt;&lt; massa partikel berat M.</li>
    <li>Eliminasi medan berat di integral lintasan: setara mengganti medan dengan solusi persamaan gerak klasiknya pada level pohon.</li>
    <li>Ekspansi propagator berat 1/(p^2 - M^2) = -(1/M^2) [1 + p^2/M^2 + (p^2/M^2)^2 + ...].</li>
    <li>Contoh ikonik: integrasi keluar boson W (M_W = 80,4 GeV) menghasilkan interaksi 4-fermion Fermi dengan G_F/sqrt(2) = g^2 / (8 M_W^2).</li>
    <li>Pembagian tegas peran: fisika UV (skala &gt;= M) masuk ke koefisien Wilson C_i(mu); fisika IR (skala &lt; M) masuk ke elemen matriks operator O_i.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M adalah massa partikel berat; C_i(mu) adalah koefisien Wilson; O_i adalah operator lokal EFT; G_F = 1,166 × 10^{-5} GeV^{-2} adalah konstanta Fermi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk skalar berat Phi bermassa M yang terkopel g Phi psi_bar psi, persamaan gerak (Box + M^2) Phi = -g psi_bar psi memberi Phi = -(g / M^2) [1 - Box/M^2 + ...] psi_bar psi. Substitusi kembali ke Lagrangian menghasilkan L_eff = +(g^2 / (2 M^2)) (psi_bar psi)^2 + O(1/M^4).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung kopling lemah SU(2)_L g dari konstanta Fermi G_F = 1,1664 × 10^{-5} GeV^{-2} dan massa boson W M_W = 80,38 GeV melalui pencocokan pohon G_F / sqrt(2) = g^2 / (8 M_W^2). Selesaikan g^2 = 4 sqrt(2) G_F M_W^2 = 5,6569 × 1,1664×10^{-5} × (80,38)^2 = 6,598×10^{-5} × 6460,9 = 0,4263. Ambil akar kuadrat: g = sqrt(0,4263) ≈ 0,6529! (Sangat cocok dengan nilai eksperimen g ≈ 0,652!). Latihan: Hitung suku berikutnya orde 1/M^4 dari ekspansi propagator skalar berat untuk peluruhan berenergi E = 10 GeV.</p>

  <h4>Batas Cakupan</h4>
  <p>Dihitung pada level pohon; koreksi pencocokan satu-loop dijelaskan pada Bab 14/B.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung intuisi Wilsonian Bab 9–10 menuju prosedur matching kuantitatif di Bab 14/B. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT (EFT &amp; Integrating Out Heavy Fields).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan ekspansi 1/M^2 pada energi tumbukan E &gt;= M di mana propagator resonansi s-channel justru meledak di p^2 = M^2.</p>

  </details>

  <details>
  <summary><h3>B. Prosedur Matching (Pencocokan) Koefisien Wilson di mu = M</h3></summary>

  <p><strong>Catatan:</strong> Menyamakan amplitudo teori penuh dan EFT pada skala mu = M agar seluruh logaritma besar ln(M/E) terpisah secara bersih.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan pencocokan satu-loop antara teori penuh dan EFT pada mu = M untuk mengekstrak bagian berhingga koefisien Wilson C_i(M) bebas logaritma besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat utama matching: amplitudo fisik teori penuh (UV) harus sama persis dengan amplitudo EFT pada skala rendah E &lt;&lt; M.</li>
    <li>Dekomposisi logaritma: ln(M^2 / E^2) = ln(M^2 / mu^2) + ln(mu^2 / E^2), sehingga suku ln(M^2/mu^2) diserap ke C_i(mu) dan suku ln(mu^2/E^2) dihitung oleh loop EFT.</li>
    <li>Mengapa pemilihan skala matching mu = M menghilangkan seluruh logaritma besar dari C_i(M).</li>
    <li>Aturan pencocokan QCD untuk alpha_s di ambang massa quark berat (mis. n_f = 5 -&gt; n_f = 6 pada mu = m_t).</li>
    <li>Kelebihan satu-loop matching: di orde satu-loop MS-bar, alpha_s^{(n_f-1)}(m_Q) = alpha_s^{(n_f)}(m_Q) (diskontinuitas baru muncul pada dua-loop!).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>alpha_s^{(n_f)}(mu) adalah kopling kuat MS-bar dengan n_f rasa aktif; m_Q adalah massa MS-bar quark berat; c_match adalah konstanta matching berhingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan matching umum satu-loop: C_i(mu) = A_full(mu, M, E) - A_EFT(mu, E). Karena divergensi IR identik di kedua teori, seluruh ketergantungan E dan 1/epsilon_IR saling meniadakan tepat! Untuk alpha_s pada ambang mu = m_Q: alpha_s^{(n_f-1)}(mu) = alpha_s^{(n_f)}(mu) [1 - (1/6 pi) alpha_s ln(mu^2/m_Q^2) + (11/72 pi^2) alpha_s^2 + ...].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Taksir selisih kopling alpha_s^{(5)}(mu) dan alpha_s^{(6)}(mu) di dua pilihan skala matching: (a) tepat di ambang mu = m_t = 162,5 GeV, dan (b) jauh di atas ambang mu = 500 GeV (dengan alpha_s^{(6)} = 0,095). Pada mu = m_t: ln(mu^2/m_t^2) = 0, sehingga selisih orde satu-loop tepat nol dan diskontinuitas dua-loop hanya sebesar (11/72 pi^2)(0,095)^2 = 0,01548 × 0,009025 = 0,00014 (0,014%!). Namun pada mu = 500 GeV: ln(500^2/162,5^2) = 2,248, sehingga koreksi satu-loop menjadi -(1/6 pi)(0,095)(2,248) = -0,0113 (-1,13%!). Ini membuktikan pentingnya melakukan matching tepat di mu = m_Q! Latihan: Hitung pergeseran dua-loop pada ambang mu = m_b = 4,18 GeV dengan alpha_s = 0,22.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas matching satu-loop umum dan aturan ambang QCD hingga dua-loop; pencocokan tiga-loop dan empat-loop berada di luar cakupan bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan integrasi pohon Bab 14/A dan langsung dipakai pada aliran multi-ambang di Bab 14/C. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Threshold Matching).</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan pencocokan teori 5-rasa dan 6-rasa di skala acak jauh dari m_t sehingga memunculkan logaritma besar yang merusak presisi.</p>

  </details>

  <details>
  <summary><h3>C. Aliran Running Antara Dua Ambang M_1 &gt; mu &gt; M_2</h3></summary>

  <p><strong>Catatan:</strong> Merangkai rantai langkah RGE-Match-RGE-Match untuk menghubungkan fisika skala tinggi dengan eksperimen skala rendah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan kopling atau koefisien Wilson melintasi beberapa ambang massa berurutan M_1 &gt; M_2 &gt; M_3 menggunakan perubahan nilai beta_0 per segmen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Algoritma standar multi-skala: (1) Hitung parameter di UV (mu = M_1). (2) Jalankan dengan RGE teori n_1. (3) Match di mu = M_2 ke teori n_2. (4) Jalankan kembali menuju M_3.</li>
    <li>Penerapan langsung pada QCD dari skala top (n_f = 6) -&gt; bottom (n_f = 5) -&gt; charm (n_f = 4) -&gt; hadron (n_f = 3).</li>
    <li>Perubahan kemiringan garis lurus 1/alpha_s terhadap ln(mu) setiap kali melintasi ambang massa quark.</li>
    <li>Mengapa nilai skala invarian Lambda^{(n_f)} berbeda untuk masing-masing rezim (Lambda^{(3)} &gt; Lambda^{(4)} &gt; Lambda^{(5)} &gt; Lambda^{(6)}).</li>
    <li>Menjaga kontinuitas kurva alpha_s(mu) pada orde satu-loop di setiap titik ambang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lambda^{(n_f)} adalah skala QCD efektif untuk n_f rasa quark aktif; beta_0^{(n_f)} = 11 - (2/3) n_f.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan kesinambungan satu-loop di ambang mu = m_Q antara rezim n_f dan n_f - 1: beta_0^{(n_f - 1)} ln(m_Q^2 / [Lambda^{(n_f - 1)}]^2) = beta_0^{(n_f)} ln(m_Q^2 / [Lambda^{(n_f)}]^2). Selesaikan untuk Lambda^{(n_f - 1)}: Lambda^{(n_f - 1)} = Lambda^{(n_f)} (m_Q / Lambda^{(n_f)})^{1 - beta_0^{(n_f)} / beta_0^{(n_f - 1)}}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Diberikan Lambda^{(5)} = 210 MeV pada rezim n_f = 5 (beta_0^{(5)} = 23/3). Hitung nilai Lambda^{(4)} yang konsisten setelah melintasi ambang massa quark bottom m_b = 4,18 GeV (n_f = 4, beta_0^{(4)} = 25/3). Pertama, rasio beta_0: 1 - (23/25) = 2/25 = 0,08. Kedua, rasio massa: m_b / Lambda^{(5)} = 4180 / 210 = 19,905. Pangkatkan: (19,905)^{0,08} = exp(0,08 × 2,991) = exp(0,2393) = 1,2703. Maka Lambda^{(4)} = 210 × 1,2703 ≈ 266,8 MeV (lebih besar dari Lambda^{(5)} sesuai aturan!). Latihan: Lanjutkan perhitungan untuk menemukan Lambda^{(3)} di ambang charm m_c = 1,27 GeV.</p>

  <h4>Batas Cakupan</h4>
  <p>Dihitung dengan syarat kontinuitas satu-loop; efek dua-loop dan tiga-loop menggeser Lambda^{(n_f)} beberapa persen.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan aturan matching Bab 14/B secara berantai dan melengkapi bahasan skema decoupling pada Bab 14/D. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Multi-Threshold Running).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai satu angka tunggal Lambda_QCD = 210 MeV untuk seluruh rentang energi dari 1 GeV hingga 1 TeV tanpa berpindah rezim n_f.</p>

  </details>

  <details>
  <summary><h3>D. Skema Decoupling pada MS-bar (Konvensi Berjenjang)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan alasan mengapa fisikawan menggunakan skema berjenjang (variable flavor number scheme) alih-alih MS-bar murni tanpa decoupling.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kelebihan dan kelemahan skema decoupling berjenjang MS-bar terhadap skema massa penuh MOM (Momentum Subtraction).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelemahan MS-bar murni: seluruh fungsi beta dan gamma independen massa sehingga quark top tetap aktif pada E = 1 GeV.</li>
    <li>Keunggulan skema MOM (on-shell/momentum subtraction): decoupling terjadi otomatis dan mulus tanpa lompatan ambang.</li>
    <li>Harga yang dibayar pada MOM: fungsi beta menjadi sangat rumit (bergantung rasio massa m_i/mu) dan melanggar invariansi gauge di orde tinggi.</li>
    <li>Solusi kompromi baku industri fisika partikel (PDG/LHC): skema decoupling MS-bar berjenjang (CWZ: Collins-Wilczek-Zee).</li>
    <li>Aturan praktis: simpan kesederhanaan fungsi beta MS-bar di dalam setiap segmen, dan lakukan matching manual tepat di ambang mu = m_Q.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CWZ adalah skema decoupling Collins-Wilczek-Zee; VFNS adalah variable flavor number scheme; MOM adalah skema momentum subtraction.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perbandingan perubahan alpha_s pada skala Q: pada skema MS-bar berjenjang, d alpha_s / d(ln Q^2) = -[beta_0^{(n_f)} / (4 pi)] alpha_s^2 dengan lompatan diskrit Delta beta_0 = -2/3 setiap melewati ambang Q = m_Q. Pada skema MOM, Delta beta_0 berubah halus sesuai fungsi ambang f(Q^2 / m_Q^2) in [0, 1].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung perbedaan nilai 1/alpha_s(M_Z) jika seseorang lalai tetap memakai n_f = 6 (beta_0 = 7) sejak m_b = 4,18 GeV hingga m_t = 162,5 GeV (seharusnya n_f = 5, beta_0 = 23/3 = 7,667). Rentang logaritma: ln(m_t^2 / m_b^2) = 2 ln(162,5 / 4,18) = 2 × 3,660 = 7,320. Selisih beta_0: 2/3 = 0,6667. Galat pada 1/alpha_s adalah [0,6667 / (4 pi)] × 7,320 = 0,388. Untuk 1/alpha_s ≈ 8,47 (alpha_s ≈ 0,118), galat relatif pada alpha_s mencapai 0,388 / 8,47 ≈ 4,6% — jauh lebih besar dari ketidakpastian eksperimen modern (&lt; 1%)! Latihan: Hitung selisih serupa bila quark bottom keliru dimasukkan ke rezim antara m_c = 1,27 GeV dan m_b = 4,18 GeV.</p>

  <h4>Batas Cakupan</h4>
  <p>Menyajikan perbandingan metodologis skema CWZ vs MOM; detail fungsi ambang analitik penuh untuk dua-loop MOM berada di luar cakupan bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyimpulkan pilihan skema bagi rantai matching Bab 14/C dan membuka evaluasi akurasi prediksi EFT pada Bab 14/E. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (CWZ Decoupling Scheme).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira tidak ada konsekuensi numerik berarti jika salah memasukkan satu rasa quark di bawah ambangnya pada presisi LHC.</p>

  </details>

  <details>
  <summary><h3>E. Validitas Prediktif EFT dan Taksiran Galat Pemotongan</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana memprediksi ketidakpastian teori secara sistematis dalam EFT dari orde operator dan variasi skala mu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir galat pemotongan daya (E/Lambda)^k dan galat variasi skala mu (mis. mu in [E/2, 2E]) pada prediksi observabel EFT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua sumber utama galat teoretis pada EFT: pemotongan deret operator (E/Lambda)^k dan pemotongan ekspansi loop alpha^n.</li>
    <li>Aturan pencacahan daya (power counting): setiap orde dimensi di atas operator utama tertekan tambahan faktor (E/Lambda) atau (E/Lambda)^2.</li>
    <li>Prosedur baku variasi skala renormalisasi: hitung observabel di mu = E/2, E, dan 2E sebagai ukuran ketidaksensitifan terhadap orde loop yang hilang.</li>
    <li>Pengurangan bertahap ketergantungan skala mu seiring naiknya orde perturbasi (LO -&gt; NLO -&gt; NNLO).</li>
    <li>Tanda kegagalan EFT: saat E mendekati Lambda sehingga rasio suku berikutnya membesar &gt;= 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E adalah energi karakteristik proses; Lambda adalah skala cutoff EFT; Delta_pow adalah galat daya; Delta_mu adalah pita variasi skala renormalisasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Taksiran galat relatif gabungan (dalam kuadratur): delta_tot = sqrt( (c_pow (E/Lambda)^k)^2 + (|O(2E) - O(E/2)| / (2 O(E)))^2 ).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Sebuah prediksi penampang lintang EFT dimensi-6 memiliki cutoff Lambda = 2 TeV dan dievaluasi pada energi proses E = 400 GeV. Misalkan suku berdimensi-6 memberikan koreksi relatif ~ (E/Lambda)^2 = (0,4/2)^2 = 0,04 (4%), dan suku berdimensi-8 belum dihitung. Jika dari variasi skala mu in [200, 800] GeV diperoleh sigma(200) = 10,4 pb, sigma(400) = 10,0 pb, dan sigma(800) = 9,7 pb, hitung galat total relatifnya. Galat pemotongan daya (dimensi-8): (E/Lambda)^4 = (0,2)^4 = 0,0016 (0,16%). Galat variasi skala: |9,7 - 10,4| / (2 × 10,0) = 0,7 / 20 = 0,035 (3,5%). Galat gabungan: sqrt(0,0016^2 + 0,035^2) ≈ 0,0350 (3,5%, didominasi oleh ketidakpastian skala loop!). Latihan: Tentukan energi maksimum E agar galat pemotongan dimensi-8 tetap di bawah 1%.</p>

  <h4>Batas Cakupan</h4>
  <p>Menyajikan metode estimasi galat baku EFT perturbatif; pendekatan statistik Bayesian untuk galat teori tingkat lanjut berada di luar fokus buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan EFT Bab 14 dan membuka horizon fenomena non-perturbatif pada Bab 15/A. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT (EFT Predictive Power &amp; Errors).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan hasil EFT sebagai angka pasti tanpa menyertakan pita variasi skala mu maupun taksiran galat pemotongan daya (E/Lambda)^k.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Renormalisasi Non-Perturbatif: Teorema c, a, dan Keamanan Asimptotik</h2></summary>

<p><strong>Catatan:</strong> Membahas struktur global aliran RG yang berlaku jauh melampaui kopling kecil: monotonisitas aliran di 2D dan 4D, keamanan asimptotik, titik tetap Banks-Zaks, dan ekspansi produk operator (OPE).</p>

  <details>
  <summary><h3>A. Keireversibilitas Aliran RG dan Teorema-c Zamolodchikov (2D)</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan secara eksak bahwa jumlah derajat kebebasan efektif selalu menurun sepanjang aliran RG dari UV ke IR pada 2 dimensi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan pernyataan Teorema-c Zamolodchikov, menafsirkan muatan sentral c sebagai ukuran derajat kebebasan, dan memverifikasi c_UV &gt; c_IR pada model minimal 2D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertanyaan global aliran RG: apakah aliran dapat membentuk siklus batas (limit cycle) atau selalu menuruni suatu fungsi potensial?</li>
    <li>Bukti Zamolodchikov (1986) pada QFT 2D unitari, lokal, dan invarian Poincare: terdapat fungsi C(g) yang monoton turun menuju IR.</li>
    <li>Pada setiap titik tetap CFT 2D, C(g*) tepat sama dengan muatan sentral Virasoro c.</li>
    <li>Persamaan gradien: dC / d(ln mu) = G_{ij}(g) beta^i beta^j &gt;= 0 (dengan metrik Zamolodchikov G_{ij} positif definit).</li>
    <li>Konsekuensi penting: siklus batas dilarang pada QFT 2D unitari; aliran selalu berakhir pada titik tetap IR dengan c_IR &lt; c_UV.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>c adalah muatan sentral Virasoro (c=1 untuk boson bebas, c=1/2 untuk fermion Majorana/model Ising 2D); G_{ij} adalah metrik positif definit di ruang kopling.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ketidaksamaan fundamental Zamolodchikov: c_UV &gt; c_IR untuk setiap aliran non-trivial dari titik tetap UV ke IR. Untuk model minimal unitari M(p+1, p) (p &gt;= 3), muatan sentral diberikan oleh c(p) = 1 - 6 / [p(p+1)].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung nilai muatan sentral c untuk tiga model minimal unitari 2D pertama: M(4,3) (Ising kritis), M(5,4) (Ising trikritis), dan M(6,5) (Potts 3-keadaan), lalu verifikasi arah aliran RG yang diizinkan. Untuk p=3: c = 1 - 6/12 = 1/2 = 0,50. Untuk p=4: c = 1 - 6/20 = 7/10 = 0,70. Untuk p=5: c = 1 - 6/30 = 4/5 = 0,80. Karena Teorema-c mewajibkan c_UV &gt; c_IR, aliran RG hanya dapat turun dari Potts (0,80) -&gt; Ising trikritis (0,70) -&gt; Ising kritis (0,50), dan mustahil mengalir sebaliknya! Latihan: Hitung jumlah penurunan derajat kebebasan Delta c jika teori 1 skalar bebas mengalir ke teori masif kosong (c_IR = 0).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku eksak pada d = 2 untuk teori unitari; versi 4 dimensi dibahas pada Bab 15/B.</p>

  <h4>Keterkaitan</h4>
  <p>Melampaui pendekatan perturbatif Bab 14 dan langsung diperumum ke d = 4 pada Bab 15/B (Teorema-a). Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT (Zamolodchikov c-Theorem).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Teorema-c tetap berlaku untuk teori statistik non-unitari (seperti titik tepi Lee-Yang yang memiliki c = -22/5).</p>

  </details>

  <details>
  <summary><h3>B. Teorema-a Komargodski-Schwimmer (4D)</h3></summary>

  <p><strong>Catatan:</strong> Memperluas keireversibilitas aliran RG ke ruang-waktu fisik 4 dimensi menggunakan koefisien anomali jejak Euler a.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan rumus koefisien anomali a untuk medan bebas 4D dan menguji ketidaksamaan a_UV &gt; a_IR pada aliran RG fisik seperti QCD.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua koefisien anomali jejak tensor energi-momentum pada ruang lengkung 4D: &lt;T^mu_mu&gt; = c W^2 - a E_4.</li>
    <li>Fakta mengejutkan: koefisien c di 4D TIDAK monoton, melainkan koefisien Euler a yang memenuhi a_UV &gt; a_IR.</li>
    <li>Sketsa bukti Komargodski-Schwimmer (2011) memakai argumen hamburan dilaton 2 -&gt; 2 dan teorema optis (unitaritas).</li>
    <li>Rumus eksak a untuk teori bebas 4D: a = (1 / 360) (n_s + 11 n_D + 62 n_v), dengan n_s skalar real, n_D fermion Dirac, dan n_v boson vektor.</li>
    <li>Uji non-perturbatif yang mengagumkan pada QCD: di UV terdapat gluon dan quark bebas, di IR hanya pion tak bermassa.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>a adalah koefisien anomali jejak Euler; E_4 adalah kepadatan Euler Gauss-Bonnet 4D; n_s, n_D, n_v adalah jumlah medan skalar real, fermion Dirac, dan vektor tak bermassa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk teori bebas di UV dan IR: hitung a_UV = (n_s + 11 n_D + 62 n_v) / 360 dan a_IR menggunakan spektrum partikel tak bermassa di masing-masing batas. Syarat konsistensi aliran RG non-perturbatif: Delta a = a_UV - a_IR &gt; 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Verifikasi Teorema-a untuk QCD dengan N_c = 3 warna dan n_f = 2 rasa quark tak bermassa (u, d). Di UV (bebas asimptotik): n_v = N_c^2 - 1 = 8 gluon, n_D = N_c n_f = 6 quark Dirac, n_s = 0. Maka 360 a_UV = 11(6) + 62(8) = 66 + 496 = 562 (a_UV ≈ 1,561). Di IR (pengurungan warna &amp; pemecahan simetri kiral SU(2)_L × SU(2)_R -&gt; SU(2)_V): tersisa n_s = n_f^2 - 1 = 3 boson Goldstone (pion) tak bermassa! Maka 360 a_IR = 3 (a_IR ≈ 0,0083). Jelas a_UV = 1,561 &gt;&gt; a_IR = 0,0083 (Delta a = +1,553 &gt; 0!). Latihan: Cek Teorema-a untuk QCD N_c = 3 dan n_f = 3 (8 meson pseudoskalar tak bermassa di IR).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas hasil utama Teorema-a untuk teori unitari 4D; pembuktian rinci amplitudo dilaton berada di luar fokus buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung langsung Teorema-c 2D Bab 15/A ke ruang-waktu 4D dan mengantar ide titik tetap UV non-trivial pada Bab 15/C. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (RG Irreversibility in 4D).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menguji monotonisitas menggunakan koefisien c di 4D alih-alih koefisien Euler a (terbukti ada contoh aliran 4D di mana c_IR &gt; c_UV).</p>

  </details>

  <details>
  <summary><h3>C. Keamanan Asimptotik (Asymptotic Safety) Weinberg</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan kemungkinan teori menjadi lengkap di UV tanpa perlu kopling menuju nol, cukup berkonvergensi ke titik tetap berhingga g* != 0.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kebebasan asimptotik dari keamanan asimptotik serta menghitung syarat dimensi permukaan kritis UV berhingga agar teori tetap prediktif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan kunci: kebebasan asimptotik menuju g* = 0 (mis. QCD), keamanan asimptotik menuju g* != 0 berhingga di UV.</li>
    <li>Usulan Weinberg (1976): jalan keluar potensial bagi ketidak-renormalisabelan perturbatif gravitasi Einstein.</li>
    <li>Syarat prediktabilitas: jumlah arah relevan UV (dimensi permukaan kritis UV) harus berhingga agar hanya perlu sejumlah hingga pengukuran eksperimen.</li>
    <li>Keberhasilan bukti konkret keamanan asimptotik pada model gauge-Yukawa 4D (Litim-Sannino, 2014).</li>
    <li>Contoh klasik mainan: model skalar phi^4 dalam d = 4 - epsilon memiliki titik tetap UV trivial? Bandingkan dengan gravitasi di d = 2 + epsilon.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>g* != 0 adalah titik tetap UV non-Gaussian; N_UV adalah jumlah arah aliran yang tertarik ke g* saat energi mu -&gt; tak hingga (dimensi permukaan kritis UV).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk kopling Newton tak-berdimensi g = G_N mu^{d - 2} di d = 2 + epsilon dimensi, fungsi beta satu-loop gravitasi memiliki bentuk beta(g) = epsilon g - b g^2 (b &gt; 0). Titik tetap non-Gaussian berada di g* = epsilon / b &gt; 0 dengan beta'(g*) = -epsilon &lt; 0 (UV-stabil!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Cari titik tetap UV dan kestabilan linier model toy gravitasi d = 2 + epsilon dengan beta(g) = epsilon g - b g^2, ambil b = 2/3 dan epsilon = 0,2. Dari g(0,2 - (2/3)g) = 0 diperoleh g_1* = 0 (Gaussian) dan g_2* = 0,2 × (3/2) = 0,30 (non-Gaussian). Hitung turunan beta'(g) = 0,2 - (4/3)g. Di g_1* = 0: beta'(0) = +0,2 &gt; 0 (tidak stabil di UV). Di g_2* = 0,30: beta'(0,30) = 0,2 - 0,4 = -0,2 &lt; 0 -&gt; stabil di UV (asymptotically safe)! Latihan: Jelaskan mengapa pada d = 4 kita tidak bisa mengandalkan epsilon = 2 kecil untuk membuktikan keamanan asimptotik gravitasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas prinsip keamanan asimptotik secara konseptual dan model toy 2+epsilon; pembuktian penuh pada gravitasi kuantum 4D masih merupakan riset aktif.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas klasifikasi titik tetap Bab 11 dan 15/A–15/B menuju contoh eksak titik tetap interaktif IR di Bab 15/D. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT (Asymptotic Safety).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap teori non-renormalisabel secara perturbatif mustahil terdefinisi secara fundamental di UV, padahal keberadaan titik tetap UV non-Gaussian tetap memungkinkan.</p>

  </details>

  <details>
  <summary><h3>D. Titik Tetap Banks-Zaks pada Teori Gauge dengan Banyak Fermion</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan secara perturbatif keberadaan titik tetap interaktif IR pada teori Yang-Mills saat beta_0 positif kecil dan beta_1 negatif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung posisi titik tetap Banks-Zaks alpha_s* dari dua-loop fungsi beta SU(N_c) dan memeriksa syarat keabsahan ekspansi perturbatif alpha_s* &lt;&lt; 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ide cerdas Banks-Zaks (1982): pilih jumlah rasa quark n_f tepat di bawah batas atas (11/2) N_c sehingga beta_0 &gt; 0 sangat kecil.</li>
    <li>Konvensi konsisten dengan Bab 8/A dan 8/E: beta(alpha_s) = -(beta_0/(2 pi)) alpha_s^2 - (beta_1/(8 pi^2)) alpha_s^3.</li>
    <li>Pada n_f mendekati (11/2) N_c, beta_1 bernilai negatif sehingga terjadi pembatalan antara suku satu-loop dan dua-loop.</li>
    <li>Rumus posisi titik tetap: alpha_s* / (4 pi) = -beta_0 / beta_1 &gt; 0.</li>
    <li>Syarat perturbasi terpercaya: nilai alpha_s* kecil (tercapai untuk N_c besar atau n_f = 16 pada SU(3)).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>alpha_s* adalah kopling titik tetap IR Banks-Zaks; beta_0 = 11 - (2/3) n_f &gt; 0; beta_1 = 102 - (38/3) n_f &lt; 0 untuk SU(3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setel beta(alpha_s*) = 0 pada mu^2 d alpha_s / d mu^2 = -[beta_0 / (4 pi)] alpha_s^2 - [beta_1 / (4 pi)^2] alpha_s^3 = 0. Solusi non-trivialnya adalah alpha_s* = -4 pi beta_0 / beta_1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung posisi titik tetap Banks-Zaks alpha_s* untuk QCD SU(3) pada n_f = 16 dan n_f = 15. (a) n_f = 16: beta_0 = 11 - 32/3 = +1/3 ≈ +0,3333; beta_1 = 102 - 608/3 = -302/3 ≈ -100,67. Maka alpha_s* = -4 pi (1/3) / (-302/3) = 4 pi / 302 ≈ 0,0416! (Sangat kecil sehingga ekspansi dua-loop sangat akurat!). (b) n_f = 15: beta_0 = 11 - 10 = +1; beta_1 = 102 - 190 = -88. Maka alpha_s* = 4 pi / 88 ≈ 0,1428 (masih cukup kecil!). (c) Cek n_f = 12: beta_0 = 3, beta_1 = -50 -&gt; alpha_s* = 12 pi / 50 ≈ 0,754 (sudah memasuki wilayah non-perturbatif!). Latihan: Tentukan nilai n_f agar alpha_s* &lt; 0,1 pada SU(5).</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan ekspansi dua-loop perturbatif; batas bawah jendela konformal (ketika pemecahan simetri kiral mulai terjadi) tidak dapat ditentukan dua-loop semata.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung langsung batas n_f Bab 8/B dan rumus beta_1 Bab 8/E dengan konsep titik tetap Bab 11; dilanjutkan pengantar OPE pada Bab 15/E. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Banks-Zaks Fixed Point).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menukar tanda beta_0 dan beta_1 sehingga memperoleh alpha_s* negatif yang tidak fisik.</p>

  </details>

  <details>
  <summary><h3>E. Metode Operator Product Expansion (OPE) dan Kaitan Non-Perturbatif</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan perkalian dua operator pada jarak sangat dekat menjadi deret operator lokal dengan koefisien Wilson yang berevolusi lewat RG.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan bentuk dasar Operator Product Expansion (OPE), menentukan penskalaan logaritmik koefisien Wilson C_n(x), dan menjelaskan aplikasinya pada DIS dan aturan jumlah QCD.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ide Wilson (1969): ketika jarak x -&gt; 0, produk dua operator lokal A(x) B(0) dapat diganti deret tak hingga operator lokal sum_n C_n(x) O_n(0).</li>
    <li>Pemisahan bersih jarak pendek (koefisien Wilson C_n(x), dihitung secara perturbatif di QCD) dari jarak panjang (elemen matriks &lt;O_n&gt;, non-perturbatif).</li>
    <li>Persamaan Callan-Symanzik langsung bagi koefisien Wilson: [mu partial/partial mu + beta partial/partial g + gamma_A + gamma_B - gamma_n] C_n(x) = 0.</li>
    <li>Perilaku jarak pendek di sekitar titik tetap: C_n(x) ~ |x|^{Delta_n - Delta_A - Delta_B}.</li>
    <li>Aplikasi besar: hamburan inelastis dalam (deep inelastic scattering/DIS) proton dan QCD sum rules Shifman-Vainshtein-Zakharov (SVZ).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>A(x), B(0) adalah operator lokal; O_n(0) adalah basis operator lokal; C_n(x) adalah koefisien Wilson singular; Delta_n adalah dimensi skala total operator O_n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis A(x) B(0) = sum_n C_n(x; g, mu) O_n(0; mu). Di ruang momentum pada transfer Q besar, C_n(Q) ~ Q^{Delta_A + Delta_B - Delta_n - d} [alpha_s(Q) / alpha_s(mu)]^{gamma_n^{(0)} / (2 beta_0)}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau OPE untuk korelasi dua arus elektromagnetik T{J_mu(x) J_nu(0)} pada teori bebas d = 4 (Delta_J = 3) dan hitung pangkat singularitas koefisien Wilson untuk operator identitas O_0 = 1 (Delta_0 = 0), operator massa O_m = m psi_bar psi (Delta_m = 4), dan kondensat gluon O_G = G_{mu nu}^a G^{a,mu nu} (Delta_G = 4). Dari C_n(x) ~ |x|^{Delta_n - 6}: (a) identitas: C_0(x) ~ |x|^{-6} (suku perturbatif paling dominan); (b) operator massa dan kondensat gluon: C_m, C_G ~ |x|^{4 - 6} = |x|^{-2} (ditekan relatif oleh (x Lambda_QCD)^4, yaitu ~ Lambda_QCD^4 / Q^4 di ruang momentum!). Pada Q = 2 GeV dan Lambda_QCD = 0,2 GeV, rasio suku kondensat terhadap perturbatif adalah (0,2/2)^4 = 10^{-4}! Latihan: Hitung eksponen |x| untuk koefisien operator dimensi-6 pada OPE dua arus.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas konsep dan penskalaan dasar OPE di ruang kontinu; perhitungan lengkap momen fungsi struktur DIS berada di luar fokus buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan operator komposit Bab 12 dan EFT Bab 14 dengan fenomena non-perturbatif Bab 15, sekaligus mengantar daftar jebakan teknis pada Bab 16/A. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Operator Product Expansion).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap koefisien Wilson C_n(x) memuat informasi non-perturbatif konfinement; seluruh efek jarak panjang justru dipisahkan ke dalam elemen matriks &lt;O_n&gt;.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Jebakan Teknis dan Kesalahan Umum dalam Perhitungan RG</h2></summary>

<p><strong>Catatan:</strong> Mengaudit lima sumber kesalahan paling sering terjadi dalam literatur dan pengerjaan soal renormalisasi beserta teknik verifikasi cepatnya.</p>

  <details>
  <summary><h3>A. Salah Tanda pada Fungsi Beta: d-4 vs 4-d di Regularisasi Dimensi</h3></summary>

  <p><strong>Catatan:</strong> Mendeteksi dan memperbaiki salah tanda akibat tertukarnya konvensi d = 4 - 2 epsilon dengan d = 4 - epsilon.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi tanda dan faktor 2 pada fungsi beta di kedua konvensi dimensi dengan uji cepat pada QED dan phi^4.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua konvensi hidup berdampingan di buku teks: d = 4 - 2 epsilon (Peskin-Schroeder/PDG/buku ini) vs d = 4 - epsilon (Wilson-Fisher/Srednicki).</li>
    <li>Perbedaan koefisien kutub: pole 1/(d-4) = -1/(2 epsilon) pada konvensi pertama, tetapi -1/epsilon pada konvensi kedua.</li>
    <li>Hubungan kopling telanjang: e_0 = mu^epsilon e (d=4-2 eps) vs e_0 = mu^{epsilon/2} e (d=4-eps).</li>
    <li>Uji silang cepat: pada d = 4 fisik, hasil akhir beta(e) = +e^3/(12 pi^2) dan beta(lambda) = +3 lambda^2/(16 pi^2) HARUS identik di semua konvensi!</li>
    <li>Daftar cek tanda untuk teori bebas asimptotik: beta_0 &gt; 0 dengan tanda minus di depan (-beta_0 g^3 / (16 pi^2)).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>eps_1 = (4 - d)/2 (konvensi d = 4 - 2 eps_1); eps_2 = 4 - d = 2 eps_1 (konvensi d = 4 - eps_2); a adalah eksponen mu dalam g_0 = mu^{a eps} Z_g g.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan konversi cepat: substitusikan eps_1 = eps_2 / 2 ke dalam pole z_1 / eps_1 = (2 z_1) / eps_2. Rumus beta(g) = a g^2 d z_1 / dg tetap invarian karena a pada eps_2 tepat setengah dari a pada eps_1: (a/2) g^2 d(2 z_1)/dg = a g^2 d z_1 / dg.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Seorang mahasiswa menghitung phi^4 menggunakan d = 4 - 2 eps_1 dan mendapat Z_lambda = 1 + 3 lambda / (32 pi^2 eps_1). Jika rekannya menggunakan d = 4 - eps_2, berapa seharusnya Z_lambda dan beta(lambda)? Karena eps_1 = eps_2 / 2, pole rekan menjadi Z_lambda = 1 + 3 lambda / (16 pi^2 eps_2) (z_1 naik dua kali lipat). Namun di d = 4 - eps_2, dimensi [lambda_0] = eps_2 sehingga a_2 = 1 (turun setengah!). Hitung beta(lambda) = 1 × lambda^2 × [3 / (16 pi^2)] = 3 lambda^2 / (16 pi^2) — identik dengan hasil mahasiswa pertama 2 × lambda^2 × [3 / (32 pi^2)]! Latihan: Cek kesamaan beta(e) QED antara kedua konvensi tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Dikhususkan untuk audit konvensi dimensi regularisasi; perbedaan skema pengurangan dibahas di Bab 16/B.</p>

  <h4>Keterkaitan</h4>
  <p>Menyintesis jebakan konvensi dari Bab 3, Bab 6/C, Bab 7/E, dan Bab 11/C, dilanjutkan audit makna fisis MS-bar di Bab 16/B. Sumber: https://users.jyu.fi/~kainulai/Sites/QFT-2_2024/harj/QFT-2_2024_5.pdf | Jyvaskyla QFT-2 (Dim Reg Conventions).</p>

  <h4>Kesalahan umum</h4>
  <p>Meminjam Z_lambda dari satu buku teks (d = 4 - eps) lalu memasukkannya ke rumus beta dari buku teks lain (d = 4 - 2 eps) sehingga meleset faktor 2.</p>

  </details>

  <details>
  <summary><h3>B. Menganggap Parameter MS-bar Sebagai Besaran Teramati Langsung</h3></summary>

  <p><strong>Catatan:</strong> Meluruskan kesalahpahaman bahwa massa atau kopling MS-bar dapat dibaca langsung di detektor tanpa konversi ke observabel fisik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan parameter bergantung-skema (m_MSbar, alpha_MSbar) dari observabel fisik (massa kutub, lebar peluruhan, penampang lintang) dan memverifikasi pembatalan ketergantungan skema.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter renormalisasi MS-bar bersifat fungsional konvensi: nilainya berubah saat skema atau skala mu diubah.</li>
    <li>Besaran fisik sejati (seperti rasio R = sigma(e+e- -&gt; hadron)/sigma(e+e- -&gt; mu+mu-), massa hadron, M_Z) harus bebas dari pilihan skema.</li>
    <li>Pembuktian pembatalan antara kopling MS-bar dan konstanta berhingga c_1 pada deret observabel R = 1 + alpha_s/pi + c_1 (alpha_s/pi)^2.</li>
    <li>Bahaya membandingkan angka m_t MS-bar (162,5 GeV) langsung dengan massa rekonstruksi kinematik detektor (~172,7 GeV).</li>
    <li>Langkah baku: laporkan selalu nama skema dan skala referensi mu bersamaan dengan nilai parameter (mis. m_b(m_b) = 4,18 GeV dalam MS-bar).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>O_phys adalah observabel fisis bebas-skema; c_1 adalah koefisien NLO dalam skema 1; r_1 adalah konstanta konversi kopling alpha' = alpha (1 + r_1 alpha/pi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk observabel R = 1 + alpha/pi + c_1 (alpha/pi)^2 + O(alpha^3), substitusikan alpha = alpha' (1 - r_1 alpha'/pi) untuk memperoleh R = 1 + alpha'/pi + (c_1 - r_1)(alpha'/pi)^2 + O(alpha'^3). Jadi koefisien baru c_1' = c_1 - r_1 tepat mengompensasi perubahan definisi kopling!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau rasio R(e+e- -&gt; hadron) untuk n_f = 5 di Q = M_Z: dalam MS-bar, R = 3 sum Q_q^2 [1 + alpha_s/pi + 1,409 (alpha_s/pi)^2]. Misalkan suatu skema alternatif MOM mendefinisikan alpha_MOM = alpha_MSbar [1 + 2,5 (alpha_MSbar / pi)]. Untuk alpha_MSbar = 0,1180, hitung alpha_MOM dan buktikan nilai koreksi QCD (R - R_0)/R_0 identik hingga orde O(alpha^2). Pertama: alpha_MOM = 0,1180 × [1 + 2,5(0,03756)] = 0,1291. Koefisien baru: c_1' = 1,409 - 2,5 = -1,091. Evaluasi koreksi di MS-bar: 0,03756 + 1,409(0,03756)^2 = 0,03756 + 0,00199 = 0,03955. Di MOM (dengan alpha_MOM/pi = 0,04109): 0,04109 - 1,091(0,04109)^2 = 0,04109 - 0,00184 = 0,03925 (selisih hanya 0,0003 berasal dari suku O(alpha^3) yang belum dihitung!). Latihan: Jelaskan mengapa penulisan 'alpha_s = 0,118' tanpa menyebut mu = M_Z dan skema MS-bar tidak lengkap.</p>

  <h4>Batas Cakupan</h4>
  <p>Dikhususkan untuk audit skema pada observabel perturbatif; perbedaan skema untuk massa quark dijelaskan di Bab 12/C.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 4/E dan Bab 12/C serta dilanjutkan oleh audit ketergantungan logaritma mu pada Bab 16/C. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Scheme Dependence of Parameters).</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan kopling alpha_s hasil skema MS-bar langsung dengan hasil skema MOM atau skema kisi tanpa konversi analitik satu-loop.</p>

  </details>

  <details>
  <summary><h3>C. Melupakan Ketergantungan Logaritmik mu di dalam Integral Feynman</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa kesalahan klasik ketika mu hilang dari bagian berhingga amplitudo sehingga gagal memverifikasi persamaan Callan-Symanzik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melacak kemunculan mu^{2 epsilon} pada ekspansi loop hingga orde O(epsilon^0) dan membuktikan pembatalan ln(mu) pada penampang lintang terpotong.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber satu-satunya ln(mu) di amplitudo berhingga: perkalian silang antara faktor (mu^2 / Delta)^epsilon dan kutub 1/epsilon.</li>
    <li>Ekspansi lengkap yang wajib dijaga: (1/epsilon) [1 + epsilon ln(mu^2/Delta)] = 1/epsilon + ln(mu^2/Delta).</li>
    <li>Uji konsistensi mutlak: terapkan mu d/dmu pada hasil akhir amplitudo NLO — seluruh suku ln(mu) orde g^3 wajib batal tepat dengan beta(g)!</li>
    <li>Pada observabel fisik terpotong orde alpha_s^N, sisa ketergantungan mu harus tertekan hingga orde O(alpha_s^{N+1}).</li>
    <li>Trik pemeriksaan cepat: gunakan ln(mu^2/Q^2) untuk menebak koefisien beta_0 tanpa menghitung ulang diagram!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>A_NLO(Q, mu) adalah amplitudo hingga orde satu-loop; Delta adalah skala momentum/massa di dalam integral Feynman.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk kopling berlari satu-loop alpha_s(mu) dengan mu d alpha_s / d mu = -[beta_0 / (2 pi)] alpha_s^2, ekspansi observabel NLO wajib memiliki bentuk O = alpha_s(mu) [1 + (alpha_s(mu) / (2 pi)) (beta_0 ln(mu / Q) + c_fin)]. Diferensiasi terhadap ln mu: mu dO / d mu = [-(beta_0/(2 pi)) alpha_s^2] + [(beta_0/(2 pi)) alpha_s^2] + O(alpha_s^3) = 0 + O(alpha_s^3)!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Cek apakah formula R = alpha_s(mu) [1 + (alpha_s(mu)/(2 pi)) (23/3 ln(mu/Q) + 1,5)] invarian terhadap skala mu hingga orde O(alpha_s^2) untuk QCD n_f = 5 (beta_0 = 23/3 ≈ 7,667). Ambil Q = 100 GeV dan alpha_s(100) = 0,1180. Di mu = 100 GeV: R(100) = 0,1180 [1 + (0,1180/6,2832)(0 + 1,5)] = 0,1180 × 1,02817 = 0,12132. Di mu = 200 GeV (ln 2 = 0,6931): alpha_s(200) ≈ 0,1180 / [1 + (7,667×0,1180/6,2832)(0,6931)] = 0,1180 / 1,0998 = 0,10729. Hitung R(200) = 0,10729 [1 + (0,10729/6,2832)(7,667×0,6931 + 1,5)] = 0,10729 × [1 + 0,017076 × 6,814] = 0,10729 × 1,11636 = 0,11977 (selisih hanya 1,3%, dibanding perubahan alpha_s sebesar 9,1%!). Latihan: Ulangi pengecekan dengan tanda minus di depan ln(mu/Q) untuk melihat bagaimana variasi skala malah membesar tajam.</p>

  <h4>Batas Cakupan</h4>
  <p>Dikhususkan bagi audit invariansi skala mu pada deret perturbatif; pemrosesan galat penuh dibahas di Bab 17/E.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi audit skema Bab 16/B dan langsung meluruskan mitos filosofis renormalisasi pada Bab 16/D. Sumber: https://users.jyu.fi/~kainulai/Sites/QFT-2_2024/harj/QFT-2_2024_5.pdf | Jyvaskyla QFT-2 (Scale Cancellation Check).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang faktor mu^{2 epsilon} sebelum melakukan ekspansi Laurent 1/epsilon sehingga kehilangan seluruh suku ln(mu^2/Q^2) dan gagal memverifikasi RGE.</p>

  </details>

  <details>
  <summary><h3>D. Menganggap Renormalisasi Sebagai 'Menyapu Ketakhinggaan ke Bawah Karpet'</h3></summary>

  <p><strong>Catatan:</strong> Membongkar kesalahpahaman klasik yang melihat renormalisasi sebagai trik aljabar semata, bukan konsekuensi pemisahan skala fisik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua bukti fisis nyata bahwa renormalisasi memiliki isi prediktif sejati (efek Uehling/Lamb shift dan lari alpha_s di LEP).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal mula kritik historis Dirac dan Feynman sebelum lahirnya paradigma Wilsonian (1971).</li>
    <li>Mengapa renormalisasi TIDAK melenyapkan logaritma fisis: rasio observabel pada dua skala berbeda E_1 dan E_2 menghasilkan ln(E_2/E_1) yang bebas dari cutoff Lambda!</li>
    <li>Bukti kuantitatif 1: pergeseran Lamb -27 MHz dari polarisasi vakum QED (Bab 5/E) dan anomali magnetik g-2 Schwinger.</li>
    <li>Bukti kuantitatif 2: penurunan terukur alpha_s(Q) dari ~0,35 di massa tau (1,78 GeV) menjadi ~0,118 di M_Z (91,2 GeV) sesuai kurva beta_0!</li>
    <li>Cara pandang modern: teori medan kuantum selalu terdefinisi sebagai teori efektif hingga skala Lambda fisik; ketakhinggaan muncul hanya jika kita memaksa ekstrapolasi ke jarak nol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lambda adalah cutoff fisik UV; E_1, E_2 adalah dua skala pengukuran eksperimen; Delta_obs = O(E_2) - O(E_1) adalah prediksi bebas-cutoff.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan pembatalan cutoff eksplisit pada beda muatan terukur: 1/alpha(E_2) = 1/alpha_0 - [2/(3 pi)] ln(Lambda/E_2) dan 1/alpha(E_1) = 1/alpha_0 - [2/(3 pi)] ln(Lambda/E_1). Kurangkan kedua persamaan: 1/alpha(E_2) - 1/alpha(E_1) = -[2/(3 pi)] ln(E_2/E_1) — seluruh Lambda dan alpha_0 hilang sempurna!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tunjukkan bahwa prediksi perbedaan 1/alpha_s antara skala Q_1 = 34 GeV (PETRA) dan Q_2 = 91,2 GeV (LEP) pada QCD n_f = 5 (beta_0 = 23/3) sama sekali tidak bergantung pada Lambda_QCD maupun cutoff UV! Rumus selisih: 1/alpha_s(Q_2) - 1/alpha_s(Q_1) = [beta_0 / (2 pi)] ln(Q_2 / Q_1) = [7,667 / 6,2832] × ln(91,2 / 34) = 1,2202 × 0,9867 = +1,204. Jika diukur alpha_s(34 GeV) = 0,138 (1/alpha_s = 7,246), maka teori meramalkan 1/alpha_s(91,2 GeV) = 7,246 + 1,204 = 8,450 =&gt; alpha_s(91,2 GeV) = 0,1183 (sesuai sempurna dengan data eksperimen LEP 0,118!). Latihan: Lakukan uji serupa untuk beda 1/alpha_QED antara Q_1 = 10 GeV dan Q_2 = 91,2 GeV.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan bersifat konseptual dan verifikasi berbasis dua pengukuran eksperimental baku.</p>

  <h4>Keterkaitan</h4>
  <p>Menjernihkan makna fisik renormalisasi dari Bab 16/C dan ditutup dengan pencegahan kekeliruan titik tetap vs minimum potensial pada Bab 16/E. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT (Physical Meaning of Renormalization).</p>

  <h4>Kesalahan umum</h4>
  <p>Berpikir renormalisasi berarti meniadakan seluruh koreksi kuantum, padahal hanya bagian sensitif-UV lokal yang diserap ke parameter awal.</p>

  </details>

  <details>
  <summary><h3>E. Mencampuradukkan Titik Tetap UV dengan Minimum Potensial Klasik</h3></summary>

  <p><strong>Catatan:</strong> Membedakan dua jenis titik kritis yang berada di ruang matematis yang sepenuhnya berbeda: ruang kopling vs ruang medan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan syarat titik tetap RG (beta(g*) = 0 di ruang kopling) dari syarat minimum potensial (V'(v) = 0 di ruang medan) serta menganalisis kedua hal secara terpisah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ruang kerja berbeda: V'(v) = 0 berada di ruang medan phi; beta(g*) = 0 berada di ruang parameter kopling (m^2, lambda, g).</li>
    <li>Minimum potensial V'(v) = 0 menentukan nilai harap vakum v dan pemecahan simetri spontan pada skala tetap.</li>
    <li>Titik tetap RG beta(g*) = 0 menentukan perilaku invariansi skala teori saat energi E -&gt; tak hingga (UV) atau E -&gt; 0 (IR).</li>
    <li>Contoh pembeda tajam: QCD memiliki titik tetap UV di g* = 0, tetapi tidak memiliki potensial skalar klasik yang harus diminimalkan.</li>
    <li>Contoh gabungan: pada mekanisme Coleman-Weinberg (Bab 13/B), nilai v ditentukan oleh V_eff'(v) = 0 sementara kestabilan skala tinggi diatur oleh beta(lambda_H).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>v adalah nilai harap vakum di ruang medan (&lt;phi&gt; = v); g* adalah titik tetap di ruang kopling (beta(g*) = 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dua uji terpisah yang tak boleh ditukar: (1) Uji vakum stabil: partial V_eff / partial phi = 0 dan partial^2 V_eff / partial phi^2 &gt; 0 (pada lambda(v) &gt; 0). (2) Uji titik tetap UV: beta(g*) = 0 dan beta'(g*) &lt; 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau potensial Higgs V_eff(phi) ≈ (lambda(phi)/4) phi^4 dengan fungsi beta skalar murni beta(lambda) = +3 lambda^2/(16 pi^2) dan kondisi awal lambda(v) = 0,13. Periksa (a) apakah lambda* = 0,13 adalah titik tetap? Tidak, karena beta(0,13) = +3(0,0169)/157,91 = +3,21 × 10^{-4} != 0. (b) Apakah di titik lambda = 0 potensial masih memiliki minimum stabil di phi = 0? Di phi besar, kestabilan potensial hanya menuntut lambda(phi) &gt; 0 (bukan beta(lambda) = 0!). Ketika lambda(phi) turun menembus nol di Model Standar (Bab 13/D), vakum elektrolemah menjadi metastabil meskipun beta(lambda_H) != 0! Latihan: Tuliskan analogi mekanika klasik untuk membedakan titik setimbang bola di lembah vs titik tetap peta iterasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Menyajikan klarifikasi konseptual penutup bagi jebakan teknis Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan menyiapkan pembaca mengerjakan lima latihan perhitungan penuh terpadu pada Bab 17/A. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT (Fixed Points vs Potential Minima).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari nilai v = &lt;phi&gt; dengan menyelesaikan beta(lambda) = 0 atau menyimpulkan teori tidak stabil hanya karena beta(lambda) &lt; 0.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Latihan Perhitungan Lengkap Renormalisasi dan RG</h2></summary>

<p><strong>Catatan:</strong> Kumpulan lima studi kasus komputasi terintegrasi dari hulu ke hilir untuk memantapkan penguasaan rumus, tanda, faktor 16 pi^2, dan verifikasi numerik.</p>

  <details>
  <summary><h3>A. Hitung Fungsi Beta Yukawa dan Aliran Gabungan (g, lambda)</h3></summary>

  <p><strong>Catatan:</strong> Mengerjakan sistem ODE aliran kopling terkopel antara interaksi Yukawa y psi_bar psi phi dan kuartik skalar lambda phi^4.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan sistem beta satu-loop model Yukawa-skalar, mencari titik nol aliran lambda akibat loop fermion negatif, dan mengintegrasikan langkah Euler numerik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lagrangian model Yukawa-skalar: L = (1/2)(partial phi)^2 + i psi_bar partial_slash psi - y phi psi_bar psi - (lambda/4!) phi^4.</li>
    <li>Fungsi beta satu-loop Yukawa (N_c = 1 fermion Dirac): 16 pi^2 beta(y) = (5/2) y^3.</li>
    <li>Fungsi beta satu-loop kuartik skalar terkopel: 16 pi^2 beta(lambda) = 3 lambda^2 + 4 lambda y^2 - 24 y^4.</li>
    <li>Kontribusi negatif -24 y^4 dari diagram kotak fermion tertutup (tanda minus statistik Fermi-Dirac!).</li>
    <li>Evolusi numerik bersama (y(t), lambda(t)) yang menunjukkan penurunan cepat lambda menuju nol bila y awal cukup besar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>y adalah kopling Yukawa; lambda adalah kopling kuartik phi^4; t = ln(mu/mu_0) adalah parameter waktu aliran RG.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sistem ODE terkopel (16 pi^2 = 157,914): dy/dt = (5/2) y^3 / (16 pi^2) dan d lambda/dt = (3 lambda^2 + 4 lambda y^2 - 24 y^4) / (16 pi^2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Gunakan kondisi awal y(0) = 1,0 dan lambda(0) = 1,0 di mu_0 = 100 GeV, lalu hitung (y, lambda) setelah satu langkah Euler Delta t = 1 (yaitu mu = 271,8 GeV). Pertama, hitung laju awal: dy/dt = (2,5 × 1,0) / 157,914 = +0,01583. d lambda/dt = (3(1) + 4(1)(1) - 24(1)) / 157,914 = -17 / 157,914 = -0,10765. Setelah Delta t = 1: y(1) ≈ 1,0 + 0,01583 = 1,0158 dan lambda(1) ≈ 1,0 - 0,10765 = 0,8923! Terlihat jelas bagaimana loop kotak fermion -24 y^4 menarik lambda turun tajam. Latihan: Tentukan nilai rasio lambda/y^2 sehingga beta(lambda) = 0 tepat di titik awal (solusi kuadratik 3 r^2 + 4 r - 24 = 0).</p>

  <h4>Batas Cakupan</h4>
  <p>Dihitung pada model mainan satu fermion Dirac tanpa warna (N_c=1) dan satu skalar real pada orde satu-loop.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan teknik Bab 6 dan Bab 13/D ke dalam latihan ODE terkopel; dilanjutkan verifikasi pole QED pada Bab 17/B. Sumber: https://users.jyu.fi/~kainulai/Sites/QFT-2_2024/harj/QFT-2_2024_5.pdf | Jyvaskyla QFT-2 (Coupled Yukawa RGE).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda pada diagram kotak fermion (memakai +24 y^4 alih-alih -24 y^4) sehingga gagal memunculkan fenomena ketidakstabilan vakum.</p>

  </details>

  <details>
  <summary><h3>B. Verifikasi Pole 1/epsilon dan Dimensi Anomali QED</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa kembali secara menyeluruh konsistensi Z_1, Z_2, Z_3, Z_m, beta(e), dan gamma_m QED di gauge R_xi umum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi ketidaktergantungan parameter gauge xi pada beta(e) dan gamma_m(e) sambil melacak ketergantungan xi pada Z_1 dan Z_2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Propagator foton gauge R_xi umum: -i [g_{mu nu} - (1 - xi) k_mu k_nu / k^2] / k^2.</li>
    <li>Hasil pole satu-loop MS: Z_2 = Z_1 = 1 - xi e^2 / (16 pi^2 epsilon) (bergantung xi!).</li>
    <li>Hasil pole satu-loop MS bebas gauge: Z_3 = 1 - e^2 / (12 pi^2 epsilon) dan Z_m = 1 - 3 e^2 / (16 pi^2 epsilon).</li>
    <li>Konfirmasi bahwa gamma_2 = xi e^2 / (8 pi^2) bergantung gauge, sedangkan beta(e) dan gamma_m bebas gauge.</li>
    <li>Uji khusus di gauge Landau (xi = 0): Z_2 = Z_1 = 1 pada orde satu-loop QED!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>xi adalah parameter gauge (xi=1 Feynman, xi=0 Landau); alpha = e^2/(4 pi); Z_1, Z_2, Z_3, Z_m adalah keempat faktor renormalisasi QED.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek dengan rumus ekstraksi Bab 6/C (a = 1): beta(e) = e^2 d z_{e,1} / de dengan z_{e,1} = +e^2/(24 pi^2) =&gt; beta(e) = +e^3/(12 pi^2). gamma_m = -e d z_{m,1} / de dengan z_{m,1} = -3 e^2/(16 pi^2) =&gt; gamma_m = +6 e^2 / (16 pi^2) = 3 alpha / (2 pi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung nilai numerik keempat koefisien pole Z_1, Z_2, Z_3, dan Z_m pada alpha = 1/137,036 di gauge Feynman (xi=1) dan gauge Landau (xi=0). Karena alpha/(4 pi) = 5,807 × 10^{-4}: (a) Di gauge Feynman (xi=1): z_{1,1} = z_{2,1} = -5,807 × 10^{-4}. (b) Di gauge Landau (xi=0): z_{1,1} = z_{2,1} = 0! (c) Bebas gauge di keduanya: z_{3,1} = -(4/3)(5,807 × 10^{-4}) = -7,743 × 10^{-4} dan z_{m,1} = -3(5,807 × 10^{-4}) = -1,742 × 10^{-3}. Maka gamma_m = 6(5,807 × 10^{-4}) = +3,484 × 10^{-3} di kedua gauge! Latihan: Tunjukkan bahwa rasio gamma_m(QED) terhadap gamma_m(QCD) tepat sama dengan 1/C_F = 3/4 bila mengganti alpha -&gt; alpha_s.</p>

  <h4>Batas Cakupan</h4>
  <p>Dihitung pada orde satu-loop QED murni; bukti gauge independence umum menggunakan identitas Nielsen.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan kembali Bab 5 dan Bab 6/C untuk audit silang mandiri; dilanjutkan latihan eksponen kritis O(N) pada Bab 17/C. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (QED Gauge Parameter Check).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Z_2 harus bebas dari parameter gauge xi, padahal hanya Z_3, Z_m, dan observabel fisik yang wajib bebas dari xi.</p>

  </details>

  <details>
  <summary><h3>C. Hitung Nilai Eksponen Kritis Wilson-Fisher untuk Model O(N)</h3></summary>

  <p><strong>Catatan:</strong> Membuat tabel kerja lengkap seluruh enam eksponen kritis (alpha, beta, gamma, delta, nu, eta) untuk N = 0, 1, 2, 3 hingga orde O(epsilon).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung secara berurutan keenam eksponen kritis model O(N) pada d = 3 (epsilon = 1) dari ekspansi epsilon dan membandingkannya dengan teori medan rata-rata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar model fisik: N = 0 (polimer acak / self-avoiding walk), N = 1 (Ising / cair-gas), N = 2 (superfluida He-4), N = 3 (feromagnet Heisenberg).</li>
    <li>Rumus orde O(epsilon): nu = 1/2 + [(N+2)/(4(N+8))] eps; gamma = 1 + [(N+2)/(2(N+8))] eps; alpha = [(4-N)/(2(N+8))] eps.</li>
    <li>Rumus lanjutan orde O(epsilon): beta = 1/2 - [3/(2(N+8))] eps; delta = 3 + eps; eta = [(N+2)/(2(N+8)^2)] eps^2.</li>
    <li>Konfirmasi bahwa nilai N = 4 tepat membuat alpha = 0 di orde pertama O(epsilon).</li>
    <li>Uji silang kedua identitas penskalaan Rushbrooke (alpha + 2 beta + gamma = 2) dan Widom pada setiap baris N.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>N adalah jumlah komponen medan vektor; epsilon = 4 - d (ambil epsilon = 1 untuk d = 3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan N ke dalam ketiga rumus utama pada epsilon = 1: nu = 1/2 + (N+2)/[4(N+8)]; gamma = 1 + (N+2)/[2(N+8)]; alpha = (4-N)/[2(N+8)]; beta = 1/2 - 3/[2(N+8)].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung lengkap keenam eksponen kritis untuk model superfluida He-4 (O(2), N = 2) pada epsilon = 1, lalu uji identitas Rushbrooke! Dengan N + 8 = 10 dan N + 2 = 4: nu = 0,5 + 4/40 = 0,600; gamma = 1 + 4/20 = 1,200; alpha = (4-2)/20 = +0,100; beta = 0,5 - 3/20 = 0,350; delta = 3 + 1 = 4,000; eta = 4/(2×100) = 0,020. Uji Rushbrooke: alpha + 2 beta + gamma = 0,100 + 2(0,350) + 1,200 = 2,000 eksak! Uji Josephson d nu = 2 - alpha di orde O(eps): (4 - eps)(1/2 + eps/10) = 2 - 0,1 eps = 2 - alpha! Latihan: Lakukan perhitungan identik untuk model polimer N = 0 (epsilon = 1) dan verifikasi nu = 0,5625.</p>

  <h4>Batas Cakupan</h4>
  <p>Dihitung hingga orde O(epsilon) (dan O(epsilon^2) untuk eta); nilai eksperimen 3D memerlukan penjumlahan ulang deret hingga orde O(epsilon^5).</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan latihan teori Bab 11/C–11/E dan dilanjutkan perhitungan numerik skala Lambda_QCD pada Bab 17/D. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT (O(N) Critical Exponents).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan N = 1 ke dalam rumus gamma atau nu yang salah menyalin faktor (N+2)/(N+8), padahal jumlahnya harus memenuhi Rushbrooke alpha + 2 beta + gamma = 2.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung Skala Lambda_QCD dari Pengukuran alpha_s(M_Z) = 0,118</h3></summary>

  <p><strong>Catatan:</strong> Membalik rumus lari kopling QCD satu-loop dan dua-loop dari data eksperimen PDG untuk mengekstrak skala fundamental Lambda^(5).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membalik persamaan lari kopling satu-loop dan dua-loop QCD menggunakan konvensi beta_0 = 11 - (2/3) n_f &gt; 0 untuk menghitung Lambda_QCD^(5) secara numerik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Data masukan baku PDG: M_Z = 91,1876 GeV, alpha_s(M_Z) = 0,1180, dan rezim aktif n_f = 5.</li>
    <li>Konstanta grup QCD konsisten dengan Bab 8/A dan 8/E: beta_0 = 23/3 ≈ 7,667 dan beta_1 = 102 - 190/3 = 116/3 ≈ 38,667.</li>
    <li>Pembalikan eksak satu-loop: Lambda^(5)_{1-loop} = M_Z exp[-2 pi / (beta_0 alpha_s(M_Z))].</li>
    <li>Pembalikan dua-loop iteratif: Lambda^(5)_{2-loop} = Lambda^(5)_{1-loop} × [beta_0 alpha_s(M_Z)/(4 pi)]^{-beta_1 / (2 beta_0^2)} (menggunakan bentuk eksak integral dua-loop).</li>
    <li>Sensitivitas eksponensial Lambda_QCD terhadap perubahan kecil alpha_s(M_Z) sebesar +/- 0,001.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M_Z = 91,19 GeV; alpha_s(M_Z) = 0,118; Lambda^(5) adalah skala QCD 5-rasa (MS-bar); beta_0 = 23/3; beta_1 = 116/3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Satu-loop: Lambda_{1L} = M_Z exp[-2 pi / (beta_0 alpha_s)]. Dua-loop eksak (dari integral d alpha_s / (beta_0 alpha_s^2 + (beta_1/(4 pi)) alpha_s^3)): ln(M_Z / Lambda_{2L}) = 2 pi / (beta_0 alpha_s) + [beta_1 / (2 beta_0^2)] ln[beta_0 alpha_s / (4 pi + (beta_1 / beta_0) alpha_s)].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung Lambda^(5)_{1-loop} dan Lambda^(5)_{2-loop} dari alpha_s(M_Z) = 0,1180 dan M_Z = 91,19 GeV (n_f = 5, beta_0 = 7,667, beta_1 = 38,667). (a) Satu-loop: 2 pi / (7,667 × 0,1180) = 6,2832 / 0,9047 = 6,945 -&gt; Lambda_{1L} = 91,19 × exp(-6,945) = 91,19 × 9,634×10^{-4} = 0,0879 GeV ≈ 87,9 MeV! (b) Koreksi dua-loop: beta_1/(2 beta_0^2) = 38,667 / (2 × 58,78) = 0,3289. Argumen logaritma: (7,667 × 0,1180) / [12,566 + (38,667/7,667)(0,1180)] = 0,9047 / (12,566 + 0,595) = 0,06874 -&gt; ln(0,06874) = -2,677. Jadi ln(M_Z / Lambda_{2L}) = 6,945 + 0,3289(-2,677) = 6,945 - 0,881 = 6,064 -&gt; Lambda_{2L} = 91,19 × exp(-6,064) = 91,19 × 2,325×10^{-3} ≈ 0,212 GeV = 212 MeV! (Cocok luar biasa dengan nilai baku PDG Lambda^(5)_MSbar ≈ 210 MeV!). Latihan: Hitung pergeseran Lambda_{1L} jika alpha_s(M_Z) berubah dari 0,118 ke 0,119.</p>

  <h4>Batas Cakupan</h4>
  <p>Dihitung hingga orde dua-loop MS-bar; nilai presisi PDG juga memperhitungkan orde tiga- dan empat-loop.</p>

  <h4>Keterkaitan</h4>
  <p>Membalik secara langsung rumus Bab 8/C dan Bab 8/E serta menyiapkan latihan audit sisa skala mu pada Bab 17/E. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Extracting Lambda_QCD).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menuliskan eksponen satu-loop sebagai -4 pi / (beta_0 alpha_s) (lupa faktor 2 karena perbandingan M_Z vs M_Z^2) sehingga mendapat nilai Lambda ratusan kali terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>E. Audit Sisa Skala mu pada Penampang Lintang Terpotong</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan secara numerik bagaimana pita variasi skala mu menyempit drastis saat kita naik dari LO ke NLO.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan audit variasi skala mu in [Q/2, 2Q] pada penampang lintang Drell-Yan/hadronik di LO dan NLO serta menghitung persentase reduksi ketidakpastian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi variasi skala baku: hitung besaran di mu = Q/2, Q, dan 2Q (variasi faktor 2 naik-turun).</li>
    <li>Pada LO (leading order), ketergantungan skala berasal penuh dari alpha_s(mu) tanpa ada logaritma kompensasi.</li>
    <li>Pada NLO (next-to-leading order), suku beta_0 alpha_s^2 ln(mu/Q) membatalkan variasi LO sehingga pita kurva menjadi jauh lebih datar.</li>
    <li>Definisi ketidakpastian skala relatif simetris: Delta = [sigma_max - sigma_min] / [2 sigma(Q)].</li>
    <li>Mengapa jika variasi NLO justru lebih besar dari LO, hal itu pertanda logaritma kinematik lain perlu diresum.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>sigma_LO(mu) dan sigma_NLO(mu) adalah prediksi penampang lintang orde pertama dan kedua; Delta_mu adalah lebar pita variasi skala relatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk proses berawal pada O(alpha_s^2) (mis. produksi dijet atau gg -&gt; H): sigma_LO(mu) = c_0 [alpha_s(mu)]^2 dan sigma_NLO(mu) = c_0 [alpha_s(mu)]^2 [1 + (alpha_s(mu) / pi) (beta_0 ln(mu / Q) + K)].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Bandingkan variasi skala mu in [Q/2, 2Q] pada Q = M_Z (n_f = 5, beta_0 = 23/3 ≈ 7,667) untuk sigma_LO = [alpha_s(mu)]^2 dan sigma_NLO = [alpha_s(mu)]^2 [1 + (alpha_s(mu)/pi)(7,667 ln(mu/Q) + 1,0)]. Gunakan nilai alpha_s(Q/2) ≈ 0,1300, alpha_s(Q) = 0,1180, dan alpha_s(2Q) ≈ 0,1080 (dengan ln 2 = 0,6931). (a) LO: sigma_LO(Q/2) = 0,01690; sigma_LO(Q) = 0,01392; sigma_LO(2Q) = 0,01166 -&gt; variasi Delta_LO = (0,01690 - 0,01166)/(2 × 0,01392) = 18,8%! (b) NLO: di Q/2: 0,01690 × [1 + 0,04138(-5,314 + 1,0)] = 0,01690 × 0,8215 = 0,01388. Di Q: 0,01392 × [1 + 0,03756(1,0)] = 0,01445. Di 2Q: 0,01166 × [1 + 0,03438(5,314 + 1,0)] = 0,01166 × 1,2171 = 0,01419. Variasi NLO: Delta_NLO = (0,01445 - 0,01388)/(2 × 0,01445) = 2,0%! Ketidakpastian skala anjlok dari 18,8% menjadi hanya 2,0%! Latihan: Ulangi audit ini dengan memilih variasi faktor 4 (mu in [Q/4, 4Q]).</p>

  <h4>Batas Cakupan</h4>
  <p>Menyajikan contoh satu skala Q; proses dengan dua skala terpisah (seperti p_T &lt;&lt; m_H) memerlukan resummation Sudakov.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kumpulan latihan Bab 17 dan membawa teknik aliran RGE terpadu ke studi kasus unifikasi Model Standar pada Bab 18/A. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Scale Uncertainty Audit).</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan ketidakpastian teori hanya dengan menguji variasi skala di LO, padahal LO tidak memiliki kompensasi logaritma sama sekali.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Studi Kasus Integrasi: Unifikasi Kopling Gauge Model Standar</h2></summary>

<p><strong>Catatan:</strong> Menggabungkan seluruh pengetahuan RGE satu-loop menjadi studi kasus klasik fisika energi tinggi: menguji apakah ketiga gaya fundamental (kuat, lemah, elektromagnetik) bertemu di satu titik pada skala GUT.</p>

  <details>
  <summary><h3>A. Normalisasi SU(5) untuk Kopling Hipermuatan alpha_1 = (5/3) alpha_Y</h3></summary>

  <p><strong>Catatan:</strong> Menentukan faktor normalisasi grup GUT agar ketiga generator U(1)_Y, SU(2)_L, dan SU(3)_C memiliki jejak yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara eksplisit faktor 5/3 pada alpha_1 = (5/3) alpha_Y dari syarat normalisasi Tr(T_a^2) = 1/2 di dalam multiplet 5-bar SU(5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Generator Model Standar memiliki normalisasi bawaan: Tr(T_3^2) = 1/2 untuk SU(2)_L dan Tr(T_8^2) = 1/2 untuk SU(3)_C.</li>
    <li>Kebutuhan menanamkan generator hipermuatan Y ke dalam matriks 5×5 tak-berjejak SU(5): Y = diag(-1/3, -1/3, -1/3, +1/2, +1/2).</li>
    <li>Perhitungan jejak hipermuatan pada multiplet 5-bar: Tr(Y^2) = 3(1/9) + 2(1/4) = 1/3 + 1/2 = 5/6.</li>
    <li>Faktor normalisasi agar Tr(T_1^2) = 1/2: T_1 = sqrt(3/5) Y sehingga g_1 = sqrt(5/3) g_Y dan alpha_1 = (5/3) alpha_Y.</li>
    <li>Prediksi klasik sudut Weinberg pada skala unifikasi: sin^2 theta_W = g_Y^2 / (g_Y^2 + g_2^2) = (3/5) / (3/5 + 1) = 3/8 = 0,375.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>g_Y adalah kopling hipermuatan U(1)_Y (Q = T_3 + Y); g_1 = sqrt(5/3) g_Y adalah kopling ternormalisasi SU(5); theta_W adalah sudut pencampuran lemah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis hubungan g_1 T_1 = g_Y Y dengan syarat Tr(T_1^2) = Tr(T_3^2) = 1/2. Dari Tr(Y^2) = 5/6, peroleh T_1 = sqrt(1/2 / (5/6)) Y = sqrt(3/5) Y, sehingga g_1 = sqrt(5/3) g_Y dan alpha_1 = (5/3) alpha_Y. Nilai awal di M_Z dihitung dari alpha_em^{-1}(M_Z) = 127,95 dan sin^2 theta_W(M_Z) = 0,2312: alpha_2^{-1} = alpha_em^{-1} sin^2 theta_W dan alpha_1^{-1} = (3/5) alpha_em^{-1} cos^2 theta_W.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung ketiga nilai awal 1/alpha_1(M_Z), 1/alpha_2(M_Z), dan 1/alpha_3(M_Z) dari data PDG: alpha_em^{-1}(M_Z) = 127,95, sin^2 theta_W(M_Z) = 0,2312, dan alpha_s(M_Z) = 0,1180. (a) 1/alpha_2(M_Z) = 127,95 × 0,2312 = 29,58. (b) cos^2 theta_W = 1 - 0,2312 = 0,7688 -&gt; 1/alpha_Y(M_Z) = 127,95 × 0,7688 = 98,37 -&gt; 1/alpha_1(M_Z) = (3/5) × 98,37 = 59,02. (c) 1/alpha_3(M_Z) = 1 / 0,1180 = 8,47. Jadi di skala M_Z kita mulai dari titik (59,02 ; 29,58 ; 8,47)! Latihan: Cek ulang apakah 1/alpha_em = (5/3)/alpha_1 + 1/alpha_2 menghasilkan tepat 127,95.</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan penyematan SU(5) standar; alternatif penyematan terbalik (flipped SU(5)) memiliki faktor normalisasi berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan data eksperimen M_Z ke dalam koordinat GUT dan langsung menghitung koefisien beta_0 ketiga gaya pada Bab 18/B. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (SU(5) Normalization).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan alpha_Y tanpa faktor 5/3 sehingga mengklaim ketiga kopling Model Standar meleset terlalu jauh atau terbalik.</p>

  </details>

  <details>
  <summary><h3>B. Koefisien beta_0 Satu-Loop untuk (U(1)_Y, SU(2)_L, SU(3)_C)</h3></summary>

  <p><strong>Catatan:</strong> Menghitung eksak ketiga koefisien kemiringan RGE Model Standar dengan tetap mengunci konvensi beta_0 dari Bab 8/A.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ketiga koefisien b_i = (b_1, b_2, b_3) satu-loop untuk Model Standar dengan n_g = 3 generasi fermion dan n_H = 1 doublet Higgs.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi tanda baku sama persis dengan Bab 8/A: mu d g_i / d mu = -b_i g_i^3 / (16 pi^2), sehingga d(1/alpha_i) / d(ln mu) = +b_i / (2 pi).</li>
    <li>Rumus umum dengan skalar kompleks: b_i = (11/3) C_A - (4/3) T_F n_f - (1/3) T_S n_s (di mana 1 generasi fermion kiral = 2 fermion Dirac? Cek: 1 generasi = 2 doublet Weyl SU(2) = 2 rasa Dirac SU(3)).</li>
    <li>Perhitungan eksplisit SU(3)_C (C_A=3, 6 rasa Dirac quark, 0 skalar berwarna): b_3 = 11 - (2/3)(6) = +7.</li>
    <li>Perhitungan eksplisit SU(2)_L (C_A=2, 4 doublet Weyl per generasi × 3 = 6 doublet Dirac, 1 doublet skalar Higgs): b_2 = 22/3 - (4/3)(3) - (1/3)(1/2) = 22/3 - 4 - 1/6 = +19/6.</li>
    <li>Perhitungan eksplisit U(1)_Y ternormalisasi (C_A=0, n_g=3 generasi, 1 doublet Higgs): b_1 = -(4/3)(3) - (1/10)(1) = -41/10.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>b_i adalah koefisien beta satu-loop (dalam konvensi d(1/alpha_i)/d(ln mu) = +b_i/(2 pi) sehingga b_i &gt; 0 berarti bebas asimptotik dan garis miring naik!); n_g = 3 generasi; n_H = 1 doublet Higgs.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus lengkap Model Standar: b_1 = -(4/3) n_g - (1/10) n_H; b_2 = 22/3 - (4/3) n_g - (1/6) n_H; b_3 = 11 - (4/3) n_g. (Perhatikan tanda b_i konsisten dengan Bab 8/A di mana beta_0 = +7 untuk n_f = 2 n_g = 6!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Substitusikan n_g = 3 dan n_H = 1 untuk memverifikasi vektor (b_1, b_2, b_3) Model Standar! (a) b_1 = -4 - 0,1 = -4,10 = -41/10 (U(1)_Y tidak bebas asimptotik -&gt; garis 1/alpha_1 miring turun saat mu naik!). (b) b_2 = 7,333 - 4,000 - 0,167 = +3,167 = +19/6 (bebas asimptotik -&gt; garis 1/alpha_2 miring naik!). (c) b_3 = 11 - 4 = +7,000 (sangat bebas asimptotik -&gt; garis 1/alpha_3 miring naik tajam!). Uji menarik: di MSSM (menambah superpartner), nilainya berubah menjadi b_i^MSSM = (-33/5, -1, +3) = (-6,6 ; -1,0 ; +3,0). Latihan: Verifikasi kontribusi 1 generasi fermion ke b_1 adalah -(3/5)[(1/3)^2×6 + (2/3)^2×3 + (1/6)^2×6 + (1/2)^2×2 + 1^2×1] × (2/3) = -4/3.</p>

  <h4>Batas Cakupan</h4>
  <p>Dihitung pada orde satu-loop dengan spektrum Model Standar minimal (n_g=3, n_H=1); efek ambang massa top dan Higgs diabaikan pada skala logaritmik besar.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung normalisasi Bab 18/A serta konvensi Bab 8/A dan langsung dipakai untuk menghitung titik potong ketiga garis di Bab 18/C. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (SM Gauge Beta Coefficients).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menyalin tanda b_i karena tertukar konvensi d(1/alpha_i)/d(ln mu) = +b_i/(2 pi) dengan -b_i/(2 pi).</p>

  </details>

  <details>
  <summary><h3>C. Plot Konvergensi Garis Lurus 1/alpha_i terhadap ln(mu)</h3></summary>

  <p><strong>Catatan:</strong> Menghitung secara analitik titik potong berpasangan dari ketiga garis lurus Model Standar untuk menguji hipotesis unifikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan skala energi pertemuan t_ij = ln(mu_ij / M_Z) antara pasangan (alpha_1, alpha_2), (alpha_2, alpha_3), dan (alpha_1, alpha_3) secara eksak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan garis lurus satu-loop terhadap t = ln(mu / M_Z): 1/alpha_i(t) = 1/alpha_i(0) + [b_i / (2 pi)] t.</li>
    <li>Kondisi pertemuan pasangan garis i dan j: t_ij = 2 pi [alpha_i^{-1}(0) - alpha_j^{-1}(0)] / (b_j - b_i).</li>
    <li>Uji konsistensi tiga garis: ketiga pasangan harus menghasilkan satu nilai t_GUT yang sama (segitiga titik potong harus mengecil menjadi satu titik).</li>
    <li>Hasil terkenal Model Standar minimal: ketiga garis HAMPIR bertemu, tetapi membentuk segitiga besar di rentang 10^{13} - 10^{17} GeV!</li>
    <li>Pengamatan bahwa celah ini sangat kecil dibanding 14 orde besar logaritma energi, mengisyaratkan adanya fisika baru antara M_Z dan M_GUT.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t = ln(mu / M_Z); t_ij adalah titik potong logaritmik antara gaya i dan j; mu_ij = M_Z exp(t_ij) dalam GeV.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setel alpha_i^{-1}(0) + [b_i / (2 pi)] t_ij = alpha_j^{-1}(0) + [b_j / (2 pi)] t_ij =&gt; t_ij = 2 pi [alpha_i^{-1}(0) - alpha_j^{-1}(0)] / (b_j - b_i).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Gunakan titik awal M_Z dari Bab 18/A (59,02 ; 29,58 ; 8,47) dan kemiringan Bab 18/B (b_1 = -4,10 ; b_2 = +3,167 ; b_3 = +7,00) untuk menghitung ketiga titik potong SM! (a) Pasangan (1, 2): t_12 = 2 pi (59,02 - 29,58) / (3,167 - (-4,10)) = 6,2832 × 29,44 / 7,267 = 25,46 -&gt; mu_12 = 91,2 × exp(25,46) ≈ 1,0 × 10^{13} GeV! (b) Pasangan (2, 3): t_23 = 2 pi (29,58 - 8,47) / (7,00 - 3,167) = 6,2832 × 21,11 / 3,833 = 34,60 -&gt; mu_23 = 91,2 × exp(34,60) ≈ 9,6 × 10^{16} GeV! (c) Pasangan (1, 3): t_13 = 2 pi (59,02 - 8,47) / (7,00 - (-4,10)) = 6,2832 × 50,55 / 11,10 = 28,61 -&gt; mu_13 ≈ 2,4 × 10^{14} GeV! Karena mu_12 != mu_23 (terpisah hampir 4 orde besar!), Model Standar minimal gagal menyatu secara eksak! Latihan: Hitung nilai 1/alpha_1, 1/alpha_2, dan 1/alpha_3 masing-masing pada mu = 10^{15} GeV.</p>

  <h4>Batas Cakupan</h4>
  <p>Dihitung pada orde satu-loop; efek dua-loop sedikit menggeser titik potong namun tidak menutup segitiga kegagalan unifikasi SM.</p>

  <h4>Keterkaitan</h4>
  <p>Menyajikan hasil numerik langsung dari Bab 18/A–18/B dan segera dibandingkan dengan solusi supersimetri MSSM di Bab 18/D. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (SM Coupling Unification).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah membagi penyebut (b_i - b_j alih-alih b_j - b_i) sehingga mendapat nilai t_ij negatif.</p>

  </details>

  <details>
  <summary><h3>D. Sensitivitas Titik Potong terhadap Konten Partikel Baru (MSSM)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana penambahan superpartner pada skala TeV mengubah kemiringan RGE dan menyatukan ketiga garis tepat di ~2 × 10^{16} GeV.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi parameter unifikasi MSSM menggunakan rasio B = (b_2 - b_3) / (b_1 - b_2) dan membandingkannya langsung dengan rasio eksperimental di M_Z.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria unifikasi elegan tanpa perlu menghitung mu_GUT terlebih dahulu: B_theory = (b_2 - b_3)/(b_1 - b_2) harus sama dengan B_exp = (alpha_2^{-1} - alpha_3^{-1})/(alpha_1^{-1} - alpha_2^{-1}).</li>
    <li>Nilai rasio eksperimen di M_Z: B_exp = (29,58 - 8,47) / (59,02 - 29,58) = 21,11 / 29,44 = 0,717.</li>
    <li>Nilai rasio Model Standar: B_SM = (19/6 - 7) / (-41/10 - 19/6) = (-23/6) / (-218/30) = 115 / 218 ≈ 0,528 (meleset jauh dari 0,717!).</li>
    <li>Koefisien MSSM satu-loop (skala SUSY ~1 TeV): b_1^MSSM = -33/5 = -6,6; b_2^MSSM = -1,0; b_3^MSSM = +3,0.</li>
    <li>Hasil menakjubkan MSSM: B_MSSM = (-1 - 3) / (-6,6 - (-1)) = -4 / -5,6 = 5/7 ≈ 0,714 — cocok hampir sempurna dengan 0,717!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>B = (b_2 - b_3) / (b_1 - b_2) adalah rasio diagnostik unifikasi; MSSM adalah Minimal Supersymmetric Standard Model.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk unifikasi sejati di satu titik t_GUT, haruslah t_12 = t_23 =&gt; (alpha_1^{-1} - alpha_2^{-1}) / (b_2 - b_1) = (alpha_2^{-1} - alpha_3^{-1}) / (b_3 - b_2) =&gt; (b_2 - b_3)/(b_1 - b_2) = (alpha_2^{-1} - alpha_3^{-1})/(alpha_1^{-1} - alpha_2^{-1}).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung skala unifikasi mu_GUT dan nilai kopling terunifikasi alpha_GUT pada MSSM menggunakan titik awal M_Z (59,02 ; 29,58 ; 8,47) dan koefisien MSSM (-6,6 ; -1,0 ; +3,0) dari M_Z (aproksimasi skala SUSY dekat M_Z). (a) t_12 = 2 pi (59,02 - 29,58) / (-1,0 - (-6,6)) = 6,2832 × 29,44 / 5,6 = 33,03 -&gt; mu_GUT = 91,2 × exp(33,03) ≈ 2,0 × 10^{16} GeV! (b) Cek t_23 = 2 pi (29,58 - 8,47) / (3,0 - (-1,0)) = 6,2832 × 21,11 / 4,0 = 33,16 -&gt; mu_23 ≈ 2,3 × 10^{16} GeV (hampir tepat sama!). (c) Nilai kopling terunifikasi: 1/alpha_GUT ≈ 29,58 + (-1,0/6,2832)(33,03) = 29,58 - 5,26 = 24,32 =&gt; alpha_GUT ≈ 1/24,3 ≈ 0,041! Latihan: Hitung prediksi sin^2 theta_W(M_Z) dari MSSM bila kita membalik input alpha_s(M_Z) = 0,118 dan alpha_em^{-1}(M_Z) = 127,95.</p>

  <h4>Batas Cakupan</h4>
  <p>Dihitung pada satu-loop dengan pendekatan skala superpartner M_SUSY ~ M_Z; pencarian langsung superpartner di LHC menggeser ambang SUSY ke atas ~1–2 TeV.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan kegagalan pertemuan garis Bab 18/C dan dievaluasi batas validitas fisiknya pada Bab 18/E. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (MSSM Unification).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan unifikasi MSSM membuktikan supersimetri sudah pasti ada tanpa memperhitungkan kemungkinan efek ambang GUT atau model ekstensi non-SUSY.</p>

  </details>

  <details>
  <summary><h3>E. Makna Fisik Skala GUT dan Batas Validitas Ekstrapolasi RGE</h3></summary>

  <p><strong>Catatan:</strong> Menilai secara kritis asumsi 'gurun energi' (desert hypothesis) antara skala TeV dan 10^{16} GeV beserta batas gravitasionalnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji batas eksperimen peluruhan proton terhadap prediksi skala M_GUT dan mengevaluasi validitas ekstrapolasi RGE mendekati skala Planck.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hipotesis gurun (desert hypothesis): ekstrapolasi 14 orde besar mengandaikan tidak ada partikel bermuatan baru di antara M_Z dan M_GUT.</li>
    <li>Keamanan terhadap gravitasi: mu_GUT ≈ 2 × 10^{16} GeV masih sekitar 600 kali lebih rendah daripada massa Planck M_Pl ≈ 1,22 × 10^{19} GeV.</li>
    <li>Taksiran waktu hidup proton oleh boson X, Y bermassa M_GUT: tau_p ~ M_GUT^4 / (alpha_GUT^2 m_p^5).</li>
    <li>Hasil uji Super-Kamiokande: tau_p(p -&gt; e+ pi^0) &gt; 2,4 × 10^{34} tahun secara ketat menyingkirkan SU(5) minimal non-SUSY (prediksi ~10^{30} tahun).</li>
    <li>Efek ambang GUT (threshold corrections) dan operator Planck berdimensi tinggi yang dapat menggeser M_GUT sebesar satu orde besar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M_GUT adalah massa boson gauge pemersatu X, Y; m_p = 0,938 GeV adalah massa proton; tau_p adalah waktu hidup parsial proton.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Taksiran dimensional waktu hidup proton: tau_p ~ [1 / alpha_GUT^2] [M_GUT^4 / m_p^5] dalam satuan natural (konversi: 1 GeV^{-1} = 6,582 × 10^{-25} s; 1 tahun = 3,156 × 10^7 s).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Bandingkan prediksi kasar waktu hidup proton pada dua nilai M_GUT berbeda (dengan alpha_GUT = 1/24 = 0,0417 dan m_p = 0,938 GeV): (a) M_GUT = 10^{15} GeV dan (b) M_GUT = 2 × 10^{16} GeV. Untuk (a): M_GUT^4 / (alpha_GUT^2 m_p^5) = 10^{60} / (0,00174 × 0,726) ≈ 7,9 × 10^{62} GeV^{-1}. Dikonversi ke tahun: 7,9×10^{62} × (6,582×10^{-25} / 3,156×10^7) ≈ 1,65 × 10^{31} tahun (tertolak mutlak oleh Super-Kamiokande!). Untuk (b): karena sebanding M_GUT^4, naik faktor 20 melipatgandakan tau_p sebesar 20^4 = 160.000 kali =&gt; tau_p ≈ 2,6 × 10^{36} tahun (aman melampaui batas eksperimen saat ini!). Latihan: Hitung massa minimum M_GUT agar tau_p &gt; 2,4 × 10^{34} tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Taksiran dimensional orde besar untuk mekanisme dimensi-6; peluruhan proton saluran K+ nu_bar di MSSM berjalan lewat operator dimensi-5.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup studi kasus unifikasi Bab 18 dan mengantar sintesis menyeluruh seluruh Buku 40 pada Bab 19/A. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (GUT Scale &amp; Proton Decay).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan pangkat empat M_GUT^4 sehingga meremehkan betapa sensitifnya waktu hidup proton terhadap pergeseran kecil skala unifikasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Sintesis Akhir dan Transisi Menuju Buku 41</h2></summary>

<p><strong>Catatan:</strong> Merangkum seluruh alur kerja renormalisasi dan RG dalam satu peta operasional, membandingkan kedua paradigma utama, menyajikan daftar pustaka primer terverifikasi, dan membuka jalan menuju topik lanjutan.</p>

  <details>
  <summary><h3>A. Peta Alur Kerja Lengkap: Regularisasi -&gt; Renormalisasi -&gt; RGE</h3></summary>

  <p><strong>Catatan:</strong> Menyusun daftar periksa operasional 6 langkah dari penulisan Lagrangian hingga prediksi fisika bebas skala.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan alur kerja standar enam langkah untuk merenormalisasi teori medan kuantum baru dan mengekstrak observabel yang stabil terhadap skala.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1 (Power Counting): hitung dimensi medan, dimensi kopling [g], dan identifikasi diagram primitif divergen.</li>
    <li>Langkah 2 (Regularisasi): pilih regulator penjaga simetri (regularisasi dimensi d = 4 - 2 epsilon untuk teori gauge kontinu).</li>
    <li>Langkah 3 (Evaluasi Loop): gunakan parameterisasi Feynman, aljabar Dirac d-dimensi, dan rumus master Euler untuk mengekstrak kutub 1/epsilon dan suku ln(mu^2/Delta).</li>
    <li>Langkah 4 (Counterterm &amp; Skema): terapkan skema MS-bar atau On-Shell untuk menyerap divergensi UV ke dalam delta_Z, delta_m, delta_g.</li>
    <li>Langkah 5 &amp; 6 (RGE &amp; Validasi): ekstrak beta(g) dan gamma(g), resum logaritma besar via mu = Q, lakukan matching ambang jika multi-skala, lalu audit variasi mu in [Q/2, 2Q].</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>NLO adalah orde koreksi satu-loop; RGE adalah persamaan grup renormalisasi; mu adalah skala renormalisasi adaptif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan verifikasi keputusan (pseudokode analitik): [D &gt;= 0?] -&gt; [Pilih d = 4 - 2 eps] -&gt; [Hitung kutub z_1/eps] -&gt; [Hitung beta(g) = a g^2 dz_1/dg] -&gt; [Selesaikan dg/d(ln mu) = beta(g)] -&gt; [Uji mu dO_NLO/dmu = O(g^{N+2})].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Terapkan keenam langkah secara ringkas untuk memeriksa konsistensi teori skalar murni g phi^3 di d = 6 dimensi (teori bebas asimptotik!). (1) Power counting: [phi] = (6-2)/2 = 2, [phi^3] = 6 =&gt; [g] = 0 (marjinal!). (2) Regularisasi: d = 6 - 2 eps dengan g_0 = mu^eps Z_g g (a = 1). (3) Pole satu-loop diketahui: Z_phi = 1 - g^2/(6(4 pi)^3 eps) dan Z_g = 1 - 3 g^2/(4(4 pi)^3 eps). (4) Counterterm MS-bar menyerap kedua kutub. (5) Ekstraksi beta(g) = a g^2 d z_1/dg = g^2 [-6 g / (4(4 pi)^3)] = -3 g^3 / [2 (4 pi)^3] &lt; 0 (bebas asimptotik!). (6) Untuk g = 1, laju awal beta(1) = -1,5 / 1984,4 ≈ -7,56 × 10^{-4}. Latihan: Gunakan peta 6 langkah yang sama untuk merancang audit teori QED skalar.</p>

  <h4>Batas Cakupan</h4>
  <p>Merangkum alur kerja perturbatif satu- dan dua-loop; persoalan non-perturbatif di luar kopling kecil dirujuk ke metode ERGE atau kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyintesis Bab 1–18 menjadi satu prosedur kerja terpadu dan dilanjutkan perbandingan konseptual pada Bab 19/B. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Complete Renormalization Workflow).</p>

  <h4>Kesalahan umum</h4>
  <p>Melompati Langkah 1 (power counting) atau Langkah 6 (audit variasi skala mu) sehingga baru menyadari kesalahan tanda pada tahap akhir.</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan Dua Perspektif: Dyson-BPHZ vs Wilson-EFT</h3></summary>

  <p><strong>Catatan:</strong> Memetakan perbedaan tujuan, bahasa matematis, dan wilayah kekuatan terbaik dari kedua mazhab besar renormalisasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih paradigma yang tepat (Dyson-BPHZ/MS-bar atau Wilsonian-EFT) sesuai masalah fisika yang sedang dihadapi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mazhab Dyson-BPHZ (1949–1969): berfokus pada pembuktian keterhinggaan semua-orde deret perturbasi dalam limit Lambda -&gt; tak hingga.</li>
    <li>Mazhab Wilsonian-EFT (1971–kini): berfokus pada bagaimana fisika efektif energi rendah muncul dari integrasi keluar mode tinggi pada cutoff Lambda fisik.</li>
    <li>Perbedaan status operator dimensi &gt;= 5: dianggap 'terlarang' di Dyson-BPHZ, dianggap 'alamiah namun tertekan' di Wilson-EFT.</li>
    <li>Perbedaan peran regulator: MS-bar memakai lanjutan analitik abstrak (ideal untuk QCD presisi tinggi LHC); Wilsonian memakai pemisahan cangkang momentum (ideal untuk transisi fase dan fenomena kritis).</li>
    <li>Kesatuan mendalam: kedua mazhab melahirkan hasil prediksi fisis identik untuk observabel energi rendah dan koefisien universal beta_0, beta_1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>BPHZ adalah metode Bogoliubov-Parasiuk-Hepp-Zimmermann; EFT adalah teori medan efektif (Effective Field Theory).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Matriks kriteria pemilihan metode: jika tujuan = perhitungan presisi tinggi teori gauge di akselerator -&gt; pilih MS-bar/Callan-Symanzik; jika tujuan = memahami sistem banyak skala, gravitasi efektif, atau titik kritis termodinamika -&gt; pilih Wilsonian-EFT.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau satu soal yang sama: menghitung rasio koreksi pada massa fermion dan kopling 4-titik phi^4 antara energi E_1 = 100 GeV dan E_2 = 10 GeV dengan lambda(100) = 0,4. Di perspektif Dyson-BPHZ (MS-bar), kita pakai beta(lambda) = +3 lambda^2/(16 pi^2) dan ln(10/100) = -2,303 untuk memperoleh lambda(10) = 0,4 / [1 + (1,2/157,91)(2,303)] = 0,3931. Di perspektif Wilsonian, kita integrasikan keluar cangkang k in [10, 100] GeV (b = 10, l = ln 10 = 2,303) dengan d lambda/dl = -3 lambda^2/(16 pi^2) dan memperoleh angka eksak yang sama: 0,3931! Kedua mazhab berbeda bahasa namun sepakat 100% pada hasilnya. Latihan: Tentukan mazhab yang lebih tepat untuk memodelkan transisi fase superfluida He-4.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan berfokus pada peran praktis bagi fisikawan teori; tinjauan sejarah lengkap berada di luar cakupan bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani Bab 1–8 dengan Bab 9–15 dan diringkas dalam tabel hasil kunci Buku 40 pada Bab 19/C. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT (Dyson vs Wilson Perspectives).</p>

  <h4>Kesalahan umum</h4>
  <p>Memandang salah satu mazhab sudah 'usang' secara mutlak; praktisi modern menggunakan keduanya secara berdampingan setiap hari.</p>

  </details>

  <details>
  <summary><h3>C. Ringkasan Hasil Kunci Buku 40 (MS-bar, beta, Wilson-Fisher)</h3></summary>

  <p><strong>Catatan:</strong> Lembar rujukan cepat (cheat sheet) rumus-rumus utama yang wajib dikuasai sebelum melangkah ke buku lanjutan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memanggil kembali dan menguji konsistensi dimensi serta tanda seluruh hasil kuantitatif terpenting dalam Buku 40.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi skala MS-bar: mu_MSbar^2 = 4 pi exp(-gamma_E) mu_MS^2 ≈ 7,055 mu_MS^2.</li>
    <li>Fungsi beta satu-loop: QED (+e^3 / (12 pi^2)), phi^4 (+3 lambda^2 / (16 pi^2)), QCD (-beta_0 g^3 / (16 pi^2) dengan beta_0 = 11 - 2 n_f / 3).</li>
    <li>Prediksi satu-loop QED ikonik: g - 2 = alpha/pi ≈ 0,002323 (a_e ≈ 0,001161) dan efek vakum pergeseran Lamb ≈ -27,1 MHz.</li>
    <li>Dimensi anomali massa quark QCD: gamma_0 = 6 C_F = 8 =&gt; m(mu)/m(mu_0) = [alpha_s(mu)/alpha_s(mu_0)]^{12/(33 - 2 n_f)}.</li>
    <li>Eksponen Wilson-Fisher Ising (N=1, d = 4 - eps): lambda* = (16 pi^2 / 3) eps, nu = 1/2 + eps/12, eta = eps^2/54.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>alpha = e^2/(4 pi); alpha_s = g_s^2/(4 pi); gamma_E ≈ 0,5772; C_F = 4/3; C_A = 3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan audit cepat sebelum memakai rumus dari lembar ringkasan: (1) Cek satuan/dimensi; (2) Cek tanda fisik (screening &gt; 0, anti-screening &lt; 0); (3) Cek konvensi d = 4 - 2 eps vs d = 4 - eps; (4) Cek jumlah rasa quark aktif n_f.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Gunakan lembar rujukan di atas untuk menghitung tiga angka kontrol cepat sekaligus: (a) Rasio mu_MSbar / mu_MS = sqrt(7,055) ≈ 2,656. (b) Faktor pengali massa quark bottom dari m_b (alpha_s = 0,22) ke M_Z (alpha_s = 0,118) pada n_f = 5: (0,118/0,22)^{12/23} = (0,5364)^{0,5217} ≈ 0,7225. (c) Nilai eksponen eta model Ising pada eps = 1: 1/54 ≈ 0,0185. Ketiga angka kontrol ini mengonfirmasi seluruh konsistensi internal Buku 40. Latihan: Susun kartu ringkas serupa untuk koefisien beta_i Model Standar dan MSSM dari Bab 18.</p>

  <h4>Batas Cakupan</h4>
  <p>Merangkum rumus utama satu-loop (dan eta dua-loop) Buku 40; tidak menggantikan derivasi lengkap pada bab terkait.</p>

  <h4>Keterkaitan</h4>
  <p>Menyajikan kristalisasi hasil Bab 1–18 dan diikuti oleh panduan pustaka terverifikasi di Bab 19/D. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4 (Summary Reference).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghafal angka dari lembar ringkasan tanpa mencatat konvensi tanda dan skema tempat rumus tersebut diturunkan.</p>

  </details>

  <details>
  <summary><h3>D. Daftar Pustaka Utama Terverifikasi dan Arah Bacaan Lanjut</h3></summary>

  <p><strong>Catatan:</strong> Panduan membaca literatur primer QFT dan RG secara berurutan dari tingkat dasar hingga riset mutakhir.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih referensi buku teks dan catatan kuliah primer yang tepat untuk mendalami setiap subtopik renormalisasi sesuai tingkat kesiapannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rujukan kuliah inti daring 1: Southampton AQFT4 (https://www.southampton.ac.uk/~doug/qft/aqft4.pdf) — mencakup regularisasi dimensi, QED/QCD satu-loop, dan RGE.</li>
    <li>Rujukan kuliah inti daring 2: Cambridge AQFT Wilsonian RG (https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf) — mencakup cangkang momentum, operator relevan/tak relevan, dan titik tetap.</li>
    <li>Rujukan kuliah inti daring 3: Jyvaskyla QFT-2 (https://users.jyu.fi/~kainulai/Sites/QFT-2_2024/harj/QFT-2_2024_5.pdf) — mencakup Callan-Symanzik, MS vs MS-bar, dan potensial efektif.</li>
    <li>Rujukan kuliah inti daring 4: USP QFT2 Lecture 3 (http://fma.if.usp.br/~burdman/QFT2/lecture_3.pdf) — mencakup Pauli-Villars dan invariansi gauge QED.</li>
    <li>Rujukan arXiv &amp; buku klasik: hep-th/9402117 (https://arxiv.org/pdf/hep-th/9402117) untuk BPHZ; buku teks Peskin &amp; Schroeder (Bab 10, 12, 13, 16), Schwartz (Bab 15–23), Srednicki (Bab 14–28), dan Weinberg Vol. II (Bab 17–18).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Literatur primer adalah buku teks baku, catatan kuliah universitas, atau tinjauan arXiv resmi; sumber ensiklopedia terbuka tidak dijadikan rujukan primer teknis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi belajar berjenjang: (1) Mulailah dari Peskin &amp; Schroeder Bab 10 (renormalisasi QED/phi^4) dan USP QFT2 untuk memahami mekanik diagram. (2) Lanjutkan ke Peskin &amp; Schroeder Bab 12 dan Cambridge AQFT untuk intuisi Wilsonian. (3) Akhiri dengan Southampton AQFT4 dan Schwartz Bab 20–23 untuk aplikasi QCD/SM/EFT.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Rancang jadwal baca 4 minggu terukur (alokasi 6 jam/minggu = 24 jam total) untuk menguasai seluruh topik Buku 40. Minggu 1 (6 jam): Bab 1–3 + Southampton AQFT4 bagian awal (latihan 4 integral loop). Minggu 2 (6 jam): Bab 4–5 + USP QFT2 Lecture 3 (turunkan ulang g-2 = alpha/pi dan Z_3). Minggu 3 (6 jam): Bab 6–10 + Cambridge AQFT (selesaikan aliran Wilsonian phi^4). Minggu 4 (6 jam): Bab 11–18 + Jyvaskyla QFT-2 (verifikasi numerik Lambda_QCD ≈ 212 MeV dan titik potong MSSM ~2×10^{16} GeV). Total: 24 jam terstruktur! Latihan: Tambahkan 1 bab pilihan dari Weinberg Vol. II untuk memperdalam bukti konvergensi Weinberg-Zimmermann.</p>

  <h4>Batas Cakupan</h4>
  <p>Daftar pustaka diprioritaskan pada sumber bebas akses daring terverifikasi dan buku teks standar QFT pascasarjana.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan peta belajar mandiri setelah ringkasan Bab 19/C dan mengantar penutupan serta batas cakupan akhir di Bab 19/E. Sumber: https://arxiv.org/pdf/hep-th/9402117 | Tinjauan Pustaka Renormalisasi &amp; BPHZ.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengutip laman tanya-jawab daring atau ringkasan ensiklopedia umum sebagai rujukan utama penurunan persamaan QFT teknis.</p>

  </details>

  <details>
  <summary><h3>E. Transisi ke Buku 41 dan Usulan Topik Lanjutan (Lattice QCD)</h3></summary>

  <p><strong>Catatan:</strong> Menutup seluruh rangkaian Buku 40 secara tegas dengan menegaskan batas cakupan kontinu dan memetakan topik non-perturbatif kisi ke kandidat buku baru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami batas akhir metode perturbatif/kontinu pada Buku 40, alasan mengapa Lattice QCD belum dibahas di sini, dan prasyarat menuju Buku 41 serta usulan buku lanjutan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rangkuman batas cakupan Buku 40: seluruh pembahasan berada di ruang-waktu kontinu (divergensi UV, Pauli-Villars, dim reg, renormalisasi muatan/massa, aliran RG, dan titik tetap).</li>
    <li>Satu-satunya titik penjelasan batas Lattice QCD: diskretisasi ruang-waktu kisi 4D (Wilson 1974), aksi gauge kisi, dan simulasi Monte Carlo berada di luar alokasi Buku 40 (kandidat buku baru tersendiri).</li>
    <li>Mengapa Lattice QCD penting di masa depan: pada energi E ~ Lambda_QCD ≈ 200 MeV, alpha_s menjadi O(1) sehingga seluruh deret perturbatif Buku 40 berhenti berlaku.</li>
    <li>Kaitan langsung ke Buku 41: menerapkan seluruh pemahaman simetri gauge dan renormalisasi ini pada studi lanjutan Teori Kuantum Medan.</li>
    <li>Kesiapan pembaca: telah menguasai pondasi kalkulasi presisi tinggi maupun intuisi skala EFT yang diperlukan untuk riset fisika energi tinggi modern.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>a_lat adalah jarak kisi (lattice spacing) dalam fm; Lambda_UV = pi / a_lat adalah cutoff momentum UV alami pada kisi; QCD non-perturbatif adalah rezim alpha_s ~ O(1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria perpindahan dari Buku 40 ke metode non-perturbatif kisi: konversikan jarak kisi ke skala momentum UV menggunakan Lambda_UV = pi hbar c / a_lat (dengan hbar c ≈ 197,3 MeV fm). Untuk simulasi hadron yang baik, harus dipenuhi a_lat &lt;&lt; 1/Lambda_QCD (sekitar 1 fm) sekaligus ukuran kotak L &gt;&gt; 1/m_pi (~1,4 fm).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika sebuah simulasi Lattice QCD (topik kandidat buku baru di luar Buku 40) memakai jarak kisi a_lat = 0,08 fm dan volume kisi 32^3 × 64, hitung cutoff momentum UV alami Lambda_UV dan panjang fisik kotak ruang L. (a) Lambda_UV = (pi × 197,3 MeV fm) / 0,08 fm = 619,8 / 0,08 ≈ 7748 MeV ≈ 7,75 GeV (jauh di atas Lambda_QCD ≈ 0,2 GeV!). (b) Panjang kotak ruang L = 32 × 0,08 fm = 2,56 fm (sekitar 1,8 kali panjang Compton pion, cukup memadai untuk mengendalikan efek volume hingga). Inilah gambaran singkat bagaimana regulator kisi bekerja berbeda secara fundamental dari regulator kontinu Buku 40. Latihan: Tentukan jumlah titik kisi minimum per dimensi ruang jika diinginkan a_lat = 0,05 fm dan L &gt;= 3,0 fm.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menjelaskan secara ringkas posisi batas cakupan Buku 40 terhadap Lattice QCD tanpa menguraikan algoritma HMC, aksi fermion Wilson/staggered, maupun renormalisasi kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup secara resmi seluruh 19 bab Buku 40 (Renormalisasi dan Group Renormalisasi) dan membuka transisi menuju Buku 41 dalam rumpun Teori Kuantum Medan. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT (Continuum Limit &amp; Outlook).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap metode kisi tidak memerlukan renormalisasi; saat a_lat -&gt; 0, kopling kisi g_0(a_lat) tetap wajib dijalankan menuju nol sesuai kebebasan asimptotik!</p>

  </details>

</details>

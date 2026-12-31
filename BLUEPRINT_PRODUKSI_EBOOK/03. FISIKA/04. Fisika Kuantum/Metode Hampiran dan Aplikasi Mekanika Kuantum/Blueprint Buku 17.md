<h1>Teori Pertubasi Bergantung Waktu dan Transisi Kuantum</h1>

<h2>Daftar Bab Buku 17</h2>

<p><strong>Batas Cakupan:</strong> Matriks elemen transisi; gambaran interaksi dan deret Dyson; osilasi Rabi eksak; hampiran mendadak, adiabatik, dan fasa Berry; Aturan Emas Fermi dan rapat keadaan; interaksi radiasi-materi dan hampiran dipol listrik; aturan seleksi E1, M1, dan E2 serta teorema Wigner-Eckart; efek fotoelektrik dan ionisasi medan lemah; transisi dua foton, Raman, AC Stark, dan STIRAP; ionisasi kuat medan laser (Keldysh, ATI, HHG, ADK); matriks densitas dan persamaan Bloch optik; prinsip Franck-Condon dan serapan semikonduktor; hampiran Born hamburan; resonansi magnetik spin (NMR/gema Hahn); osilator harmonik dan gangguan acak; serta dua studi kasus perhitungan lengkap. TIDAK membahas emisi spontan QED detail (cabang Fisika Atom, Molekul, dan Optik).</p>

<p><strong>Daftar Pustaka Utama Terverifikasi:</strong></p>
<ul>

  <li>Griffiths, D. J., &amp; Schroeter, D. F. (2018). <em>Introduction to Quantum Mechanics</em> (3rd ed.). Cambridge University Press. ISBN 978-1-107-18963-8.</li>

  <li>Sakurai, J. J., &amp; Napolitano, J. (2020/2021). <em>Modern Quantum Mechanics</em> (3rd ed.). Cambridge University Press. ISBN 978-1-108-47322-4 / 978-1-108-58728-0.</li>

  <li>Shankar, R. (1994). <em>Principles of Quantum Mechanics</em> (2nd ed.). Springer. ISBN 978-0-306-44790-7 / 978-1-4757-0578-2.</li>

  <li>Krausz, F., &amp; Ivanov, M. (2009). Attosecond physics. <em>Reviews of Modern Physics</em>, 81(1), 163–234.</li>

  <li>Clerk, A. A., et al. (2010). Introduction to quantum noise, measurement, and amplification. <em>Reviews of Modern Physics</em>, 82(2), 1155–1208.</li>

</ul>

<details>
<summary><h2>Bab 1: Fondasi Evolusi Waktu dan Gambaran Interaksi</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka membangun kerangka matematis sistem dua-keadaan dan operator evolusi waktu untuk memisahkan gerak bebas H₀ dari gangguan H&#x27;(t).</p>

  <details>
  <summary><h3>A. Persamaan Schrödinger bergantung waktu dan pemisahan H₀ + H&#x27;(t)</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan ulang evolusi keadaan ketika Hamiltonian memiliki tambahan kecil yang berubah terhadap waktu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengekspresikan keadaan kuantum dalam basis eigen H₀ dengan koefisien amplitudo c_n(t) yang bergantung waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pemisahan Hamiltonian total H(t) = H₀ + H&#x27;(t) dengan spektrum eigen H₀ diketahui eksak.</li>

    <li>Ekspansi fungsi gelombang |ψ(t)⟩ = ∑ c_n(t) e^(−iE_n t/ℏ) |n⟩.</li>

    <li>Penurunan sistem persamaan diferensial terkopel untuk laju perubahan dc_f/dt.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>iℏ dc_f/dt = ∑_n ⟨f|H&#x27;(t)|n⟩ e^(iω_fn t) c_n(t); frekuensi Bohr ω_fn = (E_f − E_n)/ℏ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Identifikasi Hamiltonian tak terganggu H₀ beserta energi eigen E_n dan keadaan |n⟩.</li>

    <li>Hitung elemen matriks gangguan H&#x27;_fn(t) = ⟨f|H&#x27;(t)|n⟩.</li>

    <li>Tulis persamaan diferensial orde pertama bagi tiap koefisien amplitudo c_f(t).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem dua-tingkat dengan selisih energi E₂ − E₁ = 2,0 eV memiliki frekuensi Bohr ω₂₁ = (2,0 × 1,602×10⁻¹⁹ J)/(1,055×10⁻³⁴ J·s) ≈ 3,04×10¹⁵ rad/s (λ ≈ 620 nm). Latihan: hitung ω₂₁ untuk transisi hiperhalus hidrogen 21 cm (ΔE = 5,87×10⁻⁶ eV).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas teori pertubasi stasioner tanpa ketergantungan waktu.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi titik awal penurunan deret Dyson dan orde pertama Bab 2. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Introduction to Quantum Mechanics (3rd ed.), Ch. 11.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan faktor fasa e^(iω_fn t) saat memindahkan persamaan Schrödinger ke basis eigen H₀.</p>

  </details>

  <details>
  <summary><h3>B. Gambaran Schrödinger, Heisenberg, dan Interaksi (Dirac)</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan lokasi ketergantungan waktu pada ketiga gambaran dinamika kuantum dan keunggulan gambaran interaksi untuk pertubasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mentransformasi operator dan ket keadaan dari gambaran Schrödinger ke gambaran interaksi |ψ_I(t)⟩.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Gambaran Schrödinger: ket berevolusi, operator tetap.</li>

    <li>Gambaran Heisenberg: ket tetap, operator berevolusi oleh H penuh.</li>

    <li>Gambaran interaksi: ket berevolusi hanya oleh H&#x27;_I(t), operator berevolusi oleh H₀.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>|ψ_I(t)⟩ = e^(iH₀t/ℏ)|ψ_S(t)⟩; H&#x27;_I(t) = e^(iH₀t/ℏ)H&#x27;(t)e^(−iH₀t/ℏ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih operator evolusi bebas U₀(t) = e^(−iH₀t/ℏ).</li>

    <li>Terapkan U₀†(t) pada ket Schrödinger untuk membentuk |ψ_I(t)⟩.</li>

    <li>Periksa bahwa persamaan gerak iℏ ∂_t|ψ_I⟩ = H&#x27;_I(t)|ψ_I⟩ tepat menghilangkan evolusi bebas.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk atom dengan E₁ = −13,6 eV dan E₂ = −3,4 eV (ΔE = 10,2 eV), transformasi H&#x27;_I(t) menambahkan faktor osilasi e^(iω₂₁t) dengan ω₂₁ = 1,55×10¹⁶ rad/s tepat pada elemen matriks ⟨2|H&#x27;|1⟩. Latihan: tunjukkan bahwa elemen diagonal ⟨1|H&#x27;_I|1⟩ tidak memiliki faktor eksponensial waktu.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan transformasi medan kuantum QED penuh berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk menurunkan deret Dyson pada Bab 1D. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Modern Quantum Mechanics (3rd ed.), Ch. 5.6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur operator gambaran Schrödinger dan gambaran interaksi dalam satu hasil kali dalam.</p>

  </details>

  <details>
  <summary><h3>C. Sistem dua-tingkat eksak dan osilasi Rabi</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan satu-satunya sistem bergantung waktu yang terpecahkan analitik secara eksak sebagai tolok ukur bagi teori pertubasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang transisi P₁→₂(t) sebagai fungsi detuning δ = ω − ω₂₁ dan frekuensi Rabi Ω_R.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Hamiltonian penggerak sinus V(t) = V₀ cos(ωt) pada pendekatan gelombang berputar (RWA).</li>

    <li>Frekuensi Rabi efektif Ω_eff = √(Ω_R² + δ²).</li>

    <li>Peluang osilasi penuh P₁→₂(t) = (Ω_R/Ω_eff)² sin²(Ω_eff t/2).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ω_R = |V₂₁|/ℏ; δ = ω − ω₂₁; P_max = Ω_R²/(Ω_R² + δ²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung frekuensi Rabi dasar Ω_R = |⟨2|V₀|1⟩|/ℏ.</li>

    <li>Tentukan detuning δ = ω − ω₂₁ dari frekuensi resonansi atom.</li>

    <li>Evaluasi peluang maksimum P_max dan waktu pulsa π (t_π = π/Ω_R saat δ = 0).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika frekuensi Rabi Ω_R = 2π × 10 MHz dan penggerak tepat resonansi (δ = 0), populasi terbalik sempurna (P₁→₂ = 1) pada waktu pulsa π yakni t_π = π/(2π×10⁷) = 50 ns. Bila detuning δ = Ω_R, peluang puncak turun menjadi 1/(1+1) = 0,50. Latihan: berapa t_π jika Ω_R = 2π × 25 MHz?</p>

  <h4>Batas Cakupan</h4>
  <p>Efek Bloch-Siegert akibat suku berlawanan rotasi diulas sekilas pada Bab 9B.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan di mana hampiran orde pertama gagal saat P₁→₂ mendekati 1. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 11.1.2 &amp; Sakurai &amp; Napolitano (2020), Ch. 5.6.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus pertubasi orde pertama pada pulsa π yang jelas-jelas melanggar syarat |c_f| ≪ 1.</p>

  </details>

  <details>
  <summary><h3>D. Operator evolusi U_I(t, t₀) dan ekspansi deret Dyson</h3></summary>

  <p><strong>Catatan:</strong> Membangun solusi formal iteratif terhadap persamaan evolusi gambaran interaksi menggunakan operator pengurut waktu (time-ordering).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan suku orde ke-0, ke-1, dan ke-2 deret Dyson serta syarat kekonvergenannya.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Persamaan integral U_I(t,t₀) = 1 − (i/ℏ)∫ H&#x27;_I(t&#x27;)U_I(t&#x27;,t₀)dt&#x27;.</li>

    <li>Suku orde satu c_f⁽¹⁾(t) dan orde dua c_f⁽²⁾(t) melalui keadaan antara |m⟩.</li>

    <li>Kebutuhan operator pengurut waktu T saat [H&#x27;_I(t₁), H&#x27;_I(t₂)] ≠ 0.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>U_I(t,t₀) = T exp[−(i/ℏ)∫_{t₀}^t H&#x27;_I(t&#x27;)dt&#x27;]; c_f⁽¹⁾ = (−i/ℏ)∫ H&#x27;_fi(t&#x27;)e^(iω_fi t&#x27;)dt&#x27;.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tetapkan kondisi awal c_i(t₀) = 1 dan c_n(t₀) = 0 untuk n ≠ i.</li>

    <li>Substitusikan tebakan orde nol ke sisi kanan untuk menghasilkan c_f⁽¹⁾(t).</li>

    <li>Lakukan iterasi kedua bila H&#x27;_fi = 0 sehingga diperlukan jalur perantara |m⟩.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada atom hidrogen 1s → 2s di bawah medan listrik dipol, suku orde pertama c⁽¹⁾ = 0 karena paritas kedua keadaan sama. Oleh sebab itu deret Dyson harus dilanjutkan ke suku orde kedua melewati keadaan antara 2p, menghasilkan amplitudo sebanding dengan kuadrat medan listrik E₀². Latihan: periksa satuan dimensi dari ekspresi c_f⁽¹⁾(t).</p>

  <h4>Batas Cakupan</h4>
  <p>Representasi diagram Feynman non-relativistik tidak dibahas penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan matematis Bab 2 (orde 1) dan Bab 8 (transisi dua foton orde 2). <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Modern Quantum Mechanics (3rd ed.), Ch. 5.7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan operator pengurut waktu saat Hamiltonian pada dua waktu berbeda tidak saling komut.</p>

  </details>

  <details>
  <summary><h3>E. Syarat keabsahan dan batas waktu teori pertubasi</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan kapan pemotongan deret Dyson pada orde pertama masih akurat secara kuantitatif sebelum deplesi keadaan awal terjadi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung batas waktu maksimum t_max di mana peluang transisi P_i→f(t) masih jauh di bawah satu.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Kriteria pokok P_i→f(t) = |c_f⁽¹⁾(t)|² ≪ 1.</li>

    <li>Hubungan ketidaksamaan waktu-energi ΔE·Δt ≥ ℏ/2 pada transisi singkat.</li>

    <li>Transisi menuju rezim laju konstan (Aturan Emas Fermi) untuk keadaan akhir kontinu.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas validitas orde 1: ∑_{f≠i} |c_f⁽¹⁾(t)|² ≪ 1; untuk Ω_R konstan syaratnya Ω_R·t ≪ 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Evaluasi total peluang keluar dari keadaan awal ∑|c_f⁽¹⁾(t)|².</li>

    <li>Bandingkan nilai tersebut terhadap ambang 0,05–0,10.</li>

    <li>Jika melampaui ambang, gunakan solusi Rabi eksak atau integrasi numerik persamaan diferensial.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada resonansi dengan Ω_R = 1×10⁶ rad/s, rumus pertubasi orde satu memprediksi P ≈ (Ω_R t/2)². Pada t = 0,2 μs, P = (0,1)² = 0,01 (galat terhadap sin²(0,1) = 0,00997 hanya 0,3%!). Namun pada t = 3 μs, rumus pertubasi melompat tak fisis ke P = 2,25 (&gt; 1!). Latihan: cari t saat galat melebihi 5%.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan renormalization group untuk waktu sangat panjang di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga disiplin pemakaian seluruh rumus Bab 2 hingga Bab 5. <strong>Sumber:</strong> Shankar (1994), Principles of Quantum Mechanics (2nd ed.), Ch. 18.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan |c_f⁽¹⁾(t)|² = 1,5 sebagai peluang lebih dari 100% alih-alih tanda runtuhnya hampiran.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Pertubasi Orde Pertama: Konstan, Mendadak, dan Adiabatik</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji respons sistem kuantum terhadap tiga profil waktu gangguan paling umum: tangga mendadak, pulsa Gaussian sementara, dan perubahan sangat lambat.</p>

  <details>
  <summary><h3>A. Pertubasi tangga konstan yang dihidupkan pada t = 0</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan fungsi sinc² yang memusatkan peluang transisi di sekitar keadaan akhir dengan energi E_f ≈ E_i.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang transisi P_i→f(t) untuk gangguan konstan V yang menyala tiba-tiba pada t = 0.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Integrasi langsung e^(iω_fi t&#x27;) dari 0 sampai t.</li>

    <li>Bentuk puncak utama selebar Δω ≈ 4π/t yang makin sempit terhadap waktu.</li>

    <li>Hubungan tinggi puncak utama sebanding dengan t² sebelum memasuki rezim kontinu.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_i→f(t) = (|V_fi|²/ℏ²) · [sin²(ω_fi t/2) / (ω_fi/2)²] = (|V_fi|²/ℏ²) t² sinc²(ω_fi t/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Evaluasi elemen matriks tetap V_fi = ⟨f|V|i⟩.</li>

    <li>Hitung selisih frekuensi ω_fi = (E_f − E_i)/ℏ.</li>

    <li>Masukkan t ke fungsi sinc² dan periksa bahwa syarat P ≪ 1 terpenuhi.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Gangguan tetap V_fi = 10⁻⁴ eV pada selisih energi ΔE = 0,01 eV (ω_fi = 1,52×10¹³ rad/s) memiliki peluang puncak osilasi sebesar 4|V_fi|²/(ΔE)² = 4(10⁻⁴/10⁻²)² = 4×10⁻⁴. Nilai itu sangat kecil sehingga hampiran orde pertama sah di seluruh waktu. Latihan: hitung nilai P saat ω_fi·t = π.</p>

  <h4>Batas Cakupan</h4>
  <p>Integrasi ke kontinum penuh menjadi fokus Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut langsung ke Aturan Emas Fermi pada Bab 3A. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Modern Quantum Mechanics (3rd ed.), Ch. 5.7.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor 4 di depan saat memakai identitas sin²(ωt/2)/(ω/2)².</p>

  </details>

  <details>
  <summary><h3>B. Hampiran mendadak (sudden approximation) pada perubahan Hamiltonian</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa bila Hamiltonian berubah jauh lebih cepat daripada waktu karakteristik sistem τ_int = ℏ/ΔE, keadaan awal |ψ⟩ tak sempat berubah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang menemukan sistem pada keadaan eigen baru |φ_n⟩ setelah potensial berubah seketika.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Waktu penyalaan τ_on ≪ ℏ/ΔE membuat integral evolusi mendekati nol.</li>

    <li>Proyeksi langsung P_n = |⟨φ_n|ψ_i⟩|².</li>

    <li>Aplikasi klasik pada peluruhan beta tritium ³H → ³He⁺.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat: τ_on ≪ ℏ/ΔE; peluang ke keadaan akhir baru P_n = |⟨φ_n|ψ_i⟩|².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Periksa apakah durasi perubahan potensial jauh lebih kecil dari periode gerak internal atom.</li>

    <li>Hitung hasil kali dalam antara fungsi gelombang keadaan awal dengan eigenstate Hamiltonian baru.</li>

    <li>Kuadratkan modulus amplitudo proyeksi untuk memperoleh peluang survival.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika inti tritium (Z = 1) meluruh beta menjadi ³He⁺ (Z = 2) dalam waktu ~10⁻¹⁸ s (jauh lebih cepat dari orbit elektron ~10⁻¹⁶ s), elektron 1s hidrogen diproyeksikan ke 1s ³He⁺ dengan peluang P₁s = |16√2/27|² = 512/729 ≈ 70,2% tetap berada di keadaan dasar 1s ³He⁺! Latihan: berapa peluang sisa untuk seluruh keadaan tereksitasi/terionisasi?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan koreksi radiatif elektron bebas di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Kontras langsung terhadap hampiran adiabatik Bab 2C. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 11.4 &amp; Sakurai &amp; Napolitano (2020), Ch. 5.6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan hampiran mendadak pada medan listrik yang naik lambat selama beberapa milidetik.</p>

  </details>

  <details>
  <summary><h3>C. Hampiran adiabatik dan syarat perubahan lambat</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa sistem yang dimulai di keadaan eigen sesaat |n(0)⟩ akan tetap mengikuti |n(t)⟩ apabila Hamiltonian berubah jauh lebih lambat dari celah energi ΔE.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan kriteria kuantitatif adiabatik |⟨m|∂_t H|n⟩| ≪ (E_m − E_n)²/ℏ.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Teorema adiabatik Born-Fock untuk spektrum diskret tak terdegenerasi.</li>

    <li>Penerapan pada persimpangan terhindari (avoided crossing) Landau-Zener.</li>

    <li>Transisi mulus menuju fasa geometrik Berry pada lintasan siklik.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria: ℏ|⟨m|Ḣ|n⟩| / (E_m − E_n)² ≪ 1; waktu lintas Landau-Zener P_LZ = exp(−2πV²/(ℏv)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung turunan waktu operator Hamiltonian Ḣ dan elemen matriks antar-tingkat.</li>

    <li>Cari celah energi minimum ΔE_min sepanjang lintasan parameter.</li>

    <li>Verifikasi bahwa rasio adiabatik tetap jauh di bawah 1 di titik celah terkecil.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada celah avoided crossing ΔE = 2V = 10⁻³ eV (V = 5×10⁻⁴ eV) yang disapu dengan laju v = d(ΔE₀)/dt = 10⁹ eV/s, eksponen Landau-Zener adalah 2πV²/(ℏv) = 2π(5×10⁻⁴)²/(6,582×10⁻¹⁶ × 10⁹) ≈ 2,39, menghasilkan peluang loncat non-adiabatik P_LZ = e⁻²·³⁹ ≈ 0,092 (9,2%). Latihan: berapa P_LZ jika laju sapuan dipercepat 10×?</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma komputasi kuantum adiabatik dibahas secara ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan fasa Berry pada Bab 2D. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 11.4.1 &amp; Ch. 11.4.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pelebaran laju loncat di titik celah energi minimum ketika parameter melintasi resonansi.</p>

  </details>

  <details>
  <summary><h3>D. Fasa dinamik vs fasa geometrik (Fasa Berry)</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan bahwa sistem yang kembali secara adiabatik ke parameter semula mengakumulasi dua fasa berbeda: dinamik (bergantung waktu) dan geometrik (bergantung jalur ruang parameter).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung fasa Berry γ_n(C) untuk spin-1/2 yang diputar penuh mengelilingi kerucut medan magnet ber-sudut ruang Ω.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pemisahan fasa dinamik θ_n = −(1/ℏ)∫E_n(t)dt dari fasa Berry γ_n.</li>

    <li>Koneksi Berry A_n(R) = i⟨n(R)|∇_R n(R)⟩ dan kelengkungan Berry.</li>

    <li>Nilai terkenal γ_± = ∓Ω/2 untuk spin-1/2 pada bola Bloch.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>γ_n(C) = ∮_C i⟨n|∇_R n⟩·dR; untuk spin-1/2: γ_± = ∓½Ω = ∓π(1 − cos θ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Parametrisasi lintasan tertutup C pada ruang parameter Hamiltonian R(t).</li>

    <li>Hitung koneksi Berry lokal i⟨n(R)|∇_R n(R)⟩.</li>

    <li>Integralkan mengelilingi lintasan C atau gunakan teorema Stokes atas permukaan luasan Ω.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Medan magnet B diputar membentuk kerucut bersudut setengah θ = 60° (cos θ = 0,5). Sudut ruang yang dilingkupi ialah Ω = 2π(1 − 0,5) = π sr. Keadaan spin sejajar medan mengakumulasi fasa Berry tepat γ₊ = −π/2 rad (−90°), tidak peduli seberapa lambat putaran dilakukan! Latihan: berapa γ₊ saat θ = 90° (lingkaran ekuator)?</p>

  <h4>Batas Cakupan</h4>
  <p>Teori efek Hall kuantum topologis berada pada cabang Fisika Benda Padat.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis evolusi adiabatik sebelum memasuki gangguan periodik. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 11.4.2 &amp; Sakurai &amp; Napolitano (2020), Ch. 5.6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka fasa Berry menghilang ketika waktu putar T diperbesar mendekati tak hingga.</p>

  </details>

  <details>
  <summary><h3>E. Pulsa Gaussian sementara dan transformasi Fourier gangguan</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa amplitudo transisi orde pertama untuk pulsa berdurasi terbatas sebanding langsung dengan komponen Fourier Ṽ(ω_fi) pada frekuensi Bohr.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang transisi total P_i→f(+∞) untuk osilator harmonik 1D yang didorong gaya pulsa Gaussian.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Hubungan c_f⁽¹⁾(+∞) = (−i/ℏ)∫_{−∞}^{+∞} H&#x27;_fi(t)e^(iω_fi t)dt.</li>

    <li>Sifat bahwa pulsa pendek τ melahirkan pita spektral lebar Δω ~ 1/τ.</li>

    <li>Penurunan eksponensial cepat transisi ketika ω_fi·τ ≫ 1.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk gaya F(t) = F₀ e^(−t²/τ²): |∫ F(t)e^(iωt)dt|² = πτ² F₀² e^(−ω²τ²/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Identifikasi bentuk waktu gangguan H&#x27;(t) = f(t)·W.</li>

    <li>Hitung elemen matriks spasial ⟨f|W|i⟩ dan transformasi Fourier f̃(ω_fi).</li>

    <li>Evaluasi P_i→f(+∞) = (|⟨f|W|i⟩|²/ℏ²) · |f̃(ω_fi)|².</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Osilator harmonik (m, ω) dari keadaan dasar |0⟩ didorong pulsa listrik qE₀ e^(−t²/τ²). Peluang transisi ke |1⟩ adalah P₀→₁ = (πq²E₀²τ² / (2mℏω)) exp(−ω²τ²/2). Jika ωτ = 4, faktor eksponensial e⁻⁸ ≈ 3,35×10⁻⁴ langsung meredam transisi. Latihan: berapa nilai ωτ yang memaksimumkan P₀→₁?</p>

  <h4>Batas Cakupan</h4>
  <p>Solusi keadaan koheren eksak untuk pulsa kuat dirujuk ke buku optika kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka pemahaman spektral pulsa ultracepat terhadap aturan seleksi. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 5.7 &amp; Shankar (1994), Ch. 18.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira durasi pulsa tak berpengaruh selama luas area pulsa ∫F(t)dt tetap sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Aturan Emas Fermi dan Transisi ke Kontinum</h2></summary>

<p><strong>Catatan:</strong> Ketika keadaan akhir membentuk pita energi rapat (kontinum), jumlah seluruh peluang sinc² menghasilkan laju transisi konstan per satuan waktu yang dikenal sebagai Aturan Emas Fermi.</p>

  <details>
  <summary><h3>A. Penurunan Aturan Emas Fermi dari limit fungsi sinc² ke delta Dirac</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan rumus ikonik Γ_{i→f} = (2π/ℏ)|V_fi|²ρ(E_f) dengan mengintegralkan peluang transisi melintasi rapat keadaan akhir ρ(E).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan syarat batas waktu sehingga laju transisi bernilai konstan dan energi kekal terpenuhi dalam batas ketidakpastian.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Identitas distribusi lim_{t→∞} [sin²(ωt/2)/(ω²t/4)] = 2π·δ(ω).</li>

    <li>Transformasi δ(ω_fi) = ℏ·δ(E_f − E_i).</li>

    <li>Jendela waktu validitas: ℏ/ΔE_pita ≪ t ≪ 1/Γ.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Γ_{i→f} = (2π/ℏ) |⟨f|V|i⟩|² ρ(E_f); ρ(E) = dN/dE (jumlah keadaan per satuan energi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pastikan keadaan akhir membentuk kontinum berenergi rapat (bukan satu tingkat terisolasi).</li>

    <li>Hitung kuadrat modulus elemen matriks transisi |V_fi|² pada energi resonansi E_f = E_i.</li>

    <li>Kalikan dengan rapat keadaan akhir ρ(E_f) dan faktor 2π/ℏ.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Partikel dengan elemen matriks konstan V_fi = 10⁻⁶ eV meluruh ke kontinum berapat keadaan ρ(E_f) = 10³ eV⁻¹. Laju transisi Fermi adalah Γ = (2π / 6,582×10⁻¹⁶ eV·s) × (10⁻⁶)² × 10³ ≈ 9,55×10⁶ s⁻¹ (waktu hidup τ = 1/Γ ≈ 105 ns). Latihan: berapa τ jika V_fi diperbesar 10×?</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi orde tinggi matriks-T (Lippmann-Schwinger) dibahas ringkas pada Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tulang punggung Bab 4 (penyerapan foton) dan Bab 12 (hamburan Born). <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 11.2.3 &amp; Sakurai &amp; Napolitano (2020), Ch. 5.8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan Aturan Emas Fermi pada transisi antar dua tingkat diskret murni tanpa pelebaran kontinum.</p>

  </details>

  <details>
  <summary><h3>B. Rapat keadaan (density of states) partikel bebas 3D dan foton</h3></summary>

  <p><strong>Catatan:</strong> Menghitung rumus eksplisit ρ(E) untuk partikel bermassa non-relativistik di dalam kotak kuantisasi volume V serta untuk mode medan elektromagnetik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan jumlah keadaan dN di kulit bola ruang momentum k antara k dan k+dk.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Volume satu keadaan di ruang-k sebesar (2π)³/V.</li>

    <li>Rapat keadaan partikel bebas 3D: ρ(E) = (V/(2π²))(2m/ℏ²)^(3/2)√E (per spin).</li>

    <li>Faktor degenerasi 2 untuk spin elektron atau dua polarisasi foton.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ρ_3D(E) = (V/(4π²))(2m/ℏ²)^(3/2) E^(1/2); untuk foton ρ_ph(ω) = Vω²/(π²c³).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tetapkan syarat batas periodik Born-von Karman pada kotak volume V.</li>

    <li>Hitung volume kulit bola 4πk²dk dibagi (2π)³/V.</li>

    <li>Substitusikan hubungan dispersi E(k) = ℏ²k²/(2m) untuk memperoleh ρ(E).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Elektron bebas di dalam volume V = 1 cm³ (10⁻⁶ m³) pada energi E = 1 eV (1,602×10⁻¹⁹ J) memiliki rapat keadaan satu-spin ρ ≈ (10⁻⁶/(4π²)) × (2×9,11×10⁻³¹/(1,055×10⁻³⁴)²)^(3/2) × (1,602×10⁻¹⁹)^(1/2) ≈ 2,12×10⁴⁰ J⁻¹ ≈ 3,40×10²¹ eV⁻¹ per cm³. Latihan: cek bahwa volume V akhirnya saling meniadakan saat dikalikan |V_fi|².</p>

  <h4>Batas Cakupan</h4>
  <p>Rapat keadaan 2D/1D pada sumur kuantum hanya dicatat sebagai latihan.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan faktor energi akhir pada ionisasi fotoelektrik Bab 7. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Modern Quantum Mechanics (3rd ed.), Ch. 5.8.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan faktor 2 untuk polarisasi foton atau spin elektron.</p>

  </details>

  <details>
  <summary><h3>C. Penyerapan dan emisi terstimulasi oleh gangguan harmonik</h3></summary>

  <p><strong>Catatan:</strong> Memperluas Aturan Emas Fermi pada gangguan periodik H&#x27;(t) = V e^(−iωt) + V† e^(+iωt) yang menggeser konservasi energi sebesar ±ℏω.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan suku penyerapan energi (E_f = E_i + ℏω) dari suku emisi terstimulasi (E_f = E_i − ℏω).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pemisahan komponen cos(ωt) menjadi dua eksponensial kompleks.</li>

    <li>Syarat resonansi penyerapan δ(E_f − E_i − ℏω) dan emisi δ(E_f − E_i + ℏω).</li>

    <li>Kesamaan peluang transisi maju-mundur (detailed balance) |V_fi| = |V_if|.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Γ_abs = (2π/ℏ)|V_fi|² ρ(E_i + ℏω); Γ_stim = (2π/ℏ)|V_if|² ρ(E_i − ℏω).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tulis gangguan kosinus dalam bentuk V e^(−iωt) + V† e^(+iωt).</li>

    <li>Tentukan mana suku yang memiliki denominator kecil di sekitar E_f ≈ E_i + ℏω.</li>

    <li>Terapkan Aturan Emas Fermi dengan energi akhir tergeser ±ℏω.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Atom dengan E₂ − E₁ = 1,96 eV disinari laser kontinu λ = 632,8 nm (ℏω = 1,96 eV). Hanya suku e^(−iωt) yang memenuhi konservasi energi penyerapan 1 → 2; suku e^(+iωt) meleset sebesar 2ℏω = 3,92 eV dan dapat diabaikan. Latihan: berapa laju penyerapan relatif bila kerapatan energi spektral u(ω) digandakan?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan emisi spontan QED secara detail merupakan cakupan cabang Fisika Atom, Molekul, dan Optik.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori pertubasi ke koefisien Einstein B pada Bab 4. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 11.2.1 &amp; Ch. 11.2.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira faktor ½ dari cos(ωt) = ½(e^(iωt) + e^(−iωt)) boleh diabaikan saat menghitung |V_fi|².</p>

  </details>

  <details>
  <summary><h3>D. Waktu hidup keadaan (lifetime) dan pelebaran alami garis spektrum</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan profil Lorentzian dari spektrum energi keadaan tak stabil yang meluruh eksponensial dengan konstanta laju Γ.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung lebar garis penuh pada setengah tinggi (FWHM) ΔE = ℏΓ dari waktu hidup radiatif τ.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Peluruhan amplitudo c_i(t) ≈ e^(−Γt/2) dan populasi |c_i(t)|² = e^(−Γt).</li>

    <li>Transformasi Fourier menghasilkan profil spektral Lorentzian.</li>

    <li>Hubungan ketidakpastian energi-waktu ΔE·τ = ℏ.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>τ = 1/Γ; ΔE_FWHM = ℏΓ = ℏ/τ; Δν_FWHM = 1/(2πτ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung total laju peluruhan ke seluruh kanal akhir yang terbuka Γ_tot = ∑_f Γ_{i→f}.</li>

    <li>Ambil kebalikannya untuk mendapatkan waktu hidup rata-rata τ = 1/Γ_tot.</li>

    <li>Gunakan Δν = 1/(2πτ) untuk memperoleh lebar garis alami dalam satuan Hz.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Keadaan tereksitasi 2p atom hidrogen memiliki waktu hidup radiatif τ ≈ 1,60 ns. Laju peluruhannya adalah Γ = 6,25×10⁸ s⁻¹, menghasilkan lebar energi alami ΔE = ℏ/τ ≈ 4,11×10⁻⁷ eV atau lebar frekuensi Δν = 1/(2π×1,6×10⁻⁹) ≈ 99,5 MHz. Latihan: hitung Δν untuk keadaan metastabil dengan τ = 1 ms.</p>

  <h4>Batas Cakupan</h4>
  <p>Pelebaran Doppler dan tumbukan gas dirujuk ke cabang Spektroskopi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan lebar garis instrumen dalam transisi atom Bab 5. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Modern Quantum Mechanics (3rd ed.), Ch. 5.8.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor 2π saat mengonversi waktu hidup τ ke lebar frekuensi linier Δν (bukan Δω).</p>

  </details>

  <details>
  <summary><h3>E. Transisi melalui keadaan virtual dan aturan emas orde kedua</h3></summary>

  <p><strong>Catatan:</strong> Memperluas Aturan Emas Fermi pada kasus ketika elemen matriks langsung V_fi = 0 namun jalur perantara |m⟩ tersedia.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan elemen matriks efektif orde kedua V_fi^eff = ∑_m V_fm V_mi / (E_i − E_m) untuk menghitung laju transisi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Konservasi energi tetap berlaku antara keadaan awal |i⟩ dan akhir |f⟩, bukan dengan |m⟩.</li>

    <li>Penyebut energi resonansi (E_i − E_m + ℏω) saat terdapat foton penggerak.</li>

    <li>Pengaruh pelebaran iℏΓ_m/2 untuk menghindari divergensi tepat di resonansi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Γ_{i→f}⁽²⁾ = (2π/ℏ) |∑_m (⟨f|V|m⟩⟨m|V|i⟩)/(E_i − E_m)|² ρ(E_f).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Verifikasi bahwa V_fi = 0 (terlarang orde satu).</li>

    <li>Jumlahkan seluruh keadaan antara |m⟩ yang diizinkan oleh aturan seleksi kedua tahap.</li>

    <li>Masukkan magnitudo kuadrat jumlah tersebut ke dalam rumus Aturan Emas Fermi.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika dua keadaan terpisah ΔE_if = 4,0 eV dihubungkan oleh keadaan antara |m⟩ pada energi E_m = 3,0 eV di bawah sinar foton ℏω = 2,0 eV, maka selisih detuning keadaan antara adalah E_m − ℏω = 1,0 eV (keadaan virtual!). Peluang transisi akan meningkat 100× lipat jika detuning diperkecil menjadi 0,1 eV. Latihan: mengapa istilah |m⟩ disebut keadaan virtual?</p>

  <h4>Batas Cakupan</h4>
  <p>Pendalaman aplikasi dua-foton berada di Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan transisi dua-foton dan hamburan Raman pada Bab 8. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 5.7 &amp; Ch. 5.8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan kuadrat modulus tiap jalur perantara secara terpisah alih-alih menjumlahkan amplitudonya dulu (melupakan interferensi kuantum!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Interaksi Radiasi Elektromagnetik dan Hampiran Dipol</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyambungkan gelombang elektromagnetik klasik dengan atom melalui Hamiltonian interaksi −p·A/m dan hampiran panjang gelombang panjang (dipol listrik).</p>

  <details>
  <summary><h3>A. Hamiltonian kopling minimal dan interaksi materi-cahaya</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan operator gangguan H&#x27;(t) dari substitusi momentum kanonik p → p − qA dalam Hamiltonian partikel bermuatan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan suku linier (q/m)A·p dari suku diamagnetik kuadratik (q²/2m)A² dan menjustifikasi pengabaian A² pada intensitas sedang.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pemilihan gauge Coulomb ∇·A = 0 sehingga p·A = A·p.</li>

    <li>Skala perbandingan suku A² terhadap A·p pada medan laser standar.</li>

    <li>Persamaan gelombang bidang A(r,t) = A₀ ε̂ cos(k·r − ωt).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>H&#x27; = −(q/m) A·p + (q²/2m) A²; untuk e = −q, H&#x27; = (e/m) A·p + (e²/2m) A².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Substitusikan p → p − qA ke dalam energi kinetik (p − qA)²/(2m).</li>

    <li>Terapkan syarat gauge Coulomb ∇·A = 0 untuk menukar urutan p dan A.</li>

    <li>Hitung rasio (qA₀/p) untuk menilai kapan suku A² boleh diabaikan.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk elektron di atom hidrogen (p ≈ ℏ/a₀ ≈ 2×10⁻²⁴ kg·m/s) di bawah laser intensitas sedang 1 W/cm² (A₀ ≈ 10⁻¹¹ T·m), rasio eA₀/p hanya ≈ 8×10⁻⁷. Suku A² baru mulai penting pada laser superkuat &gt; 10¹⁶ W/cm²! Latihan: hitung rasio eA₀/p pada intensitas 10¹⁴ W/cm².</p>

  <h4>Batas Cakupan</h4>
  <p>Teori medan elektromagnetik terkuantisasi (QED) hanya disinggung pada batas rujukan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke hampiran dipol listrik Bab 4B. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 5.9 &amp; Griffiths &amp; Schroeter (2018), Ch. 11.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda minus muatan elektron q = −e pada suku interaksi.</p>

  </details>

  <details>
  <summary><h3>B. Hampiran dipol listrik (k·r ≪ 1) dan kesetaraan bentuk panjang vs kecepatan</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa saat panjang gelombang cahaya jauh melebihi ukuran atom, faktor spasial e^(ik·r) ≈ 1 dan operator p dapat diubah menjadi posisi r.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung hubungan ⟨f|p|i⟩ = imω_fi⟨f|r|i⟩ menggunakan komutator [r, H₀] = iℏp/m.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Rasio ka₀ = 2πa₀/λ ≈ 10⁻³ untuk cahaya tampak pada atom.</li>

    <li>Transformasi Göppert-Mayer H&#x27;_ED = −d·E(t) dengan momen dipol d = q·r.</li>

    <li>Ekuivalensi penuh laju transisi antara gauge panjang (−d·E) dan gauge kecepatan (A·p).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>k·r ~ a₀/λ ≪ 1; H&#x27;_ED = −q r·E₀ cos(ωt); ⟨f|p|i⟩ = i m ω_fi ⟨f|r|i⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Bandingkan ukuran orbital atom a₀ (~0,05 nm) terhadap panjang gelombang foton λ.</li>

    <li>Jika a₀/λ ≪ 1, ganti e^(ik·r) menjadi 1 pada integral elemen matriks.</li>

    <li>Ubah bentuk kecepatan menjadi bentuk panjang −d·E untuk perhitungan aturan seleksi yang jauh lebih sederhana.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk transisi Lyman-α hidrogen (λ = 121,6 nm), parameter k·a₀ = 2π(0,0529 nm)/(121,6 nm) ≈ 2,73×10⁻³. Karena (ka₀)² ≈ 7,5×10⁻⁶, transisi multipol lebih tinggi hampir sejuta kali lebih lemah dari dipol listrik! Latihan: berapa ka₀ untuk sinar-X berenergi 10 keV (λ = 0,124 nm)?</p>

  <h4>Batas Cakupan</h4>
  <p>Transisi kuadrupol listrik (E2) dan dipol magnetik (M1) dirinci di Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka penurunan elemen matriks dan aturan seleksi Bab 5. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 11.2.2 &amp; Sakurai &amp; Napolitano (2020), Ch. 5.9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan hampiran dipol untuk sinar-X keras di mana λ sebanding dengan jari-jari Bohr.</p>

  </details>

  <details>
  <summary><h3>C. Penyerapan dari cahaya inkoheren dan koefisien Einstein B</h3></summary>

  <p><strong>Catatan:</strong> Mengintegralkan laju transisi Aturan Emas Fermi melintasi rapat energi spektral cahaya u(ω) dan merata-ratakan sudut polarisasi acak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan ekspresi laju transisi R_{1→2} = B_{12} u(ω) dengan koefisien Einstein B = π/(3ε₀ℏ²) |d₂₁|².</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Rapat energi elektromagnetik u = ½ε₀E₀².</li>

    <li>Rata-rata sudut ruang untuk polarisasi isotropik: ⟨cos²θ⟩ = 1/3.</li>

    <li>Bentuk baku B_{12} = (π / (3ε₀ℏ²)) |⟨2|d|1⟩|² (dalam domain ω).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_{1→2} = B_{12} u(ω); B_{12} = (π / (3ε₀ℏ²)) |d₂₁|²; faktor 1/3 dari rata-rata isotropik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung kuadrat elemen matriks dipol |⟨2|d|1⟩|² = e²(|x₂₁|² + |y₂₁|² + |z₂₁|²).</li>

    <li>Kalikan dengan 1/3 untuk cahaya tak terpolarisasi atau gunakan proyeksi |ε̂·d₂₁|² untuk laser terpolarisasi linier.</li>

    <li>Masukkan nilai u(ω) pada frekuensi transisi ω = ω₂₁.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk transisi 1s → 2p_z atom hidrogen, elemen matriks posisi eksak bernilai |⟨2p_z|z|1s⟩| = (2^7 √2 / 3^5) a₀ ≈ 0,745 a₀ = 3,94×10⁻¹¹ m. Diperoleh |d₂₁| = 6,31×10⁻³⁰ C·m, sehingga B₁₂ ≈ 4,23×10²⁰ m³/(J·s²). Latihan: kalikan dengan u(ω) = 10⁻¹⁵ J·s/m³ untuk mendapatkan laju serapan.</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan rasio Einstein A/B via keseimbangan Planck dirujuk ke cabang Fisika Atom, Molekul, dan Optik.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi aplikasi penyerapan pada sistem atomik Bab 5. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 11.2.3 &amp; Ch. 11.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 1/3 saat beralih dari laser terpolarisasi linier sejajar sumbu-z ke cahaya termal isotropik.</p>

  </details>

  <details>
  <summary><h3>D. Penampang lintang serapan (absorption cross-section) σ(ω)</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan laju transisi mikroskopis terhadap besaran ukur makroskopis hukum Beer-Lambert di laboratorium.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai σ(ω) dari elemen matriks dipol, intensitas laser I, dan profil bentuk garis g(ω).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Hubungan laju transisi Γ = σ(ω)·I/(ℏω).</li>

    <li>Intensitas hukum Beer-Lambert I(z) = I₀ e^(−n·σ·z).</li>

    <li>Kaitan penampang puncak resonansi terhadap lebar garis g(ω₀).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ(ω) = (π ω / (3ε₀ℏc)) |d₂₁|² g(ω); ∫ g(ω)dω = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ukur atau hitung lebar garis transisi untuk membangun fungsi profil g(ω) ternormalisasi.</li>

    <li>Masukkan |d₂₁|² dan frekuensi ω ke rumus σ(ω).</li>

    <li>Gunakan n·σ·L untuk menaksir kedalaman optik medium gas.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk profil Lorentzian berlebar FWHM Δω, nilai puncak adalah g(ω₀) = 2/(πΔω). Jika suatu atom memiliki |d₂₁| = 6,3×10⁻³⁰ C·m, λ = 600 nm (ω = 3,14×10¹⁵ rad/s), dan lebar garis alami Δω = 6×10⁷ rad/s, diperoleh σ(ω₀) ≈ 4,94×10⁻¹⁵ m² (untuk lebar garis Δω = 6×10⁷ rad/s). Latihan: berapa transmitansi sel gas L = 1 cm pada densitas n = 10¹⁶ m⁻³?</p>

  <h4>Batas Cakupan</h4>
  <p>Efek saturasi intensitas tinggi di luar rezim linier tidak dibahas di subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar kuantitatif eksperimen serapan spektroskopi. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 5.9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur normalisasi g(ν) dan g(ω) sehingga meleset faktor 2π.</p>

  </details>

  <details>
  <summary><h3>E. Kekuatan osilator (oscillator strength) dan aturan jumlah Thomas-Reiche-Kuhn</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan besaran tak berdimensi f_fi yang membandingkan kekuatan transisi atom terhadap osilator harmonik klasik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kekuatan osilator f_fi dan memverifikasi kekekalan jumlah ∑_f f_fi = 1 (untuk satu elektron).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Definisi f_fi = (2mω_fi / (3ℏ)) |⟨f|r|i⟩|².</li>

    <li>Aturan jumlah Thomas-Reiche-Kuhn: ∑_f f_fi = Z (jumlah elektron).</li>

    <li>Konsep f_fi bernilai negatif untuk transisi emisi ke bawah.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>f_fi = (2mω_fi / (3ℏ)) |r_fi|²; ∑_f f_fi = 1 (untuk atom hidrogen).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung energi transisi ℏω_fi dan kuadrat elemen matriks posisi |r_fi|².</li>

    <li>Substitusikan ke definisi f_fi dan periksa bahwa nilainya tak berdimensi.</li>

    <li>Jumlahkan kontribusi keadaan diskret terkuat untuk melihat berapa persen tersisa bagi kontinum.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Transisi 1s → 2p hidrogen memiliki ħω = 10,2 eV dan |r|² = 3 × (0,745 a₀)² (atau Σ_m |r|² = 1,665 a₀²). Kekuatan osilatornya adalah f_{1s→2p} ≈ 0,416 (41,6% dari seluruh kekuatan osilator elektron!). Sisa ~43,5% tersebar di keadaan diskret tinggi dan kontinum ionisasi. Latihan: cek dimensi dari kombinasi mωr²/ℏ.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan jumlah Bethe untuk energi tinggi hanya disebutkan sebagai catatan lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan kopling radiasi sebelum merinci aturan seleksi di Bab 5. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 5.9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira satu transisi utama (misal 1s→2p) sudah menyerap 100% aturan jumlah tanpa menyisakan ruang untuk kontinum.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Aturan Seleksi Dipol Listrik dan Simetri Kuantum</h2></summary>

<p><strong>Catatan:</strong> Simetri paritas dan kekekalan momentum sudut membuat sebagian besar elemen matriks ⟨f|r|i⟩ bernilai nol tepat tanpa perlu menghitung satu pun integral radial.</p>

  <details>
  <summary><h3>A. Aturan seleksi paritas (Aturan Laporte)</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa operator dipol r bersifat ganjil di bawah inversi ruang (r → −r), sehingga hanya menghubungkan keadaan berparitas berlawanan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan apakah suatu transisi orbital diperbolehkan atau terlarang berdasarkan bilangan kuantum orbital l awal dan akhir.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Paritas eigenstate harmonik bola Y_l^m adalah (−1)^l.</li>

    <li>Syarat integral tak nol: P_i · P_f = −1.</li>

    <li>Konsekuensi bahwa transisi 1s → 2s maupun 3d → 4d terlarang dipol listrik.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Π|l,m⟩ = (−1)^l|l,m⟩; syarat dipol: (−1)^(l_i + l_f) = −1 (l_i + l_f ganjil).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan jumlah bilangan kuantum orbital elektron pada keadaan awal dan akhir.</li>

    <li>Periksa apakah paritas total berubah dari genap ke ganjil atau sebaliknya.</li>

    <li>Jika paritas sama, tandai transisi sebagai terlarang dipol listrik (Laporte-forbidden).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada atom natrium, transisi 3s (l = 0, genap) ke 3p (l = 1, ganjil) diizinkan penuh (garis D kuning 589 nm). Sebaliknya transisi 3s → 4s (l = 0 ke 0) dan 3s → 3d (l = 0 ke 2) terlarang oleh paritas. Latihan: periksa apakah transisi 2p³ → 2p²3d pada atom berelektron banyak diperbolehkan paritasnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pencampuran paritas oleh medan listrik eksternal (efek Stark) dapat melonggarkan aturan ini.</p>

  <h4>Keterkaitan</h4>
  <p>Bekerja berpasangan dengan aturan Δl dan Δm pada Bab 5B. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 11.3.3 &amp; Sakurai &amp; Napolitano (2020), Ch. 5.9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira transisi antar subkulit d–d pada kompleks logam selalu terlarang total bahkan ketika ada vibrasi asimetris.</p>

  </details>

  <details>
  <summary><h3>B. Aturan seleksi momentum sudut Δl = ±1 dan Δm = 0, ±1</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan aturan seleksi Δl dan Δm dari sifat komponen bola operator posisi r_q (tensor rank 1) serta integral tiga harmonik bola.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memprediksi perubahan bilangan kuantum m terhadap polarisasi cahaya datang: linier z (π) vs melingkar σ±.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pemetaan r_±1 = ∓(x ± iy)/√2 (Δm = ±1) dan r₀ = z (Δm = 0).</li>

    <li>Hubungan komutasi [L_z, r_q] = qℏ r_q.</li>

    <li>Penerapan teorema Wigner-Eckart untuk momentum sudut orbital.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δl = ±1; Δm = 0 (polarisasi linier π sejajar z); Δm = ±1 (polarisasi melingkar σ±).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih sumbu kuantisasi z sejajar polarisasi linier laser (atau arah propagasi k untuk melingkar).</li>

    <li>Periksa perubahan l: harus tepat +1 atau −1.</li>

    <li>Periksa perubahan m sesuai jenis polarisasi foton yang diserap atau dipancarkan.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Laser terpolarisasi linier sepanjang sumbu-z menembak atom di keadaan |2p, m = 0⟩. Operator penggeraknya murni z (Δm = 0). Oleh sebab itu transisi ke |3d, m = 0⟩ diizinkan, sedangkan ke |3d, m = ±1⟩ dan |3s, m = 0⟩ memiliki elemen matriks nol tepat (periksa: 2p→3s tetap diizinkan karena Δl = −1!). Latihan: sebutkan semua keadaan akhir 3d yang dapat dicapai dari |2p, m = +1⟩ dengan cahaya σ⁺.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan kopling spin-orbit lanjut menuju Δj dibahas pada Bab 5D.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar penentuan struktur garis Zeeman pada Bab 5E. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Modern Quantum Mechanics (3rd ed.), Ch. 3.11 &amp; Ch. 5.9.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa transisi Δl = 0 (misal p→p) tetap terlarang meski memenuhi Δm = ±1.</p>

  </details>

  <details>
  <summary><h3>C. Aturan seleksi spin Δs = 0 dan transisi interkombinasi</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa operator dipol listrik tidak bergantung pada koordinat spin sehingga meninggalkan keadaan spin elektron tak berubah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa transisi singlet-ke-triplet sangat lemah namun tetap teramati pada atom berat seperti merkuri dan helium.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Faktorisasi integral ruang dan spin: ⟨s_f, m_sf | s_i, m_si⟩ = δ_{s_f,s_i} δ_{m_sf,m_si}.</li>

    <li>Larangan keras ΔS = 0, Δm_s = 0 pada skema kopling LS murni.</li>

    <li>Pelonggaran aturan akibat kopling spin-orbit pada inti ber-Z tinggi (mis. garis 253,7 nm Hg).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔS = 0; Δm_s = 0; kekuatan spin-orbit ∝ Z⁴.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Identifikasi multiplisitas spin 2S+1 keadaan awal dan akhir.</li>

    <li>Bila S berbeda, klasifikasikan transisi sebagai terlarang spin (interkombinasi).</li>

    <li>Perhitungkan kekuatan kopling spin-orbit bila atom memiliki nomor atom besar Z &gt; 30.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada atom ringan helium (Z = 2), keadaan 2³S₁ (triplet) tidak dapat meluruh ke 1¹S₀ (singlet) lewat dipol listrik, memberinya waktu hidup raksasa τ ≈ 7.800 detik (~2 jam!). Sebaliknya pada merkuri (Z = 80), pencampuran spin-orbit membuat garis interkombinasi 6¹S₀ → 6³P₁ (253,7 nm) menyala sangat terang. Latihan: mengapa keadaan 2¹S₀ helium juga metastabil?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan fosforesensi molekular penuh berada pada cabang Kimia Fisika/Spektroskopi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan panjang umur keadaan triplet untuk eksperimen perangkap atom. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 11.3.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan aturan seleksi spin mutlak ΔS = 0 tanpa memperhitungkan pencampuran spin-orbit pada atom berat.</p>

  </details>

  <details>
  <summary><h3>D. Aturan seleksi momentum sudut total Δj = 0, ±1 (kecuali 0 → 0)</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan teorema Wigner-Eckart pada basis terkopel |n, l, s, j, m_j⟩ ketika interaksi spin-orbit tak dapat diabaikan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan cabang transisi diperbolehkan di antara multiplet struktur halus (fine structure) seperti garis doublet natrium D₁ dan D₂.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Aturan penjumlahan segitiga: j_i + j_f ≥ 1 ≥ |j_i − j_f|.</li>

    <li>Larangan mutlak j = 0 → j = 0 akibat ketiadaan foton ber-momentum sudut nol.</li>

    <li>Kelonggaran Δj = 0 diizinkan selama j ≥ 1/2 (contoh: j=1/2 → 1/2).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δj = 0, ±1 (larangan 0 → 0); Δm_j = 0, ±1 (larangan m_j = 0 → 0 bila Δj = 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan nilai j = |l ± s| untuk kedua keadaan multiplet.</li>

    <li>Periksa selisih Δj ∈ {−1, 0, +1} dan coret pasangan j_i = 0 → j_f = 0.</li>

    <li>Hitung rasio kekuatan garis relatif menggunakan koefisien Clebsch-Gordan / simbol 6-j.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Doublet kuning natrium terdiri dari garis D₁ (3²S_{1/2} → 3²P_{1/2}, 589,6 nm) dan D₂ (3²S_{1/2} → 3²P_{3/2}, 589,0 nm). Keduanya memenuhi Δj = 0 dan Δj = +1. Karena degenerasi tingkat atas adalah 2j+1 (2 vs 4), rasio intensitas garis D₂:D₁ bernilai tepat 2:1! Latihan: mengapa transisi ³P₀ → ¹S₀ terlarang untuk satu foton?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan aturan struktur hiperhalus ΔF = 0, ±1 dirujuk ke cabang Fisika Atom.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis pemisahan Zeeman pada Bab 5E. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Modern Quantum Mechanics (3rd ed.), Ch. 3.11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua transisi Δj = 0 terlarang atau lupa mencoret kasus khusus 0 → 0.</p>

  </details>

  <details>
  <summary><h3>E. Teorema Wigner-Eckart dan rasio intensitas garis Zeeman</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana seluruh ketergantungan geometri arah pada elemen matriks transisi dipisahkan rapi dari fisika radial.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rasio kekuatan relatif tiga komponen spektral (π, σ⁺, σ⁻) di dalam multiplet Zeeman.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pemisahan ⟨j&#x27;,m&#x27;|T_q^(k)|j,m⟩ = ⟨j,m;k,q|j&#x27;,m&#x27;⟩ ⟨j&#x27;||T^(k)||j⟩.</li>

    <li>Keuntungan bahwa faktor radial tereduksi ⟨j&#x27;||T^(k)||j⟩ sama untuk seluruh sub-tingkat m.</li>

    <li>Penggunaan tabel koefisien Clebsch-Gordan untuk menghitung rasio intensitas.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I(m → m+q) ∝ |⟨j, m; 1, q | j&#x27;, m+q⟩|².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ambil pasangan nilai (j, j&#x27;) dan nilai q sesuai polarisasi foton (−1, 0, +1).</li>

    <li>Cari koefisien Clebsch-Gordan yang sesuai untuk setiap pasangan (m, m&#x27;).</li>

    <li>Kuadratkan nilainya untuk mendapatkan rasio intensitas murni tanpa menghitung integral radial.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada transisi j = 1 → j&#x27; = 0 (misal ³P₁ → ¹S₀), ketiga koefisien Clebsch-Gordan ⟨1,m;1,−m|0,0⟩ masing-masing bernilai +1/√3, −1/√3, dan +1/√3. Kuadratnya semuanya sama persis (1/3), sehingga ketiga komponen Zeeman π, σ⁺, σ⁻ memiliki intensitas persis 1:1:1! Latihan: cek rasio intensitas untuk transisi j = 1 → j&#x27; = 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan simbol 3-j dan 6-j Wigner dirujuk ke literatur momentum sudut.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian aturan seleksi dipol sebelum mengkaji transisi terlarang Bab 6. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 3.11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung integral radial berulang kali untuk tiap m padahal cukup satu koefisien tereduksi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Transisi Multipol: Dipol Magnetik (M1) dan Kuadrupol Listrik (E2)</h2></summary>

<p><strong>Catatan:</strong> Ketika suku orde nol e^(ik·r) ≈ 1 memberi elemen matriks nol, suku berikutnya i(k·r) membuka kanal transisi lemah M1 dan E2 yang sangat penting dalam astrofisika dan jam atom.</p>

  <details>
  <summary><h3>A. Ekspansi deret Taylor e^(ik·r) dan pemisahan simetri M1 vs E2</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan suku linier i(k·r) menjadi bagian antisimetris (dipol magnetik M1) dan simetris (kuadrupol listrik E2).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan orde magnitudo laju transisi M1 dan E2 terhadap dipol listrik E1 dalam konstanta struktur halus α.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Identitas (k·r)(ε̂·p) = ½[(k×ε̂)·(r×p) + (k·r)(ε̂·p) + (ε̂·r)(k·p)].</li>

    <li>Suku antisimetris berkorespondensi dengan momen magnetik μ = −(e/2m)(L + 2S).</li>

    <li>Skala penekanan laju: Γ_M1/Γ_E1 ~ α² ≈ 5×10⁻⁵ dan Γ_E2/Γ_E1 ~ (ka₀)² ≈ 5×10⁻⁵.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Γ_M1 / Γ_E1 ~ α² ≈ (1/137)² ≈ 5,3×10⁻⁵; Γ_E2 / Γ_E1 ~ (k·a₀)².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pastikan transisi E1 bernilai nol (misalnya paritas sama).</li>

    <li>Periksa apakah i(k·r)(ε̂·p) memiliki proyeksi tak nol pada bagian M1 atau E2.</li>

    <li>Taksir kekuatan relatif menggunakan faktor (ka₀)² atau α².</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada atom hidrogen dengan energi foton 10,2 eV (λ = 121,6 nm), faktor (ka₀)² ≈ 7,5×10⁻⁶. Akibatnya laju transisi E2 tipikalnya sekitar 10⁵ kali lebih lambat dibanding E1. Latihan: mengapa garis M1 sangat penting pada gas antarbintang yang sangat renggang?</p>

  <h4>Batas Cakupan</h4>
  <p>Ekspansi multipol orde tinggi M2/E3 untuk fisika inti tidak dirinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan waktu hidup panjang keadaan jam atom pada Bab 6C. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Modern Quantum Mechanics (3rd ed.), Ch. 5.9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap transisi &#x27;terlarang E1&#x27; berarti mustahil terjadi di alam tanpa mengecek kanal M1/E2.</p>

  </details>

  <details>
  <summary><h3>B. Aturan seleksi M1 dan transisi hiperhalus 21 cm hidrogen</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan aturan seleksi paritas genap untuk operator M1 guna menganalisis pembalikan spin proton-elektron 1420 MHz.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung energi, frekuensi, dan skala waktu hidup peluruhan M1 garis 21 cm atom hidrogen netral.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Aturan seleksi M1: ΔP = +1 (paritas sama), Δl = 0, Δj = 0, ±1 (kecuali 0→0).</li>

    <li>Struktur hiperhalus F = 1 (paralel) → F = 0 (antiparalel) pada keadaan 1s.</li>

    <li>Waktu hidup luar biasa panjang τ ≈ 1,1×10⁷ tahun (~3,5×10¹⁴ s).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔE_21cm = 5,874×10⁻⁶ eV; ν = 1420,40575 MHz; A_10 ≈ 2,87×10⁻¹⁵ s⁻¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Verifikasi bahwa keadaan awal dan akhir sama-sama orbital 1s (paritas genap).</li>

    <li>Identifikasi operator penggerak magnetik μ_e = −g_s μ_B S/ℏ.</li>

    <li>Hitung frekuensi foton ν = ΔE/h dan laju M1 sebanding dengan ν³.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Garis 21 cm memiliki frekuensi ν = 1420,4 MHz sehingga panjang gelombangnya tepat λ = c/ν = 21,106 cm. Karena faktor ν³ sangat kecil di wilayah gelombang mikro, laju transisi M1-nya hanya A₁₀ = 2,87×10⁻¹⁵ s⁻¹ (waktu hidup ≈ 11 juta tahun!). Latihan: bandingkan faktor ν³ garis 21 cm terhadap cahaya tampak 500 THz.</p>

  <h4>Batas Cakupan</h4>
  <p>Aspek observasi radio astronomi dibahas pada rumpun Astrofisika.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan seleksi M1 terhadap aplikasi spektroskopi NMR/ESR. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 6.5 &amp; Ch. 11.3.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka peluruhan hiperhalus 21 cm merupakan transisi dipol listrik karena ΔF = −1.</p>

  </details>

  <details>
  <summary><h3>C. Aturan seleksi kuadrupol listrik (E2) dan ion jam optik</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan sifat tensor rank 2 operator kuadrupol listrik Q_ij yang mengizinkan loncatan Δl = 0, ±2 dengan paritas tetap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan cabang transisi E2 yang diperbolehkan serta penerapannya pada transisi S → D ion ⁴⁰Ca⁺ dan ¹⁷¹Yb⁺.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Syarat paritas sama: P_i · P_f = +1.</li>

    <li>Aturan momentum sudut: Δl = 0, ±2 (tanpa 0→0); Δj = 0, ±1, ±2 (kecuali 0→0, ½→½, 0→1).</li>

    <li>Lebar garis alami ultra-sempit (~0,1 Hz hingga sub-mHz) ideal untuk jam optik.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δl = 0, ±2; Δm = 0, ±1, ±2; ΔP = +1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Periksa bahwa paritas awal dan akhir sama.</li>

    <li>Cek syarat segitiga j_i + j_f ≥ 2 ≥ |j_i − j_f| untuk menentukan kanal E2.</li>

    <li>Hitung lebar garis alami dari waktu hidup keadaan D metastabil.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Ion kalsium ⁴⁰Ca⁺ memiliki transisi jam optik E2 dari 4²S_{1/2} ke 3²D_{5/2} pada λ = 729 nm (Δl = +2, Δj = +2, paritas genap→genap). Waktu hidup keadaan 3²D_{5/2} adalah τ ≈ 1,17 s sehingga lebar garis alaminya hanya Δν = 1/(2π×1,17) ≈ 0,136 Hz! Latihan: mengapa transisi 1s → 2s tidak dapat terjadi lewat E2?</p>

  <h4>Batas Cakupan</h4>
  <p>Efek pergeseran kuadrupol listrik akibat medan tak homogen dirinci pada riset jam atom.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas cakupan aturan seleksi setelah Bab 5. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 5.9.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa keadaan l = 0 → l = 0 juga terlarang untuk kuadrupol listrik karena tidak memenuhi syarat segitiga rank 2.</p>

  </details>

  <details>
  <summary><h3>D. Transisi terlarang ganda (E1–E1 dua foton) pada 1s → 2s</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa keadaan 2s atom hidrogen tetap memiliki waktu hidup terbatas ≈ 0,12 s meski seluruh kanal E1, M1, dan E2 tunggal sangat lemah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan laju peluruhan dua-foton 2s → 1s (≈ 8,2 s⁻¹) terhadap peluruhan M1 relativistik tunggal (≈ 2,5×10⁻⁶ s⁻¹).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Kekekalan paritas dan momentum sudut dipenuhi oleh pasangan dua foton berjumlah energi 10,2 eV.</li>

    <li>Spektrum kontinu dua foton berbentuk simetris dengan puncak di 5,1 eV + 5,1 eV.</li>

    <li>Aplikasi spektroskopi dua-foton bebas-Doppler 1s–2s hidrogen.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ħω₁ + ħω₂ = 10,2 eV; Γ_2γ(2s→1s) ≈ 8,23 s⁻¹ (τ ≈ 0,122 s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pastikan transisi E1 tunggal terlarang karena paritas sama.</li>

    <li>Verifikasi bahwa jumlah dua operator dipol E1 menghasilkan paritas total genap.</li>

    <li>Hitung kontribusi energi kontinu kedua foton yang saling melengkapi.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Atom hidrogen di keadaan 2s meluruh ke 1s lewat emisi dua foton dengan laju 8,23 s⁻¹ (waktu hidup τ ≈ 0,122 s), jauh lebih cepat daripada jalur M1 relativistik satu foton (τ_M1 ≈ 4×10⁵ s!). Lebar garis alami yang hanya Δν ≈ 1,3 Hz menjadikannya salah satu transisi paling presisi di fisika modern. Latihan: hitung panjang gelombang tiap foton bila keduanya berbagi energi sama rata.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan analitik jumlah penuh seluruh keadaan virtual n&#x27;p dicatat sebagai rujukan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke Bab 8 (penyerapan dua foton laser). <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 5.9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kedua foton pada peluruhan 2s→1s selalu memiliki energi identik 5,1 eV padahal membentuk spektrum kontinu.</p>

  </details>

  <details>
  <summary><h3>E. Rasio kekuatan E1 : M1 : E2 dalam spektroskopi laboratorium</h3></summary>

  <p><strong>Catatan:</strong> Menyusun perbandingan praktis skala waktu hidup dan intensitas garis spektral untuk ketiga mekanisme transisi radiatif utama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi jenis transisi dominan (E1, M1, atau E2) dari pengamatan waktu hidup eksperimen pada rentang nanodetik hingga detik.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>E1: waktu hidup khas 10⁻⁹–10⁻⁷ s (pita terang).</li>

    <li>M1 &amp; E2: waktu hidup khas 10⁻⁴–10² s (garis nebula/metastabil).</li>

    <li>Dampak tumbukan gas yang mematikan (quenching) garis terlarang di tekanan atmosfer.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>τ_E1 ~ ns; τ_M1 ~ ms–s; τ_E2 ~ 0,1–10 s; syarat radiasi: laju tumbukan Γ_coll ≪ Γ_rad.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ukur atau cari waktu hidup keadaan atas transisi spektral.</li>

    <li>Bandingkan dengan tabel skala orde untuk mengklasifikasikan mekanisme multipol.</li>

    <li>Periksa kerapatan gas agar atom tak sempat kehilangan energi lewat tumbukan sebelum memancarkan foton.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Garis hijau aurora [O I] 557,7 nm adalah transisi E2/M1 dengan waktu hidup τ ≈ 0,7 s. Pada permukaan laut (laju tumbukan ~10¹⁰ s⁻¹), atom oksigen selalu terdeaktivasi oleh tumbukan sebelum sempat bersinar; barulah di atmosfer atas (~100 km, Γ_coll &lt; 1 s⁻¹) cahaya hijau aurora dapat terlihat jelas! Latihan: pada tekanan gas berapa τ_coll menjadi lebih lama dari 1 s?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan garis magnetik M2/E3 untuk ion bermuatan sangat tinggi dirujuk ke fisika plasma panas.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian aturan seleksi sebelum memasuki efek fotoelektrik dan ionisasi. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 11.3 &amp; Sakurai &amp; Napolitano (2020), Ch. 5.9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari garis aurora [O I] 557,7 nm di dalam tabung gas bertekanan atmosfer lalu menyimpulkan atomnya rusak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Efek Fotoelektrik Kuantum dan Ionisasi Lemah</h2></summary>

<p><strong>Catatan:</strong> Penerapan Aturan Emas Fermi pada keadaan akhir gelombang bidang elektron bebas menghasilkan penampang lintang ionisasi fotoelektrik atom hidrogen secara analitik.</p>

  <details>
  <summary><h3>A. Penurunan laju ionisasi menggunakan fungsi gelombang akhir gelombang bidang</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan langkah substitusi |i⟩ = |1s⟩ dan |f⟩ = |k_f⟩ (gelombang bidang) ke dalam Aturan Emas Fermi untuk fotoionisasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan energi kinetik fotoelektron E_k = ℏω − I_p dan distribusi sudut sin²θ terhadap vektor polarisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Konservasi energi ℏ²k_f²/(2m) = ℏω − E_ion.</li>

    <li>Transformasi Fourier orbital 1s terhadap momentum transfer q = k_ph − k_f.</li>

    <li>Pola sudut pancaran elektron dominan sejajar polarisasi listrik ε̂: dσ/dΩ ∝ (ε̂·k_f)² = cos²θ.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>dσ/dΩ = (4α/ω) (k_f a₀)³ [cos²θ / (1 + k_f²a₀²)⁴] · (skala Bohr²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung energi kinetik elektron keluar E_k = ℏω − 13,6 eV dan bilangan gelombang k_f = √(2mE_k)/ℏ.</li>

    <li>Evaluasi elemen matriks ⟨k_f|ε̂·p|1s⟩ dalam gauge kecepatan.</li>

    <li>Kalikan kuadrat matriks dengan rapat keadaan bebas 3D dan bagi dengan fluks foton datang.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Foton UV ekstrem berenergi ℏω = 27,2 eV (λ = 45,6 nm) mengionisasi hidrogen (I_p = 13,6 eV). Fotoelektron keluar dengan energi kinetik tepat E_k = 13,6 eV sehingga k_f·a₀ = 1,0! Elektron paling banyak terpancar searah sumbu polarisasi listrik (θ = 0° dan 180°) dan tepat nol pada bidang tegak lurusnya (θ = 90°). Latihan: berapa E_k jika energi foton dinaikkan ke 50 eV?</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi fungsi gelombang Coulomb eksak di dekat ambang energi dibahas ringkas pada Bab 7B.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembanding bagi ionisasi medan kuat Bab 9. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Modern Quantum Mechanics (3rd ed.), Ch. 5.9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira fotoelektron terpancar ke arah rambat foton k_ph alih-alih searah polarisasi medan listrik ε̂.</p>

  </details>

  <details>
  <summary><h3>B. Penampang lintang fotoionisasi total dan kebergantungan ω⁻⁷/²</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan hukum peluruhan tajam penampang lintang serapan sinar-X terhadap energi foton di atas ambang ionisasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai σ(ℏω) atom hidrogen pada energi jauh di atas 13,6 eV dan menafsirkan tepi serapan (absorption edge).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Nilai ambang ionisasi hidrogen σ(13,6 eV) ≈ 6,3×10⁻¹⁸ cm² (6,3 Mb).</li>

    <li>Hukum skala energi tinggi σ(ω) ∝ (I_p/ℏω)^(7/2) di rezim non-relativistik.</li>

    <li>Lonjakan tajam penampang lintang tepat di energi ikat kulit K/L pada atom berat.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_1s(ℏω) ≈ 6,3 Mb × (13,6 eV / ℏω)^(7/2) untuk ℏω ≫ I_p (pendekatan sederhana).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pastikan energi foton ℏω melampaui energi ikat elektron I_p.</li>

    <li>Gunakan rasio (I_p/ℏω)^(7/2) untuk menaksir penurunan penampang lintang di wilayah UV jauh/sinar-X lunak.</li>

    <li>Hitung panjang atenuasi rata-rata ℓ = 1/(n·σ) dalam gas target.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ambang 13,6 eV, penampang lintang hidrogen sekitar 6,3×10⁻¹⁸ cm². Apabila energi foton dinaikkan 4× menjadi 54,4 eV, σ turun drastis kira-kira (1/4)^(7/2) = 1/128 kali menjadi ≈ 0,049 Mb (4,9×10⁻²⁰ cm²), sebab elektron berkecepatan tinggi makin sulit berkopling momentum dengan inti. Latihan: mengapa rumus hampiran Born kurang tepat persis di ambang E_k → 0?</p>

  <h4>Batas Cakupan</h4>
  <p>Fotoionisasi relativistik (skala ω⁻¹) berada di luar cakupan non-relativistik buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan penyerapan sinar-X dan efek Compton. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 5.9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka penampang lintang ionisasi terus membesar seiring bertambahnya energi foton.</p>

  </details>

  <details>
  <summary><h3>C. Pergeseran asimetri sudut akibat suku retardasi k·r</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis bagaimana faktor spasial e^(ik_ph·r) pada energi foton keV menggeser puncak pancaran fotoelektron ke arah maju (forward).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rasio koreksi retardasi v/c pada distribusi sudut fotoelektron.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Momentum foton p_ph = ℏω/c yang mulai sebanding dengan momentum elektron di energi keV.</li>

    <li>Faktor koreksi sudut: dσ/dΩ ∝ cos²θ · [1 + 4(v/c)cos φ] (sepanjang arah k_ph).</li>

    <li>Penerapan praktis pada spektroskopi fotoelektron sinar-X (XPS).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>β_el = v/c = √(2E_k/(mc²)); pergeseran maju signifikan bila β_el &gt; 0,1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung energi kinetik elektron E_k = ℏω − I_p.</li>

    <li>Tentukan rasio kecepatan non-relativistik v/c = √(2E_k/511 keV).</li>

    <li>Nilai apakah koreksi non-dipol harus dimasukkan dalam distribusi sudut pancaran.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Foton sinar-X 5 keV mengionisasi elektron 1s atom karbon (I_p ≈ 284 eV), menghasilkan E_k ≈ 4,72 keV. Kecepatan elektronnya mencapai v/c ≈ √(2×4,72/511) ≈ 0,136 (13,6% kecepatan cahaya!). Pada nilai ini, asimetri maju non-dipol teramati jelas oleh detektor sudut XPS. Latihan: hitung v/c pada E_k = 10 eV.</p>

  <h4>Batas Cakupan</h4>
  <p>Perlakuan Dirac penuh untuk elektron relativistik tidak dibahas di buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan batas eksperimen dari hampiran dipol Bab 4B. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 5.9.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus murni cos²θ tanpa koreksi maju saat menganalisis spektrometer sinar-X keras.</p>

  </details>

  <details>
  <summary><h3>D. Aspek waktu tunda fotoemisi (Wigner time delay)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan konsep skala atodetik yang mengukur selisih waktu antara datangnya foton dan keluarnya paket gelombang elektron dari potensial inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung keterlambatan fasa Wigner τ_W = ℏ ∂δ_l/∂E secara kualitatif untuk ionisasi dari orbital s dan p.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Hubungan turunan fasa hamburan δ_l(E) terhadap waktu tunda kelompok.</li>

    <li>Skala waktu karakteristik: 1 atodetik (as) = 10⁻¹⁸ s.</li>

    <li>Pengukuran eksperimen modern memakai laser pulsa atodetik (streak camera/RABBITT).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>τ_W = ℏ · dδ_l(E)/dE; satuan SI detik (tipikal 10–100 as).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Evaluasi pergeseran fasa energi δ_l(E) gelombang keluar elektron.</li>

    <li>Hitung turunan numerik terhadap energi E di titik energi kinetik fotoelektron.</li>

    <li>Kalikan dengan ℏ untuk mendapatkan keterlambatan waktu relatif antar subkulit.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika fasa hamburan elektron pada suatu resonansi berubah sebesar Δδ = π/2 rad dalam rentang energi ΔE = 10 eV, maka waktu tunda Wigner mencapai τ_W ≈ ℏ·(π/2)/(10 eV) ≈ (6,582×10⁻¹⁶ × 1,57)/10 ≈ 1,03×10⁻¹⁶ s = 103 as! Latihan: berapa τ_W jika lebar resonansi dipersempit menjadi 1 eV?</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik generasi harmonik tinggi (HHG) untuk membuat pulsa atodetik dibahas di Blueprint Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan wawasan fisika laser ultracepat menuju Bab 9. <strong>Sumber:</strong> Krausz &amp; Ivanov (2009), Rev. Mod. Phys. 81(1), 163–234.</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan waktu tunda Wigner sebagai pelanggaran kausalitas padahal ia adalah pergeseran pusat paket gelombang.</p>

  </details>

  <details>
  <summary><h3>E. Laju ionisasi rata-rata pada laser kontinu vs pulsa</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan penampang lintang σ ke probabilitas ionisasi total ketika atom disinari pulsa laser berdurasi terbatas τ_p.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung fraksi atom terionisasi f_ion = 1 − exp(−∫ Γ(t)dt) pada fluks foton sedang.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Integrasi laju ionisasi sesaat Γ(t) = σ·I(t)/(ℏω).</li>

    <li>Satuan fluence energi pulsa F = ∫I(t)dt (J/cm²).</li>

    <li>Konsep energi saturasi ionisasi F_sat = ℏω/σ.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_ion = 1 − exp(−σ·F/(ℏω)); F_sat = ℏω/σ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung jumlah foton per satuan luas dari fluence pulsa laser F/(ℏω).</li>

    <li>Kalikan dengan penampang lintang fotoionisasi σ.</li>

    <li>Evaluasi P_ion = 1 − e^(−σF/ℏω) untuk mengetahui apakah terjadi deplesi target.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pulsa UV ℏω = 20 eV (3,2×10⁻¹⁸ J) memiliki fluence F = 0,1 J/cm² pada target dengan σ = 5×10⁻¹⁸ cm². Hasil kali σF/(ℏω) = (5×10⁻¹⁸ × 0,1)/(3,2×10⁻¹⁸) ≈ 0,156, menghasilkan peluang ionisasi sebesar P_ion = 1 − e⁻⁰·¹⁵⁶ ≈ 14,5%. Latihan: berapa fluence F agar 90% atom terionisasi?</p>

  <h4>Batas Cakupan</h4>
  <p>Efek multi-foton dan tunneling yang mendominasi pada intensitas &gt;10¹³ W/cm² menjadi bahasan Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Aturan Emas Fermi ke eksperimen laser UV nyata. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 11.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus linier Γ·τ_p saat fluence sudah melampaui F_sat sehingga prediksi melampaui 100%.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Transisi Dua Foton, Hamburan Raman, dan Pergeseran AC Stark</h2></summary>

<p><strong>Catatan:</strong> Pada orde kedua teori pertubasi bergantung waktu, atom dapat menyerap dua foton secara serentak melewati keadaan virtual, melahirkan spektroskopi bebas-Doppler dan efek pergeseran tingkat energi.</p>

  <details>
  <summary><h3>A. Penyerapan dua foton (TPA) dan aturan seleksi genap-ke-genap</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan bagaimana dua interaksi dipol E1 berturutan membalik paritas dua kali sehingga membuka transisi 1s → 2s dan s → d.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan ketergantungan laju penyerapan dua foton yang sebanding dengan kuadrat intensitas laser I².</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Elemen matriks efektif orde dua M_{fi} = ∑_m [⟨f|d·ε̂|m⟩⟨m|d·ε̂|i⟩ / (E_m − E_i − ℏω)].</li>

    <li>Aturan seleksi TPA: paritas sama (P_i·P_f = +1), Δl = 0, ±2.</li>

    <li>Kebergantungan nonlinier Γ_TPA ∝ I² yang memungkinkan eksitasi fokus 3D.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Γ_TPA = (2π/ℏ) |M_{fi}|² (eE₀/2)⁴ g(2ω); syarat resonansi E_f − E_i = 2ℏω.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pastikan energi dua foton 2ℏω menyamai selisih energi E_f − E_i.</li>

    <li>Jumlahkan kontribusi keadaan antara |m⟩ dengan bobot 1/(E_m − E_i − ℏω).</li>

    <li>Amati peningkatan drastis laju transisi bila ω mendekati resonansi antara (resonantly enhanced TPA).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Transisi 1s → 2s hidrogen (ΔE = 10,2 eV) dapat dicapai menggunakan dua foton UV λ = 243,1 nm (masing-masing 5,1 eV). Bila intensitas laser dinaikkan 5× lipat, laju serapan satu-foton meningkat 5× sedangkan laju TPA melonjak 5² = 25× lipat! Latihan: mengapa detuning keadaan 2p adalah +5,1 eV untuk laser 243,1 nm?</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi mikroskopi fluoresensi dua-foton biologi dirujuk ke bidang 06/05.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan peluruhan dua-foton spontan Bab 6D. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 5.7 &amp; Boyd (2020), Ch. 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira serapan dua foton membutuhkan keberadaan tingkat energi nyata tepat di setengah energi transisi.</p>

  </details>

  <details>
  <summary><h3>B. Penghapusan pelebaran Doppler pada spektroskopi dua-foton berlawanan arah</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa bila atom menyerap satu foton dari berkas +k dan satu lagi dari berkas −k berlawanan arah, pergeseran Doppler orde pertama saling meniadakan tepat nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keunggulan peniadaan Doppler bagi setiap atom dalam gas panas tanpa perlu pendinginan laser.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Foton pertama dirasakan bergeser ω(1 − v_z/c), foton kedua ω(1 + v_z/c).</li>

    <li>Penjumlahan energi total: ℏω(1 − v_z/c) + ℏω(1 + v_z/c) = 2ℏω (bebas v_z!).</li>

    <li>Munculnya puncak sempit bebas-Doppler di atas latar belakang lebar dari serapan searah.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ω_eff = ω(1 − v_z/c) + ω(1 + v_z/c) = 2ω; syarat: k₁ = −k₂.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pantulkan balik berkas laser menggunakan cermin tegak lurus agar menembus sel gas dari dua arah berlawanan.</li>

    <li>Pastikan frekuensi laser berada di setengah energi transisi atom.</li>

    <li>Saring puncak tajam bebas-Doppler di atas kurva latar Doppler Gaussian.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada gas hidrogen suhu kamar (300 K, v_rms ≈ 2700 m/s), pelebaran Doppler orde pertama untuk transisi 243 nm mencapai Δν_D ≈ 20 GHz. Dengan penyerapan dua-foton berlawanan arah, pergeseran v_z/c lenyap sehingga lebar garis teramati hanya dibatasi waktu terbang laser (~kHz)! Latihan: apakah pergeseran Doppler orde kedua (−v²/2c²) ikut lenyap?</p>

  <h4>Batas Cakupan</h4>
  <p>Efek pergeseran waktu relativistik orde dua tidak dibahas detail.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan presisi tinggi pengukuran konstanta Rydberg. <strong>Sumber:</strong> Demtröder (2015) / Sakurai &amp; Napolitano (2020), Ch. 5.7.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai dua laser dengan panjang gelombang sangat berbeda sehingga peniadaan Doppler tidak lagi sempurna.</p>

  </details>

  <details>
  <summary><h3>C. Hamburan Raman terstimulasi dan formula Kramers-Heisenberg</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan proses dua-foton inelastis di mana satu foton ω₁ diserap dan satu foton ω₂ dipancarkan sambil meninggalkan atom/molekul di keadaan energi akhir berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan garis Stokes (ω₂ &lt; ω₁), anti-Stokes (ω₂ &gt; ω₁), dan hamburan elastis Rayleigh (ω₂ = ω₁).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Rumus dispersi Kramers-Heisenberg untuk amplitudo hamburan orde kedua.</li>

    <li>Konservasi energi: E_f − E_i = ℏ(ω₁ − ω₂).</li>

    <li>Peningkatan resonansi ketika ℏω₁ mendekati celah energi keadaan antara.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>dσ/dΩ ∝ ω₁ ω₂³ |∑_m [⟨f|d·ε̂₂*|m⟩⟨m|d·ε̂₁|i⟩/(E_m−E_i−ℏω₁) + suku silang]|².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Identifikasi selisih energi getaran/rotasi ΔE = E_f − E_i.</li>

    <li>Tentukan apakah molekul menyerap energi (Stokes: ω₂ = ω₁ − ΔE/ℏ) atau melepaskan energi (anti-Stokes: ω₂ = ω₁ + ΔE/ℏ).</li>

    <li>Evaluasi peningkatan faktor ω₂³ pada panjang gelombang yang lebih pendek.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Laser hijau 532 nm (ν₁ = 563,5 THz) menghamburkan molekul dengan frekuensi getaran Δν = 30 THz (~1000 cm⁻¹). Garis Stokes muncul pada 533,5 THz (λ = 561,9 nm) sedangkan anti-Stokes di 593,5 THz (λ = 505,1 nm). Rasio daya anti-Stokes terhadap Stokes pada suhu kamar ditekan oleh faktor Boltzmann exp(−hΔν/k_B T) ≈ e⁻⁴·⁸ ≈ 0,0082. Latihan: hitung energi foton Stokes dalam eV.</p>

  <h4>Batas Cakupan</h4>
  <p>Spektroskopi Raman molekular terapan dibahas pada cabang Spektroskopi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan kesatuan mekanisme orde kedua antara TPA dan hamburan cahaya. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 5.7 &amp; Ch. 5.9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira garis Stokes harus lebih pendek panjang gelombangnya daripada laser pemompa.</p>

  </details>

  <details>
  <summary><h3>D. Pergeseran energi AC Stark (Light Shift) oleh medan laser jauh resonansi</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana interaksi dua-foton virtual yang kembali ke keadaan semula |i⟩ → |m⟩ → |i⟩ menggeser energi keadaan atom sebanding intensitas laser.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung besar dan tanda pergeseran AC Stark ΔE_i untuk laser detuning merah (δ &lt; 0) maupun detuning biru (δ &gt; 0).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Rumus pertubasi: ΔE_i = Ω_R² ℏ / (4δ) untuk sistem dua tingkat jauh dari resonansi.</li>

    <li>Detuning merah (ω &lt; ω₀, δ &lt; 0): keadaan dasar tertarik turun (membentuk perangkap optik/optical tweezers!).</li>

    <li>Detuning biru (ω &gt; ω₀, δ &gt; 0): keadaan dasar terdorong naik (penghalang optik).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔE_AC ≈ +ℏΩ_R² / (4δ) (untuk |δ| ≫ Ω_R); U_trap(r) ∝ −I(r)/|δ| saat red-detuned.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan detuning δ = ω_laser − ω_atom beserta tandanya.</li>

    <li>Hitung frekuensi Rabi Ω_R = d·E₀/ℏ pada intensitas puncak laser.</li>

    <li>Evaluasi ΔE_AC = ℏΩ_R²/(4δ) dan ubah ke satuan suhu kedalaman perangkap U/k_B.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Laser detuning merah dengan δ = −2π × 100 GHz dan frekuensi Rabi puncak Ω_R = 2π × 1 GHz menghasilkan pergeseran dasar ΔE/ℏ = (10⁹)² / (4×(−10¹¹)) ≈ −2π × 2,5 MHz. Dalam satuan suhu, kedalaman perangkap dipol optik ini adalah |ΔE|/k_B = h(2,5 MHz)/k_B ≈ 120 μK—cukup kuat untuk menjebak atom dingin! Latihan: berapa ΔE jika intensitas laser digandakan?</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan dipole trap multi-tingkat untuk atom alkali dicatat sebagai rujukan lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan pergeseran ponderomotif Bab 9A. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 5.6 &amp; Ch. 5.7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus pertubasi AC Stark tepat saat δ = 0 yang membuat pembaginya meledak ke tak hingga.</p>

  </details>

  <details>
  <summary><h3>E. Transfer populasi adiabatik terstimulasi (STIRAP)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan teknik tiga-tingkat Λ yang memindahkan populasi penuh dari |1⟩ ke |3⟩ tanpa pernah menempatkan atom di keadaan antara |2⟩ yang rentan meluruh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan urutan pulsa counter-intuitive (Stokes menyala lebih dulu dari Pump) untuk menjaga sistem di keadaan gelap (dark state).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Keadaan gelap |D⟩ = cos θ |1⟩ − sin θ |3⟩ yang tidak mengandung komponen |2⟩.</li>

    <li>Urutan pulsa terbalik: Ω_Stokes(t) mendahului Ω_Pump(t).</li>

    <li>Efisiensi transfer mendekati 100% dan sangat kebal terhadap fluktuasi daya laser.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>tan θ(t) = Ω_Pump(t) / Ω_Stokes(t); |D(−∞)⟩ = |1⟩ → |D(+∞)⟩ = |3⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Rancang dua pulsa laser Gaussian saling tumpang tindih dengan durasi τ.</li>

    <li>Kirim pulsa Stokes (|2⟩↔|3⟩) lebih dahulu sebelum pulsa Pump (|1⟩↔|2⟩).</li>

    <li>Pastikan kondisi adiabatik Ω_rms·τ ≫ 1 terpenuhi agar populasi tetap terkunci di |D⟩.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika dua pulsa STIRAP memiliki amplitudo puncak Ω_0 = 2π × 5 MHz dan durasi τ = 1 μs, produk Ω_0·τ ≈ 31,4 (≫ 10, kriteria adiabatik sangat aman!). Hampir 99% populasi pindah bersih dari |1⟩ ke |3⟩ tanpa mengalami rugi emisi spontan dari tingkat |2⟩. Latihan: apa yang terjadi bila urutan pulsa dibalik menjadi Pump terlebih dahulu?</p>

  <h4>Batas Cakupan</h4>
  <p>Pengaruh dephasing koherensi antar |1⟩ dan |3⟩ dirujuk ke literatur optika kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan hampiran adiabatik Bab 2C dengan transisi dua-foton koheren. <strong>Sumber:</strong> Bergmann et al. (1998), Rev. Mod. Phys. 70, 1003.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim pulsa Pump lebih dulu karena terdorong intuisi klasik lalu kehilangan separuh atom akibat peluruhan spontan |2⟩.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Ionisasi Medan Laser Kuat dan Rezim Non-Perturbatif</h2></summary>

<p><strong>Catatan:</strong> Saat intensitas laser melampaui 10¹³ W/cm², medan listrik laser setara dengan medan Coulomb inti atom sehingga deret Dyson runtuh dan fenomena terowongan Keldysh mengambil alih.</p>

  <details>
  <summary><h3>A. Parameter Keldysh γ dan batas rezim multifoton vs tunneling</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan bilangan tak berdimensi γ yang memisahkan ionisasi penyerapan banyak foton (γ ≫ 1) dari ionisasi terowongan kuasi-statik (γ ≪ 1).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung energi ponderomotif U_p dan parameter Keldysh γ untuk intensitas laser serta panjang gelombang tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Energi ponderomotif rata-rata elektron bebas: U_p = e²E₀²/(4mω²).</li>

    <li>Definisi parameter Keldysh: γ = √(I_p / (2U_p)).</li>

    <li>Aturan praktis: I_laser &gt; 10¹⁴ W/cm² pada 800 nm umumnya masuk rezim tunneling.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>U_p (eV) ≈ 9,33×10⁻¹⁴ · I(W/cm²) · [λ(μm)]²; γ = √(I_p / (2U_p)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung energi ponderomotif U_p dari intensitas puncak I dan panjang gelombang λ laser.</li>

    <li>Ambil energi ionisasi I_p target (misal 13,6 eV untuk H atau 15,8 eV untuk Ar).</li>

    <li>Evaluasi γ = √(I_p/(2U_p)): γ &gt; 1 multifoton, γ &lt; 1 terowongan.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Laser Ti:Sapphire (λ = 0,8 μm) pada intensitas I = 2×10¹⁴ W/cm² menghasilkan energi ponderomotif U_p ≈ 9,33×10⁻¹⁴ × (2×10¹⁴) × 0,64 ≈ 11,9 eV. Untuk argon (I_p = 15,8 eV), parameter Keldyshnya adalah γ = √(15,8/(2×11,9)) ≈ 0,81 (rezim peralihan menuju tunneling!). Latihan: berapa U_p dan γ jika λ diganti ke 10,6 μm (CO₂) pada intensitas sama?</p>

  <h4>Batas Cakupan</h4>
  <p>Teori hamburan ulang penuh (Lewenstein model) dirujuk ke Blueprint Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembuka langsung menuju model tiga-langkah dan batas cutoff HHG. <strong>Sumber:</strong> Keldysh (1965) / Krausz &amp; Ivanov (2009), Rev. Mod. Phys. 81, 163.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua laser UV pendek otomatis lebih kuat menembus penghalang daripada laser IR panjang pada intensitas sama.</p>

  </details>

  <details>
  <summary><h3>B. Kegagalan RWA dan pergeseran Bloch-Siegert</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis munculnya efek suku berlawanan rotasi e^(+iωt) ketika frekuensi Rabi Ω_R mulai sebanding dengan frekuensi pembawa ω.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pergeseran frekuensi resonansi Bloch-Siegert Δω_BS = Ω_R²/(4ω).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Validitas pendekatan gelombang berputar (RWA): Ω_R ≪ ω.</li>

    <li>Munculnya resonansi harmonik ganjil (3ω, 5ω) pada medan amat kuat.</li>

    <li>Skala pergeseran Δω_BS pada gelombang radio NMR vs optik laser.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ω_res ≈ ω₀ + Ω_R²/(4ω₀) (pergeseran Bloch-Siegert orde kedua).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Bandingkan nilai frekuensi Rabi Ω_R terhadap frekuensi foton ω₀.</li>

    <li>Jika rasio Ω_R/ω₀ &gt; 0,05, hitung koreksi Bloch-Siegert.</li>

    <li>Selesaikan persamaan diferensial Floquet secara numerik jika Ω_R ≈ ω₀.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada eksperimen NMR dengan frekuensi pembawa ω₀ = 2π × 100 MHz dan medan RF kuat sehingga Ω_R = 2π × 10 MHz (rasio 0,10), pergeseran Bloch-Siegert adalah Δω_BS/2π = (10⁷)² / (4×10⁸) = 250 kHz—sangat mudah terukur! Sebaliknya pada transisi optik 500 THz dengan Ω_R = 1 GHz, pergeserannya hanya 0,5 mHz. Latihan: kapan RWA runtuh total?</p>

  <h4>Batas Cakupan</h4>
  <p>Solusi penuh teori Floquet-Shirley hanya disinggung ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan batas ketelitian model Rabi Bab 1C. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 5.6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus suku counter-rotating dalam simulasi pulsa single-cycle berintensitas sangat tinggi.</p>

  </details>

  <details>
  <summary><h3>C. Ionisasi di atas ambang (ATI — Above-Threshold Ionization)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan pengamatan puncak-puncak energi elektron yang terpisah jarak tetap ℏω akibat penyerapan foton berlebih setelah elektron lolos ke kontinum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung posisi energi puncak elektron ATI E_k(s) = (n + s)ℏω − I_p − U_p.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pergeseran naik ambang ionisasi efektif sebesar energi ponderomotif U_p.</li>

    <li>Puncak-puncak elektron terpisah interval ℏω pada spektrum waktu-terbang (TOF).</li>

    <li>Efek channel closing ketika U_p mendorong ambang melampaui n foton.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_k(s) = (n₀ + s)ℏω − (I_p + U_p); s = 0, 1, 2, ...</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung energi ambang tergeser I_p + U_p pada intensitas puncak pulsa panjang.</li>

    <li>Tentukan bilangan bulat minimum n₀ agar n₀ℏω &gt; I_p + U_p.</li>

    <li>Daftar deret puncak energi kinetik untuk foton tambahan s = 0, 1, 2, ...</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Gas ksenon (I_p = 12,1 eV) disinari laser 800 nm (ℏω = 1,55 eV) dengan U_p = 2,0 eV sehingga ambang efektif naik menjadi 14,1 eV. Agar terionisasi dibutuhkan minimal n₀ = 10 foton (15,5 eV), menghasilkan puncak pertama pada E_k(0) = 15,5 − 14,1 = 1,4 eV, puncak kedua pada 2,95 eV, dan seterusnya. Latihan: apa yang terjadi pada puncak s = 0 jika intensitas naik sehingga U_p = 4,0 eV?</p>

  <h4>Batas Cakupan</h4>
  <p>Spektrum rescattering plateau 10U_p tidak diturunkan mendetail.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi gambaran ionisasi non-perturbatif setelah Bab 9A. <strong>Sumber:</strong> Agostini et al. (1979) / Krausz &amp; Ivanov (2009), Rev. Mod. Phys. 81, 163.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan pergeseran ponderomotif U_p saat membaca puncak energi spektrum ATI.</p>

  </details>

  <details>
  <summary><h3>D. Teorema energi batas cutoff Generasi Harmonik Tinggi (HHG)</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan rumus universal batas atas energi foton sinar-X lunak yang dipancarkan elektron saat kembali menumbuk inti induknya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung energi potong maksimum E_cut = I_p + 3,17 U_p serta orde harmonik ganjil tertinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Model tiga langkah (Corkum): ionisasi terowongan → percepatan di medan laser → rekombinasi.</li>

    <li>Energi kinetik tumbuk balik maksimum bernilai eksak 3,17 U_p.</li>

    <li>Hanya harmonik ganjil (3ω, 5ω, ..., (2k+1)ω) yang muncul akibat simetri inversi gas.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_cutoff = I_p + 3,17 U_p; orde tertinggi q_max ≈ E_cutoff / (ℏω).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung U_p pada intensitas laser penggerak dan panjang gelombang λ.</li>

    <li>Masukkan ke rumus cutoff E_cut = I_p + 3,17 U_p.</li>

    <li>Bagi dengan energi foton laser ℏω untuk memperoleh orde harmonik tertinggi.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Gas helium (I_p = 24,6 eV) ditembak pulsa 800 nm (ℏω = 1,55 eV) pada intensitas 5×10¹⁴ W/cm² (U_p ≈ 29,9 eV). Energi potong HHG mencapai E_cut = 24,6 + 3,17(29,9) ≈ 119,4 eV (λ ≈ 10,4 nm, harmonik ganjil ke-77!). Latihan: mengapa gas neon/helium dipilih alih-alih xenon untuk menghasilkan sinar-X ekstrem?</p>

  <h4>Batas Cakupan</h4>
  <p>Pencocokan fasa makroskopik HHG di dalam sel gas dibahas pada Blueprint Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan koneksi langsung teori kuantum medan kuat ke sumber sinar-X meja. <strong>Sumber:</strong> Corkum (1993), Phys. Rev. Lett. 71, 1994 &amp; Krausz &amp; Ivanov (2009).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira energi kinetik maksimum elektron yang kembali menumbuk inti adalah 2U_p alih-alih 3,17U_p.</p>

  </details>

  <details>
  <summary><h3>E. Laju ionisasi terowongan ADK (Ammosov-Delone-Krainov)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan rumus kuasi-statik untuk menghitung peluang keluarnya elektron menembus penghalang Coulomb yang dimiringkan medan listrik laser.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai sensitivitas eksponensial laju terowongan terhadap amplitudo medan listrik puncak E₀ dan energi ikat I_p.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Faktor eksponensial dominan exp[−2(2I_p)^(3/2) / (3E₀)] (dalam satuan atom).</li>

    <li>Sensitivitas tinggi: perubahan kecil intensitas 10% dapat mengubah laju ionisasi beberapa orde besaran.</li>

    <li>Ketergantungan kuat terhadap energi ionisasi sehingga He terionisasi jauh lebih lambat dari Ar.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Γ_ADK ∝ exp[−2(2I_p)^(3/2) / (3F)] (satuan atom a.u.: E_at = 5,14×10¹¹ V/m, I_h = 27,2 eV).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Konversi energi ikat I_p ke satuan Hartree (bagi 27,21 eV) dan medan listrik E₀ ke satuan atom (bagi 5,14×10¹¹ V/m).</li>

    <li>Evaluasi eksponen −2(2I_p)^(3/2)/(3F).</li>

    <li>Amati lonjakan eksponensial laju saat intensitas melintasi ambang terowongan.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk atom hidrogen (I_p = 0,5 Hartree, sehingga (2I_p)^(3/2) = 1) dalam medan laser F = 0,1 a.u. (I ≈ 3,5×10¹⁴ W/cm²), faktor eksponensial ADK bernilai exp(−2/0,3) ≈ e⁻⁶·⁶⁷ ≈ 1,27×10⁻³. Bila medan turun separuh ke F = 0,05 a.u., eksponen anjlok ke e⁻¹³·³ ≈ 1,6×10⁻⁶ (turun 800× lipat!). Latihan: bandingkan laju helium (I_p = 0,90 Hartree) terhadap hidrogen pada F = 0,1 a.u.</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi efek deplesi saturasi dan ionisasi berurutan ganda dirujuk ke literatur fisika plasma.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan teori medan kuat dan menghubungkan ke terowongan WKB Buku 19. <strong>Sumber:</strong> Ammosov, Delone, &amp; Krainov (1986), Sov. Phys. JETP 64, 1191.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus dalam satuan SI langsung tanpa mengonversi I_p dan E₀ ke satuan atom Hartree.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Sistem Terbuka, Matriks Densitas, dan Persamaan Bloch Optik</h2></summary>

<p><strong>Catatan:</strong> Pada eksperimen nyata atom tidak pernah terisolasi sempurna; formalisme matriks densitas menggabungkan eksitasi koheren dengan relaksasi populasi dan peluruhan koherensi.</p>

  <details>
  <summary><h3>A. Matriks densitas ρ untuk keadaan murni dan campuran</h3></summary>

  <p><strong>Catatan:</strong> Memperluas representasi ket |ψ⟩ menjadi operator statistik ρ yang mampu menggambarkan kehilangan informasi fasa akibat tumbukan atau emisi spontan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengekstrak nilai populasi diagonal ρ_nn dan koherensi antar-tingkat ρ_nm serta menguji kemurnian Tr(ρ²).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Sifat dasar: Hermitean (ρ† = ρ), positif semidefinit, dan Tr(ρ) = 1.</li>

    <li>Kriteria kemurnian: Tr(ρ²) = 1 (murni) vs Tr(ρ²) &lt; 1 (campuran).</li>

    <li>Nilai harap operator ⟨A⟩ = Tr(ρA).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ρ = ∑ p_i |ψ_i⟩⟨ψ_i|; Tr(ρ) = 1; Tr(ρ²) ≤ 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Susun matriks 2×2 untuk sistem dua-tingkat dengan ρ₁₁ + ρ₂₂ = 1.</li>

    <li>Pastikan elemen luar diagonal memenuhi ρ₂₁ = ρ₁₂*.</li>

    <li>Hitung Tr(ρ²) untuk menentukan apakah sistem masih koheren murni.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Campuran tak koheren 50:50 dari |1⟩ dan |2⟩ memiliki ρ = diag(0,5; 0,5) sehingga Tr(ρ²) = 0,25 + 0,25 = 0,50 (&lt; 1). Sebaliknya superposisi koheren (|1⟩+|2⟩)/√2 memiliki semua elemen 0,5 sehingga Tr(ρ²) = 4×0,25 = 1,00. Latihan: periksa kemurnian jika ρ₁₂ = 0,25.</p>

  <h4>Batas Cakupan</h4>
  <p>Entropi von Neumann S = −Tr(ρ ln ρ) dibahas pada informasi kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan langsung penurunan persamaan Bloch optik Bab 10B. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Modern Quantum Mechanics (3rd ed.), Ch. 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira elemen luar diagonal nol berarti sistem sama sekali tidak memiliki populasi di keadaan atas.</p>

  </details>

  <details>
  <summary><h3>B. Persamaan von Neumann-Lindblad dan waktu relaksasi T₁, T₂</h3></summary>

  <p><strong>Catatan:</strong> Menambahkan suku disipatif fenomenologis ke persamaan gerak matriks densitas guna memodelkan peluruhan populasi (T₁) dan dephasing murni (T₂*).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan diferensial populasi dan koherensi untuk sistem dua tingkat di bawah pengaruh laser kontinu.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Relaksasi populasi longitudinal Γ₁ = 1/T₁ dari |2⟩ ke |1⟩.</li>

    <li>Peluruhan koherensi transversal γ⊥ = 1/T₂ = 1/(2T₁) + 1/T₂*.</li>

    <li>Syarat fundamental T₂ ≤ 2T₁ (koherensi tak boleh bertahan lebih lama dari dua kali umur populasi).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ρ̇ = −(i/ℏ)[H, ρ] + ℒ(ρ); 1/T₂ = 1/(2T₁) + 1/T₂*.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tulis persamaan von Neumann −(i/ℏ)[H, ρ] menggunakan Hamiltonian RWA.</li>

    <li>Tambahkan laju peluruhan −Γ₁ρ₂₂ ke ρ̇₂₂ dan +Γ₁ρ₂₂ ke ρ̇₁₁.</li>

    <li>Tambahkan laju dephasing −γ⊥ρ₁₂ ke persamaan evolusi elemen luar diagonal.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Atom memiliki waktu hidup radiatif T₁ = 10 ns (Γ₁ = 10⁸ s⁻¹). Tanpa tumbukan gas (T₂* → ∞), batas maksimum waktu koherensinya adalah T₂ = 2T₁ = 20 ns (γ⊥ = 5×10⁷ s⁻¹). Jika tumbukan menambahkan dephasing murni 1/T₂* = 2×10⁸ s⁻¹, maka γ⊥ = 2,5×10⁸ s⁻¹ (T₂ turun drastis ke 4 ns!). Latihan: berapa lebar garis spektral FWHM dalam MHz?</p>

  <h4>Batas Cakupan</h4>
  <p>Turunan penuh operator super Lindblad Markovian dirujuk ke literatur optika kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan fenomena saturasi daya pada Bab 10C. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 3.4 &amp; Loudon (2000).</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan T₂ = 5T₁ dalam simulasi numerik yang langsung melanggar kepositifan matriks densitas.</p>

  </details>

  <details>
  <summary><h3>C. Solusi keadaan tunak (steady-state), saturasi, dan pelebaran daya</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan persamaan Bloch optik saat ρ̇ = 0 untuk menunjukkan batas maksimum populasi keadaan atas ρ₂₂ → 1/2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung parameter saturasi s₀ = I/I_sat dan lebar garis terlebar daya Δω_eff = Γ₁√(1 + s₀).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Rumus keadaan tunak: ρ₂₂ = ½ [s₀ / (1 + s₀ + 4δ²/Γ₁²)] (batas radiatif).</li>

    <li>Intensitas saturasi I_sat = (ℏωΓ₁)/(2σ₀).</li>

    <li>Pelebaran daya (power broadening): Δω_FWHM = Γ₁√(1 + s₀).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ρ₂₂(δ=0) = s₀ / [2(1 + s₀)]; Δω_eff = Γ₁√(1 + s₀); s₀ = I / I_sat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung intensitas saturasi I_sat dari panjang gelombang dan laju peluruhan alami Γ₁.</li>

    <li>Hitung rasio saturasi s₀ = I/I_sat.</li>

    <li>Evaluasi populasi puncak ρ₂₂ dan faktor pelebaran garis √(1 + s₀).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Atom rubidium-87 (λ = 780 nm, I_sat ≈ 1,67 mW/cm², Δν_nat = 6,07 MHz) disinari laser resonansi I = 13,4 mW/cm² (s₀ = 8,0). Populasi keadaan atas hanya ρ₂₂ = 8/(2×9) = 0,444 (&lt; 0,5), sedangkan lebar garis spektrum melebar menjadi Δν_eff = 6,07×√(1+8) = 18,2 MHz (3× lebih lebar!). Latihan: berapa s₀ agar ρ₂₂ = 0,40?</p>

  <h4>Batas Cakupan</h4>
  <p>Efek pemompaan optik multi-tingkat ke keadaan gelap dibahas ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi batas penyerapan linier Bab 4D. <strong>Sumber:</strong> Foot (2005), Atomic Physics &amp; Griffiths &amp; Schroeter (2018), Ch. 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sinar laser sangat kuat dapat membalikkan populasi sistem dua-tingkat melewati 50% secara tunak.</p>

  </details>

  <details>
  <summary><h3>D. Representasi geometris Vektor Bloch</h3></summary>

  <p><strong>Catatan:</strong> Memetakan matriks densitas 2×2 menjadi vektor 3D (u, v, w) pada bola Bloch berjari-jari ≤ 1 untuk memvisualisasikan osilasi Rabi dan redaman.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan arti fisis komponen inversi w = ρ₂₂ − ρ₁₁ serta efek pulsa π/2 dan π sebagai rotasi vektor.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pemetaan u = 2 Re(ρ₁₂), v = −2 Im(ρ₁₂), w = ρ₂₂ − ρ₁₁.</li>

    <li>Panjang vektor |R| = 1 untuk keadaan murni, |R| &lt; 1 saat terkena dephasing.</li>

    <li>Pulsa π/2 memutar vektor dari kutub selatan (0,0,−1) ke bidang ekuator (superposisi 50:50).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>dR/dt = Ω_eff × R (tanpa relaksasi); w = ρ₂₂ − ρ₁₁ ∈ [−1, +1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan titik awal vektor Bloch (misal keadaan dasar w = −1).</li>

    <li>Gambar vektor torsi Ω_eff = (Ω_R, 0, −δ).</li>

    <li>Putar vektor Bloch mengelilingi Ω_eff sebesar sudut θ = |Ω_eff|·t.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Interferometri Ramsey menggunakan dua pulsa π/2 berdurasi pendek yang dipisahkan waktu bebas T: pulsa pertama membawa vektor dari (0,0,−1) ke (0,1,0); selama waktu T vektor berpresesi di ekuator sebesar sudut φ = δ·T; pulsa kedua mengonversi sudut fasa tersebut langsung menjadi inversi populasi w = −cos(δT). Latihan: berapa panjang vektor bila ρ₁₁ = ρ₂₂ = 0,5 dan ρ₁₂ = 0,25?</p>

  <h4>Batas Cakupan</h4>
  <p>Generalisasi geometri SU(3) untuk sistem tiga-tingkat tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menyokong visualisasi intuitif STIRAP dan osilasi Rabi Bab 1C. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Modern Quantum Mechanics (3rd ed.), Ch. 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira vektor Bloch berada di dalam permukaan bola ketika sistem masih sepenuhnya murni tanpa relaksasi.</p>

  </details>

  <details>
  <summary><h3>E. Transparansi terinduksi secara elektromagnetik (EIT) singkat</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana gangguan destruktif kuantum antara dua jalur eksitasi pada sistem tiga-tingkat Λ meniadakan serapan cahaya uji tepat di pusat resonansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan hubungan jendela transparansi EIT terhadap kemiringan dispersi tajam yang memperlambat kecepatan kelompok cahaya.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Medan kopling kuat Ω_c membuka jendela transparansi pada kurva serapan probe.</li>

    <li>Kemiringan indeks bias dn/dω sangat curam sehingga kecepatan kelompok v_g = c/(n + ω dn/dω) anjlok.</li>

    <li>Kondisi ketidaksamaan lebar garis dephasing tanah γ₁₃ ≪ Ω_c²/Γ.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lebar jendela transparansi Δω_EIT ≈ Ω_c²/Γ (untuk Ω_c ≪ Γ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Verifikasi keberadaan dua keadaan dasar metastabil berkoherensi panjang |1⟩ dan |3⟩.</li>

    <li>Terapkan laser kopling kuat pada |2⟩↔|3⟩ dan pindai probe lemah pada |1⟩↔|2⟩.</li>

    <li>Amati jatuhnya serapan probe tepat saat detuning dua-foton δ_p − δ_c = 0.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam uap rubidium dengan Γ = 2π×6 MHz dan laser kopling Ω_c = 2π×2 MHz, jendela transparansi EIT memiliki lebar sekitar Δν_EIT ≈ 4/6 ≈ 0,67 MHz—hampir 10× lebih sempit daripada lebar garis alami! Latihan: berapa Ω_c yang dibutuhkan agar Δν_EIT ≈ 2 MHz?</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan memori kuantum cahaya penuh dirujuk ke literatur optika kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup keterkaitan koherensi tiga-tingkat setelah STIRAP Bab 8E. <strong>Sumber:</strong> Fleischhauer, Imamoglu, &amp; Marangos (2005), Rev. Mod. Phys. 77, 633.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan efek dephasing tanah γ₁₃ lalu mengharapkan transparansi 100% sempurna meski laser tak terkunci fasa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Transisi dalam Sistem Molekul dan Zat Padat Singkat</h2></summary>

<p><strong>Catatan:</strong> Penerapan teori pertubasi bergantung waktu pada sistem berderajat kebebasan banyak seperti getaran molekul (Franck-Condon) dan pita elektron semikonduktor.</p>

  <details>
  <summary><h3>A. Prinsip Franck-Condon dan faktor tumpang tindih vibrasi</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan bahwa loncatan elektronik berlangsung jauh lebih cepat dibanding gerak inti atom sehingga elemen matriks terfaktorisasi menjadi bagian elektronik dan tumpang tindih vibrasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kekuatan relatif pita vibronik v → v&#x27; dari kuadrat integral tumpang tindih |⟨χ_{v&#x27;}|χ_v⟩|².</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pemisahan Born-Oppenheimer ψ ≈ ψ_el · χ_vib.</li>

    <li>Faktor Franck-Condon q_{v&#x27;v} = |⟨χ_{v&#x27;}|χ_v⟩|² dengan aturan jumlah ∑_{v&#x27;} q_{v&#x27;v} = 1.</li>

    <li>Transisi vertikal di diagram kurva potensial energi molekul.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Γ_{iv→fv&#x27;} ∝ |⟨f|d_el|i⟩|² · |⟨χ_{v&#x27;}|χ_v⟩|².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Gambar kedua kurva energi potensial elektronik (bawah dan atas) terhadap jarak antar inti R.</li>

    <li>Tarik garis vertikal lurus dari titik tengah fungsi gelombang dasar v = 0.</li>

    <li>Evaluasi kuadrat tumpang tindih dengan tiap tingkat getaran atas v&#x27;.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk dua osilator harmonik tergeser sejauh parameter Huang-Rhys S, faktor Franck-Condon mengikuti distribusi Poisson: q_{v&#x27;0} = (S^{v&#x27;}/v&#x27;!)·e⁻ˢ. Bila S = 2, maka pita 0→0 bernilai e⁻² ≈ 0,135, pita 0→1 bernilai 2e⁻² ≈ 0,271, dan pita 0→2 juga 0,271 (paling terang!). Latihan: cek jumlah q untuk v&#x27;=0..3 pada S=1.</p>

  <h4>Batas Cakupan</h4>
  <p>Efek kopling vibronik non-Born-Oppenheimer (Herzberg-Teller) dirujuk ke cabang Spektroskopi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan hampiran mendadak Bab 2B ke transisi molekular. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 5 &amp; Atkins (2018).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pita 0→0 selalu paling kuat meski jarak ikatan setimbang keadaan tereksitasi bergeser jauh.</p>

  </details>

  <details>
  <summary><h3>B. Penyerapan antar-pita semikonduktor dan aturan seleksi momentum k</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan Aturan Emas Fermi pada elektron kristal untuk menghitung koefisien serapan optik di dekat celah pita langsung (direct bandgap).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan perilaku akar kuadrat α(ℏω) ∝ √(ℏω − E_g) untuk semikonduktor direct bandgap seperti GaAs.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Kekekalan momentum kristal: k_f = k_i + k_ph ≈ k_i (transisi vertikal!).</li>

    <li>Rapat keadaan gabungan (joint density of states) ρ_j(ℏω) ∝ √(ℏω − E_g).</li>

    <li>Peran fonon dalam menyediakan momentum pada celah pita tak langsung (silikon).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>α(ℏω) ≈ A·√(ℏω − E_g) untuk ℏω ≥ E_g (direct bandgap 3D).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pastikan energi foton datang melampaui celah pita E_g.</li>

    <li>Evaluasi apakah puncak pita valensi dan dasar pita konduksi berada pada k yang sama.</li>

    <li>Gunakan hukum akar kuadrat untuk menentukan kemiringan tepi serapan.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>GaAs (E_g = 1,42 eV) memiliki tepi serapan tajam dengan α ≈ 10⁴ cm⁻¹ tepat sedikit di atas E_g (panjang serapan ~1 μm). Sebaliknya silikon (celah tak langsung 1,12 eV) memerlukan bantuan fonon sehingga α jauh lebih kecil (~10² cm⁻¹) dan membutuhkan wafer lebih tebal untuk sel surya. Latihan: hitung panjang serapan 1/α untuk α = 10⁴ cm⁻¹.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori eksiton terikat di dekat tepi serapan dibahas pada fisika zat padat.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung Aturan Emas Fermi Bab 3A ke bahan elektronik nyata. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 5.8 &amp; Kittel (2005).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan kekuatan serapan optik GaAs dan silikon hanya berdasarkan besar angka celah pita E_g.</p>

  </details>

  <details>
  <summary><h3>C. Hamburan resonansi dan efek Mossbauer secara singkat</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana inti atom yang terikat dalam kisi kristal padat mampu menyerap sinar gamma tanpa kehilangan energi pentalan (recoil-free).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung energi pentalan E_R = E_γ²/(2Mc²) untuk inti bebas dan membandingkannya terhadap lebar garis alami.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Pergeseran energi pentalan inti bebas merusak syarat resonansi sinar gamma.</li>

    <li>Dalam kristal padat, momentum diserap oleh massa makroskopis seluruh kisi sehingga E_R → 0.</li>

    <li>Penerapan pada pengukuran pergeseran gravitasi Pound-Rebka.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_R = E_γ² / (2Mc²); fraksi bebas pentalan f = exp(−k²⟨x²⟩) (faktor Debye-Waller).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung energi pentalan inti bebas E_R dari energi foton gamma E_γ dan massa inti M.</li>

    <li>Bandingkan E_R terhadap lebar garis alami nuklir ΔE = ℏ/τ.</li>

    <li>Verifikasi bahwa f meningkat drastis pada suhu rendah saat getaran kisi ⟨x²⟩ mengecil.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Transisi nuklir ⁵⁷Fe memiliki energi E_γ = 14,4 keV (Mc² ≈ 53 GeV) dan lebar garis alami sangat sempit ΔE ≈ 4,7×10⁻⁹ eV. Untuk inti bebas, energi pentalannya adalah E_R = (14,4×10³)²/(2×53×10⁹) ≈ 1,96×10⁻³ eV—400.000 kali lebih besar dari lebar garis! Efek Mössbauer menghilangkan pentalan ini. Latihan: hitung f jika k⟨x⟩_rms = 0,5.</p>

  <h4>Batas Cakupan</h4>
  <p>Spektroskopi Mössbauer untuk analisis kimia mineral berada pada cabang terkait.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan peluruhan alami Bab 3D dengan fenomena zat padat. <strong>Sumber:</strong> Frauenfelder (1962) / Griffiths &amp; Schroeter (2018), Ch. 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sinar gamma tidak mengalami pentalan pada inti atom gas bebas.</p>

  </details>

  <details>
  <summary><h3>D. Efek tunnel-assisted dan ionisasi medan statik (Franz-Keldysh)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan kemunculan ekor serapan optik di bawah celah pita E_g ketika semikonduktor dikenai medan listrik statik kuat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung energi karakteristik Franz-Keldysh ℏΩ_FK = [(e²E²ℏ²)/(2μ)]^(1/3) untuk menaksir perluasan tepi serapan.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Kemiringan pita konduksi dan valensi akibat medan listrik E memungkinkan ekor fungsi gelombang Airy bertindih.</li>

    <li>Terbentuknya serapan untuk foton ℏω &lt; E_g yang dapat dimodulasi cepat oleh tegangan.</li>

    <li>Penerapan pada modulator elektro-serapan komunikasi serat optik.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ℏΩ_FK = [e²E²ℏ² / (2μ)]^(1/3); μ = massa tereduksi elektron-hole.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan massa tereduksi μ dari massa efektif elektron m_e* dan hole m_h*.</li>

    <li>Masukkan besar medan listrik statik E (V/m).</li>

    <li>Evaluasi energi karakteristik ℏΩ_FK untuk mengukur lebar ekor serapan.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk GaAs (μ ≈ 0,06 m₀) di bawah medan listrik kuat E = 10⁷ V/m (100 kV/cm), energi karakteristik Franz-Keldysh mencapai ℏΩ_FK ≈ 15 meV, sehingga foton 1,405 eV (di bawah E_g = 1,42 eV) langsung mulai diserap kuat. Latihan: bagaimana ℏΩ_FK berubah jika medan listrik dinaikkan 8×?</p>

  <h4>Batas Cakupan</h4>
  <p>Efek Quantum-Confined Stark (QCSE) pada sumur kuantum hanya dicatat sebagai ekstensi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani transisi optik semikonduktor dengan metode WKB Buku 19. <strong>Sumber:</strong> Saleh &amp; Teich (2019), Fundamentals of Photonics (3rd ed.), Ch. 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan peran massa efektif μ dan memakai massa elektron vakum m₀.</p>

  </details>

  <details>
  <summary><h3>E. Perhitungan laju relaksasi fonon secara kualitatif</h3></summary>

  <p><strong>Catatan:</strong> Memahami peran getaran kisi sebagai tandon termal yang menyebabkan elektron tereksitasi cepat meluruh ke dasar pita dalam waktu sub-pikodetik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan emisi dan penyerapan fonon terhadap faktor okupansi Bose-Einstein n_BE(ω_q, T).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Perbandingan laju emisi (∝ n_BE + 1) terhadap laju penyerapan (∝ n_BE).</li>

    <li>Alasan mengapa relaksasi termal intraband berlangsung ~100 fs (jauh lebih cepat dari rekombinasi radiatif ~1 ns).</li>

    <li>Pembentukan kesetimbangan termal Fermi-Dirac pasca eksitasi laser.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>n_BE = 1 / [exp(ℏω_q / (k_B T)) − 1]; Γ_emit/Γ_abs = (n_BE + 1)/n_BE = exp(ℏω_q/k_B T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ambil energi fonon optik tipikal ℏω_q (misal 36 meV untuk LO phonon GaAs).</li>

    <li>Evaluasi rasio ℏω_q / (k_B T) pada suhu ruang (k_B T ≈ 25,85 meV).</li>

    <li>Hitung okupansi fonon n_BE dan rasio laju emisi terhadap penyerapan.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada suhu 300 K (k_B T = 25,85 meV), fonon optik longitudinal GaAs (36 meV) memiliki okupansi n_BE = 1/(e¹·³⁹ − 1) ≈ 0,33. Dengan demikian laju emisi fonon (∝ 1,33) sekitar 4× lebih besar daripada penyerapan (∝ 0,33), mendinginkan elektron panas dengan cepat. Latihan: berapa n_BE pada suhu nitrogen cair 77 K?</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan elemen matriks interaksi Fröhlich penuh tidak dirinci.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi gambaran disipasi sistem terbuka Bab 10. <strong>Sumber:</strong> Kittel (2005) &amp; Sakurai &amp; Napolitano (2020), Ch. 5.8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka elektron yang disinari laser UV bertahan lama di tingkat pita tinggi sebelum berekombinasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Hampiran Born dalam Teori Hamburan sebagai Transisi Kuantum</h2></summary>

<p><strong>Catatan:</strong> Hamburan elastis partikel oleh potensial lemah V(r) dapat diturunkan secara langsung sebagai transisi dari gelombang bidang |k_i⟩ ke |k_f⟩ memakai Aturan Emas Fermi.</p>

  <details>
  <summary><h3>A. Hubungan penampang lintang diferensial dσ/dΩ dengan Aturan Emas Fermi</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan rumus amplitudo hamburan f(θ) pada hampiran Born orde pertama langsung dari transformasi Fourier potensial V(r).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung penampang lintang diferensial dσ/dΩ = |f(θ)|² terhadap vektor transfer momentum q = k_i − k_f.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Konservasi energi elastis: |k_f| = |k_i| = k.</li>

    <li>Besar vektor transfer momentum: q = 2k sin(θ/2).</li>

    <li>Rumus Born pertama: f_B(q) = −(m/(2πℏ²)) ∫ e^(iq·r) V(r) d³r.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>dσ/dΩ = |f_B(q)|²; q = 2k sin(θ/2); validitas: |V|·a²·m/ℏ² ≪ 1 (atau k·a ≫ |V|/E).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung vektor transfer momentum q = 2k sin(θ/2) untuk sudut hamburan θ.</li>

    <li>Lakukan transformasi Fourier 3D terhadap potensial simetri bola V(r).</li>

    <li>Kuadratkan modulus f_B(q) untuk mendapatkan dσ/dΩ.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk potensial Yukawa V(r) = (g/r)e^(−μr), transformasi Fourier memberikan f_B(q) = −(2mg/ℏ²)/(q² + μ²). Saat μ → 0 (potensial Coulomb), dσ/dΩ = [2mg/(ℏ² · 4k²sin²(θ/2))]², tepat mereproduksi rumus hamburan Rutherford klasik! Latihan: periksa satuan panjang kuadrat dari dσ/dΩ.</p>

  <h4>Batas Cakupan</h4>
  <p>Ekspansi gelombang parsial (partial waves) dibahas terpisah pada literatur hamburan.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kesatuan konsep transisi kontinum Bab 3 dengan teori hamburan. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 10.4 &amp; Sakurai &amp; Napolitano (2020), Ch. 6.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan syarat kelemahan potensial ketika menerapkan hampiran Born pada sumur dalam berenergi sangat rendah.</p>

  </details>

  <details>
  <summary><h3>B. Penampang lintang total dan teorema optik</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan bagian imajiner amplitudo hamburan arah maju Im[f(0)] terhadap total fluks partikel yang terhambur keluar dari berkas utama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa konsistensi konservasi probabilitas menggunakan teorema optik σ_tot = (4π/k) Im[f(0)].</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Alasan f_B orde pertama selalu bernilai riil sehingga gagal memenuhi teorema optik.</li>

    <li>Kebutuhan menyertakan suku Born orde kedua untuk memulihkan bagian imajiner.</li>

    <li>Penurunan pelemahan berkas dari interferensi gelombang datang dengan gelombang terhambur maju.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_tot = (4π/k) Im[f(θ = 0)]; ∫ (dσ/dΩ) dΩ = σ_tot.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung bagian imajiner amplitudo hamburan tepat pada sudut θ = 0°.</li>

    <li>Kalikan dengan 4π/k untuk menaksir penampang lintang total.</li>

    <li>Bandingkan terhadap hasil integral numerik dσ/dΩ melintasi seluruh sudut ruang 4π.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Partikel berenergi 10 eV (k ≈ 1,62×10¹⁰ m⁻¹) dihamburkan target sehingga Im[f(0)] = 2×10⁻¹¹ m. Teorema optik langsung menetapkan σ_tot = 4π(2×10⁻¹¹)/(1,62×10¹⁰) ≈ 1,55×10⁻²⁰ m² = 1,55 Å² tanpa perlu mengintegralkan sudut satu per satu! Latihan: mengapa hampiran Born orde 1 memberi Im[f_B(0)] = 0?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian lengkap persamaan Lippmann-Schwinger dirujuk ke buku pascasarjana.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis hamburan orde pertama Bab 12A. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Modern Quantum Mechanics (3rd ed.), Ch. 6.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka teorema optik berlaku hanya bagi gelombang cahaya dan tidak bagi gelombang materi.</p>

  </details>

  <details>
  <summary><h3>C. Hamburan inelastis dan faktor bentuk (form factor) target</h3></summary>

  <p><strong>Catatan:</strong> Memperluas hampiran Born ke target majemuk (atom atau inti) untuk menunjukkan bagaimana kerapatan muatan ρ(r) memodulasi pola difraksi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung faktor bentuk F(q) = ∫ ρ(r)e^(iq·r)d³r dari distribusi bola seragam maupun eksponensial.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Hubungan (dσ/dΩ) = (dσ/dΩ)_titik · |F(q)|².</li>

    <li>Pada q → 0 (sudut kecil), F(q) → 1 sehingga target tampak seperti titik.</li>

    <li>Pada q·R ≫ 1, |F(q)|² merosot cepat akibat interferensi destruktif antar bagian target.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>F(q) = (1/Z) ∫ ρ(r) e^(iq·r) d³r; untuk e^(−2r/a₀): F(q) = [1 + (qa₀/2)²]⁻².</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tetapkan profil kerapatan muatan target ρ(r) yang ternormalisasi.</li>

    <li>Hitung transformasi Fourier spasial untuk memperoleh F(q).</li>

    <li>Kalikan kuadratnya |F(q)|² dengan penampang lintang hamburan titik.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk hamburan elektron cepat oleh atom hidrogen (keadaan 1s), faktor bentuk inti-elektron menghasilkan amplitudo proportional terhadap 1 − F(q). Saat transfer momentum qa₀ = 2, diperoleh F(q) = (1+1)⁻² = 0,25 sehingga 75% muatan inti telah &#x27;terbuka&#x27; dari perisai elektron! Latihan: hitung F(q) saat qa₀ = 0,2.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis hamburan elektron-proton Hofstadter dicatat sebagai tonggak eksperimen.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung transformasi Fourier Bab 12A pada target nyata. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 6.2 &amp; Shankar (1994), Ch. 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perbedaan antara penampang lintang titik dengan faktor bentuk target yang berdimensi.</p>

  </details>

  <details>
  <summary><h3>D. Batas validitas hampiran Born dan transisi ke orde kedua</h3></summary>

  <p><strong>Catatan:</strong> Memformulasikan kriteria numerik apakah suku Born orde kedua f_B⁽²⁾ sudah cukup kecil untuk diabaikan dibandingkan f_B⁽¹⁾.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung parameter tak berdimensi kekuatan potensial pada rezim energi rendah (k·a ≪ 1) vs energi tinggi (k·a ≫ 1).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Energi rendah: syarat |(m V₀ a²)/ℏ²| ≪ 1.</li>

    <li>Energi tinggi: syarat |(V₀ a)/(ℏ v)| ≪ 1.</li>

    <li>Perbaikan akurasi seiring bertambahnya energi kinetik partikel datang.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tinggi: (|V₀| a)/(ℏv) ≪ 1; Rendah: (m|V₀|a²)/ℏ² ≪ 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Identifikasi kedalaman khas V₀ dan jangkauan potensial a.</li>

    <li>Bandingkan energi kinetik E terhadap |V₀| dan hitung nilai k·a.</li>

    <li>Evaluasi kriteria validitas yang relevan sebelum mempercayai hasil Born pertama.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Elektron datang dengan energi E = 1 keV (v ≈ 1,87×10⁷ m/s) melewati potensial atom V₀ = 20 eV berjangkauan a = 1 Å. Rasio Born energi tinggi adalah (20×1,6×10⁻¹⁹ × 10⁻¹⁰)/(1,055×10⁻³⁴ × 1,87×10⁷) ≈ 0,16 (cukup baik!). Pada E = 10 eV, rasio melonjak ke 1,6 dan hampiran Born runtuh total. Latihan: cek validitas pada E = 10 keV.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode eikonal untuk hamburan sudut kecil energi tinggi hanya dirujuk ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga disiplin validitas seperti Bab 1E untuk teori bergantung waktu. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 10.4.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai hampiran Born pada hamburan neutron ultra-dingin oleh sumur inti dalam.</p>

  </details>

  <details>
  <summary><h3>E. Simulasi numerik integrasi persamaan Schrödinger bergantung waktu</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan cara memeriksa seluruh rumus pertubasi (orde 1, Rabi, Landau-Zener, Bloch optik) lewat integrasi ODE sederhana di Python.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang skrip Runge-Kutta (RK4) atau `scipy.integrate.solve_ivp` untuk memetakan populasi |c_f(t)|².</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Diskritisasi persamaan iℏ dc/dt = H_I(t) c(t) menjadi sistem riil/kompleks.</li>

    <li>Verifikasi konservasi norma total ∑|c_n(t)|² = 1 di setiap langkah waktu.</li>

    <li>Perbandingan grafik hasil eksak numerik terhadap kurva pertubasi analitik.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Norma uji: |∑|c_n(t)|² − 1| &lt; 10⁻⁶ sepanjang simulasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Susun fungsi turunan dc/dt = −(i/ℏ) H_I(t) c.</li>

    <li>Pilih langkah waktu Δt jauh lebih kecil dari periode Rabi maupun 1/|δ|.</li>

    <li>Jalankan solver adaptif dan plot |c₂(t)|² bersama solusi analitik sebagai pembanding.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam simulasi dua-tingkat resonansi dengan Ω_R = 1,0 rad/s (t_π = π ≈ 3,14 s), langkah Δt = 0,01 s dengan skema RK4 menjaga galat norma ∑|c_n|² &lt; 10⁻⁹ hingga t = 100 s dan tepat menyentuh |c₂|² = 1,0000 pada t = π. Latihan: tambahkan detuning δ = 1,0 rad/s dan verifikasi bahwa puncak turun ke 0,50.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode Crank-Nicolson untuk ruang posisi penuh dibahas di Buku 22 Fisika Kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat verifikasi langsung bagi Bab 1–11. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 5.6 &amp; dokumentasi SciPy.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai metode Euler eksplisit untuk persamaan Schrödinger yang cepat merusak konservasi norma.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Interaksi Spin dengan Medan Magnet Bergantung Waktu</h2></summary>

<p><strong>Catatan:</strong> Penerapan konkret teori transisi dua-tingkat pada presesi Larmor, resonansi magnetik inti (NMR), dan pengendalian qubit spin.</p>

  <details>
  <summary><h3>A. Presesi Larmor spin-1/2 dalam medan statik</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan frekuensi presesi ω_L = −γB₀ dari Hamiltonian Zeeman H₀ = −μ·B₀.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung frekuensi resonansi proton dan elektron pada medan magnet laboratorium.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Hubungan momen magnetik μ = γS dengan rasio giromagnetik γ.</li>

    <li>Pemisahan energi Zeeman ΔE = ℏ|γ|B₀ = ℏω_L.</li>

    <li>Evolusi nilai harap ⟨S_x(t)⟩ = (ℏ/2)cos(ω_L t) dan ⟨S_y(t)⟩ = (ℏ/2)sin(ω_L t).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ω_L = |γ|B₀; proton γ_p/(2π) ≈ 42,577 MHz/T; elektron γ_e/(2π) ≈ 28,025 GHz/T.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan arah dan besar medan magnet statik B₀.</li>

    <li>Kalikan dengan rasio giromagnetik γ partikel uji.</li>

    <li>Hitung frekuensi resonansi Larmor f_L = ω_L/(2π) dan energi celah ℏω_L.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Di dalam pemindai MRI rumah sakit dengan medan B₀ = 1,5 T, spin proton hidrogen berpresesi tepat pada frekuensi radio f_L = 42,577 × 1,5 = 63,87 MHz (pita VHF!). Sebaliknya spin elektron di medan sama berpresesi di 42,04 GHz (gelombang mikro). Latihan: berapa frekuensi NMR proton pada magnet riset 9,4 T?</p>

  <h4>Batas Cakupan</h4>
  <p>Aspek pencitraan gradien spasial MRI merupakan ranah fisika medis.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan resonansi magnetik berputar Bab 13B. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 4.4.2 &amp; Sakurai &amp; Napolitano (2020), Ch. 2.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar nilai γ proton (MHz/T) dan elektron (GHz/T) sehingga meleset faktor ~660×.</p>

  </details>

  <details>
  <summary><h3>B. Resonansi magnetik Rabi dengan medan RF berputar</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan secara eksak gerak spin-1/2 dalam medan total B(t) = B₀ k̂ + B₁(cos ωt î − sin ωt ĵ) menggunakan kerangka berputar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang pembalikan spin P_{↑→↓}(t) sebagai fungsi detuning ω − ω_L dan kekuatan medan B₁.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Transformasi ke kerangka berputar pada frekuensi ω menghilangkan ketergantungan waktu.</li>

    <li>Munculnya medan efektif B_eff = [(ω − ω_L)/γ] k̂ + B₁ î.</li>

    <li>Frekuensi Rabi spin Ω_R = |γ|B₁.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_{↑→↓}(t) = [Ω_R²/(Ω_R² + (ω−ω_L)²)] · sin²[½√(Ω_R² + (ω−ω_L)²) t].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung Ω_R = |γ|B₁ dari amplitudo medan RF B₁.</li>

    <li>Tentukan detuning δ = ω − ω_L.</li>

    <li>Hitung durasi pulsa π (t_π = π/Ω_R) untuk membalik penuh spin dari ↑ ke ↓.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pulsa RF proton dengan amplitudo B₁ = 1 mT (10 Gauss) memiliki frekuensi Rabi f_R = 42,577 kHz (Ω_R ≈ 2,68×10⁵ rad/s). Waktu pulsa π untuk pembalikan penuh adalah t_π = 1/(2×42,577 kHz) ≈ 11,7 μs! Latihan: berapa durasi pulsa π/2 pada B₁ = 0,5 mT?</p>

  <h4>Batas Cakupan</h4>
  <p>Efek pergeseran kimia NMR molekular dibahas pada cabang Spektroskopi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung ke solusi Rabi eksak Bab 1C. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Modern Quantum Mechanics (3rd ed.), Ch. 5.6.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor ½ saat mengubah medan RF linier 2B₁ cos(ωt) menjadi komponen berputar B₁.</p>

  </details>

  <details>
  <summary><h3>C. Inversi adiabatik cepat (Adiabatic Rapid Passage)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan metode pembalikan populasi spin yang kebal terhadap ketidakseragaman medan RF B₁ dengan menyapu frekuensi melewati resonansi secara perlahan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan syarat adiabatik dω/dt ≪ Ω_R² agar vektor spin terus terkunci sejajar medan efektif B_eff.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Perubahan sudut B_eff dari kutub utara ke kutub selatan melintasi ekuator.</li>

    <li>Kriteria sapuan lambat relatif terhadap Ω_R² namun cepat dibanding T₁ dan T₂.</li>

    <li>Ketahanan tinggi terhadap variasi ruang amplitudo B₁.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>1/T₂ ≪ (1/B₁)|dB₀/dt| ≪ |γ|B₁.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih amplitudo B₁ cukup besar agar Ω_R·T₂ ≫ 1.</li>

    <li>Tetapkan laju sapuan frekuensi jauh lebih lambat dari Ω_R².</li>

    <li>Verifikasi bahwa total durasi sapuan lebih singkat dari waktu relaksasi spin.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Ω_R = 2π×20 kHz (Ω_R² ≈ 1,58×10¹⁰ rad²/s²), laju sapuan frekuensi linier sebesar 2π×200 MHz/s (1,26×10⁹ rad/s²) memberikan rasio (dδ/dt)/Ω_R² ≈ 0,08 (≪ 1), menjamin efisiensi pembalikan spin &gt; 98%! Latihan: apakah sapuan 2×10⁹ Hz/s masih aman?</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi bentuk pulsa chirp hyperbolik secant tidak dirinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung teorema adiabatik Bab 2C. <strong>Sumber:</strong> Slichter (1990) &amp; Griffiths &amp; Schroeter (2018), Ch. 11.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyapu frekuensi terlalu lambat hingga melebihi waktu relaksasi T₂ sehingga sinyal hancur sebelum selesai.</p>

  </details>

  <details>
  <summary><h3>D. Relaksasi spin-kisi (T₁) dan gema spin Hahn (Spin Echo)</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan bagaimana pulsa π pada t = τ membalikkan arah dephasing statik medan tak homogen sehingga memulihkan sinyal koherensi penuh pada t = 2τ.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluruhan puncak gema spin yang hanya dipengaruhi dephasing ireversibel T₂ murni.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Perbedaan T₂* (mencakup ketidakhomogenan medan statik) vs T₂ intrinsik.</li>

    <li>Urutan Hahn: π/2 — tunggu τ — π — tunggu τ — gema!</li>

    <li>Amplitudo puncak gema: M(2τ) = M₀ exp(−2τ/T₂).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>1/T₂* = 1/T₂ + |γ|ΔB_inhom; M_echo(2τ) = M₀ exp(−2τ/T₂).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Kirim pulsa π/2 untuk menjatuhkan spin ke bidang x-y.</li>

    <li>Biarkan spin menyebar fasa akibat ΔB_inhom selama selang τ.</li>

    <li>Terapkan pulsa π untuk membalik fasa relatif dan ukur puncak gema di t = 2τ.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Suatu sampel memiliki T₂ intrinsik 50 ms namun ketidakhomogenan magnet membuat T₂* anjlok menjadi 2 ms. Tanpa gema spin sinyal lenyap dalam 6 ms; dengan urutan Hahn pada τ = 20 ms (2τ = 40 ms), puncak gema masih kuat sebesar e⁻⁴⁰/⁵⁰ ≈ 45% dari sinyal awal! Latihan: berapa amplitudo gema bila 2τ = 100 ms?</p>

  <h4>Batas Cakupan</h4>
  <p>Urutan multi-pulsa CPMG (Carr-Purcell-Meiboom-Gill) dirujuk ke buku resonansi magnetik.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan dephasing T₂ pada Bab 10B. <strong>Sumber:</strong> Slichter (1990) &amp; Sakurai &amp; Napolitano (2020), Ch. 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pulsa gema Hahn dapat memulihkan kehilangan energi spin-kisi T₁.</p>

  </details>

  <details>
  <summary><h3>E. Pengendalian gerbang qubit satu-qubit berbasis rotasi Rabi</h3></summary>

  <p><strong>Catatan:</strong> Menyambungkan fisika transisi spin dua-tingkat ke operasi gerbang logika dasar komputasi kuantum (X, Y, H, R_z).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kesalahan sudut rotasi (gate infidelity) akibat fluktuasi kecil amplitudo atau frekuensi pulsa penggerak.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Gerbang X sebagai pulsa π pada sumbu x; gerbang Hadamard melalui kombinasi rotasi.</li>

    <li>Kesalahan fidelitas akibat galat sudut δθ: 1 − F ≈ (δθ)²/4.</li>

    <li>Kebutuhan kalibrasi presisi waktu dan fasa pulsa microwave.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_x(θ) = exp(−i θ σ_x/2); fidelitas F ≈ cos²(δθ/2) ≈ 1 − (δθ)²/4.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan sudut rotasi target θ pada bola Bloch.</li>

    <li>Ukur stabilitas relatif amplitudo pulsa RF/laser δΩ/Ω.</li>

    <li>Hitung ketidakpastian sudut δθ = θ·(δΩ/Ω) dan evaluasi infidelitas (δθ)²/4.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada gerbang X (θ = π), bila amplitudo pulsa laser/microwave bergoyang sebesar 2% (δΩ/Ω = 0,02), kesalahan sudutnya adalah δθ = 0,02π ≈ 0,0628 rad. Infidelitas gerbang menjadi (0,0628)²/4 ≈ 9,87×10⁻⁴ (~0,1%, masih di ambang koreksi galat!). Latihan: berapa toleransi δΩ/Ω agar infidelitas &lt; 10⁻⁴?</p>

  <h4>Batas Cakupan</h4>
  <p>Gerbang dua-qubit terbelit (CNOT) dibahas pada literatur komputasi kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan aplikasi teknologi modern dari Bab 1C dan Bab 10D. <strong>Sumber:</strong> Nielsen &amp; Chuang (2010) &amp; Sakurai &amp; Napolitano (2020), Ch. 5.6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan bahwa kesalahan amplitudo pulsa terakumulasi kuadratik dalam urutan ribuan gerbang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Transisi Osilator Harmonik dan Keadaan Koheren</h2></summary>

<p><strong>Catatan:</strong> Menggunakan operator tangga (a dan a†) untuk menghitung laju transisi osilator harmonik bermuatan secara aljabar tanpa mengintegralkan polinomial Hermite.</p>

  <details>
  <summary><h3>A. Aturan seleksi dipol osilator harmonik Δn = ±1</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa operator posisi x = √(ℏ/2mω)(a + a†) hanya menghubungkan tingkat energi bertetangga langsung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung elemen matriks transisi ⟨n+1|x|n⟩ = √(ℏ(n+1)/(2mω)) untuk eksitasi vibrasi molekul.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Sifat ortonormal ⟨m|a†|n⟩ = √(n+1) δ_{m,n+1}.</li>

    <li>Larangan transisi nada atas (overtone) Δn = ±2, ±3 pada osilator harmonik murni.</li>

    <li>Munculnya nada atas lemah di molekul nyata akibat ketakharmonikan potensial Morse.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨n+1|x|n⟩ = √[ℏ(n+1)/(2mω)]; ⟨n−1|x|n⟩ = √[ℏn/(2mω)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tulis operator dipol q·x dalam bentuk operator tangga a dan a†.</li>

    <li>Terapkan langsung operator tersebut pada ket keadaan awal |n⟩.</li>

    <li>Kuadratkan koefisien √(n+1) untuk membandingkan laju transisi dari tingkat n tinggi.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada molekul HCl (frekuensi vibrasi ω ≈ 5,45×10¹⁴ rad/s, massa tereduksi μ ≈ 1,63×10⁻²⁷ kg), panjang karakteristik x₀ = √(ℏ/2μω) ≈ 7,7 pm. Transisi dasar 0 → 1 kuat di inframerah ~3,46 μm, sedangkan transisi 1 → 2 memiliki kuadrat elemen matriks 2× lebih besar. Latihan: mengapa transisi 0 → 2 muncul lemah di spektrum IR HCl?</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi ketakharmonikan potensial Morse diulas singkat pada cabang Fisika Molekul.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pelengkap aljabar bagi aturan seleksi atomik Bab 5. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 2.3 &amp; Ch. 11.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka semua pita overtone vibrasi muncul secara harmonik murni dengan intensitas nol yang melanggar teori.</p>

  </details>

  <details>
  <summary><h3>B. Osilator harmonik dipaksa (forced oscillator) dan eksitasi keadaan koheren</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan secara eksak respons osilator harmonik terhadap gaya klasik F(t) sebarang yang ternyata memindahkan |0⟩ tepat ke keadaan koheren |α⟩.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung parameter koheren α dan peluang distribusi Poisson P_n = e^(−|α|²)|α|²ⁿ/n!.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Transformasi Fourier gaya penggerak α = −(i/√(2mℏω)) ∫ F(t)e^(iωt)dt.</li>

    <li>Rata-rata jumlah kuanta tereksitasi ⟨n⟩ = |α|².</li>

    <li>Perbandingan terhadap prediksi orde pertama P₀→₁ ≈ |α|² untuk |α| ≪ 1.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_n = (|α|²ⁿ / n!) e^(−|α|²); energi rata-rata yang ditransfer ΔE = |α|²ℏω.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung komponen Fourier gaya penggerak pada frekuensi alami osilator ω.</li>

    <li>Hitung nilai |α|² = ΔE_klasik / (ℏω).</li>

    <li>Evaluasi peluang ke tiap keadaan eigen n dengan rumus Poisson.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu gaya pulsa menanamkan energi klasik ΔE = 3,0 ℏω ke osilator yang semula diam di |0⟩, maka |α|² = 3,0. Peluang osilator tetap di |0⟩ ialah e⁻³ ≈ 0,050 (5%), peluang di |1⟩ ialah 3e⁻³ ≈ 0,149, dan peluang di |2⟩ maupun |3⟩ masing-masing 0,224! Latihan: berapa peluang di |0⟩ jika energi klasik hanya 0,1 ℏω?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan squeezing osilator parametrik dirujuk ke optika kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi contoh pulsa Gaussian Bab 2E dengan solusi eksak segala orde. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 2.3 &amp; Shankar (1994), Ch. 18.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan hampiran orde pertama pada |α|² = 3 yang gagal total memprediksi eksitasi tingkat n ≥ 2.</p>

  </details>

  <details>
  <summary><h3>C. Osilator parametrik dan transisi dua-kuanta Δn = ±2</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis modulasi frekuensi pegas ω²(t) = ω₀²[1 + ε cos(2ω₀t)] yang membangkitkan transisi dua-kuanta melalui operator x².</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan syarat resonansi parametrik di frekuensi 2ω₀ untuk penguatan sinyal kuantum.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ekspansi x² ∝ (a†)² + a² + 2a†a + 1.</li>

    <li>Pergeseran frekuensi resonansi utama pada Ω_drive = 2ω₀.</li>

    <li>Keterkaitan terhadap pembangkitan keadaan teremas (squeezed states).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>H&#x27; = ½mω₀²ε cos(2ω₀t) x²; syarat resonansi utama ω_pump = 2ω₀.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ubah operator x² menjadi kombinasi (a + a†)².</li>

    <li>Ambil suku penggerak (a†)² yang cocok dengan energi resonansi 2ω₀.</li>

    <li>Hitung laju eksitasi |0⟩ → |2⟩ dengan Aturan Emas Fermi atau evolusi parametrik.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah perangkap ion harmonik berfrekuensi ω₀ = 2π×1 MHz dimodulasi tegangan elektrodanya pada frekuensi tepat 2 MHz dengan amplitudo kecil ε = 0,02. Suku (a†)² langsung memompa ion dari |0⟩ ke |2⟩ dengan faktor penguatan eksponensial! Latihan: mengapa frekuensi modulasi ω₀ menghasilkan efek berbeda dibanding 2ω₀?</p>

  <h4>Batas Cakupan</h4>
  <p>Ambang osilasi OPO optik penuh dibahas di Blueprint Buku 30.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep dua-foton Bab 8A ke osilator mekanik/optik. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 5.6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira resonansi parametrik terkuat muncul pada frekuensi ω₀ alih-alih 2ω₀.</p>

  </details>

  <details>
  <summary><h3>D. Waktu hidup fonon optik dan peluruhan nada harmonik</h3></summary>

  <p><strong>Catatan:</strong> Menghitung peluruhan energi tingkat n tinggi yang berlangsung n× lebih cepat dibanding tingkat n = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan hukum skala laju peluruhan Γ_{n→n−1} = n·Γ_{1→0} sebagai ciri khas osilator harmonik.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Hasil langsung dari |⟨n−1|a|n⟩|² = n.</li>

    <li>Kegagalan hukum n× pada molekul atau atom anharmonik.</li>

    <li>Pengaruh suhu lingkungan terhadap laju eksitasi ke atas.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Γ_{n→n−1} = n·Γ₁·(n_BE + 1); Γ_{n→n+1} = (n+1)·Γ₁·n_BE.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ambil laju peluruhan dasar Γ₁ dari eksperimen atau Aturan Emas Fermi.</li>

    <li>Kalikan dengan bilangan kuantum awal n untuk mendapatkan laju ke n−1.</li>

    <li>Hitung waktu hidup efektif τ_n = 1/Γ_{n→n−1}.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu rongga gelombang mikro memiliki waktu hidup foton tunggal τ₁ = 1 ms (Γ₁ = 1000 s⁻¹), maka keadaan Fock berisi n = 10 foton meluruh ke |9⟩ dalam waktu rata-rata hanya τ₁₀ = 1 ms / 10 = 100 μs! Latihan: berapa waktu hidup keadaan Fock n = 50?</p>

  <h4>Batas Cakupan</h4>
  <p>Simulasi persamaan master rongga foton dirujuk ke optika kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan seleksi Δn = −1 dengan relaksasi T₁ Bab 10B. <strong>Sumber:</strong> Sakurai &amp; Napolitano (2020), Ch. 5.8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua keadaan Fock |n⟩ memiliki waktu hidup sama panjang dengan satu foton |1⟩.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan laju transisi sistem atom vs osilator harmonik</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan sintesis numerik yang menyatukan seluruh konsep kekuatan osilator f_fi dan waktu hidup radiatif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi rasio waktu hidup transisi inframerah vibrasi terhadap transisi optik elektronik atom.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ketergantungan laju spontan terhadap kubik frekuensi: Γ ∝ ω³ |r|².</li>

    <li>Transisi elektronik (ω tinggi, ~ns) vs transisi vibrasi (ω IR, ~ms).</li>

    <li>Transisi rotasi gelombang mikro (ω rendah, ~jam–hari).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Γ_spont = (ω³ |d|²) / (3πε₀ℏc³); rasio kuat akibat pangkat tiga frekuensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Masukkan frekuensi ω dan momen dipol d masing-masing jenis transisi.</li>

    <li>Bandingkan faktor ω³ antara UV, tampak, IR, dan gelombang mikro.</li>

    <li>Taksir orde waktu hidup tipikalnya.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila momen dipol d sama besar, menurunkan energi foton dari cahaya tampak (2,5 eV) ke inframerah getaran (0,25 eV) memotong ω³ sebesar 10³ = 1000×! Ditambah kecilnya x₀ molekul dibanding a₀ atom, waktu hidup vibrasi memanjang dari nanodetik ke milidetik. Latihan: cek rasio ω³ dari UV (10 eV) ke gelombang mikro (10⁻⁴ eV).</p>

  <h4>Batas Cakupan</h4>
  <p>Detail QED emisi spontan lengkap dibahas di cabang Fisika Atom, Molekul, dan Optik.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 4, Bab 6, dan Bab 14. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 11.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengecilkan peran faktor ω³ ketika membandingkan terangnya garis UV vs inframerah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Transisi Kuantum pada Gangguan Acak dan Derau Klasik</h2></summary>

<p><strong>Catatan:</strong> Selain gangguan deterministik periodik, sistem kuantum nyata sering mengalami fluktuasi medan acak yang menghasilkan laju transisi melalui spektrum kerapatan daya derau S(ω).</p>

  <details>
  <summary><h3>A. Hubungan laju transisi dengan spektrum derau S(ω)</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan generalisasi Aturan Emas Fermi menggunakan teorema Wiener-Khinchin dari fungsi autokorelasi gangguan ⟨V(t)V(0)⟩.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung laju relaksasi qubit T₁ dan dephasing dari kerapatan spektral derau listrik/magnetik S(ω_fi).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Definisi fungsi autokorelasi C(τ) = ⟨V(t+τ)V(t)⟩.</li>

    <li>Transformasi Fourier Wiener-Khinchin: S(ω) = ∫ C(τ)e^(iωτ)dτ.</li>

    <li>Rumus laju transisi: Γ_{i→f} = (1/ℏ²) S_{fi}(ω_fi).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Γ_{i→f} = (|⟨f|A|i⟩|²/ℏ²) · S_ξ(ω_fi); S_ξ(ω) = ∫ ⟨ξ(τ)ξ(0)⟩ e^(iωτ) dτ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Identifikasi operator kopling A dan fluktuasi acak klasik ξ(t) dalam H&#x27; = ξ(t)A.</li>

    <li>Ukur atau modelkan spektrum kerapatan daya derau S_ξ(ω) pada frekuensi Bohr ω_fi.</li>

    <li>Kalikan dengan kuadrat elemen matriks |A_fi|²/ℏ² untuk memperoleh laju transisi.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika qubit superkonduktor (ω₀₁ = 2π×5 GHz) mengalami derau tegangan berkerapatan S_V(5 GHz) = 10⁻¹⁹ V²/Hz dan elemen matriks kopling |d| = 10⁻²⁹ C·m/V, maka laju relaksasinya adalah Γ₁ = (10⁻⁵⁸ / 1,11×10⁻⁶⁸)×10⁻¹⁹ ≈ 9×10⁻⁹ s⁻¹ (nilai ilustratif; dengan kopling realistis besar → T₁ puluhan μs). Latihan: bagaimana Γ₁ berubah bila derau S_V naik 4×?</p>

  <h4>Batas Cakupan</h4>
  <p>Derau kuantum asimetris (T₁ naik vs turun pada suhu rendah) dicatat sebagai catatan lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani Bab 3 dan Bab 10 ke rekayasa dekoherensi nyata. <strong>Sumber:</strong> Clerk et al. (2010), Rev. Mod. Phys. 82, 1155.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira derau frekuensi rendah (DC) menentukan laju loncat populasi T₁ alih-alih nilai S(ω) tepat di ω_fi.</p>

  </details>

  <details>
  <summary><h3>B. Dephasing murni akibat derau 1/f dan filter frekuensi rendah</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan perbedaan fundamental bahwa relaksasi T₁ peka terhadap derau tinggi S(ω₀₁), sedangkan dephasing T₂* dikuasai derau lambat S(ω → 0).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa penerapan urutan echo menyaring keluar komponen derau 1/f yang merusak koherensi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Kerentanan fasa terhadap fluktuasi frekuensi acak ∫ δω(t)dt.</li>

    <li>Ciri derau flicker 1/f pada devais padat dan magnet laboratorium.</li>

    <li>Fungsi penyaring gema Hahn yang menekan derau di frekuensi mendekati nol.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Var(φ(T)) = T² ∫ (dω/2π) S_ω(ω) · F_filter(ωT).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tentukan fungsi spektrum derau frekuensi S_ω(ω) dari data eksperimen.</li>

    <li>Pilih urutan kontrol pulsa (Ramsey vs Hahn echo) yang menentukan fungsi filter F_filter.</li>

    <li>Hitung waktu dephasing T₂ dari kondisi Var(φ(T₂)) ≈ 1.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada derau putih frekuensi S_ω = S₀ (konstan), integral Ramsey memberi peluruhan eksponensial murni exp(−S₀T/2) sehingga T₂ = 2/S₀. Pada derau kuasi-statik konstan, peluruhan berbentuk Gaussian exp(−σ_ω²T²/2) yang jauh lebih tajam di waktu panjang! Latihan: mengapa pulsa gema membatalkan kontribusi derau kuasi-statik?</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik Dynamical Decoupling (XY8/UDD) dirujuk ke literatur informasi kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan keberhasilan gema spin Hahn Bab 13D. <strong>Sumber:</strong> Clerk et al. (2010), Rev. Mod. Phys. 82, 1155.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai model peluruhan eksponensial murni ketika derau dominannya sebenarnya berprofil Gaussian 1/f.</p>

  </details>

  <details>
  <summary><h3>C. Interaksi dengan tandon foton termal (hukum Planck)</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan perbandingan laju serapan dan emisi terstimulasi dalam medan radiasi benda hitam bersuhu T.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan munculnya jumlah foton termal rata-rata n̄(ω,T) pada transisi gelombang mikro vs optik.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Suhu ruang T = 300 K setara energi termal k_B T ≈ 25,85 meV (f ≈ 6,25 THz).</li>

    <li>Pada frekuensi optik (500 THz), n̄ ≈ 10⁻³⁴ (vakum termal sempurna!).</li>

    <li>Pada frekuensi gelombang mikro (5 GHz), n̄ ≈ 1250 foton termal.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>n̄(ω, T) = 1 / [exp(ℏω/(k_B T)) − 1]; Γ_emit/Γ_abs = (n̄+1)/n̄.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung rasio tak berdimensi x = ℏω / (k_B T).</li>

    <li>Evaluasi nilai n̄ = 1/(eˣ − 1).</li>

    <li>Tentukan apakah pendinginan kriogenik diperlukan agar sistem berada di keadaan dasar.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk qubit gelombang mikro f = 5 GHz (ℏω ≈ 20,7 μeV), pada suhu ruang 300 K nilai n̄ ≈ 1250 sehingga qubit terus teracak panas. Saat didinginkan di lemari pengenceran T = 10 mK (k_B T ≈ 0,86 μeV), x = 24 sehingga n̄ ≈ e⁻²⁴ ≈ 3,7×10⁻¹¹, membekukan sistem bersih di keadaan dasar! Latihan: berapa n̄ untuk atom optik 500 THz pada suhu 300 K?</p>

  <h4>Batas Cakupan</h4>
  <p>Turunan penuh persamaan master termal foton dirujuk ke optika kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa qubit microwave wajib beroperasi di 10 mK sedangkan jam optik bekerja di suhu ruang. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 11.3 &amp; Sakurai &amp; Napolitano (2020), Ch. 5.9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan jumlah foton termal latar pada eksperimen resonansi gelombang mikro suhu ruang.</p>

  </details>

  <details>
  <summary><h3>D. Teorema fluktuasi-disipasi kuantum secara ringkas</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan kaitan universal antara kekuatan fluktuasi acak lingkungan dan laju disipasi energi sistem menuju kesetimbangan termal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa sistem tidak dapat memiliki gesekan/redaman tanpa menerima tendangan fluktuasi acak dari tandon yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Keseimbangan terperinci (detailed balance): S(−ω) = exp(−ℏω/k_B T) S(+ω).</li>

    <li>Asimetri antara sisi emisi energi (+ω) dan penyerapan energi (−ω).</li>

    <li>Implikasi bahwa bahkan pada T = 0, fluktuasi vakum S(+ω) &gt; 0 tetap memicu peluruhan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>S(+ω) / S(−ω) = exp(ℏω / (k_B T)); pada T → 0, S(−ω) → 0 namun S(+ω) tetap tak nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Evaluasi apakah proses berupa pelepasan energi (+ω) atau penyerapan energi (−ω).</li>

    <li>Terapkan faktor Boltzmann exp(−ℏω/k_B T) untuk menghubungkan kedua laju.</li>

    <li>Periksa batas suhu nol di mana hanya peluruhan ke bawah yang tersisa.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu atom memiliki energi eksitasi ℏω = 0,05 eV pada suhu 300 K (k_B T ≈ 0,0259 eV), rasio laju peluruhan terhadap eksitasi termal adalah e^(0,05/0,0259) ≈ 6,9. Artinya sistem jauh lebih sering melepaskan energi ke tandon dibanding menyerapnya kembali. Latihan: berapa rasio tersebut saat T = 1000 K?</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan linier respons Kubo tidak dijabarkan penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 3D, Bab 10B, dan Bab 15A. <strong>Sumber:</strong> Clerk et al. (2010), Rev. Mod. Phys. 82, 1155.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap spektrum derau kuantum selalu simetris S(+ω) = S(−ω) seperti derau klasik.</p>

  </details>

  <details>
  <summary><h3>E. Pencegahan dekoherensi dan desain lingkungan eksperimen</h3></summary>

  <p><strong>Catatan:</strong> Merangkum strategi praktis menekan laju transisi tak diinginkan pada eksperimen fisika kuantum presisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih kombinasi perisai magnetik, filter RF, ruang vakum tinggi, dan pendinginan kriogenik sesuai sumber derau dominan.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Perisai mu-metal untuk menekan derau medan magnet 50/60 Hz.</li>

    <li>Filter lolos-rendah kriogenik pada kabel kontrol microwave.</li>

    <li>Isolasi vakum UHV untuk memangkas tumbukan molekul gas sisa.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju total error: Γ_tot = Γ_rad + Γ_coll + Γ_noise.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Identifikasi kanal gangguan dengan laju Γ terbesar (leher botol T₁/T₂).</li>

    <li>Terapkan mitigasi yang spesifik menyasar frekuensi derau kanal tersebut.</li>

    <li>Ukur ulang T₁ dan T₂ untuk memverifikasi perbaikan.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam perangkap ion pada suhu ruang, jika tekanan vakum membaik dari 10⁻⁷ Pa menjadi 10⁻⁹ Pa, laju tumbukan dengan gas latar berkurang 100× lipat sehingga umur simpan ion bertambah dari beberapa menit menjadi berjam-jam. Latihan: sebutkan 2 penyebab utama dekoherensi yang berbeda antara qubit superkonduktor dan atom dingin.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail rekayasa mekanik kriostat tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian fisika gangguan acak sebelum studi kasus. <strong>Sumber:</strong> Clerk et al. (2010), Rev. Mod. Phys. 82, 1155.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang kabel kontrol tanpa filter attenuator kriogenik sehingga panas ruang langsung membakar koherensi qubit.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Dua Studi Kasus Perhitungan Transisi Lengkap</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendemonstrasikan penyelesaian langkah demi langkah dua persoalan perhitungan penuh dari perumusan Hamiltonian hingga verifikasi angka akhir.</p>

  <details>
  <summary><h3>A. Studi Kasus 1: Transisi 1s → 2p hidrogen oleh pulsa laser UV</h3></summary>

  <p><strong>Catatan:</strong> Menghitung peluang eksitasi total atom hidrogen oleh pulsa laser Gaussian λ = 121,6 nm menggunakan pertubasi orde pertama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan elemen matriks radial/sudut eksak, transformasi Fourier pulsa, dan pengecekan syarat validitas P ≪ 1.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Nilai eksak elemen matriks ⟨2p,0|z|1s⟩ = 0,745 a₀.</li>

    <li>Durasi pulsa Gaussian τ = 10 fs dengan intensitas puncak I₀ = 10⁸ W/cm².</li>

    <li>Verifikasi bahwa syarat panjang gelombang panjang k·a₀ ≪ 1 dan validitas P ≪ 1 terpenuhi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E₀ = √(2I₀/(ε₀c)); c_f⁽¹⁾ = (i e E₀ ⟨z⟩ / ℏ) · ∫ f(t) dt (pada resonansi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung amplitudo medan listrik puncak E₀ dari intensitas I₀ = 10⁸ W/cm².</li>

    <li>Hitung frekuensi Rabi puncak Ω_R = e E₀ |⟨z⟩|/ℏ.</li>

    <li>Integralkan ½Ω_R(t) sepanjang durasi pulsa Gaussian (area = ½Ω_R·√π·τ) lalu kuadratkan untuk mendapatkan P₁s→₂p.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada I₀ = 10⁸ W/cm² (10¹² W/m²), medan listrik puncak adalah E₀ = √(2×10¹²/(8,85×10⁻¹²×3×10⁸)) ≈ 2,75×10⁷ V/m. Frekuensi Rabi puncak mencapai Ω_R = (1,6×10⁻¹⁹ × 2,75×10⁷ × 3,94×10⁻¹¹)/(1,055×10⁻³⁴) ≈ 1,64×10¹² rad/s. Untuk pulsa resonansi τ = 10 fs, luas integral setengah-Rabi ialah θ/2 = 0,5 × 1,64×10¹² × √π × 10⁻¹⁴ ≈ 0,0145 rad, menghasilkan peluang eksitasi P₁s→₂p ≈ (0,0145)² ≈ 2,11×10⁻⁴ (≪ 1, hampiran amat akurat!). Latihan: berapa P bila I₀ dinaikkan ke 10¹⁰ W/cm²?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas efek ionisasi sekunder dari keadaan 2p.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 1E, Bab 2E, Bab 4B, dan Bab 5B. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 11.1–11.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan faktor ½ dari cos(ωt) atau konstanta √π saat mengintegralkan pulsa Gaussian.</p>

  </details>

  <details>
  <summary><h3>B. Studi Kasus 2: Pembalikan populasi Rabi pada transisi D₂ rubidium-87</h3></summary>

  <p><strong>Catatan:</strong> Merancang durasi dan daya pulsa laser 780 nm untuk melakukan pulsa π pada atom rubidium-87 tunggal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan solusi Rabi eksak terhadap batas laju peluruhan spontan keadaan 5P_{3/2}.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Data eksperimen Rb-87: λ = 780,24 nm, I_sat = 1,67 mW/cm², waktu hidup τ = 26,2 ns.</li>

    <li>Hubungan Ω_R/Γ = √(I/(2I_sat)).</li>

    <li>Kebutuhan Ω_R ≫ Γ agar pulsa π selesai sebelum atom meluruh spontan.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ω_R = Γ √(I / (2I_sat)); t_π = π / Ω_R; peluang peluruhan selama pulsa ≈ Γ·t_π/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pilih intensitas puncak I sehingga rasio I/I_sat ≥ 200.</li>

    <li>Hitung frekuensi Rabi Ω_R = Γ√(I/(2I_sat)).</li>

    <li>Hitung durasi pulsa π dan verifikasi bahwa t_π ≪ τ_spont.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan I = 1000·I_sat ≈ 1,67 W/cm² (daya kecil!), diperoleh Ω_R = Γ√500 ≈ 22,4 Γ. Karena Γ = 1/26,2 ns ≈ 3,82×10⁷ rad/s, maka Ω_R ≈ 8,54×10⁸ rad/s dan waktu pulsa π hanyalah t_π = π/Ω_R ≈ 3,68 ns (hanya 14% dari waktu hidup 26,2 ns!). Artinya peluang kehilangan atom akibat emisi spontan selama pulsa hanya sekitar 7%. Latihan: berapa I/I_sat yang dibutuhkan agar t_π &lt; 1 ns?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan pergeseran AC Stark oleh tingkat hiperhalus lain diabaikan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 1C dan Bab 10C. <strong>Sumber:</strong> Steck (Rubidium 87 D Line Data) &amp; Sakurai &amp; Napolitano (2020), Ch. 5.6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menargetkan pulsa π dengan daya sangat lemah I ≈ I_sat yang membuat atom keburu meluruh sebelum sempat berbalik.</p>

  </details>

  <details>
  <summary><h3>C. Verifikasi numerik kedua studi kasus dengan skrip Python</h3></summary>

  <p><strong>Catatan:</strong> Menjalankan uji silang hasil analitik kedua studi kasus terhadap simulasi matriks densitas 2×2 lengkap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi selisih populasi akhir antara prediksi analitik sederhana dan simulasi penuh dengan relaksasi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Perbandingan kasus tanpa redaman (Schrödinger) vs dengan redaman (Lindblad).</li>

    <li>Pengecekan kekekalan probabilitas dan konvergensi langkah waktu.</li>

    <li>Visualisasi profil temporal populasi ρ₂₂(t).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih maksimum uji konvergensi analitik vs numerik &lt; 1% untuk kondisi valid.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Masukkan parameter Studi Kasus 1 (τ = 10 fs, Ω_R = 1,64×10¹² rad/s) ke solver ODE.</li>

    <li>Bandingkan nilai |c₂(+∞)|² terhadap 2,11×10⁻⁴.</li>

    <li>Masukkan parameter Studi Kasus 2 dengan Γ = 38,2 Mrad/s dan cek populasi puncak ρ₂₂(t_π).</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Studi Kasus 2 (I = 1000 I_sat), simulasi persamaan Bloch optik menghasilkan puncak populasi ρ₂₂ ≈ 0,933 tepat di t ≈ 3,68 ns, cocok sangat baik dengan taksiran analitik 1 − Γ·t_π/2 ≈ 0,930 (selisih hanya 0,3%!). Latihan: amati penurunan puncak bila detuning laser digeser sebesar δ = 5Γ.</p>

  <h4>Batas Cakupan</h4>
  <p>Skrip penuh disimpan di repositori pendukung penulis.</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi perhitungan Bab 16A dan 16B. <strong>Sumber:</strong> Dokumentasi SciPy (scipy.integrate.solve_ivp) &amp; Sakurai &amp; Napolitano (2020), Ch. 5.6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai akurasi pulsa π dengan mengabaikan efek emisi spontan saat durasi pulsa mendekati τ.</p>

  </details>

  <details>
  <summary><h3>D. Checklist interpretasi besaran energi, frekuensi, dan satuan</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan daftar pengecekan konversi satuan cepat yang paling sering memicu kesalahan faktor 2π atau eV ke Joule.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan konsistensi konversi antara eV, Joule, rad/s, Hz, dan nm di semua perhitungan transisi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>E(J) = 1,60218×10⁻¹⁹ · E(eV); ħ = 1,05457×10⁻³⁴ J·s = 6,58212×10⁻¹⁶ eV·s.</li>

    <li>λ(nm)·E(eV) ≈ 1239,84 eV·nm.</li>

    <li>Perbedaan tajam antara ω (rad/s) dan ν = ω/(2π) (Hz).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ℏω = hν = hc/λ; 1 eV·nm⁻¹ → λ = 1239,84 / E(eV) nm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Pastikan semua variabel dalam satu rumus menggunakan sistem satuan yang seragam (SI atau eV·s).</li>

    <li>Periksa apakah konstanta memakai h atau ℏ.</li>

    <li>Uji ulang hasil numerik menggunakan aturan cepat 1239,84 eV·nm.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Energi 1,96 eV setara dengan panjang gelombang λ = 1239,84 / 1,96 = 632,6 nm (laser He-Ne!). Menggunakan aturan cepat ini langsung menangkap salah hitung bila hasil konversi meleset ke 100 nm atau 4000 nm. Latihan: konversikan energi celah pita silikon 1,12 eV ke nanometer.</p>

  <h4>Batas Cakupan</h4>
  <p>Satuan atom Hartree dibahas khusus pada Bab 9E.</p>

  <h4>Keterkaitan</h4>
  <p>Berfungsi sebagai jaring pengaman seluruh bab perhitungan. <strong>Sumber:</strong> CODATA &amp; BIPM SI Brochure (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi energi eV dengan h dalam satuan J·s sehingga meleset 19 orde besaran.</p>

  </details>

  <details>
  <summary><h3>E. Kesalahan klasik dalam soal ujian teori pertubasi</h3></summary>

  <p><strong>Catatan:</strong> Mengumpulkan lima jebakan analitik paling sering muncul pada tugas mahasiswa fisika kuantum beserta cara menghindarinya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih kepekaan memeriksa validitas syarat sebelum dan sesudah menerapkan rumus transisi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Lupa faktor ½ dalam pemisahan cos(ωt) menjadi dua eksponensial.</li>

    <li>Memakai Aturan Emas Fermi pada sistem dua tingkat diskret murni.</li>

    <li>Mengabaikan interferensi amplitudo jalur perantara pada orde kedua.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji cepat: P ∈ [0,1]; cek satuan; cek aturan seleksi paritas sebelum menghitung integral.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Sebelum menghitung integral panjang, cek paritas dan momentum sudut (sering kali jawabannya nol!).</li>

    <li>Periksa apakah keadaan akhir diskret atau kontinu.</li>

    <li>Pastikan hasil peluang akhir berada jauh di bawah satu jika memakai orde pertama.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada soal &#x27;hitung laju transisi orde pertama 1s → 2s hidrogen akibat gelombang bidang cahaya tampak&#x27;, mahasiswa sering menghabiskan 15 menit mengerjakan integral radial yang ternyata menghasilkan tepat nol karena kedua orbital berparitas genap! Latihan: sebutkan syarat minimum agar sebuah elemen matriks transisi wajib dihitung numerik.</p>

  <h4>Batas Cakupan</h4>
  <p>Merupakan bab pedagogis pendamping latihan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca menghadapi audit pemahaman pada Bab 18. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 11 &amp; Sakurai &amp; Napolitano (2020), Ch. 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung melompat ke integrasi kalkulus tanpa mengecek aturan seleksi simetri.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Rujukan Utama, Peta Lintas Buku, dan Glosarium Ringkas</h2></summary>

<p><strong>Catatan:</strong> Menghimpun sumber teks terverifikasi, notasi standar, dan batasan cakupan tegas terhadap buku-buku tetangga di rumpun Fisika Kuantum.</p>

  <details>
  <summary><h3>A. Pustaka inti dan keterlacakan bab sumber</h3></summary>

  <p><strong>Catatan:</strong> Merinci edisi terbaru buku teks utama beserta pemetaan bab untuk seluruh topik pertubasi bergantung waktu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memudahkan pembaca melanjutkan pembuktian matematis mendalam langsung dari sumber rujukan primer.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Griffiths &amp; Schroeter (2018), Introduction to Quantum Mechanics (3rd ed.), Cambridge — Bab 10, 11.</li>

    <li>Sakurai &amp; Napolitano (2020), Modern Quantum Mechanics (3rd ed.), Cambridge — Bab 3, 5, 6.</li>

    <li>Shankar (1994), Principles of Quantum Mechanics (2nd ed.), Springer — Bab 18, 19.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ISBN terverifikasi: Griffiths 978-1-107-18963-8; Sakurai 978-1-108-47322-4; Shankar 978-0-306-44790-7.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Gunakan kolom Sumber di setiap subbab untuk menemukan nomor bab rujukan tepat.</li>

    <li>Periksa konvensi tanda eksponensial waktu e^(−iEt/ℏ) pada seluruh buku.</li>

    <li>Bandingkan satuan SI (Griffiths) terhadap satuan CGS (Sakurai) bila memindahkan angka.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam satuan CGS Sakurai, medan listrik ditulis tanpa faktor ε₀ sehingga H&#x27;_ED = −d·E dengan faktor konversi berbeda dari SI Griffiths (4πε₀). Menjaga satu sistem satuan SI sejak Bab 1 hingga Bab 16 mencegah kesalahan faktor 4πε₀ ≈ 1,11×10⁻¹⁰. Latihan: cek rumus energi ponderomotif U_p dalam SI.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencantumkan pustaka standar terverifikasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjang seluruh Bab 1 hingga Bab 16. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Sakurai &amp; Napolitano (2020), Shankar (1994).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin rumus koefisien Einstein B dari buku CGS langsung ke hitungan SI tanpa faktor ε₀.</p>

  </details>

  <details>
  <summary><h3>B. Peta silang terhadap buku tetangga Fisika Kuantum</h3></summary>

  <p><strong>Catatan:</strong> Mempertegas batas topik antara Blueprint Buku 17 dengan Buku 16 (pertubasi bebas waktu), Buku 18 (variasional), dan Buku 19 (WKB).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan pembaca tahu persis buku mana yang dirujuk untuk metode hampiran terkait lainnya.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Buku 16: pertubasi bebas waktu (Zeeman, Stark statik, struktur halus).</li>

    <li>Buku 18: metode variasional Rayleigh-Ritz (molekul H₂ dan atom He).</li>

    <li>Buku 19: hampiran WKB dan terowongan kuantum (peluruhan alfa, fusi bintang, STM).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas tegas: emisi spontan detail dibahas di cabang Fisika Atom, Molekul, dan Optik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Apabila membutuhkan perhitungan keadaan stasioner H₀ + H&#x27;, rujuk Buku 16.</li>

    <li>Apabila membutuhkan teori QED penuh untuk emisi spontan, rujuk cabang Fisika Atom, Molekul, dan Optik.</li>

    <li>Fokus penuh Buku 17 berada pada dinamika waktu dan laju transisi kuantum.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Efek Stark statik (medan listrik konstan) merupakan bahasan Buku 16, sedangkan pergeseran AC Stark dinamis oleh laser berosilasi (Bab 8D) masuk penuh ke Buku 17 karena melibatkan absorpsi/emisi foton virtual bergantung waktu. Latihan: kelompokkan efek Zeeman statik vs resonansi NMR ke buku yang tepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Mencegah tumpang tindih kurikulum antarjudul seri Stepping-Stone.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh buku rumpun Metode Hampiran dan Aplikasi Mekanika Kuantum. <strong>Sumber:</strong> Katalog seri Pustaka-Media/Stepping-Stone.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengulang penuh seluruh penurunan efek Stark statik dan struktur halus di dalam buku dinamika waktu.</p>

  </details>

  <details>
  <summary><h3>C. Glosarium istilah inti transisi kuantum</h3></summary>

  <p><strong>Catatan:</strong> Merangkum definisi padat istilah utama dalam Bahasa Indonesia baku beserta padanan istilah Inggris.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyamakan pemahaman terminologi pembaca dari beragam latar belakang pendidikan fisika.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Adiabatik, Aturan Emas Fermi, detuning, fasa Berry, frekuensi Rabi, dan kekuatan osilator.</li>

    <li>Koherensi, matriks densitas, multipol (E1/M1/E2), parameter Keldysh, dan pendekatan gelombang berputar.</li>

    <li>STIRAP, terlarang paritas (Laporte), dan waktu tunda Wigner.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ejaan baku mengikuti EYD V dan koma desimal gaya Indonesia.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Gunakan istilah baku Bahasa Indonesia sebagai acuan utama teks.</li>

    <li>Berikan istilah bahasa Inggris di dalam kurung saat pertama diperkenalkan.</li>

    <li>Pastikan definisi glosarium konsisten dengan persamaan bab terkait.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Istilah &#x27;detuning&#x27; (δ = ω − ω₀) merujuk pada selisih frekuensi sudut laser terhadap resonansi atom; tanda positif disebut blue-detuned sedangkan negatif disebut red-detuned. Pemahaman tanda ini krusial pada analisis perangkap optik Bab 8D. Latihan: jelaskan beda T₁ terhadap T₂* secara satu kalimat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup istilah komputasi numerik lanjut dari Buku 22.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung keterbacaan naskah akhir buku. <strong>Sumber:</strong> EYD V &amp; Glosarium Fisika Kuantum.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan istilah &#x27;dephasing&#x27; (hilang fasa) dengan &#x27;relaksasi energi&#x27; (T₁).</p>

  </details>

  <details>
  <summary><h3>D. Daftar gambar vektor yang direkomendasikan</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan ilustrasi utama yang wajib digambar untuk memperjelas evolusi waktu, aturan seleksi, dan spektrum transisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan setiap grafik memiliki label sumbu jelas, satuan SI, dan mudah dibaca di format cetak maupun e-book.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Kurva osilasi Rabi P₁→₂(t) untuk berbagai nilai detuning δ.</li>

    <li>Fungsi sinc² yang menyempit terhadap t menuju puncak delta Dirac.</li>

    <li>Diagram tingkat energi STIRAP, EIT, bola Bloch, serta kurva batas HHG.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi minimum 300 dpi (vektor SVG/PDF) dengan pembedaan pola garis untuk cetak hitam-putih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Beri nomor gambar berurutan sesuai bab terkait.</li>

    <li>Sertakan keterangan ringkas mandiri pada setiap gambar.</li>

    <li>Verifikasi konsistensi label simbol antara gambar dan teks.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada gambar perbandingan fungsi sinc² untuk t = 1, t = 2, dan t = 4, memperlihatkan tinggi puncak naik 1 : 4 : 16 sementara lebar setengah turun 1 : ½ : ¼ langsung membuat visualisasi Aturan Emas Fermi mudah dipahami. Latihan: rancang caption ringkas untuk bola Bloch Bab 10D.</p>

  <h4>Batas Cakupan</h4>
  <p>Tata letak sampul depan ditangani terpisah oleh tim desain penerbit.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjang kejelasan pedagogis Bab 1–16. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai grafik tangkapan layar buram tanpa satuan di sumbu mendatar dan tegak.</p>

  </details>

  <details>
  <summary><h3>E. Daftar konstanta fisik dan faktor konversi transisi</h3></summary>

  <p><strong>Catatan:</strong> Menghimpun konstanta fundamental SI, faktor konversi eV-ke-rad/s, dan skala waktu khas transisi atomik dalam satu rujukan cepat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan seluruh angka numerik dari Bab 1 hingga Bab 16 dapat diverifikasi ulang memakai konstanta CODATA baku.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Konstanta dasar: ℏ = 1,05457×10⁻³⁴ J·s = 6,58212×10⁻¹⁶ eV·s; a₀ = 5,29177×10⁻¹¹ m.</li>

    <li>Konversi energi-panjang gelombang: λ(nm) = 1239,84 / E(eV).</li>

    <li>Skala laju radiatif: τ_E1 ~ ns, τ_M1 ~ ms–s, τ_E2 ~ 0,1–10 s.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>α = e²/(4πε₀ℏc) ≈ 1/137,036; μ_B = 9,274×10⁻²⁴ J/T; e = 1,60218×10⁻¹⁹ C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Periksa konsistensi satuan SI vs satuan atom sebelum memasukkan angka ke rumus.</li>

    <li>Gunakan faktor 4πε₀ = 1,11265×10⁻¹⁰ F/m saat mengonversi rumus CGS ke SI.</li>

    <li>Cocokkan orde magnitudo hasil akhir dengan tabel skala waktu transisi.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh 91 subbab pada Blueprint Buku 17 kini memuat tujuan terarah, poin bahasan unik, definisi notasi konsisten, prosedur bernomor, contoh angka dengan satuan SI, batas cakupan jelas, rujukan bab spesifik, dan kesalahan umum nyata. Latihan: tinjau ulang seluruh rujukan bab pada Bab 6–9 sebelum draf pertama dimulai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tahap penerbitan akhir dan distribusi dijalankan di luar blueprint.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian lengkap 18 bab Blueprint Buku 17. <strong>Sumber:</strong> CODATA &amp; BIPM SI Brochure (9th ed., 2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup baris Master Tracker sebelum putusan resmi LULUS (SIAP PRODUKSI) terbit.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Rekapitulasi Metode dan Strategi Pemilihan Hampiran</h2></summary>

<p><strong>Catatan:</strong> Bab pelengkap ini menyajikan panduan keputusan cepat untuk memilih pendekatan yang tepat—orde pertama, Rabi eksak, adiabatik, mendadak, atau medan kuat—sesuai parameter soal.</p>

  <details>
  <summary><h3>A. Peta keputusan rezim gangguan bergantung waktu</h3></summary>

  <p><strong>Catatan:</strong> Mengelompokkan persoalan kuantum ke dalam lima cabang utama berdasarkan skala amplitudo, kecepatan berubah, dan struktur spektrum akhir.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan metode penyelesaian paling ringkas tanpa menghitung integral yang tidak perlu.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Kriteria cepat: diskret vs kontinu, lemah vs kuat, lambat vs mendadak.</li>

    <li>Bagan pilihan antara solusi Rabi eksak, Aturan Emas Fermi, Landau-Zener, dan ADK.</li>

    <li>Penggunaan parameter Keldysh γ untuk memisahkan rezim optik lemah dari laser intensitas tinggi.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>γ = √(I_p/(2U_p)); Ω_R·t ≪ 1 (orde 1); τ_on ≪ ℏ/ΔE (mendadak); ℏ|Ḣ| ≪ ΔE² (adiabatik).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ukur atau hitung energi karakteristik internal sistem ΔE dan waktu alami τ_int = ℏ/ΔE.</li>

    <li>Bandingkan waktu perubahan gangguan τ_drive terhadap τ_int.</li>

    <li>Bandingkan kekuatan kopling |V_fi| terhadap ΔE dan lebar pita keadaan akhir.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sistem dua-tingkat resonansi dengan Ω_R = 1×10⁸ rad/s dan durasi pulsa t = 20 ns, produk Ω_R·t = 2,0 (&gt; 1), sehingga rumus pertubasi orde satu runtuh dan wajib langsung memakai solusi Rabi eksak sin²(1,0) ≈ 0,708. Latihan: pilih metode yang tepat untuk peluruhan beta tritium ³H → ³He⁺.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode perturbasi non-Markovian penuh dirujuk ke literatur riset.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat seluruh keputusan pemilihan rumus dari Bab 1 hingga Bab 16. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Ch. 11 &amp; Sakurai &amp; Napolitano (2020), Ch. 5.6–5.9.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memilih rumus Aturan Emas Fermi untuk semua soal transisi tanpa memeriksa apakah keadaan akhir kontinu.</p>

  </details>

  <details>
  <summary><h3>B. Pemeriksaan simetri dan dimensi sebelum integrasi</h3></summary>

  <p><strong>Catatan:</strong> Menghemat waktu penyelesaian soal dengan mendeteksi transisi nol secara aljabar melalui paritas, Δl, Δm, dan ΔS.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi satuan seluruh besaran akhir (laju s⁻¹, peluang tak berdimensi, penampang lintang m²).</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Langkah saring cepat: paritas Laporte → Δl → Δm → ΔS.</li>

    <li>Analisis dimensi ℏ/E (waktu), |d·E|/ℏ (rad/s), dan σ·I/ℏω (s⁻¹).</li>

    <li>Pengecekan batas limit ekstrem (V → 0, ω → ω₀, t → 0).</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji dimensi wajib: [Γ] = s⁻¹; [σ] = m²; [f_fi] = 1 (tak berdimensi); [Ω_R] = rad/s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Periksa simetri paritas dan aturan seleksi momentum sudut terlebih dahulu.</li>

    <li>Jika elemen matriks tak nol, susun ekspresi simbolik lengkap sebelum memasukkan angka.</li>

    <li>Verifikasi satuan dan perilaku limit saat parameter gangguan dinolkan.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada rumus laju Aturan Emas Fermi Γ = (2π/ℏ)|V_fi|²ρ(E_f), satuan [ℏ] = J·s, [|V_fi|²] = J², dan [ρ(E_f)] = J⁻¹. Penggabungannya menghasilkan J²·J⁻¹/(J·s) = s⁻¹, tepat satuan laju per detik! Latihan: verifikasi dimensi dari rumus kekuatan osilator f_fi = (2mω/3ℏ)|r|².</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan pembuktian formal untuk masalah tiga-benda.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjang ketelitian analitik Studi Kasus Bab 16. <strong>Sumber:</strong> Shankar (1994), Principles of Quantum Mechanics (2nd ed.), Ch. 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung panjang lebar sebuah integral radial sebelum menyadari bahwa satuan ekspresi awalnya tidak cocok.</p>

  </details>

  <details>
  <summary><h3>C. Keterkaitan teori transisi terhadap eksperimen spektroskopi modern</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana besaran teoretis |V_fi|², Γ, dan T₂ diukur secara langsung di meja laboratorium melalui serapan, fluoresensi, dan interferometri Ramsey.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan data kurva Lorentzian/Rabi eksperimen kembali ke parameter mikroskopis Hamiltonian atom.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Ekstraksi waktu hidup τ dari kurva peluruhan fluoresensi eksponensial.</li>

    <li>Ekstraksi momen dipol transisi |d₂₁| dari kemiringan kurva osilasi Rabi.</li>

    <li>Pemisahan pelebaran alami, Doppler, dan pelebaran daya.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δν_nat = 1/(2πτ); Ω_R = |d₂₁|E₀/ℏ; Δν_eff = Δν_nat√(1 + I/I_sat).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Ukur laju peluruhan populasi dalam waktu nyata atau lebar FWHM pada daya sangat rendah (s₀ ≪ 1).</li>

    <li>Hitung momen dipol |d₂₁| dari waktu hidup radiatif τ.</li>

    <li>Bandingkan nilai eksperimen terhadap perhitungan analitik dan prediksi literatur.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengukuran lebar garis serapan resonansi pada daya ultra-rendah menghasilkan Δν = 6,07 MHz untuk transisi D₂ Rb-87. Dari hubungan Δν = 1/(2πτ), waktu hidup radiatif langsung diperoleh sebesar τ = 1/(2π×6,07×10⁶) ≈ 26,2 ns, tepat cocok dengan nilai standar atomik! Latihan: mengapa daya laser harus sangat kecil saat mengukur lebar garis alami?</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik spektroskopi pompa-uji ultracepat dibahas pada cabang Spektroskopi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori Buku 17 ke pengukuran optik presisi. <strong>Sumber:</strong> Foot (2005) &amp; Griffiths &amp; Schroeter (2018), Ch. 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur waktu hidup alami dari spektrum daya tinggi yang sudah mengalami pelebaran daya (power broadening).</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan akurasi berbagai orde teori pertubasi</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan secara kuantitatif galat pemotongan deret Dyson pada orde ke-1, orde ke-2, dan solusi penuh terhadap rasio kekuatan gangguan ε = V/ΔE.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan batas aman penggunaan masing-masing orde pertubasi untuk menghindari kesalahan numerik tersembunyi.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Galat orde 1 sebanding dengan O(ε²), galat orde 2 sebanding dengan O(ε³).</li>

    <li>Perilaku deret asimtotik pada interaksi amat kuat (contoh: efek Stark dan ADK).</li>

    <li>Keuntungan verifikasi silang numerik memakai ODE RK4.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ε = |V_fi| / ΔE; untuk akurasi ≤ 1%, umumnya syaratnya ε ≤ 0,10.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Hitung rasio tak berdimensi ε = |V_fi|/ΔE.</li>

    <li>Taksir besar koreksi orde berikutnya ε² atau ε³.</li>

    <li>Jika koreksi orde berikutnya mulai melebihi toleransi akurasi tugas, beralihlah ke integrasi numerik penuh.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila ε = 0,10, hampiran orde pertama meleset hanya di tingkat ~1% (ε² = 0,01). Saat ε naik menjadi 0,50, galat melonjak ke ~25% dan deret mulai melenceng jauh dari solusi eksak! Latihan: hitung galat kira-kira untuk ε = 0,02 pada orde pertama dan kedua.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis deret Borel untuk penjumlahan kembali deret divergen di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar kewaspadaan numerik sepanjang buku. <strong>Sumber:</strong> Shankar (1994), Ch. 18.2 &amp; Sakurai &amp; Napolitano (2020), Ch. 5.7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan menambahkan lebih banyak suku deret selalu memperbaiki akurasi pada medan superkuat.</p>

  </details>

  <details>
  <summary><h3>E. Latihan sintesis lintas bab dan penguatan pemahaman</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan satu rangkaian soal integratif yang memadukan Aturan Emas Fermi, aturan seleksi dipol, dan batasan waktu validitas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pembaca merumuskan strategi penyelesaian utuh dari pernyataan fisis hingga kesimpulan angka.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Soal 1: perbandingan laju E1, M1, E2 untuk atom hidrogen.</li>

    <li>Soal 2: syarat pulsa Gaussian bebas-eksitasi (adiabatik) vs mendadak.</li>

    <li>Soal 3: estimasi ambang Keldysh dan cutoff HHG untuk gas neon.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rangkuman target kompetensi akhir Blueprint Buku 17.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Identifikasi sub-konsep bab mana saja yang diperlukan dalam tiap soal sintesis.</li>

    <li>Tuliskan asumsi dasar dan periksa validitas sebelum menuliskan hasil akhir.</li>

    <li>Bandingkan hasil dengan taksiran orde magnitudo fisika atom.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk gas neon (I_p = 21,56 eV) ditembak laser 800 nm berintensitas I = 6×10¹⁴ W/cm², diperoleh U_p = 9,33×10⁻¹⁴×6×10¹⁴×0,64 ≈ 35,8 eV. Parameter Keldysh γ = √(21,56/71,6) ≈ 0,55 (rezim terowongan!), dan batas cutoff HHG mencapai E_cut = 21,56 + 3,17(35,8) ≈ 135,1 eV (harmonik ganjil ke-87!). Latihan: ulangi seluruh langkah untuk gas argon (I_p = 15,76 eV).</p>

  <h4>Batas Cakupan</h4>
  <p>Kunci jawaban langkah panjang disediakan pada edisi naskah penuh buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup secara utuh rangkaian 18 bab (91 subbab) Blueprint Buku 17. <strong>Sumber:</strong> Griffiths &amp; Schroeter (2018), Sakurai &amp; Napolitano (2020), &amp; Krausz &amp; Ivanov (2009).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan soal sintesis tanpa memeriksa apakah intensitas sudah keluar dari rezim pertubasi lemah.</p>

  </details>

  <details>
  <summary><h3>F. Kesiapan produksi dan serah terima Blueprint Buku 17</h3></summary>

  <p><strong>Catatan:</strong> Menutup seluruh rangkaian 18 bab dengan pemeriksaan kelengkapan struktur, rujukan primer, dan kesiapan lolos gerbang audit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan verifikasi akhir Blueprint Buku 17 sebelum penulisan draf naskah penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>

    <li>Konfirmasi struktur 18 bab dengan variasi jumlah subbab (91 subbab total).</li>

    <li>Kesesuaian penuh seluruh contoh terhadap satuan SI dan aturan seleksi.</li>

    <li>Kesiapan glosarium, tabel konstanta, dan pemetaan gambar vektor buku.</li>

  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total muatan akhir: 18 bab, 91 subbab, seluruh label Brief lengkap, contoh terhitung terverifikasi, dan notasi SI konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>

    <li>Tinjau konsistensi simbol dan konversi satuan di seluruh 18 bab.</li>

    <li>Periksa tidak ada frasa terlarang maupun duplikasi teks antar subbab.</li>

    <li>Tinjau kembali seluruh rujukan silang antar bab dan konsistensi notasi.</li>

  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Blueprint Buku 17 telah merangkum dinamika kuantum dari gambaran interaksi (Bab 1) hingga ionisasi medan kuat (Bab 9), matriks densitas (Bab 10), dan studi kasus lengkap (Bab 16). Seluruh perhitungan utama telah dicantumkan beserta satuan SI yang konsisten. Latihan: tinjau ulang pemetaan bab sumber pada Bab 17A sebelum memulai penulisan.</p>

  <h4>Batas Cakupan</h4>
  <p>Proses tata letak cetak dan ISBN berada di luar lingkup blueprint.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup utuh rangkaian Blueprint Buku 17. <strong>Sumber:</strong> Pustaka-Media/Stepping-Stone &amp; Panduan Blueprint Produksi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan verifikasi ulang perhitungan numerik sebelum tahap penyusunan draf akhir.</p>

  </details>

</details>

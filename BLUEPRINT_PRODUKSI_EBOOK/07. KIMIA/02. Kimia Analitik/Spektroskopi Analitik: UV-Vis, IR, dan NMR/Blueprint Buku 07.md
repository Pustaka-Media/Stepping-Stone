<h1>UV-Vis Spectroscopy: Hukum Beer-Lambert</h1>

<h2>Daftar Bab Buku 07</h2>

<p><strong>Batas Cakupan:</strong> UV-Vis (hukum Beer-Lambert, absorbansi, transmittance, panjang gelombang, spektrofotometer); aplikasi (kuantifikasi protein, DNA, logam kompleks, obat); aplikasi klinik dan industri. TIDAK membahas IR (dibahas di Buku 08)</p>

<p><strong>Referensi Utama:</strong></p>
<ol>
  <li>Skoog, D. A., Holler, F. J., &amp; Crouch, S. R. (2018). <em>Principles of Instrumental Analysis</em> (Ed. 7). Cengage Learning. ISBN 978-1-305-57721-3.</li>
  <li>Harris, D. C., &amp; Lucy, C. A. (2019). <em>Quantitative Chemical Analysis</em> (Ed. 10). W. H. Freeman and Company. ISBN 978-1-319-16430-0.</li>
  <li>Perkampus, H.-H. (1992). <em>UV-VIS Spectroscopy and Its Applications</em> (terj. H. C. Grinter &amp; T. L. Threlfall). Springer-Verlag. ISBN 978-3-540-55421-9.</li>
  <li>Owen, T. (2000). <em>Fundamentals of Modern UV-Visible Spectroscopy: A Primer</em>. Agilent Technologies (Pub. No. 5980-1397E).</li>
</ol>

<details>
<summary><h2>Bab 1: Radiasi Elektromagnetik dan Dasar Spektroskopi UV-Vis</h2></summary>

<p><strong>Catatan:</strong> Bab ini meletakkan dasar gelombang elektromagnetik, energi foton, daerah spektrum UV-Vis, serta definisi fotometrik utama sebelum masuk ke transisi elektronik molekul dan hukum Beer-Lambert.</p>

  <details>
  <summary><h3>A. Sifat gelombang dan partikel radiasi UV-Vis</h3></summary>
  <p><strong>Catatan:</strong> Memahami dualisme cahaya dalam interaksi dengan materi analit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan hubungan antara panjang gelombang, frekuensi, bilangan gelombang, dan energi foton pada rentang UV-Vis serta menghitung besaran konversinya secara tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang UV vakum (&lt; 200 nm), UV dekat (200–380 nm), dan tampak (380–780 nm)</li>
    <li>Hubungan kecepatan cahaya c = λν dan bilangan gelombang ν̄ = 1/λ</li>
    <li>Energi foton E = hν = hc/λ dan konversi ke kJ/mol</li>
    <li>Konsekuensi optik perambatan radiasi dalam medium indeks bias n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>λ = panjang gelombang (nm atau m); ν = frekuensi (Hz atau s⁻¹); ν̄ = bilangan gelombang (cm⁻¹); h = 6,626 × 10⁻³⁴ J·s; c = 2,998 × 10⁸ m/s; Nₐ = 6,022 × 10²³ mol⁻¹; E = energi foton (J atau eV).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan E = hc/λ untuk satu foton dan Eₘₒₗ = Nₐ·h·c/λ untuk satu mol foton. Untuk bilangan gelombang dalam cm⁻¹, ν̄ = 10⁷/λ(nm). Konversi ke elektronvolt: E(eV) = 1239,8/λ(nm).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cahaya 280 nm (serapan aromatik protein) memiliki ν = 2,998 × 10⁸ / (280 × 10⁻⁹) = 1,071 × 10¹⁵ Hz; E = 6,626 × 10⁻³⁴ × 1,071 × 10¹⁵ = 7,09 × 10⁻¹⁹ J = 4,43 eV = 427,2 kJ/mol. Latihan: Hitung ν, ν̄, E (eV), dan Eₘₒₗ (kJ/mol) untuk lampu natrium 589 nm dan laser merah 633 nm.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada interaksi radiasi UV-Vis molekuler (Skoog, Holler, &amp; Crouch, 2018); radiasi inframerah vibrasional dibahas pada Buku 08 dan emisi fluoresensi dibahas pada Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi kuantitatif untuk Bab 2 (transisi elektronik) dan Bab 5 (dispersi monokromator).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan satuan nm langsung ke dalam persamaan hc/λ tanpa mengonversi ke meter (10⁻⁹ m), sehingga menghasilkan galat sembilan orde besaran.</p>
  </details>

  <details>
  <summary><h3>B. Hubungan spektrum elektromagnetik dengan warna komplementer</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan panjang gelombang serapan dengan warna larutan yang teramati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan warna yang teramati dari larutan berwarna berdasarkan pita serapan maksimumnya pada spektrum tampak serta mengaitkannya dengan warna komplementer.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian pita spektrum tampak: ungu (400–430 nm), biru (430–490 nm), hijau (490–560 nm), kuning (560–590 nm), jingga (590–630 nm), merah (630–750 nm)</li>
    <li>Konsep serapan selektif versus transmisi/pantulan komplementer</li>
    <li>Pengaruh lebar pita serapan terhadap persepsi rona warna</li>
    <li>Pemilihan filter atau panjang gelombang analisis awal secara visual</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>λₘₐₖₛ = panjang gelombang absorbansi maksimum (nm); warna teramati = warna komplementer dari pita yang paling kuat diserap oleh sampel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur spektrum serapan pada rentang 380–780 nm, identifikasi λₘₐₖₛ terkuat, lalu petakan pada roda warna komplementer (mis. serapan 400–450 nm menghasilkan larutan kuning; serapan 580–620 nm menghasilkan larutan biru).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Larutan CuSO₄·5H₂O encer menyerap kuat di daerah merah-jingga (λₘₐₖₛ ≈ 810 nm dengan ekor di 620–750 nm) sehingga tampak biru. Larutan KMnO₄ menyerap kuat di hijau (525 dan 545 nm) sehingga tampak ungu-magenta. Latihan: Jika larutan kompleks Fe(III)-tiosianat tampak merah darah, perkirakan rentang λₘₐₖₛ serapannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada persepsi warna larutan transparan untuk seleksi awal panjang gelombang (Owen, 2000); kolorimetri tristimulus CIE L*a*b* industri tidak dirinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep spektrum tampak pada Bab 1.A dengan pemilihan panjang gelombang analisis pada Bab 8 dan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan warna larutan yang terlihat dengan warna cahaya yang diserap oleh analit, padahal keduanya saling komplementer.</p>
  </details>

  <details>
  <summary><h3>C. Transmitansi, absorbansi, dan skala pengukuran fotometrik</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan besaran dasar intensitas cahaya yang diukur oleh spektrofotometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung transmitansi, persen transmitansi, dan absorbansi dari data daya radiasi insiden dan tertransmisi serta menafsirkan maknanya secara fisis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daya radiasi awal (P₀) dan daya radiasi setelah melewati sampel (P)</li>
    <li>Definisi transmitansi T = P/P₀ dan persen transmitansi %T = 100 × P/P₀</li>
    <li>Definisi absorbansi logaritmik A = -log₁₀(T) = log₁₀(P₀/P)</li>
    <li>Hubungan tak-linear antara %T dan A serta rentang kerja optimal instrumen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>T = P/P₀ (tanpa dimensi, 0–1); %T = 100T; A = -log₁₀(T) = 2 - log₁₀(%T). Istilah lama 'densitas optik' (OD) sering digunakan pada biokimia pada λ = 600 nm untuk kekeruhan sel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi %T ke A dengan A = 2 - log₁₀(%T). Konversi A ke %T dengan %T = 10^(2 - A). Selalu ukur P₀ menggunakan larutan blanko yang identik dengan matriks sampel untuk menghilangkan kehilangan refleksi dan serapan pelarut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika %T = 25,0%, maka T = 0,250 dan A = -log₁₀(0,250) = 0,602. Jika A = 1,301, maka T = 10⁻¹·³⁰¹ = 0,0500 (%T = 5,00%). Latihan: Lengkapilah tabel konversi untuk %T = 80%, 50%, 10%, dan 1% beserta fraksi cahaya yang diserap.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk larutan homogen non-hambur dengan berkas cahaya monokromatik (Harris &amp; Lucy, 2019); spektroskopi reflektansi difus padatan dibahas ringkas pada Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat langsung bagi perumusan Hukum Beer-Lambert pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan logaritma natural ln(P₀/P) alih-alih logaritma basis sepuluh log₁₀(P₀/P), sehingga nilai absorbansi terlalu besar sebesar faktor 2,303.</p>
  </details>

  <details>
  <summary><h3>D. Sifat fisik serapan, refleksi, dan hamburan dalam kuvet</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kehilangan intensitas cahaya sejati oleh analit dari kehilangan optik antarmuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi kontribusi refleksi antarmuka udara-kuarsa-larutan, serapan pelarut, dan hamburan partikel terhadap daya radiasi terukur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kehilangan refleksi Fresnel pada batas udara-dinding kuvet dan dinding-larutan (~4% per antarmuka udara-kaca)</li>
    <li>Kompensasi kehilangan optik melalui pengukuran larutan blanko</li>
    <li>Hamburan Rayleigh (sebanding dengan λ⁻⁴) pada partikel koloid kecil</li>
    <li>Dampak kekeruhan terhadap kenaikan semu garis dasar spektrum UV-Vis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P_insiden = P_refleksi + P_serapan + P_hamburan + P_transmisi; A_terukur = A_analit + A_pelarut + A_refleksi + A_hamburan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bersihkan permukaan optik kuvet dari sidik jari dan debu; 2) Gunakan pelarut murni bermutu spektroskopi sebagai blanko; 3) Saring sampel keruh melalui membran 0,45 μm atau 0,22 μm bila analit terlarut; 4) Periksa kenaikan garis dasar di daerah tanpa serapan (mis. &gt; 700 nm).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu berkas cahaya yang melewati kuvet kaca (n ≈ 1,50) dari udara mengalami refleksi tiap antarmuka R = ((1,50-1,00)/(1,50+1,00))² = 0,04 (4%). Dua antarmuka udara-kaca saja mengurangi transmisi sekitar 7,8% sebelum larutan menyerap foton. Latihan: Jelaskan mengapa sel pasangan (matched cuvettes) diperlukan pada instrumen berkas ganda.</p>
  <h4>Batas Cakupan</h4>
  <p>Menitikberatkan koreksi kehilangan optik pada pengukuran larutan UV-Vis (Perkampus, 1992); teori hamburan Raman inelastik dibahas di Buku 12.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan pemilihan kuvet dan preparasi sampel pada Bab 8 serta diagnostik artefak pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan koreksi blanko menggunakan air suling ketika sampel dilarutkan dalam etanol atau penyangga berkadar garam tinggi.</p>
  </details>

  <details>
  <summary><h3>E. Kedudukan UV-Vis dalam peta spektroskopi analitik modern</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan spektroskopi serapan UV-Vis secara proporsional dibanding metode optik lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan keunggulan, keterbatasan selektivitas, dan peran UV-Vis terhadap spektroskopi IR, NMR, atomik, fluoresensi, dan Raman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan jenis transisi: elektronik molekul (UV-Vis), vibrasi (IR/Raman), spin inti (NMR), elektronik atom (AAS/ICP)</li>
    <li>Keunggulan UV-Vis: biaya operasional rendah, kecepatan tinggi, rentang dinamis kuantitatif baik</li>
    <li>Keterbatasan UV-Vis: pita serapan lebar di fasa cair sehingga daya identifikasi struktur terbatas</li>
    <li>Integrasi UV-Vis sebagai detektor HPLC/UHPLC dan instrumen skrining rutin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔE_elektronik ≈ 150–600 kJ/mol (UV-Vis) &gt; ΔE_vibrasi ≈ 4–40 kJ/mol (IR) &gt;&gt; ΔE_spin ≈ 0,0001–0,001 kJ/mol (NMR).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun matriks keputusan pemilihan metode analitik: gunakan UV-Vis untuk kuantifikasi rutin analit berkromofor pada konsentrasi μM–mM; alihkan ke fluoresensi untuk batas deteksi sangat rendah, IR untuk gugus fungsi, dan NMR untuk elusidasi struktur lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk penentuan kadar parasetamol (λₘₐₖₛ = 243 nm dalam air/NaOH 0,1 M) dari tablet tunggal yang bebas eksipien pengganggu UV, UV-Vis memadai dalam waktu &lt; 1 menit per sampel dibanding NMR yang memerlukan biaya dan waktu jauh lebih tinggi. Latihan: Pilih metode spektroskopi yang paling tepat untuk empat skenario: logam Pb renik dalam air minum, konfirmasi gugus C=O, kadar protein BSA, dan penentuan posisi substituen cincin benzena.</p>
  <h4>Batas Cakupan</h4>
  <p>Menetapkan batas disiplin buku ini terhadap Buku 08 (IR), Buku 09 (NMR), Buku 10 (AAS/ICP-OES), Buku 11 (Fluoresensi), dan Buku 12 (Raman) (Skoog, Holler, &amp; Crouch, 2018).</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar pembaca ke teori transisi elektronik Bab 2 dan seluruh aplikasi kuantitatif Bab 9–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan kemiripan λₘₐₖₛ UV-Vis semata sebagai bukti tunggal identitas senyawa asing tanpa konfirmasi pemisahan atau spektroskopi struktur.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Transisi Elektronik Molekul dan Struktur Kromofor</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan asal pita serapan UV-Vis dari sudut pandang orbital molekul, jenis transisi elektronik, kromofor, auksokrom, pergeseran spektral, serta aturan empiris Woodward-Fieser.</p>

  <details>
  <summary><h3>A. Orbital molekul dan klasifikasi transisi elektronik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan jenis transisi σ, π, dan n menuju orbital anti-ikatan σ* dan π*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengklasifikasikan transisi elektronik utama dalam molekul organik serta mengaitkan besaran celah energi dengan panjang gelombang dan absortivitas molarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orbital ikatan (σ, π), non-ikatan (n), dan anti-ikatan (σ*, π*)</li>
    <li>Urutan energi transisi: n → π* &lt; π → π* &lt; n → σ* &lt; σ → σ*</li>
    <li>Transisi terlarang simetri vs diperbolehkan (ε ≈ 10–100 vs 10³–10⁵ L·mol⁻¹·cm⁻¹)</li>
    <li>Mengapa pelarut UV-Vis harus bebas ikatan π terkonjugasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ε (absortivitas molar, L·mol⁻¹·cm⁻¹); transisi n → π* biasanya ε &lt; 100 L·mol⁻¹·cm⁻¹, sedangkan π → π* biasanya ε = 10³–10⁵ L·mol⁻¹·cm⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi gugus fungsional molekul, tentukan pasangan elektron bebas atau ikatan rangkap yang tersedia, lalu petakan kemungkinan transisi pada rentang 200–400 nm beserta perkiraan intensitasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Aseton menunjukkan dua pita khas: transisi π → π* kuat sekitar 189 nm (ε ≈ 900 L·mol⁻¹·cm⁻¹) dan transisi n → π* lemah sekitar 279 nm (ε ≈ 15 L·mol⁻¹·cm⁻¹). Latihan: Urutkan transisi elektronik yang mungkin terjadi pada metanol, etena, dan formaldehida berdasarkan λₘₐₖₛ.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan bersifat kualitatif untuk spektroskopi analitik (Perkampus, 1992); perhitungan mekanika kuantum DFT lanjutan tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari konsep kromofor di Bab 2.B dan efek pelarut di Bab 2.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua gugus karbonil harus memberikan puncak sangat kuat di daerah 280 nm, padahal transisi n → π* bernilai ε kecil sehingga memerlukan konsentrasi lebih tinggi.</p>
  </details>

  <details>
  <summary><h3>B. Kromofor, auksokrom, dan efek konjugasi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan struktur kimia tak jenuh dan substituen dengan posisi serta intensitas pita serapan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memprediksi arah perubahan λₘₐₖₛ dan ε ketika sistem konjugasi diperpanjang atau diberi gugus auksokrom pendonor elektron.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kromofor (gugus tak jenuh penyerap cahaya) dan auksokrom (-OH, -OR, -NH₂, -NR₂)</li>
    <li>Delokalisasi elektron π yang mempersempit celah HOMO-LUMO</li>
    <li>Deret poliena terkonjugasi (etena 171 nm, 1,3-butadiena 217 nm, β-karoten ~450 nm)</li>
    <li>Konjugasi silang versus konjugasi linear</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>HOMO = Highest Occupied Molecular Orbital; LUMO = Lowest Unoccupied Molecular Orbital; ΔE = E_LUMO - E_HOMO = hc/λₘₐₖₛ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung jumlah ikatan rangkap terkonjugasi berturut-turut; 2) Identifikasi keberadaan heteroatom berpasangan elektron bebas yang terikat langsung pada kromofor; 3) Evaluasi apakah protonasi (mis. anilina menjadi ion anilinium) memutus konjugasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: β-Karoten memiliki 11 ikatan rangkap terkonjugasi sehingga ΔE menyusut ke daerah tampak biru (λₘₐₖₛ ≈ 450 nm, ε ≈ 1,4 × 10⁵ L·mol⁻¹·cm⁻¹) dan tampak jingga terang. Latihan: Jelaskan perbedaan λₘₐₖₛ antara benzena (254 nm), fenol (270 nm), dan ion fenolat (287 nm).</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup hubungan struktur-spektrum organik dan bio-organik (Skoog, Holler, &amp; Crouch, 2018); derivatisasi warna kompleks logam dibahas di Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan kembali pada kuantifikasi protein/asam nukleat (Bab 15) dan obat aromatik (Bab 16).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa penambahan ikatan rangkap terisolasi (tidak terkonjugasi) akan menggeser λₘₐₖₛ secara bermakna ke panjang gelombang lebih panjang.</p>
  </details>

  <details>
  <summary><h3>C. Pergeseran batokromik, hipsokromik, hiperkromik, dan hipokromik</h3></summary>
  <p><strong>Catatan:</strong> Membakukan terminologi deskriptif perubahan pita serapan UV-Vis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan empat istilah pergeseran spektral secara tepat saat menafsirkan perubahan pelarut, pH, kompleksasi, atau modifikasi struktur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batokromik (red shift): pergeseran λₘₐₖₛ ke panjang gelombang lebih panjang</li>
    <li>Hipsokromik (blue shift): pergeseran λₘₐₖₛ ke panjang gelombang lebih pendek</li>
    <li>Hiperkromik: kenaikan intensitas absorbansi (ε membesar)</li>
    <li>Hipokromik: penurunan intensitas absorbansi (ε mengecil)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Δλ = λₘₐₖₛ,akhir - λₘₐₖₛ,awal (&gt; 0 batokromik, &lt; 0 hipsokromik); Δε = ε_akhir - ε_awal (&gt; 0 hiperkromik, &lt; 0 hipokromik).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan spektrum kondisi awal dan akhir pada sumbu seragam, catat λₘₐₖₛ dan ε (bukan sekadar A mentah jika konsentrasi berbeda), lalu klasifikasikan arah Δλ dan Δε.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Denaturasi DNA untai ganda menjadi untai tunggal meningkatkan absorbansi pada 260 nm sebesar ~30–40% (efek hiperkromik akibat hilangnya tumpukan basa). Protonasi anilina menjadi C₆H₅NH₃⁺ menggeser pita dari 280 nm ke 254 nm (efek hipsokromik) disertai penurunan ε (hipokromik). Latihan: Tentukan jenis pergeseran ketika indikator metil jingga berubah dari pH 6 (464 nm) ke pH 2 (508 nm).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada terminologi dan interpretasi perubahan pita serapan UV-Vis (Owen, 2000).</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan pada titrasi spektrofotometrik (Bab 12) dan denaturasi biomolekul (Bab 15).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai istilah hiperkromik untuk menyebut pergeseran ke kanan atau batokromik untuk kenaikan tinggi puncak.</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh pelarut (solvatokromisme) dan struktur vibrasional</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana polaritas pelarut dan ikatan hidrogen menggeser posisi dan kehalusan pita elektronik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memprediksi arah solvatokromisme pada transisi n → π* dan π → π* serta menjelaskan hilangnya struktur halus vibrasional dalam pelarut polar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Stabilisasi dipol dan ikatan hidrogen pada keadaan dasar versus tereksitasi</li>
    <li>Transisi n → π*: pergeseran hipsokromik saat polaritas pelarut naik</li>
    <li>Transisi π → π*: pergeseran batokromik saat polaritas pelarut naik</li>
    <li>Prinsip Franck-Condon dan pelebaran pita di fase cair</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Δλ(n → π*) &lt; 0 saat ε_r (tetapan dielektrik pelarut) meningkat; Δλ(π → π*) &gt; 0 saat ε_r meningkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika perlu membedakan pita n → π* dari π → π*, rekam spektrum sampel yang sama dalam pelarut nonpolar (mis. heksana) dan polar protik (mis. etanol/air), lalu amati arah pergeseran puncak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pita n → π* benzofenon bergeser dari ~347 nm di sikloheksana ke ~332 nm di etanol (hipsokromik 15 nm), sedangkan pita π → π* bergeser dari ~248 nm ke ~253 nm (batokromik 5 nm). Latihan: Jelaskan mengapa spektrum uap benzena menampilkan puncak-puncak vibrasional tajam sedangkan larutan benzena dalam air tampak lebih lebar.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pelarut cair suhu kamar (Perkampus, 1992); efek solvatokromik pada fluoresensi dibahas pada Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari pemilihan pelarut spektroskopi pada Bab 8.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan λₘₐₖₛ dari pustaka yang diukur dalam metanol langsung terhadap data laboratorium yang diukur dalam air tanpa memperhatikan solvatokromisme.</p>
  </details>

  <details>
  <summary><h3>E. Transisi medan ligan (d–d), transfer muatan, dan aturan Woodward-Fieser</h3></summary>
  <p><strong>Catatan:</strong> Mencakup dua mekanisme serapan penting pada kompleks logam dan estimasi empiris diena/enon organik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan perbedaan intensitas serapan d–d dan charge transfer pada ion logam serta menaksir λₘₐₖₛ diena terkonjugasi menggunakan aturan Woodward-Fieser.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transisi d–d yang lemah (terlarang Laporte, ε ≈ 5–100 L·mol⁻¹·cm⁻¹)</li>
    <li>Transisi transfer muatan ligan-ke-logam (LMCT) dan logam-ke-ligan (MLCT, ε = 10³–10⁴ L·mol⁻¹·cm⁻¹)</li>
    <li>Nilai dasar diena asiklik/heteroanular (214 nm) dan homoanular (253 nm)</li>
    <li>Penambahan substituen alkil (+5 nm), ikatan rangkap eksosiklik (+5 nm), perpanjangan konjugasi (+30 nm)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>λₘₐₖₛ,taksiran = λ_dasar + ΣΔλ_substituen; contoh: [Fe(phen)₃]²⁺ memiliki pita MLCT pada 510 nm (ε ≈ 1,1 × 10⁴ L·mol⁻¹·cm⁻¹).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk kompleks logam, identifikasi bilangan oksidasi dan sifat π-akseptor ligan guna memprediksi sensitivitas kuantifikasi. Untuk diena terkonjugasi, tentukan jenis kromofor dasar (heteroanular/homoanular) lalu jumlahkan seluruh inkremen substituen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kompleks [Cu(H₂O)₆]²⁺ hanya memiliki ε ≈ 12 L·mol⁻¹·cm⁻¹ pada 810 nm (d–d), sedangkan [Fe(phen)₃]²⁺ memiliki ε = 11.100 L·mol⁻¹·cm⁻¹ pada 510 nm (MLCT), hampir 1.000 kali lebih sensitif. Pada diena heteroanular dengan 2 substituen alkil (+10 nm) dan 1 ikatan rangkap eksosiklik (+5 nm): λₘₐₖₛ = 214 + 10 + 5 = 229 nm. Latihan: Taksir λₘₐₖₛ untuk 1,3-sikloheksadiena tersubstitusi dua gugus metil.</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan Woodward-Fieser berlaku sebagai estimasi empiris ±5 nm untuk diena/enon standar (Harris &amp; Lucy, 2019); spektroskopi atomik logam unsur bebas dibahas di Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar langsung bagi pemilihan ligan kolorimetrik pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pita d–d murni yang sangat lemah untuk mengukur logam renik kadar ppb tanpa menambahkan reagen pembentuk kompleks transfer muatan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Hukum Bouguer-Lambert-Beer dan Turunannya</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan hukum dasar serapan optik secara matematis, menguraikan satuan absortivitas, sifat aditivitas serapan, serta penentuan absortivitas molar dan ketidakpastian fotometrik.</p>

  <details>
  <summary><h3>A. Penurunan matematis hukum Bouguer-Lambert-Beer</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan eksponensial antara penurunan daya radiasi dan tebal lintasan/konsentrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan persamaan A = εbc dari persamaan diferensial atenuasi foton beserta asumsi fisik yang melandasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model irisan tipis larutan ketebalan dx yang menyerap fraksi -dP/P proporsional terhadap jumlah molekul</li>
    <li>Integrasi dari x = 0 (P = P₀) hingga x = b (P = P)</li>
    <li>Konversi dari logaritma natural (σ, N) ke logaritma basis sepuluh (ε, c)</li>
    <li>Asumsi wajib: radiasi monokromatik, larutan encer, spesies tunggal tak-berinteraksi, dan berkas kolimasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>dP/P = -k·c·dx → ln(P₀/P) = k·b·c → log₁₀(P₀/P) = A = εbc, dengan ε = k/2,303.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tuliskan kondisi batas integrasi; 2) Pisahkan variabel dP/P = -β·dx; 3) Integrasikan kedua ruas; 4) Gunakan hubungan ln(y) = 2,303·log₁₀(y) untuk memperoleh absortivitas molar ε.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika penampang lintang serapan molekuler σ = 3,82 × 10⁻¹⁷ cm²/molekul, maka ε = (Nₐ · σ)/(2303) = (6,022 × 10²³ × 3,82 × 10⁻¹⁷)/2303 = 9.990 L·mol⁻¹·cm⁻¹. Latihan: Tunjukkan bahwa dua larutan berurutan masing-masing dengan transmitansi 50% menghasilkan transmitansi total 25% dan absorbansi aditif 0,602.</p>
  <h4>Batas Cakupan</h4>
  <p>Diturunkan untuk sistem homogen non-hambur dengan berkas sejajar (Skoog, Holler, &amp; Crouch, 2018); koreksi deviasi dibahas di Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi poros matematis seluruh perhitungan kuantitatif di Bab 9–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan asumsi radiasi monokromatik saat menggunakan hukum Beer pada instrumen berfilter lebar.</p>
  </details>

  <details>
  <summary><h3>B. Satuan absortivitas molar (ε) dan absortivitas spesifik (a, A¹%₁cm)</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan berbagai konvensi satuan absortivitas dalam kimia analitik, biokimia, dan farmakope.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi secara akurat antara absortivitas molar ε, absortivitas spesifik a (L·g⁻¹·cm⁻¹), dan nilai E¹%₁cm yang lazim dipakai di farmakope.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>ε dalam L·mol⁻¹·cm⁻¹ (M⁻¹·cm⁻¹) untuk konsentrasi molar</li>
    <li>a dalam L·g⁻¹·cm⁻¹ (atau mL·mg⁻¹·cm⁻¹) untuk konsentrasi g/L</li>
    <li>E¹%₁cm (A¹%₁cm) untuk larutan 1% b/v (10 g/L) pada kuvet 1 cm</li>
    <li>Faktor konversi melalui massa molar M (g/mol)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A = ε·b·c (M) = a·b·c (g/L) = A¹%₁cm · b · c (% b/v); hubungan: ε = (A¹%₁cm × M) / 10 dan a = A¹%₁cm / 10.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa satuan konsentrasi dan tebal kuvet sebelum memasukkan angka. Bila kuvet tidak berukuran 1,00 cm (mis. 0,50 cm atau 0,10 cm), sertakan b secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Parasetamol (M = 151,16 g/mol) memiliki A¹%₁cm ≈ 715 pada 243 nm dalam air/NaOH 0,1 M. Maka ε = (715 × 151,16)/10 = 10.808 L·mol⁻¹·cm⁻¹, dan a = 71,5 L·g⁻¹·cm⁻¹. Larutan 10 mg/L (0,010 g/L) pada kuvet 1 cm memberi A = 71,5 × 1 × 0,010 = 0,715. Latihan: Jika suatu protein (M = 66.000 g/mol) memiliki ε₂₈₀ = 43.824 M⁻¹·cm⁻¹, hitung nilai A¹%₁cm dan absorbansi larutan 0,5 mg/mL pada kuvet 1 cm.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengacu konvensi IUPAC dan farmakope standar (Perkampus, 1992); penggunaan OD₆₀₀ untuk biomassa sel bukan serapan murni Beer-Lambert.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan secara luas pada kuantifikasi protein (Bab 15) dan monografi obat (Bab 16).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampurkan satuan mg/mL dengan g/L atau lupa membagi 10 saat mengonversi A¹%₁cm ke ε.</p>
  </details>

  <details>
  <summary><h3>C. Sifat aditivitas absorbansi untuk campuran multi-spesies</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan total absorbansi sebagai penjumlahan linear kontribusi tiap komponen independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis persamaan sistem linear untuk campuran dua atau lebih spesies penyerap tanpa interaksi kimia.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip superposisi foton terserap secara independen</li>
    <li>Persamaan A_total(λ) = Σ εᵢ(λ)·b·cᵢ</li>
    <li>Syarat tidak adanya reaksi kimia, asosiasi, atau transfer energi antar-analit</li>
    <li>Konsep titik isosbestik sebagai bukti dua spesies berkesetimbangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A(λ) = ε₁(λ)·b·c₁ + ε₂(λ)·b·c₂ + ... + εₙ(λ)·b·cₙ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji aditivitas dengan membandingkan spektrum campuran sintetis terhadap jumlah matematis spektrum masing-masing larutan murni pada konsentrasi yang sama. Jika residu |A_campuran - (A₁ + A₂)| ≈ 0, aditivitas berlaku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 520 nm, spesies X (ε = 1.200 M⁻¹·cm⁻¹) berkonsetrasi 2,0 × 10⁻⁴ M dan spesies Y (ε = 3.500 M⁻¹·cm⁻¹) berkonsentrasi 1,0 × 10⁻⁴ M dalam kuvet 1 cm memberikan A = (1.200 × 2,0 × 10⁻⁴) + (3.500 × 1,0 × 10⁻⁴) = 0,240 + 0,350 = 0,590. Latihan: Tentukan apakah dua komponen berinteraksi bila spektrum campuran 1:1 menunjukkan A = 0,810 sementara jumlah A murni keduanya 0,680.</p>
  <h4>Batas Cakupan</h4>
  <p>Dasar teoritis bagi analisis multikomponen Bab 10 dan titrasi spektrofotometrik Bab 12 (Owen, 2000).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Hukum Beer tunggal di Bab 3.A dengan sistem matriks Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan aditivitas tetap berlaku pada campuran indikator asam-basa atau ion logam dengan ligan yang saling bereaksi membentuk kompleks baru.</p>
  </details>

  <details>
  <summary><h3>D. Ketidakpastian fotometrik relatif (kurva Twyman-Lothian)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan rentang absorbansi dengan presisi pengukuran terbaik secara analitis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung galat konsentrasi relatif Δc/c akibat ketidakpastian transmitansi ΔT serta menetapkan rentang absorbansi kerja optimal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan diferensial dari A = -log₁₀(T) = εbc</li>
    <li>Persamaan galat relatif σ_c/c = (0,4343 / (T·A)) · σ_T</li>
    <li>Minimum matematis pada A = 0,434 (T = 36,8%) untuk derau tembakan konstan σ_T</li>
    <li>Pengaruh derau sumber vs derau gelap detektor pada instrumen modern</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>σ_c / c = [0,4343 / (T · log₁₀(1/T))] · σ_T = [-0,4343 / (T · A)] · σ_T (nilai mutlak).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi nilai σ_c/c pada rentang A = 0,05 hingga A = 2,5 untuk nilai σ_T instrumen (mis. 0,002–0,005). Sesuaikan pengenceran agar absorbansi sampel berada pada rentang optimal 0,2–0,8 (atau hingga 1,5 pada instrumen modern berderau rendah).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika σ_T = 0,003 konstan, pada A = 0,434 (T = 0,368), σ_c/c = 0,4343 × 0,003 / (0,368 × 0,434) = 0,00816 (0,82%). Pada A = 0,020 (T = 0,955), σ_c/c = 0,4343 × 0,003 / (0,955 × 0,020) = 0,0682 (6,82%). Pada A = 2,50 (T = 0,00316), σ_c/c = 0,4343 × 0,003 / (0,00316 × 2,50) = 0,165 (16,5%). Latihan: Hitung σ_c/c untuk A = 0,10; 0,50; 1,00; dan 2,00 bila σ_T = 0,002.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis perambatan galat klasik untuk spektrofotometer dengan σ_T konstan (Skoog, Holler, &amp; Crouch, 2018); model derau shot-noise detektor PMT/diode dibahas di Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar keputusan pengenceran sampel di Bab 8 dan evaluasi rentang linier validasi di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan sampel dibaca pada A = 0,03 atau A = 2,8 tanpa mengencerkan atau mengganti panjang lintasan kuvet.</p>
  </details>

  <details>
  <summary><h3>E. Pengaruh lebar lintasan kuvet (b) dan strategi penskalaan</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan panjang lintasan optik untuk mengatur sinyal masuk ke rentang linear instrumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung panjang lintasan kuvet yang diperlukan agar larutan encer atau sangat pekat tetap terbaca dalam jendela fotometrik optimal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kuvet mikro/ultra-pendek (0,1 mm–1 mm), standar (10 mm), dan lintasan panjang (50 mm–100 mm)</li>
    <li>Penskalaan absorbansi A₂/A₁ = b₂/b₁ pada konsentrasi tetap</li>
    <li>Volume kerja minimum dan potensi penyimpangan berkas optik</li>
    <li>Platform mikrovolume (0,5–2 μL) untuk protein dan DNA</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A₁/b₁ = A₂/b₂ = ε·c (pada λ dan pelarut sama).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika sampel sangat pekat (A &gt; 1,5), gunakan kuvet berlintasan lebih pendek (mis. 1 mm atau 0,1 mm) agar terhindar dari galat pengenceran atau pergeseran kesetimbangan kimia. Jika sangat encer (A &lt; 0,05), gunakan kuvet 5 cm atau 10 cm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Larutan obat memberi A = 2,40 pada kuvet 1,00 cm. Menggunakan kuvet mikro 0,20 cm (2 mm) tanpa pengenceran memberi A = 2,40 × (0,20/1,00) = 0,480 yang tepat berada di zona presisi optimal. Latihan: Jika suatu larutan polutan air memberi A = 0,018 pada kuvet 1,00 cm, berapa absorbansi yang diharapkan pada kuvet 10,0 cm?</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk kuvet optik sejajar dengan keselarasan berkas terkalibrasi (Harris &amp; Lucy, 2019).</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan desain sel sampel pada Bab 8.A dan aplikasi mikrovolume DNA/protein Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan absorbansi dari kuvet 1 mm langsung dengan kurva kalibrasi yang diukur memakai kuvet 10 mm tanpa normalisasi terhadap b.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Penyimpangan Hukum Beer-Lambert dan Batas Linearitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji penyebab nyata kurva kalibrasi melengkung dari garis lurus: penyimpangan sejati pada konsentrasi tinggi, kesetimbangan kimia, radiasi polikromatik, serta cahaya nyasar (stray light).</p>

  <details>
  <summary><h3>A. Penyimpangan sejati pada konsentrasi tinggi dan indeks bias</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keterbatasan intrinsik hukum Beer di atas konsentrasi ~0,01 M.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan interaksi elektrostatik antar-analit dan ketergantungan indeks bias n pada konsentrasi terhadap nilai absortivitas molar efektif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Interaksi elektrostatik dan pembentukan pasangan ion/dimer pada c &gt; 0,01 M</li>
    <li>Koreksi indeks bias n dalam faktor Lorentz-Lorenz: ε' = ε·n/(n²+2)²</li>
    <li>Batas konsentrasi rendah hingga sedang di mana ε tetap konstan</li>
    <li>Perbedaan kurva kalibrasi linear vs cekung ke bawah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A_terkoreksi sebanding dengan [n / (n² + 2)²] · b · c.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Amati residual regresi linier kurva kalibrasi; bila titik konsentrasi tinggi secara konsisten berada di bawah garis ekstrapolasi linear (&gt; 2% bias), lakukan pengenceran sampel ke rentang linier.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika suatu zat warna organik mulai mengalami dimerisasi (2M ⇌ M₂) pada c &gt; 5 × 10⁻⁴ M dengan ε_M₂ &lt; 2·ε_M, plot A terhadap c akan melengkung ke bawah (deviasi negatif). Latihan: Bandingkan pengaruh perubahan indeks bias larutan dari n = 1,333 (air) menjadi n = 1,360 terhadap rasio faktor n/(n²+2)².</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada larutan analit bermuatan atau konsentrasi tinggi (Skoog, Holler, &amp; Crouch, 2018).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi batas teoritis yang diuji pada validasi linearitas Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik garis regresi linear paksa melintasi seluruh rentang konsentrasi meskipun plot residual jelas menunjukkan pola lengkungan kuadratik.</p>
  </details>

  <details>
  <summary><h3>B. Penyimpangan kimia: disosiasi, asosiasi, dan kesetimbangan pH</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana perubahan konsentrasi menggeser distribusi spesies penyerap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pengaruh derajat disosiasi atau kesetimbangan asam-basa terhadap hubungan absorbansi dan konsentrasi analit total.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesetimbangan asam lemah-basa konjugasi (HA ⇌ H⁺ + A⁻) dalam media tak berpenyangga</li>
    <li>Kesetimbangan dikromat-kromat (Cr₂O₇²⁻ + H₂O ⇌ 2 CrO₄²⁻ + 2 H⁺)</li>
    <li>Kompleksasi bertahap dan hidrolisis ion logam</li>
    <li>Peran buffer kuat untuk menstabilkan fraksi spesies</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A_total = b·C_T·[ε_HA·α₀ + ε_A⁻·α₁], dengan α₀ = [H⁺]/([H⁺]+Kₐ) dan α₁ = Kₐ/([H⁺]+Kₐ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung pH awal atau tetapkan kondisi buffer minimal 2 satuan pH di luar pKₐ (atau tepat pada pH tetap); 2) Pastikan kapasitas buffer jauh melampaui konsentrasi analit; 3) Lakukan pengukuran pada titik isosbestik jika pH tidak dapat dijaga konstan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Asam lemah (pKₐ = 5,00) dalam air murni diukur pada berbagai pengenceran: pengenceran 10× menaikkan α₁ sehingga plot A vs C_T melengkung jika ε_HA ≠ ε_A⁻. Dengan buffer pH 2,00, α₀ = 1/(1+10⁻³) = 0,999, sehingga 99,9% spesies berupa HA dan hukum Beer terpenuhi linier. Latihan: Hitung α₁ untuk indikator dengan pKₐ = 4,80 pada pH 3,80; 4,80; dan 6,80.</p>
  <h4>Batas Cakupan</h4>
  <p>Khas untuk analit ionogenik dan kompleks labil (Harris &amp; Lucy, 2019); penentuan pKₐ secara kuantitatif dibahas di Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan preparasi buffer sampel Bab 8 dan titrasi spektrofotometrik Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur sampel obat asam/basa lemah hanya dalam air suling yang pH-nya mudah berubah oleh CO₂ terlarut atau pengenceran.</p>
  </details>

  <details>
  <summary><h3>C. Penyimpangan instrumental akibat radiasi polikromatik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak lebar celah spektral (SBW) pada lereng curam puncak serapan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan mengapa radiasi dengan dua atau lebih panjang gelombang menghasilkan deviasi negatif hukum Beer kecuali ε konstan sepanjang SBW.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan transmitansi efektif untuk dua panjang gelombang λ' dan λ''</li>
    <li>Syarat agar A_eff linear: ε' = ε'' (puncak serapan datar)</li>
    <li>Rasio lebar celah spektral terhadap lebar pita alami (SBW/NBW ≤ 0,1)</li>
    <li>Alasan pemilihan pengukuran di λₘₐₖₛ bukan di lereng pita</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A_eff = -log₁₀[(P₀'·10^(-ε'bc) + P₀''·10^(-ε''bc)) / (P₀' + P₀'')].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur spektrum dengan berbagai pengaturan slit (mis. 0,5; 1,0; 2,0; 5,0 nm). Pastikan rasio SBW/NBW ≤ 0,1 agar kesalahan pembacaan tinggi puncak &lt; 0,5% dan linearitas tetap terjaga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Anggap P₀' = P₀'' = 1, b = 1 cm, ε' = 1000, ε'' = 500. Pada c = 1×10⁻³ M: A_eff = -log₁₀[(10⁻¹ + 10⁻⁰·⁵)/2] = -log₁₀[(0,100+0,316)/2] = 0,682. Pada c = 2×10⁻³ M: A_eff = -log₁₀[(0,010+0,100)/2] = 1,260 (bukan 2×0,682 = 1,364 — deviasi negatif −7,6%). Latihan: Ulangi perhitungan bila ε' = ε'' = 750.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas mekanisme lebar celah optik terhadap linearitas (Owen, 2000); pengujian SBW dibahas di Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari perancangan monokromator pada Bab 5 dan pemecahan masalah puncak tumpul pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih panjang gelombang bahu curam (shoulder) untuk menghindari puncak lain tanpa memeriksa dampak pelebaran slit.</p>
  </details>

  <details>
  <summary><h3>D. Cahaya nyasar (stray light) dan batas atas absorbansi</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi bagaimana radiasi di luar panjang gelombang nominal merusak pembacaan absorbansi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung absorbansi terukur akibat fraksi cahaya nyasar (s atau f_s) dan menentukan batas atas linearitas instrumen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi cahaya nyasar (radiasi bocor di luar passband monokromator)</li>
    <li>Asal: hamburan debu cermin, difraksi orde tinggi kisi, kebocoran ruang sampel</li>
    <li>Pengaruh eksponensial pada T kecil (absorbansi &gt; 1,5)</li>
    <li>Penurunan kurva menuju batas asimtotik A_maks = -log₁₀(f_s)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A_terukur = -log₁₀[(T_sejati + f_s) / (1 + f_s)], atau ≈ -log₁₀(10^(-A_sejati) + f_s) untuk f_s kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan filter pemotong batas (cut-off filter) seperti larutan KI 10 g/L (pada 220 nm), NaNO₂ 50 g/L (pada 340 nm), atau aseton (pada 250–320 nm) untuk menguji tingkat cahaya nyasar secara rutin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Instrumen memiliki f_s = 0,001 (0,1% stray light). Jika A_sejati = 2,00 (T = 0,010), maka A_terukur = -log₁₀(0,011) = 1,959 (galat −2,1%). Jika A_sejati = 3,00 (T = 0,001), maka A_terukur = -log₁₀(0,002) = 2,699 (galat −10,0%). Latihan: Berapa f_s maksimum agar pembacaan A = 2,00 memiliki galat bias tidak lebih dari −1,0%?</p>
  <h4>Batas Cakupan</h4>
  <p>Terkait langsung dengan spesifikasi instrumen komersial dan uji farmakope (USP &lt;857&gt;, Perkampus, 1992).</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan desain monokromator ganda Bab 5 dan kualifikasi alat Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempercayai angka A = 3,8 dari spektrofotometer meja monokromator tunggal standar untuk perhitungan konsentrasi kuantitatif.</p>
  </details>

  <details>
  <summary><h3>E. Strategi diagnostik dan koreksi penyimpangan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun protokol sistematis untuk membedakan penyimpangan kimia dari instrumental.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang eksperimen sederhana untuk mengidentifikasi akar penyebab kurva kalibrasi non-linear dan memilih tindakan koreksi yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji pengenceran berjenjang terhadap konsistensi A/c</li>
    <li>Uji variasi slit untuk mendeteksi efek polikromatik</li>
    <li>Uji panjang lintasan berbeda (b = 0,1 vs 1,0 cm) untuk memisahkan efek konsentrasi vs cahaya nyasar</li>
    <li>Evaluasi batas toleransi deviasi (mis. ≤ 2% atau r² ≥ 0,999 beserta uji residual)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria linearitas: absortivitas semu ε_app = A/(b·c) tetap konstan dalam rentang ketidakpastian metode.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika A/c menurun saat c naik: (1) uji pada b lebih pendek; bila deviasi hilang → masalah cahaya nyasar/polikromatik; (2) bila deviasi tetap pada produk b·c yang sama → periksa interaksi kimia/buffer/dimerisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua larutan X memberi A = 1,85 pada b = 1 cm dan c = c₀. Ketika diukur dengan kuvet 0,1 cm pada c = 10·c₀ (produk b·c sama), jika alat bebas stray light keduanya memberi A ≈ 1,85; namun jika A turun ke 1,52 saat c = 10·c₀, maka terjadi penyimpangan kimia/dimerisasi pada konsentrasi tinggi. Latihan: Rancang diagram alir pemecahan masalah bila kurva kalibrasi pewarna sintetis melengkung di atas A = 1,2.</p>
  <h4>Batas Cakupan</h4>
  <p>Merangkum diagnosis penyimpangan Hukum Beer untuk praktisi analitik (Owen, 2000).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani teori Bab 3–4 menuju instrumentasi Bab 5–7 dan pemecahan masalah Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah model regresi linear menjadi polinomial orde 2 atau 3 untuk menutupi kegagalan preparasi buffer atau kerusakan lampu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Sumber Radiasi, Monokromator, dan Dispersi Optik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan komponen optik pembangkit dan pemilih panjang gelombang pada spektrofotometer UV-Vis: lampu UV dan tampak, celah, cermin, prisma, kisi difraksi, serta filter orde.</p>

  <details>
  <summary><h3>A. Sumber radiasi kontinu UV: lampu deuterium dan xenon</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip kerja dan rentang emisi lampu kontinum ultraviolet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan karakteristik spektral, umur pakai, stabilitas, dan kebutuhan pemanasan antara lampu deuterium (D₂) dan lampu kilat xenon.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme pelepasan busur deuterium dalam selubung kuarsa (160–380 nm)</li>
    <li>Karakteristik puncak tajam D₂ pada 656,1 nm dan 486,0 nm untuk kalibrasi panjang gelombang</li>
    <li>Lampu kilat xenon (pulsed Xe): emisi lebar 190–1100 nm, pemanasan instan, umur panjang</li>
    <li>Penurunan intensitas UV seiring waktu dan penuaan jendela kuarsa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang efektif lampu D₂ ≈ 190–370 nm; garis emisi Balmer D_α = 656,1 nm dan D_β = 486,0 nm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pemanasan lampu D₂ selama 15–30 menit sebelum pengukuran presisi agar fluks optik stabil. Pantau energi energi lampu melalui mode diagnosa instrumen (biasanya dibandingkan nilai pabrikan awal).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lampu D₂ baru umumnya memiliki umur operasional ~1.000–2.000 jam. Bila energi lampu pada 230 nm turun di bawah 50% batas minimum, derau fotometrik meningkat tajam dan menyebabkan pembacaan tidak stabil. Latihan: Jelaskan mengapa lampu D₂ tidak dapat digunakan dengan jendela kaca borosilikat biasa.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada sumber radiasi kontinu spektrofotometer molekuler (Skoog, Holler, &amp; Crouch, 2018); lampu katoda berongga (HCL) untuk AAS dibahas di Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan sumber radiasi tampak Bab 5.B dan perakitan optik Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengambil pembacaan kuantitatif sesaat setelah menyalakan spektrofotometer lampu deuterium tanpa waktu pemanasan.</p>
  </details>

  <details>
  <summary><h3>B. Sumber radiasi tampak-NIR: lampu tungsten-halogen dan LED</h3></summary>
  <p><strong>Catatan:</strong> Mengulas sumber cahaya untuk rentang tampak hingga inframerah dekat beserta pergantian sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan siklus halogen regeneratif pada lampu tungsten-halogen serta pengelolaan titik transisi pergantian lampu UV-Vis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Filamen tungsten dengan gas halogen (I₂/Br₂) pada 320–2500 nm</li>
    <li>Pencegahan penghitaman dinding kuarsa melalui siklus tungsten-halida</li>
    <li>Penggunaan LED khusus pada kolorimeter portabel dan instrumen lapangan</li>
    <li>Artefak lonjakan kecil pada panjang gelombang pergantian lampu (biasanya 340–380 nm)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lampu tungsten-halogen: suhu filamen ~3.000 K; transisi perpindahan cermin D₂ ↔ W umumnya pada λ = 340 nm, 360 nm, atau 380 nm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa posisi pergantian lampu dalam perangkat lunak spektrofotometer. Hindari menempatkan puncak kuantifikasi analit persis di atas titik pergantian lampu; geser titik pergantian bila diperlukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pemindaian spektrum sampel bening di 300–450 nm, lonjakan vertikal kecil 0,005 AU sering muncul tepat di 350 nm akibat perbedaan fluks dan posisi fokus cermin lampu D₂ dan tungsten. Latihan: Tentukan apakah artefak di 350 nm tersebut dapat dihilangkan dengan memperpanjang waktu integrasi atau memindahkan titik ganti lampu ke 320 nm.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup sumber cahaya instrumen analitik modern (Owen, 2000).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 5.A dan berkaitan langsung dengan pemecahan masalah spektrum Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyentuh kaca lampu tungsten-halogen dengan tangan telanjang; minyak kulit menyebabkan devitrifikasi dan pecahnya kuarsa saat panas.</p>
  </details>

  <details>
  <summary><h3>C. Kisi difraksi (diffraction grating) dan dispersi sudut</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan difraksi yang digunakan oleh monokromator modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung sudut difraksi dan dispersi linear kebalikan kisi difraksi untuk memisahkan panjang gelombang radiasi UV-Vis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kisi pantul holografik vs kisi tergores mekanis (ruled grating)</li>
    <li>Kerapatan garis (mis. 600, 1200, atau 1800 garis/mm) dan sudut blaze</li>
    <li>Orde difraksi (n = 1, 2, ...) serta masalah tumpang tindih orde kedua (2λ₁ = λ₂)</li>
    <li>Keunggulan kisi dibanding prisma: dispersi linear lebih seragam di seluruh spektrum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan kisi: nλ = d(sin i + sin r); dispersi linear kebalikan D⁻¹ = dλ/dx = d·cos(r) / (n·f), dengan d = jarak antar-alur dan f = jarak fokus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan d = 1/N (N = jumlah garis per mm); 2) Hitung sudut difraksi pada orde n = 1; 3) Periksa kemungkinan masuknya orde ke-2 (mis. λ = 250 nm orde-2 jatuh bersama λ = 500 nm orde-1) dan pastikan filter pemotong orde terpasang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kisi 1200 garis/mm memiliki d = 1/(1200 mm⁻¹) = 8,333 × 10⁻⁷ m = 833,3 nm. Jika f = 200 mm, cos(r) ≈ 0,98, dan orde n = 1: D⁻¹ = (833,3 × 0,98)/(1 × 200) = 4,08 nm/mm. Untuk lebar celah keluar 0,5 mm, lebar pita spektral SBW = 4,08 × 0,5 = 2,04 nm. Latihan: Hitung SBW bila kisi diganti ke 1800 garis/mm dengan jarak fokus dan slit yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada optik dispersif UV-Vis (Perkampus, 1992); interferometer Michelson dibahas di Buku 08 (FTIR).</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan perhitungan resolusi celah di Bab 5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa cahaya 300 nm orde ke-2 akan tumpang tindih di 600 nm orde ke-1 tanpa adanya filter pemotong kaca.</p>
  </details>

  <details>
  <summary><h3>D. Lebar celah spektral (SBW) dan resolusi optik</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan geometri celah fisik monokromator dengan kemurnian spektral keluaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung SBW dari dispersi linear kebalikan dan lebar celah fisik serta memilih SBW optimum untuk kompromi resolusi terhadap rasio sinyal-derau.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan lebar celah mekanis (w) terhadap lebar pita spektral (SBW)</li>
    <li>Aturan praktis SBW/NBW ≤ 0,1 untuk galat tinggi puncak &lt; 0,5%</li>
    <li>Kompromi energi: memperkecil w meningkatkan resolusi namun menurunkan daya radiasi (sebanding w²)</li>
    <li>Kebutuhan resolusi ketat (&lt; 1 nm) pada uap benzena, uap holmium oksida, dan farmakope</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SBW = w · D⁻¹; daya radiasi keluar P ∝ w² (ketika celah masuk dan keluar sama lebar).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sesuaikan slit berdasarkan lebar pita alami (NBW) puncak tersempit analit. Untuk larutan berair berfasa lebar (NBW ≈ 20–40 nm), SBW 1–2 nm memadai; untuk standar kalibrasi tajam (holmium oksida, NBW ≈ 2–5 nm), gunakan SBW ≤ 1 nm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika pita serapan aromatik tajam memiliki NBW = 8 nm, gunakan SBW ≤ 0,8 nm (mis. 0,5 nm) agar bentuk puncak tidak terdistorsi. Jika slit diperlebar 2× dari 0,5 nm ke 1,0 nm, sinyal energi cahaya meningkat 4× (derau turun), tetapi puncak tajam mengalami penurunan tinggi semu. Latihan: Hitung rasio SBW/NBW dan nilai kesesuaian untuk sampel dengan NBW = 30 nm yang diukur pada SBW = 2 nm.</p>
  <h4>Batas Cakupan</h4>
  <p>Diterapkan pada spektrofotometer dispersif celah variabel maupun tetap (Owen, 2000).</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan penyimpangan polikromatik Bab 4.C dan uji resolusi toluena/heksana Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan lebar slit ke 5 nm pada uji resolusi toluena dalam heksana sehingga rasio puncak terhadap lembah gagal memenuhi syarat farmakope.</p>
  </details>

  <details>
  <summary><h3>E. Filter optik, filter pemotong orde, dan cermin achromatik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran filter kaca dan cermin kolimator dalam menjaga kemurnian berkas optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi fungsi filter panjang gelombang selektif, filter pemotong orde tinggi, dan keunggulan cermin pantul aluminium terlapisi dibanding lensa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Filter absorpsi kaca dan filter interferensi Fabry-Pérot untuk kolorimeter sederhana</li>
    <li>Filter pemotong panjang gelombang pendek (long-pass) penghilang orde kedua kisi</li>
    <li>Cermin cekung berlapis Al/MgF₂ untuk meminimalkan aberasi kromatik</li>
    <li>Degradasi oksidasi dan debu pada optik reflektif laboratorium lembap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cermin pemantul: fokus tidak bergantung pada λ (bebas aberasi kromatik); filter pemotong λ_cut memblokir λ &lt; λ_cut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan filter roda (order-sorting filter) sinkron dengan posisi sudut kisi monokromator. Pada laboratorium tropis lembap, jaga ruang optik tetap tertutup rapat dengan silika gel atau aliran nitrogen kering bila tersedia.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat memindai 550–800 nm, filter kuning-jingga dipasang otomatis untuk memblokir cahaya UV 275–400 nm agar orde ke-2 kisi tidak jatuh pada rentang tampak-NIR. Latihan: Sebutkan gejala pada spektrum jika roda filter pemotong orde macet di posisi terbuka saat membaca di 700 nm.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup komponen pasif jalur optik UV-Vis (Skoog, Holler, &amp; Crouch, 2018).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kisi difraksi Bab 5.C dengan konfigurasi spektrofotometer penuh Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan lensa kaca biasa pada jalur UV 200–320 nm yang menyerap sebagian besar foton ultraviolet.</p>
  </details>

  <details>
  <summary><h3>F. Monokromator tunggal vs monokromator ganda</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan arsitektur dispersi tunggal dan seri ganda dalam menekan cahaya nyasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi kapan laboratorium memerlukan spektrofotometer bermonokromator ganda dibanding konfigurasi tunggal standar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip pengurangan eksponensial cahaya nyasar pada dua kisi seri (f_s,ganda ≈ f_s,1 × f_s,2)</li>
    <li>Spesifikasi umum cahaya nyasar: 0,05–0,1% (tunggal) vs &lt; 0,0005% (ganda)</li>
    <li>Trade-off biaya, ukuran fisik, dan sedikit kehilangan efisiensi energi total</li>
    <li>Penggunaan utama: sampel padatan/film pekat, A &gt; 3,0, dan riset fotofisika</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>f_s,total ≈ f_s,1 · f_s,2; contoh: 10⁻³ × 10⁻³ = 10⁻⁶ (0,0001%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan monokromator tunggal untuk kuantifikasi larutan rutin (A = 0,1–1,5). Pilih monokromator ganda bila aplikasi rutin membutuhkan pembacaan sampel berabsorbansi tinggi (A = 2,5–4,5) atau dispersi material keruh/padat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kaca film optik dengan transmisi 0,05% (A = 3,30) akan terbaca keliru A = 2,92 pada alat tunggal (f_s = 0,0007), tetapi terbaca akurat A = 3,30 pada alat bermonokromator ganda (f_s = 0,000001). Latihan: Bandingkan kelayakan investasi monokromator ganda bagi laboratorium QC air minum versus laboratorium riset material optik.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjadi jembatan antara komponen optik Bab 5 dan spesifikasi instrumen Bab 6 (Owen, 2000).</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan batas linearitas stray light Bab 4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli spektrofotometer bermonokromator ganda mahal padahal seluruh sampel hanya diukur pada A = 0,2–0,8 dengan kuvet 1 cm.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Arsitektur Spektrofotometer: Berkas Tunggal, Ganda, dan Diode Array</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan empat konfigurasi utama instrumen UV-Vis: fotometer filter, spektrofotometer berkas tunggal, berkas ganda, dan dioda larik (PDA/DAD), beserta pemilihan sesuai beban kerja.</p>

  <details>
  <summary><h3>A. Spektrofotometer berkas tunggal (single-beam)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kesederhanaan, keunggulan efisiensi energi, dan keterbatasan drift pada desain satu jalur optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengoperasikan alur pengukuran berkas tunggal secara tepat termasuk penjadwalan ulang blanko untuk mengendalikan pergeseran lampu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jalur optik: sumber → monokromator → ruang sampel tunggal → detektor</li>
    <li>Efisiensi foton tinggi dan biaya investasi/perawatan paling rendah</li>
    <li>Keterbatasan: tidak mengoreksi fluktuasi intensitas lampu secara real-time</li>
    <li>Prosedur auto-zero berulang untuk pengukuran deret panjang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_tersedia tinggi karena tidak terbagi oleh pemecah berkas (beam splitter); T = P_sampel(t₂) / P_blanko(t₁).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Lakukan pemanasan alat minimal 20 menit; 2) Ukur blanko (auto-zero) pada panjang gelombang kerja; 3) Baca sampel secara berurutan; 4) Baca ulang blanko setiap 10–15 menit atau setelah mengganti panjang gelombang untuk mendeteksi drift.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika intensitas lampu mengalami drift +0,5% selama 10 menit antara pembacaan blanko dan sampel, absorbansi semu bergeser ΔA = -log₁₀(1,005) = −0,0022 AU. Untuk sampel A = 0,50, galat relatif −0,44%, tetapi untuk A = 0,05 galatnya mencapai −4,4%. Latihan: Tentukan interval pengukuran ulang blanko ideal untuk praktikum 60 sampel dengan alat berkas tunggal.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada instrumen meja rutin dan pendidikan (Skoog, Holler, &amp; Crouch, 2018).</p>
  <h4>Keterkaitan</h4>
  <p>Dibandingkan langsung dengan arsitektur berkas ganda pada Bab 6.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca 50 sampel berturut-turut dalam 2 jam tanpa sekali pun memeriksa kembali pembacaan blanko (zero drift).</p>
  </details>

  <details>
  <summary><h3>B. Spektrofotometer berkas ganda (double-beam)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme kompensasi fluktuasi sumber dan serapan matriks secara kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan rancangan berkas ganda dalam waktu (chopper berputar) dan dalam ruang (pemecah berkas dan dua detektor).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemecahan berkas menjadi jalur sampel (S) dan jalur acuan (R)</li>
    <li>Double-beam-in-time: sektor cermin berputar (chopper) dan satu detektor</li>
    <li>Double-beam-in-space: beam splitter dan dua detektor terpisah yang disamakan gain-nya</li>
    <li>Kompensasi otomatis drift sumber cahaya, tegangan listrik, dan perubahan pelarut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>T = P_sampel(t) / P_acuan(t); karena diukur hampir serentak, variasi daya sumber ΔP₀ saling meniadakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang dua kuvet pasangan (matched cuvettes) berisi blanko di kedua jalur terlebih dahulu, jalankan koreksi garis dasar (baseline correction), lalu ganti hanya kuvet jalur sampel dengan larutan uji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika fluktuasi tegangan jala menurunkan daya lampu 2,0% sesaat pada waktu pengukuran, baik P_sampel maupun P_acuan sama-sama turun faktor 0,98 sehingga rasio T = (0,98·P_S)/(0,98·P_R) tetap konstan dan absorbansi tidak bergeser. Latihan: Mengapa double-beam-in-time lebih tahan terhadap perbedaan penuaan detektor dibanding double-beam-in-space?</p>
  <h4>Batas Cakupan</h4>
  <p>Arsitektur standar untuk pemindaian spektrum presisi dan QC farmasi (Harris &amp; Lucy, 2019).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar bagi analisis spektrum multi-panjang gelombang di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan ruang referensi kosong (udara) saat melakukan pemindaian sampel berpelarut organik yang menyerap kuat di bawah 240 nm.</p>
  </details>

  <details>
  <summary><h3>C. Spektrofotometer dioda larik (PDA/DAD) dan optik terbalik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip akuisisi seluruh spektrum dalam hitungan milidetik tanpa pemindaian mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan keunggulan kecepatan, reproduksibilitas panjang gelombang, dan keterbatasan optik terbalik pada spektrofotometer PDA/DAD.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konfigurasi optik terbalik: cahaya putih melewati sampel terlebih dahulu, baru didispersikan ke larik fotodioda</li>
    <li>Akuisisi spektrum penuh 190–1100 nm dalam &lt; 0,1 detik</li>
    <li>Reproduksibilitas λ tinggi karena tidak ada bagian bergerak (grating tetap)</li>
    <li>Risiko fotodegradasi sampel peka cahaya dan keterbatasan cahaya nyasar lebih tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi digital ditentukan oleh jumlah piksel dioda (mis. 1024 piksel mencakup 800 nm → ~0,78 nm/piksel).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan PDA/DAD untuk studi kinetika cepat, deteksi puncak kromatografi, dan pengukuran rutin berkecepatan tinggi. Untuk sampel fotosensitif, manfaatkan shutter otomatis yang hanya terbuka saat integrasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pemantauan reaksi oksidasi cepat berwaktu paruh 3 detik, spektrofotometer pemindai mekanis hanya mampu merekam 1–2 titik spektrum, sedangkan DAD dapat merekam 10 spektrum penuh per detik secara berurutan. Latihan: Identifikasi dua kelemahan optik terbalik saat digunakan untuk menganalisis sampel berfluoresensi kuat.</p>
  <h4>Batas Cakupan</h4>
  <p>Prinsip inti instrumen diode-array modern (Owen, 2000); penggunaan DAD sebagai detektor HPLC/UHPLC dirinci pada Buku 02 dan Buku 05.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan pada kinetika reaksi dan enzim Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan sampel fotosensitif (mis. vitamin B₂ atau obat nifedipin) di berkas cahaya penuh DAD terlalu lama sebelum memulai akuisisi.</p>
  </details>

  <details>
  <summary><h3>D. Kolorimeter, fotometer filter, dan mikroplat (plate reader)</h3></summary>
  <p><strong>Catatan:</strong> Mencakup instrumen praktis berbiaya rendah dan berdaya tampung tinggi untuk klinik serta pangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih antara fotometer filter portabel dan pembaca mikroplat 96/384 sumur sesuai kebutuhan presisi panjang gelombang dan throughput sampel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fotometer filter dan LED portabel untuk pengujian air lapangan (klorin, nitrat, besi)</li>
    <li>Microplate reader UV-Vis untuk skrining 96/384 sumur (ELISA, protein BCA/Bradford)</li>
    <li>Pengaruh meniskus dan variasi tinggi cairan sumur terhadap panjang lintasan b</li>
    <li>Fungsi pathlength correction menggunakan pita serapan air dekat-IR (900/977 nm)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk mikroplat 96-sumur dasar datar, volume 200 μL umumnya memberikan b ≈ 0,60 cm (bergantung diameter sumur), bukan otomatis 1,00 cm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pengosongan gelembung udara sebelum membaca mikroplat. Aktifkan koreksi panjang lintasan (pathlength check) pada perangkat lunak plate reader bila membandingkan hasil terhadap kurva kuvet 1 cm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika suatu reagen berwarna memberi A = 0,420 pada sumur 96-well dengan b = 0,60 cm, absorbansi ekuivalen pada kuvet 1,00 cm adalah A_eq = 0,420 × (1,00/0,60) = 0,700. Latihan: Hitung penghematan waktu dan volume reagen bila 96 sampel diuji memakai plate reader (200 μL/sumur) dibanding kuvet standar (3 mL/kuvet).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada instrumen fotometrik UV-Vis untuk throughput tinggi (Perkampus, 1992).</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan kembali pada kuantifikasi protein Bab 15 dan uji klinik Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai absorbansi mentah dari plate reader ke dalam persamaan kurva kalibrasi yang dibuat dengan kuvet 1,00 cm tanpa koreksi panjang lintasan.</p>
  </details>

  <details>
  <summary><h3>E. Matriks pemilihan instrumen berdasarkan kebutuhan laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan panduan terukur dalam pengadaan dan pemanfaatan spektrofotometer UV-Vis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi spesifikasi kunci (rentang λ, SBW, stray light, akurasi λ/fotometrik, kecepatan pindai) untuk laboratorium pendidikan, QC, dan riset.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria untuk laboratorium pendidikan (ketahanan, kemudahan, biaya rendah)</li>
    <li>Kriteria untuk QC farmasi (kepatuhan audit trail 21 CFR Part 11, kualifikasi USP/FI)</li>
    <li>Kriteria untuk riset material dan kimia fisik (stray light rendah, SBW variabel, rentang NIR)</li>
    <li>Biaya kepemilikan total (lampu cadangan, kuvet, kalibrasi tahunan)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter pembanding minimum: Δλ (nm), SBW (nm), stray light (%), A_maks, dan reproduksibilitas fotometrik (AU).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun daftar kebutuhan aplikasi 3–5 tahun ke depan, tetapkan spesifikasi wajib vs opsional, lalu cocokkan dengan lembar data pabrikan dan layanan purna jual lokal di Indonesia.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laboratorium QC farmasi wajib memprioritaskan akurasi panjang gelombang ±1 nm (UV) / ±0,5 nm (Vis), stray light &lt; 0,05% pada 220 nm, dan perangkat lunak audit trail sesuai regulasi BPOM/CPOB, bukan sekadar harga termurah. Latihan: Susun spesifikasi pengadaan untuk spektrofotometer laboratorium kimia analitik perguruan tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Merangkum pertimbangan praktis instrumentasi (Skoog, Holler, &amp; Crouch, 2018).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok instrumentasi optik sebelum membahas detektor Bab 7 dan kuvet Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih instrumen hanya berdasarkan rentang panjang gelombang terlebar tanpa memeriksa spesifikasi stray light, SBW, dan ketersediaan suku cadang lampu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Detektor Optik, Rasio Sinyal-Derau, dan Kinerja Fotometrik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara detektor mengubah foton UV-Vis menjadi sinyal listrik, jenis detektor utama, asal derau optik dan elektronik, serta strategi mengoptimalkan rasio sinyal terhadap derau (S/N).</p>

  <details>
  <summary><h3>A. Fotomultiplier (PMT) dan amplifikasi elektron sekunder</h3></summary>
  <p><strong>Catatan:</strong> Memahami prinsip kerja detektor paling sensitif untuk daerah UV-Vis pada instrumen pemindai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mekanisme efek fotolistrik, kaskade dinoda, dan kelebihan rentang dinamis PMT dibanding fototabung sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fotokatoda (material semikonduktor/alkali) dan efisiensi kuantum (QE)</li>
    <li>Rangkaian 9–14 dinoda bertegangan bertingkat untuk penguatan 10⁶–10⁷ kali</li>
    <li>Rentang respons 190–900 nm (tergantung bahan jendela dan fotokatoda)</li>
    <li>Kerentanan terhadap paparan cahaya ruang terang saat tegangan tinggi aktif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>G = δⁿ (gain total; δ = faktor emisi sekunder per dinoda, n = jumlah dinoda). Untuk δ = 4 dan n = 10, G = 4¹⁰ ≈ 1,05 × 10⁶.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan penutup kompartemen sampel selalu tertutup rapat sebelum membuka shutter. Hindari menyalakan tegangan PMT tinggi pada intensitas cahaya berlebih agar tidak terjadi kelelahan atau kerusakan fotokatoda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 1 foton pada 400 nm membebaskan 1 fotoelektron dengan QE = 0,25 dan melalui 10 dinoda (δ = 3,5), arus elektron yang keluar per foton insiden diperkuat sekitar 0,25 × 3,5¹⁰ = 69.000 elektron. Latihan: Hitung gain total PMT 12 dinoda dengan δ = 3,0.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada deteksi spektrofotometer UV-Vis molekuler (Skoog, Holler, &amp; Crouch, 2018).</p>
  <h4>Keterkaitan</h4>
  <p>Dibandingkan dengan detektor semikonduktor padat pada Bab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuka tutup ruang kuvet saat PMT aktif tanpa interlock pengaman sehingga mempercepat kenaikan arus gelap.</p>
  </details>

  <details>
  <summary><h3>B. Fotodioda silikon, CCD, dan larik dioda (PDA)</h3></summary>
  <p><strong>Catatan:</strong> Mengulas detektor semikonduktor padat pada spektrofotometer meja dan portabel modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan efisiensi kuantum, biaya, ketahanan mekanis, dan respons spektral fotodioda silikon serta PDA/CCD dibanding PMT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur sambungan p-n yang menghasilkan arus foto proporsional fluks foton</li>
    <li>Rentang spektral silikon: 190–1100 nm (mencakup NIR dekat)</li>
    <li>Larik linear 256–2048 elemen untuk akuisisi paralel seluruh spektrum</li>
    <li>Kebutuhan pendinginan (Peltier) untuk menekan arus gelap pada waktu integrasi panjang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Responsivitas R(λ) = I_foto / P (A/W); arus gelap meningkat eksponensial dengan suhu (sekitar 2× setiap kenaikan 7–10 °C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk detektor larik silikon, sesuaikan waktu integrasi agar sinyal maksimum blanko mencapai 60–85% kapasitas saturasi (full-well capacity) tanpa mengalami clipping.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah fotodioda silikon berkapasitas 100.000 elektron dengan waktu integrasi 50 ms terisi 80.000 elektron pada 450 nm (80% skala penuh — optimal). Bila waktu integrasi dinaikkan menjadi 100 ms, piksel akan jenuh (clipping) dan memotong puncak spektrum. Latihan: Jelaskan mengapa detektor silikon tidak mudah rusak oleh cahaya ruangan dibanding PMT.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup detektor solid-state untuk instrumen UV-Vis (Owen, 2000).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi arsitektur PDA/DAD pada Bab 6.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan waktu integrasi terlalu tinggi hingga sinyal blanko mengalami saturasi sehingga nilai absorbansi berubah menjadi datar di sekitar nol.</p>
  </details>

  <details>
  <summary><h3>C. Sumber derau: tembakan (shot), termal, dan fluktuasi sumber</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan komponen derau statistik dan sistematis yang membatasi presisi dan batas deteksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan sifat fisik shot noise, thermal/Johnson noise, dark current noise, dan flicker noise (1/f) beserta cara mendeteksinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Shot noise: berbanding lurus dengan √N (akar jumlah foton/elektron)</li>
    <li>Johnson (thermal) noise pada resistor beban: proporsional √(4kTRΔf)</li>
    <li>Flicker noise (1/f): fluktuasi intensitas lampu frekuensi rendah dan drift daya</li>
    <li>Penggabungan varians derau independen (penjumlahan kuadrat)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>σ_total = √(σ_shot² + σ_termal² + σ_gelap² + σ_flicker²); S/N_shot = N / √N = √N.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menentukan jenis derau dominan, ukur absorbansi blanko berulang pada berbagai daya cahaya (atau slit). Jika S/N meningkat seiring √P, shot noise dominan; jika S/N konstan saat P dinaikkan, flicker noise dominan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika suatu pengukuran rata-rata mengumpulkan N = 10.000 foton per titik, shot noise adalah √10.000 = 100 foton sehingga S/N = 100. Jika waktu integrasi diperpanjang 4× (N = 40.000), S/N naik menjadi √40.000 = 200 (hanya 2× lebih baik). Latihan: Berapa kali lebih lama waktu integrasi harus ditambah agar S/N shot noise naik 5× lipat?</p>
  <h4>Batas Cakupan</h4>
  <p>Teori derau fotometrik standar (Skoog, Holler, &amp; Crouch, 2018).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan matematis untuk Bab 7.D (perata-rataan sinyal) dan batas deteksi LOD/LOQ Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira peningkatan waktu integrasi 10× akan menurunkan derau statistik sebesar 10×, padahal penurunan shot noise hanya √10 ≈ 3,16×.</p>
  </details>

  <details>
  <summary><h3>D. Optimasi S/N melalui waktu integrasi, averaging, dan smoothing</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan metode akuisisi dan pemrosesan digital untuk memperjelas sinyal lemah tanpa mendistorsi puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung peningkatan rasio S/N akibat perata-rataan banyak pindaian serta menerapkan filter Savitzky-Golay secara proporsional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peningkatan S/N sebesar √n untuk perata-rataan n pengukuran independen</li>
    <li>Pemilihan waktu integrasi dan kecepatan pindai (scan speed)</li>
    <li>Filter penghalusan bergerak (moving average) vs polinomial Savitzky-Golay</li>
    <li>Risiko distorsi tinggi dan pelebaran puncak akibat smoothing berlebihan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>(S/N)_n = √n · (S/N)₁; lebar jendela filter Savitzky-Golay idealnya ≤ 0,5 × FWHM pita.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Utamakan perbaikan optik dan waktu integrasi sebelum menerapkan smoothing perangkat lunak. Jika smoothing Savitzky-Golay dipakai, catat orde polinomial dan jumlah titik jendela agar dapat direproduksi dan bandingkan spektrum sebelum vs sesudah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengambil rata-rata 16 pindaian independen dari larutan encer (S/N awal = 15) meningkatkan S/N menjadi 15 × √16 = 60. Bila lebar pita FWHM = 20 titik data, gunakan jendela Savitzky-Golay 5–9 titik (orde 2 atau 3), bukan 25 titik yang akan meratakan puncak. Latihan: Tentukan berapa banyak pindaian diperlukan untuk menaikkan S/N dari 12 menjadi 48.</p>
  <h4>Batas Cakupan</h4>
  <p>Diterapkan pada pemrosesan sinyal UV-Vis kuantitatif (Perkampus, 1992).</p>
  <h4>Keterkaitan</h4>
  <p>Sangat krusial untuk spektrofotometri derivatif di Bab 11 yang cenderung memperkuat derau.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaplikasikan filter smoothing berjendela lebar untuk memperhalus spektrum sebelum menghitung tinggi puncak kuantitatif.</p>
  </details>

  <details>
  <summary><h3>E. Batas deteksi fotometrik dan stabilitas garis dasar (baseline)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan derau garis dasar instrumen dengan batas absorbansi terkecil yang dapat dipercaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menaksir derau puncak-ke-puncak (peak-to-peak) dan RMS baseline untuk menghitung batas deteksi instrumen (IDL) dalam satuan absorbansi dan konsentrasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengukuran baseline flatness (±AU) dan baseline noise (RMS AU) pada 500 nm</li>
    <li>Konversi derau RMS ke batas deteksi sinyal 3σ</li>
    <li>Faktor suhu lingkungan, getaran meja, dan stabilitas listrik terhadap drift baseline</li>
    <li>Kriteria pemeliharaan preventif bila drift melebihi batas pabrikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A_LOD = 3 · σ_baseline; c_LOD = (3 · σ_baseline) / (ε · b).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur spektrum udara-ke-udara atau blanko-ke-blanko selama 1 jam pada 500 nm (dan 250 nm untuk lampu D₂) guna mencatat nilai RMS noise dan drift maksimum (AU/jam).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika σ_baseline pada 510 nm adalah 0,00020 AU dan kompleks [Fe(phen)₃]²⁺ memiliki ε = 11.100 M⁻¹·cm⁻¹ pada kuvet 1 cm, maka c_LOD ≈ (3 × 0,00020)/11.100 = 5,4 × 10⁻⁸ M (54 nM ≈ 3,0 μg/L Fe). Latihan: Hitung c_LOD bila kuvet diganti dari 1,00 cm menjadi 5,00 cm dengan derau baseline yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kinerja instrumen UV-Vis (Owen, 2000); validasi LOD metode penuh berbasis matriks dibahas di Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok instrumentasi dan membuka bagian praktik laboratorium Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur derau baseline hanya pada 500 nm (lampu tungsten) dan mengabaikan daerah UV 220–250 nm di mana lampu deuterium jauh lebih berderau.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Kuvet, Pemilihan Pelarut, dan Preparasi Larutan Sampel</h2></summary>

<p><strong>Catatan:</strong> Bab ini memberikan panduan praktis pemilihan material kuvet, batas potong UV pelarut, stabilitas pH/suhu, pencegahan gelembung, serta teknik pengenceran gravimetri dan volumetri.</p>

  <details>
  <summary><h3>A. Material kuvet: kaca optik, plastik disposibel, dan kuarsa (fused silica)</h3></summary>
  <p><strong>Catatan:</strong> Memilih material sel sampel yang transparan terhadap panjang gelombang pengukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan rentang transmisi efektif kuvet kaca, polistirena, PMMA, dan kuarsa serta memahami perbedaan kelas kuarsa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kaca optik / borosilikat: 340–2500 nm (tidak tembus UV)</li>
    <li>Plastik disposibel: polistirena (~340–900 nm), PMMA (~280–900 nm), UV-plastic khusus (~220–900 nm)</li>
    <li>Kuarsa lebur (fused silica, Suprasil): 190–2500 nm (standar wajib UV)</li>
    <li>Tanda sisi optik bening vs buram (frosted) serta tanda panah orientasi kuvet</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai potong transmisi praktis (cut-off, T &lt; 10%): kaca ~320 nm; polistirena ~340 nm; kuarsa UV ~185–190 nm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa simbol huruf pada bagian atas kuvet: 'Q', 'QS', 'S', atau 'UV' menandakan kuarsa; 'G' atau 'OG' menandakan kaca optik. Pegang selalu kuvet pada sisi buramnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengukuran DNA pada 260 nm dan ikatan peptida pada 215 nm wajib menggunakan kuvet kuarsa (atau plastik UV khusus tersertifikasi). Jika kuvet kaca biasa digunakan pada 260 nm, dinding kuvet menyerap &gt; 99% cahaya sehingga sampel tampak 'jenuh' (A &gt; 2,5) meskipun hanya berisi air. Latihan: Tentukan material kuvet paling ekonomis namun valid untuk uji Bradford pada 595 nm, parasetamol pada 243 nm, dan kolorimetri besi pada 510 nm.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada sel transmisi larutan UV-Vis (Harris &amp; Lucy, 2019); sel KBr/ATR untuk IR dibahas di Buku 08.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan panjang lintasan kuvet di Bab 3.E dan pencegahan artefak Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kuvet polistirena standar untuk mengukur protein pada 280 nm atau menaruh pelarut kloroform/aseton di kuvet plastik yang dapat melarutkannya.</p>
  </details>

  <details>
  <summary><h3>B. Pemilihan pelarut dan batas potong UV (UV cut-off)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah serapan latar belakang pelarut menenggelamkan puncak analit di daerah UV jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih pelarut bermutu spektroskopi dengan UV cut-off minimal 20–30 nm di bawah panjang gelombang analisis terendah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>UV cut-off didefinisikan sebagai λ tempat pelarut murni pada b = 1 cm memiliki A = 1,0</li>
    <li>Pelarut ramah UV: air (190 nm), asetonitril (190 nm), heksana (195 nm), metanol (205 nm), etanol (205 nm)</li>
    <li>Pelarut terbatas di UV: kloroform (245 nm), diklorometana (233 nm), DMSO (268 nm), aseton (330 nm), toluena (284 nm)</li>
    <li>Pengaruh pengotor oksigen terlarut dan stabilisator (BHT pada THF, etanol pada kloroform)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria aman: λ_analisis ≥ λ_cut-off + 20 nm agar transmisi blanko pelarut memadai (T &gt; 60%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan selalu pelarut grade HPLC atau spectroscopic grade. Sebelum memasukkan sampel, pindai pelarut murni terhadap udara; jika muncul pita tak diharapkan di 210–280 nm, curigai kontaminasi botol atau degradasi pelarut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Asam benzoat memiliki λₘₐₖₛ = 230 nm. Asetonitril (cut-off 190 nm) dan metanol (205 nm) cocok digunakan, tetapi aseton (330 nm) dan DMSO (268 nm) tidak dapat digunakan karena akan menyerap habis cahaya di 230 nm. Latihan: Urutkan pelarut berikut dari yang paling aman untuk analisis obat pada 225 nm: air, kloroform, metanol, diklorometana.</p>
  <h4>Batas Cakupan</h4>
  <p>Data cut-off mengacu spesifikasi standar pelarut spektroskopi (Perkampus, 1992).</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari strategi blanko pada Bab 1.C dan analisis obat aromatik Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengekstraksi analit ke dalam etil asetat atau aseton lalu langsung membacanya pada 240 nm.</p>
  </details>

  <details>
  <summary><h3>C. Pengendalian pH, suhu, dan gas terlarut</h3></summary>
  <p><strong>Catatan:</strong> Menstabilkan keadaan kimia dan optik analit selama rentang waktu pembacaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan kondisi buffer, suhu cuvet, dan perlindungan terhadap oksidasi maupun fotodegradasi untuk meningkatkan reproduksibilitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Stabilitas spesi asam-basa pada pH tertentu (minimal ±2 unit dari pKₐ)</li>
    <li>Efek suhu terhadap volume larutan (ekspansi termal) dan pergeseran kesetimbangan/kinetika</li>
    <li>Pengaruh CO₂ terlarut (menurunkan pH air murni) dan O₂ (oksidasi reagen reduktor)</li>
    <li>Penggunaan kompartemen sel berpendingin Peltier atau penangas air termostat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekspansi termal air ≈ 0,02%/°C; pelarut organik seperti etanol/heksana ≈ 0,11–0,14%/°C.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat suhu laboratorium saat pengukuran kinetika atau kalibrasi presisi. Untuk pelarut organik volatil (heksana, diklorometana, metanol), wajib gunakan kuvet bertutup PTFE untuk mencegah penguapan yang menaikkan konsentrasi secara semu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Larutan analit dalam heksana tanpa tutup pada suhu 28 °C kehilangan 3% volume akibat penguapan selama 10 menit, sehingga absorbansi terukur naik +3% secara keliru. Pada studi enzim (Bab 14), perbedaan suhu 1 °C dapat mengubah laju reaksi 5–10%. Latihan: Jelaskan mengapa kuvet bertutup diperlukan pada uji stabilitas larutan iodin.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengacu praktik baku penyiapan larutan UV-Vis (Owen, 2000).</p>
  <h4>Keterkaitan</h4>
  <p>Sangat penting bagi titrasi spektrofotometrik Bab 12 dan kinetika enzim Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur larutan sampel yang baru keluar dari lemari es (4 °C) langsung di spektrofotometer ruang lembap sehingga uap air mengembun di dinding luar kuvet.</p>
  </details>

  <details>
  <summary><h3>D. Teknik pengenceran akurat dan perambatan ketidakpastian</h3></summary>
  <p><strong>Catatan:</strong> Menghitung dan meminimalkan galat penyiapan larutan standar maupun sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang langkah pengenceran bertingkat menggunakan labu takar dan mikropipet terkalibrasi serta menghitung ketidakpastian gabungannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengenceran tunggal vs bertingkat (serial dilution)</li>
    <li>Toleransi gelas ukur vs labu takar kelas A dan pipet volumetri</li>
    <li>Kesalahan memipet volume terlalu kecil (&lt; 10 μL) secara manual</li>
    <li>Rumus perambatan ketidakpastian relatif untuk perkalian/pembagian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>C₁V₁ = C₂V₂; (u_C/C)² = (u_m/m)² + (u_V1/V1)² + (u_V2/V2)² + ... .</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rencanakan pengenceran agar faktor pengenceran tiap tahap tidak ekstrem (umumnya 5×–20× per tahap, minimal volume pipet 1,0 mL dengan pipet gondok kelas A atau ≥ 20 μL dengan mikropipet terkalibrasi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk membuat larutan standar 2,00 mg/L dari larutan induk 1.000 mg/L, lebih akurat melakukan dua tahap: (1) pipet 1,00 mL ke labu 100,0 mL → 10,0 mg/L; (2) pipet 20,0 mL ke labu 100,0 mL → 2,00 mg/L, daripada memipet langsung 20 μL ke labu 10,0 mL yang memiliki ketidakpastian relatif jauh lebih tinggi. Latihan: Hitung konsentrasi akhir dan ketidakpastian gabungan bila 5,00 ± 0,01 mL larutan 100,0 ± 0,2 mg/L diencerkan ke 50,00 ± 0,05 mL.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada preparasi larutan analitik (Harris &amp; Lucy, 2019).</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan kualitas data kurva kalibrasi pada Bab 9 dan validasi akurasi Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan gelas ukur atau tabung reaksi untuk mengencerkan larutan standar kalibrasi kuantitatif.</p>
  </details>

  <details>
  <summary><h3>E. Kebersihan, pencocokan kuvet (matching), dan pencegahan gelembung</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan galat mekanis dari kontaminasi dinding sel dan gelembung mikro.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melakukan prosedur pencucian kuarsa yang benar, uji kesamaan kuvet pasangan, serta pembuangan gelembung udara sebelum pengukuran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembersihan rutin: bilas pelarut sampel, air deionisasi, etanol; hindari sikat kasar dan deterjen abrasif</li>
    <li>Larutan pencuci residu membandel: asam nitrat encer atau rendaman Hellmanex II</li>
    <li>Pencegahan gelembung mikro dari larutan dingin yang menghangat di ruang sampel</li>
    <li>Metode uji pencocokan (matching): isi dua kuvet dengan air/pelarut lalu ukur ΔA di seluruh rentang UV-Vis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria pasangan kuvet baik: perbedaan |A_kuvet2 - A_kuvet1| ≤ 0,005–0,010 AU pada 220 nm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum membilas kuvet dengan sampel baru, bilas 2–3 kali dengan sedikit larutan sampel tersebut. Usap permukaan optik luar memakai tisu lensa (tidak berbulu) dalam satu arah. Ketuk perlahan kuvet atau degas singkat bila tampak gelembung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah gelembung udara berdiameter 1 mm tepat di jalur berkas cahaya (tinggi berkas ~5 mm) dapat menghamburkan dan membelokkan cahaya sehingga menimbulkan lonjakan acak +0,05 hingga +0,30 AU. Latihan: Susun SOP pembersihan kuvet kuarsa setelah digunakan untuk mengukur larutan kompleks warna pekat dan protein pekat.</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan keselamatan dan perawatan optik laboratorium (Skoog, Holler, &amp; Crouch, 2018).</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari pencegahan artefak garis dasar pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kuvet kuarsa dengan larutan NaOH pekat panas atau asam fluorida (HF) yang secara permanen menggores permukaan optik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Kurva Kalibrasi, Adisi Standar, dan Kuantifikasi Zat Tunggal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas strategi kuantifikasi paling umum pada UV-Vis: kalibrasi eksternal, regresi kuadrat terkecil, evaluasi residual, metode adisi standar untuk efek matriks, standar internal, serta pelaporan ketidakpastian.</p>

  <details>
  <summary><h3>A. Perancangan kurva kalibrasi eksternal</h3></summary>
  <p><strong>Catatan:</strong> Menyusun deret larutan standar yang mewakili rentang konsentrasi analit sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan jumlah titik standar, rentang konsentrasi, replikat, serta urutan pembacaan acak guna menghindari bias drift.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Minimal 5–6 tingkat konsentrasi di luar blanko (biasanya 80–120% kadar uji atau LOQ–150%)</li>
    <li>Blanko reagen sejati (berisi seluruh pereaksi kecuali analit)</li>
    <li>Pembacaan dari konsentrasi terendah ke tertinggi atau diacak untuk mendeteksi carry-over</li>
    <li>Penggunaan larutan induk independen untuk verifikasi silang (check standard)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model garis lurus: y = m·x + b₀, dengan y = absorbansi (AU), x = konsentrasi, m = sensitivitas kalibrasi (≈ ε·b), b₀ = intersep.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Siapkan deret standar dengan sebaran merata; 2) Ukur blanko dan standar dalam kondisi instrumen identik; 3) Sisipkan check standard konsentrasi menengah setiap 10 sampel untuk memverifikasi tidak adanya drift.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk tablet parasetamol dengan target pengenceran 10,0 mg/L, siapkan deret 4,0; 6,0; 8,0; 10,0; 12,0; dan 14,0 mg/L (rentang 40–140% target). Pastikan seluruh titik berada di kisaran A ≈ 0,25–1,00 AU. Latihan: Tentukan rentang standar yang sesuai bila sampel air limbah memiliki kadar nitrat diperkirakan 2–8 mg/L dengan ε_eff ≈ 0,10 L·mg⁻¹·cm⁻¹.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur standar kuantifikasi zat tunggal (Harris &amp; Lucy, 2019).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi masukan matematis bagi regresi linear di Bab 9.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membuat 2 titik standar atau memaksa kurva melewati titik (0,0) tanpa bukti statistik bahwa intersep benar-benar tidak berbeda dari nol.</p>
  </details>

  <details>
  <summary><h3>B. Regresi kuadrat terkecil biasa (OLS) dan evaluasi residual</h3></summary>
  <p><strong>Catatan:</strong> Menghitung parameter garis terbaik beserta pengujian kelayakan statistik model linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kemiringan (m), intersep (b₀), simpangan baku regresi (s_y), koefisien determinasi (R²), serta membaca plot residual.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus OLS: S_xx, S_yy, S_xy, m = S_xy/S_xx, b₀ = ȳ - m·x̄</li>
    <li>Keterbatasan R² tunggal (bisa &gt; 0,999 walau ada lengkungan sistematis ringan)</li>
    <li>Plot residual (y_i - ŷ_i) terhadap x_i: pola acak vs pola parabola/corong</li>
    <li>Uji signifikansi intersep (t = |b₀|/s_b0) terhadap nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>m = Σ(xᵢ-x̄)(yᵢ-ȳ) / Σ(xᵢ-x̄)²; b₀ = ȳ - m·x̄; s_y = √[Σ(yᵢ-ŷᵢ)² / (n-2)].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan berhenti pada nilai R²! Selalu plot residual yᵢ - ŷᵢ terhadap konsentrasi xᵢ. Bila residual membentuk pola U atau U-terbalik yang jelas, linearitas tidak terpenuhi walau R² = 0,998. Bila sebaran residual melebar di konsentrasi tinggi, pertimbangkan regresi terbobot (WLS).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 5 standar (x = 2, 4, 6, 8, 10 mg/L; y = 0,152; 0,305; 0,451; 0,604; 0,749 AU), diperoleh x̄ = 6,00, ȳ = 0,4522, S_xx = 40,0, S_xy = 2,986, sehingga m = 0,07465 AU·L/mg, b₀ = 0,0043 AU, dan s_y = 0,0023 AU. Sampel dengan y = 0,527 AU memberi x = (0,527 − 0,0043)/0,07465 = 7,00 mg/L. Latihan: Hitung residual tiap titik data pada contoh di atas dan periksa apakah ada pola sistematis.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengacu statistika kalibrasi analitik (Skoog, Holler, &amp; Crouch, 2018).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perhitungan ketidakpastian konsentrasi sampel pada Bab 9.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus titik standar secara sewenang-wenang untuk menaikkan R² tanpa justifikasi kesalahan eksperimen yang terdokumentasi.</p>
  </details>

  <details>
  <summary><h3>C. Regresi linear terbobot (WLS) untuk heteroskedastisitas</h3></summary>
  <p><strong>Catatan:</strong> Menangani variasi derau yang membesar seiring kenaikan konsentrasi atau absorbansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kapan data UV-Vis bersifat heteroskedastik serta menerapkan bobot wᵢ = 1/xᵢ² atau 1/xᵢ agar akurasi di konsentrasi rendah tetap terjaga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan homoskedastisitas vs heteroskedastisitas</li>
    <li>Dampak dominasi titik konsentrasi tinggi pada OLS sehingga bias relatif di titik rendah membesar</li>
    <li>Pemilihan fungsi pembobot: 1/x, 1/x², atau 1/sᵢ²</li>
    <li>Evaluasi % bias balik (back-calculated concentration) tiap standar (target ±2%–±5%)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Minimalkan Σ wᵢ·(yᵢ - m·xᵢ - b₀)².</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa rasio varians titik tertinggi terhadap titik terendah atau amati plot residual relatif. Bila % bias balik titik standar terendah pada OLS melebihi batas metode, beralihlah ke WLS dengan bobot 1/x atau 1/x² dan dokumentasikan pemilihannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika standar 0,5 mg/L memiliki simpangan baku 0,001 AU sedangkan standar 50 mg/L memiliki simpangan baku 0,020 AU, varians berbeda 400× lipat. OLS akan mengabaikan presisi titik 0,5 mg/L, sedangkan WLS (1/sᵢ²) memberi bobot 400× lebih besar pada titik rendah sehingga % error di seluruh rentang lebih merata. Latihan: Hitung % deviasi balik untuk standar 2 mg/L bila model OLS memberi ŷ = 0,1536 AU padahal y_terukur = 0,1450 AU.</p>
  <h4>Batas Cakupan</h4>
  <p>Digunakan pada metode bioanalitik dan farmasi berentang lebar (Harris &amp; Lucy, 2019).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 9.B dan kriteria akurasi validasi Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan WLS secara membabi buta pada rentang sempit (mis. 80–120% nominal) di mana varians sudah homogen.</p>
  </details>

  <details>
  <summary><h3>D. Metode adisi standar (standard addition) untuk efek matriks</h3></summary>
  <p><strong>Catatan:</strong> Mengoreksi gangguan matriks sampel yang mengubah kemiringan sensitivitas (efek proporsional).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang eksperimen adisi standar multi-titik dan menghitung konsentrasi asli sampel beserta syarat berlakunya metode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan gangguan aditif (diatasi blanko) vs gangguan proporsional/matriks (diatasi adisi standar)</li>
    <li>Penambahan alikuot standar diketahui ke volume sampel tetap</li>
    <li>Persamaan linear A terhadap volume standar (V_s) atau konsentrasi tambahan (c_add)</li>
    <li>Keterbatasan: tidak mengoreksi serapan latar belakang aditif konstan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>c_x = (b₀ · c_s) / (m · V_x) atau c_x = |x-intercept| pada plot A vs konsentrasi standar yang ditambahkan ke labu akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pipet volume sampel (V_x) identik ke 4–5 labu takar; 2) Tambahkan volume standar bertingkat (0, V_s, 2V_s, 3V_s, 4V_s); 3) Encerkan ke tanda batas V_t dan ukur A; 4) Plot A vs c_add dan ekstrapolasi ke A = 0; pastikan seluruh titik tetap dalam rentang linear Beer-Lambert.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lima labu takar 50,0 mL masing-masing diisi 10,0 mL sampel sari buah. Ditambahkan 0; 1,0; 2,0; 3,0; dan 4,0 mL standar 50,0 mg/L (sehingga c_add = 0; 1,0; 2,0; 3,0; 4,0 mg/L). Diperoleh persamaan regresi A = 0,120·c_add + 0,216. Maka konsentrasi dalam labu akhir adalah 0,216/0,120 = 1,80 mg/L, dan konsentrasi asli sari buah = 1,80 × (50,0/10,0) = 9,00 mg/L. Latihan: Mengapa metode adisi standar tidak boleh digunakan bila matriks menimbulkan kekeruhan konstan A_latar = 0,15?</p>
  <h4>Batas Cakupan</h4>
  <p>Metode kalibrasi matriks standar (Skoog, Holler, &amp; Crouch, 2018).</p>
  <h4>Keterkaitan</h4>
  <p>Berbeda dari analisis multikomponen aditif Bab 10; relevan bagi matriks pangan dan klinik Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan standar terlalu kecil (&lt; 20% sinyal awal) sehingga ekstrapolasi sumbu-x menghasilkan ketidakpastian sangat besar.</p>
  </details>

  <details>
  <summary><h3>E. Penggunaan standar internal (internal standard) pada UV-Vis</h3></summary>
  <p><strong>Catatan:</strong> Memahami kapan dan bagaimana standar internal dipakai pada spektroskopi serapan optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keterbatasan penggunaan standar internal di UV-Vis dibanding kromatografi serta penerapannya pada kasus variasi volume/penguapan ekstrem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat standar internal: pita serapan terpisah bersih dari analit, tidak bereaksi, sifat fisik mirip</li>
    <li>Rasio absorbansi (A_analit / A_IS) terhadap rasio konsentrasi</li>
    <li>Mengapa jarang diperlukan untuk UV-Vis larutan biasa dibanding GC/HPLC</li>
    <li>Contoh penerapan: koreksi volume penguapan pelarut organik atau reaksi derivatisasi ganda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A_x / A_IS = k · (c_x / c_IS).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan λ_IS berada pada daerah tempat A_analit ≈ 0 dan λ_analit pada daerah tempat A_IS ≈ 0 agar rasio sinyal bersih dari interferensi silang. Bila keduanya tumpang tindih, gunakan metode multikomponen Bab 10.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika suatu sampel analit mengalami penguapan parsial saat pemanasan derivatisasi, penambahan pewarna acuan inert dengan pita di 620 nm (jauh dari analit di 380 nm) memungkinkan koreksi faktor pemekatan melalui rasio A₃₈₀/A₆₂₀. Latihan: Sebutkan dua alasan mengapa standar internal lebih jarang dipakai di UV-Vis rutin dibanding HPLC.</p>
  <h4>Batas Cakupan</h4>
  <p>Bahas proporsional sesuai konteks UV-Vis (Perkampus, 1992); penggunaan IS kromatografi dibahas pada Buku 01–05.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi strategi kalibrasi eksternal dan adisi standar pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih standar internal yang memiliki tumpang tindih pita serapan kuat dengan analit utama.</p>
  </details>

  <details>
  <summary><h3>F. Ketidakpastian konsentrasi hasil kalibrasi dan angka penting</h3></summary>
  <p><strong>Catatan:</strong> Melaporkan hasil kuantifikasi UV-Vis secara ilmiah lengkap dengan interval kepercayaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung simpangan baku konsentrasi terukur (s_x) dari kurva kalibrasi dan menuliskan hasil akhir sesuai kaidah angka penting.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber ketidakpastian: sebaran residual regresi (s_y), jumlah standar (n), jumlah replikat sampel (k)</li>
    <li>Mengapa ketidakpastian paling kecil tepat di tengah kurva (ȳ ≈ y_sampel)</li>
    <li>Ekspresi hasil: c_sampel ± t·s_x (tingkat kepercayaan 95%)</li>
    <li>Aturan pembulatan angka penting berdasarkan ketidakpastian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>s_x = (s_y / |m|) · √[ (1/k) + (1/n) + (y_sampel - ȳ)² / (m² · S_xx) ].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu pastikan absorbansi sampel mendekati pusat kurva kalibrasi (ȳ). Gunakan nilai t Student dua sisi untuk derajat kebebasan (n − 2) pada α = 0,05.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Melanjutkan data Bab 9.B (n = 5, m = 0,07465, s_y = 0,0023, S_xx = 40,0, ȳ = 0,4522). Untuk k = 3 replikat sampel dengan y_sampel = 0,527 (c = 7,00 mg/L): s_x = (0,0023/0,07465) × √[1/3 + 1/5 + (0,527−0,4522)²/(0,07465²×40,0)] = 0,0308 × √(0,5584) = 0,0230 mg/L. Dengan t(0,05; df=3) = 3,182, interval kepercayaan 95% = 7,00 ± 0,07 mg/L. Latihan: Hitung s_x bila sampel hanya diukur 1 kali (k = 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup bab kalibrasi zat tunggal (Harris &amp; Lucy, 2019).</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan pada laporan validasi metode di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil seperti '7,0043819 mg/L' padahal ketidakpastian regresi berada di angka kedua di belakang koma (±0,07 mg/L).</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Analisis Multikomponen dan Panjang Gelombang Ganda</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan cara mengkuantifikasi campuran dua atau lebih analit dengan pita serapan tumpang tindih tanpa pemisahan kromatografi terlebih dahulu menggunakan sistem persamaan linear dan kemometrika dasar.</p>

  <details>
  <summary><h3>A. Persamaan simultan dua komponen (Vierordt's method)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan kadar campuran biner memakai pembacaan absorbansi pada dua panjang gelombang terpilih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun dan menyelesaikan sistem dua persamaan linear untuk menentukan konsentrasi komponen X dan Y secara simultan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan λ₁ (serapan kuat X, lemah Y) dan λ₂ (serapan kuat Y, lemah X)</li>
    <li>Pengukuran empat absortivitas molar murni: ε_X1, ε_Y1, ε_X2, ε_Y2</li>
    <li>Syarat kestabilan: determinan D = ε_X1·ε_Y2 − ε_X2·ε_Y1 tidak mendekati nol</li>
    <li>Pengujian aditivitas sebelum penerapan ke sampel nyata</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A₁ = ε_X1·b·c_X + ε_Y1·b·c_Y; A₂ = ε_X2·b·c_X + ε_Y2·b·c_Y. Solusi (b=1): c_X = (ε_Y2·A₁ − ε_Y1·A₂)/D; c_Y = (ε_X1·A₂ − ε_X2·A₁)/D.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pindai spektrum murni X dan Y pada konsentrasi diketahui; 2) Tentukan dua panjang gelombang yang memaksimalkan selektivitas (biasanya λₘₐₖₛ masing-masing); 3) Hitung D dan verifikasi pada campuran buatan (synthetic mixture) bahwa perolehan kembali 98–102%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada b = 1 cm, λ₁: ε_X1 = 10.000, ε_Y1 = 2.000; λ₂: ε_X2 = 1.500, ε_Y2 = 8.000. Determinan D = (10.000×8.000) − (1.500×2.000) = 77.000.000. Jika campuran memberi A₁ = 0,580 dan A₂ = 0,460, maka c_X = (8.000×0,580 − 2.000×0,460)/77.000.000 = 4,83 × 10⁻⁵ M; c_Y = (10.000×0,460 − 1.500×0,580)/77.000.000 = 4,84 × 10⁻⁵ M. Latihan: Verifikasi jawaban dengan memasukkan kembali c_X dan c_Y ke persamaan A₁ dan A₂.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode multikomponen klasik untuk campuran biner bersih (Perkampus, 1992).</p>
  <h4>Keterkaitan</h4>
  <p>Diperluas ke n-komponen dengan matriks pada Bab 10.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih dua panjang gelombang yang terlalu berdekatan sehingga rasio ε_X/ε_Y hampir sama dan galat perhitungan meledak (ill-conditioned).</p>
  </details>

  <details>
  <summary><h3>B. Regresi kuadrat terkecil klasik (CLS) berbasis matriks</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan seluruh titik data spektrum (overdetermined) untuk menekan derau dan meningkatkan ketelitian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan sistem persamaan matriks A = K·C dan menyelesaikan estimasi konsentrasi dengan pseudoinvers.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan sistem overdetermined (m panjang gelombang &gt;&gt; n komponen)</li>
    <li>Representasi vektor-matriks: A (m×1), K (m×n), C (n×1)</li>
    <li>Penyelesaian kuadrat terkecil: Ĉ = (KᵀK)⁻¹ Kᵀ A</li>
    <li>Evaluasi residual spektrum (E = A − K·Ĉ) untuk mendeteksi pengganggu tak dikenal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ĉ = (KᵀK)⁻¹ Kᵀ A; syarat: matriks KᵀK harus nonsingular dan seluruh spesies penyerap wajib diketahui.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan perangkat lunak spreadsheet atau Python/R untuk menghitung matriks CLS. Setelah memperoleh Ĉ, rekonstruksi spektrum A_hat = K·Ĉ dan amati plot residual E(λ). Residual terstruktur menandakan adanya komponen ketiga yang belum dimodelkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk campuran kafein dan parasetamol di rentang 220–300 nm (setiap 2 nm, m = 41 titik), metode CLS mengurangi variasi acak derau fotometrik secara signifikan dibandingkan hanya mengambil 2 titik tunggal pada metode Vierordt. Latihan: Jelaskan arti fisik apabila residual E(λ) bernilai positif tinggi di sekitar 290 nm sementara mendekati nol di 230 nm.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan matriks multikomponen untuk UV-Vis (Owen, 2000); kemometrika PCA/PLS mendalam dibahas di rumpun Instrumentasi Analitik dan Kemometrika.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan matematis bagi perangkat lunak dekonvolusi spektrum pada instrumen PDA/DAD.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan residual spektrum sehingga analit pengganggu yang tidak termasuk dalam matriks K menyebabkan bias tinggi.</p>
  </details>

  <details>
  <summary><h3>C. Pengenalan metode Q-absorbance ratio (ratio method)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan titik isosbestik sebagai panjang gelombang referensi tetap pada campuran biner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung konsentrasi komponen biner menggunakan perbandingan absorbansi pada λ₁ dan titik isosbestik λ_iso.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat titik isosbestik: absortivitas spesifik kedua komponen bernilai sama (a_X = a_Y)</li>
    <li>Total konsentrasi (c_X + c_Y) terbaca langsung dari absorbansi di λ_iso</li>
    <li>Rasio Q_M = A₂/A₁ untuk memisahkan proporsi relatif masing-masing komponen</li>
    <li>Kelebihan: tahan terhadap variasi pengenceran kecil dan sangat lazim dalam jurnal analisis obat biner</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Q_M = A₂/A₁; Q_X = a_X2/a_X1; Q_Y = a_Y2/a_Y1; c_X = [(Q_M − Q_Y)/(Q_X − Q_Y)] · (A₁ / a_X1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan λ_iso (tempat spektrum murni X dan Y berpotongan pada konsentrasi b/v sama); 2) Pilih λ₂ pada λₘₐₖₛ salah satu komponen; 3) Hitung Q_X, Q_Y, dan Q_M; 4) Hitung c_X dan c_Y dari persamaan rasio.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada campuran obat X dan Y dengan λ_iso = 250 nm (a_X1 = a_Y1 = 40 L·g⁻¹·cm⁻¹) dan λ₂ = 280 nm (a_X2 = 60, a_Y2 = 20), maka Q_X = 1,50 dan Q_Y = 0,50. Bila sampel memberi A₁ = 0,800 dan A₂ = 0,960, maka Q_M = 1,20; sehingga c_X = [(1,20−0,50)/(1,50−0,50)] × (0,800/40) = 0,0140 g/L (14,0 mg/L), dan c_Y = (0,800/40) − 0,0140 = 0,0060 g/L (6,0 mg/L). Latihan: Verifikasi nilai A₂ menggunakan c_X dan c_Y yang diperoleh.</p>
  <h4>Batas Cakupan</h4>
  <p>Alternatif praktis analisis biner farmasi (Perkampus, 1992).</p>
  <h4>Keterkaitan</h4>
  <p>Terkait dengan konsep titik isosbestik pada Bab 3.C dan Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan titik perpotongan dua spektrum yang diukur dalam satuan molaritas (M) alih-alih satuan massa (g/L) saat massa molar keduanya berbeda jauh.</p>
  </details>

  <details>
  <summary><h3>D. Spektrofotometri panjang gelombang ganda (dual-wavelength)</h3></summary>
  <p><strong>Catatan:</strong> Mengeliminasi interferensi matriks yang berubah seragam atau menyerap sama pada dua panjang gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan pasangan panjang gelombang λ₁ dan λ₂ agar selisih absorbansi ΔA hanya bergantung pada konsentrasi analit target.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep selisih absorbansi ΔA = A(λ₁) − A(λ₂)</li>
    <li>Kondisi penghapusan pengganggu: ε_pengganggu(λ₁) = ε_pengganggu(λ₂)</li>
    <li>Aplikasi pada kekeruhan latar belakang atau serapan protein/eksipien miring</li>
    <li>Koreksi garis dasar tiga titik (Allen correction / baseline subtraction)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔA = [ε_A(λ₁) − ε_A(λ₂)] · b · c_A + [ε_I(λ₁) − ε_I(λ₂)] · b · c_I; jika ε_I(λ₁) = ε_I(λ₂), suku kedua nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pindai spektrum komponen pengganggu murni, cari sepasang panjang gelombang pada kedua sisi puncak analit yang memiliki nilai A pengganggu sama tinggi (iso-absorbance pair), lalu bangun kurva kalibrasi ΔA terhadap konsentrasi analit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika suatu pengganggu memiliki absorbansi konstan (mis. kekeruhan ringan A ≈ 0,12 di 520 nm maupun 600 nm), sementara analit menyerap kuat di 520 nm (ε = 5.000) dan tidak menyerap di 600 nm (ε = 0), maka ΔA = A₅₂₀ − A₆₀₀ menghapus kekeruhan latar secara otomatis. Latihan: Jelaskan prinsip koreksi 3-titik Allen untuk mengukur vitamin A dalam minyak ikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Digunakan secara luas pada sampel keruh klinik, lingkungan, dan pangan (Owen, 2000).</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan koreksi kekeruhan OD₆₀₀ dan analisis enzim di Bab 14–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pasangan panjang gelombang untuk koreksi latar miring padahal pengganggu menunjukkan lengkungan puncak tajam di rentang tersebut.</p>
  </details>

  <details>
  <summary><h3>E. Kapan beralih dari multikomponen UV-Vis ke HPLC/UHPLC</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas selektivitas praktis analisis multikomponen tanpa pemisahan fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi jumlah komponen, derajat kemiripan spektrum, dan potensi pengganggu tak terduga untuk memutuskan penggunaan UV-Vis vs pemisahan kromatografi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas praktis CLS/Vierordt: umumnya efektif untuk 2–3 komponen dengan perbedaan spektrum jelas</li>
    <li>Efek matriks biologis kompleks (plasma, darah, ekstrak tanaman mentah)</li>
    <li>Sensitivitas terhadap pergeseran λ alat sekecil 0,5 nm pada lereng curam</li>
    <li>Biaya/waktu validasi dibanding pemisahan HPLC rutin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Indikator matematis kolinearitas: condition number (cond(K)) yang besar (&gt; 10–30) menandakan risiko galat tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji pemulihan (recovery) pada matriks sampel nyata dengan tiga tingkat konsentrasi. Bila pemulihan di luar 95–105% akibat komponen asing yang tak teridentifikasi, alihkan metode ke HPLC/UHPLC dengan detektor UV/DAD (Buku 02/05).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Campuran tablet biner parasetamol + kafein dari pabrikan terkendali cocok untuk metode Vierordt/ratio. Sebaliknya, kuantifikasi 5 flavonoid sekaligus dalam ekstrak daun herbal liar memerlukan pemisahan HPLC karena banyak senyawa fenolik memiliki spektrum UV nyaris identik. Latihan: Evaluasi dua skenario di atas berdasarkan risiko kesalahan tipe I/II.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga batas cakupan terhadap Buku 02 (HPLC) dan Buku 05 (UHPLC) (Skoog, Holler, &amp; Crouch, 2018).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pertimbangan desain metode di Bab 16–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan dekonvolusi UV-Vis terhadap 6–8 senyawa aromatik yang memiliki pita serapan hampir berimpitan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Spektrofotometri Derivatif dan Peningkatan Resolusi Pita</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas dasar matematis diferensiasi spektrum terhadap panjang gelombang (orde 1 sampai 4) untuk mempertajam bahu puncak, menghilangkan latar belakang miring, dan menekan gangguan spektral.</p>

  <details>
  <summary><h3>A. Prinsip matematis spektrum turunan orde 1 hingga 4</h3></summary>
  <p><strong>Catatan:</strong> Memahami transformasi bentuk puncak Gaussian/Lorentzian saat diturunkan terhadap λ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan ciri utama kurva turunan pertama (dA/dλ), kedua (d²A/dλ²), ketiga, dan keempat termasuk posisi titik nol dan puncak maksimum/minimum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orde 1 (dA/dλ): melewati nol (zero-crossing) tepat pada λₘₐₖₛ spektrum asli; memiliki puncak (+) dan lembah (−)</li>
    <li>Orde 2 (d²A/dλ²): puncak negatif tajam tepat pada λₘₐₖₛ asli dengan dua sayap satelit positif</li>
    <li>Orde 4 (d⁴A/dλ⁴): puncak positif tajam tepat pada λₘₐₖₛ asli dengan resolusi tertinggi</li>
    <li>Penghapusan otomatis latar belakang: konstanta hilang di orde 1, garis miring linear hilang di orde 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dⁿ = dⁿA / dλⁿ; jika A_bg = a + bλ, maka dA_bg/dλ = b (konstan) dan d²A_bg/dλ² = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rekam spektrum digital dengan interval pengambilan data rapat (mis. Δλ = 0,2–0,5 nm). Terapkan turunan Savitzky-Golay terlebih dahulu untuk melihat posisi titik nol dan ketajaman pita analit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pita serapan analit Gaussian yang tumpang tindih dengan latar belakang linear A_bg = 0,15 + 0,002λ menghasilkan kurva orde-2 di mana seluruh kontribusi latar belakang hilang tepat menjadi nol tanpa menggeser posisi λₘₐₖₛ. Latihan: Gambarkan bentuk kualitatif spektrum orde 0, orde 1, dan orde 2 untuk satu puncak tunggal simetris.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode peningkatan resolusi matematis UV-Vis (Perkampus, 1992).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi metode koreksi latar Bab 10.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan turunan orde tinggi pada data spektrum yang diambil dengan langkah panjang gelombang terlalu lebar (mis. 5 nm).</p>
  </details>

  <details>
  <summary><h3>B. Metode zero-crossing pada analisis campuran</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan titik potong sumbu nol dari satu komponen untuk mengukur komponen lain secara bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan prinsip zero-crossing pada spektrum turunan orde-1 atau orde-2 untuk kuantifikasi campuran biner/terner.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi λ_zc tempat Dⁿ komponen pengganggu = 0</li>
    <li>Kestabilan tinggi terhadap variasi konsentrasi pengganggu</li>
    <li>Linearitas amplitudo Dⁿ terhadap konsentrasi analit target (Hukum Beer dalam bentuk derivatif)</li>
    <li>Persyaratan ketepatan panjang gelombang instrumen (±0,1 nm) karena kemiringan tajam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dⁿ(λ_zc) = (dⁿε_X/dλⁿ)|_λ_zc · b · c_X + 0 = m_deriv · c_X.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pindai standar murni X dan Y pada berbagai konsentrasi; 2) Ubah ke spektrum orde-1 atau orde-2; 3) Verifikasi bahwa seluruh konsentrasi Y benar-benar memotong nol di λ_zc yang sama; 4) Bangun kurva kalibrasi amplitudo Dⁿ milik X di λ_zc tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada spektrum orde-1 suatu campuran obat, komponen Y melintasi nol tepat di 268,0 nm sementara komponen X memiliki nilai dA/dλ = −0,0240 AU/nm per mg/L. Jika campuran memberi dA/dλ = −0,1920 AU/nm di 268,0 nm, maka c_X = (−0,1920)/(−0,0240) = 8,00 mg/L. Latihan: Jelaskan mengapa pergeseran panjang gelombang alat sebesar 0,5 nm dapat merusak akurasi metode zero-crossing.</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi klasik derivatif pada analisis sediaan farmasi dan lingkungan (Owen, 2000).</p>
  <h4>Keterkaitan</h4>
  <p>Alternatif kuat bagi metode Vierordt Bab 10.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih titik zero-crossing yang sangat curam atau terlalu dekat dengan puncak derau UV jauh (&lt; 210 nm).</p>
  </details>

  <details>
  <summary><h3>C. Trade-off derau dan efek parameter Δλ / Savitzky-Golay</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan penguatan derau yang tidak terhindarkan pada proses diferensiasi numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai dampak penurunan rasio S/N pada tiap kenaikan orde turunan serta memilih lebar jendela smoothing yang optimal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penguatan derau frekuensi tinggi setiap kali diturunkan (orde 2 lebih berderau dari orde 1)</li>
    <li>Hubungan lebar Δλ dengan amplitudo dan resolusi puncak derivatif</li>
    <li>Pengaturan parameter filter Savitzky-Golay (derajat polinomial, jumlah titik)</li>
    <li>Validasi agar bentuk puncak asli tidak terdistorsi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sinyal puncak Gaussian sebanding dengan (1/σⁿ) — makin sempit pita makin kuat sinyal derivatifnya; namun derau acak juga diperkuat secara eksponensial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu optimalkan kualitas spektrum mentah terlebih dahulu (averaging/integrasi tinggi). Uji 2–3 ukuran jendela Δλ (mis. 2 nm, 4 nm, 6 nm) dan pilih nilai terkecil yang tetap memberikan S/N &gt; 30 pada puncak derivatif terendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Spektrum mentah memiliki S/N = 500. Setelah diturunkan ke orde-1 tanpa smoothing, S/N bisa turun ke ~80; pada orde-2 tanpa smoothing turun ke ~15; dan pada orde-4 nyaris tenggelam di derau. Penerapan jendela Savitzky-Golay 9 titik orde-3 memulihkan S/N orde-2 kembali ke &gt; 100. Latihan: Bandingkan risiko over-smoothing pada puncak lebar (NBW = 40 nm) versus puncak tajam (NBW = 6 nm).</p>
  <h4>Batas Cakupan</h4>
  <p>Aspek pemrosesan sinyal praktis derivatif UV-Vis (Perkampus, 1992).</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari prosedur optimasi sinyal pada Bab 7.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan diferensiasi orde ke-4 langsung pada spektrum mentah tanpa memeriksa derau atau memvalidasi reproduksibilitas λ.</p>
  </details>

  <details>
  <summary><h3>D. Resolusi bahu pita (shoulder) dan konfirmasi kemurnian</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan turunan orde-2 dan orde-4 untuk mengungkap puncak tersembunyi di balik pita lebar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan bahu pita nyata dari derau acak serta menguji apakah satu pita serapan terdiri dari dua spesies bertumpuk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat selektivitas terhadap lebar pita (amplitudo D² ∝ 1/w²)</li>
    <li>Deteksi puncak sempit (mis. fenilalanin dalam protein) yang tertutupi pita lebar</li>
    <li>Uji konsistensi puncak melalui pengulangan pemindaian independen</li>
    <li>Keterbatasan: tidak dapat memastikan kemurnian mutlak bila senyawa pengotor identik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika dua pita tumpang tindih memiliki lebar w₁ (sempit) dan w₂ = 3·w₁ (lebar) dengan tinggi sama, rasio sinyal D² menjadi (3/1)² = 9× lebih unggul untuk pita sempit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rekam dua spektrum replikat independen. Jika puncak kecil pada spektrum D² atau D⁴ muncul pada posisi panjang gelombang dan tinggi identik di kedua replikat, fitur tersebut adalah pita molekuler nyata, bukan derau.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam larutan protein, pita lemah residu fenilalanin (250–265 nm) tampak nyaris rata pada spektrum orde-0 karena tertutupi pita tirosin/triptofan yang lebar, namun tampak jelas sebagai puncak-puncak vibrasional tajam pada spektrum turunan orde-2 dan orde-4. Latihan: Mengapa turunan orde-2 efektif mengeliminasi efek kekeruhan hamburan Rayleigh λ⁻⁴ yang landai?</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan spektrum derivatif pada biokimia dan farmasi (Skoog, Holler, &amp; Crouch, 2018).</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung analisis residu aromatik protein di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan riak derau berfrekuensi tinggi di daerah UV jauh sebagai pita bahu tersembunyi.</p>
  </details>

  <details>
  <summary><h3>E. Protokol pelaporan dan validasi metode derivatif</h3></summary>
  <p><strong>Catatan:</strong> Memastikan metode spektrofotometri derivatif terdokumentasi lengkap dan dapat direproduksi antar-laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun parameter wajib pelaporan metode derivatif termasuk algoritma, Δλ, titik zero-crossing, serta validasi silang dengan metode acuan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dokumentasi wajib: kecepatan pindai, SBW, interval Δλ, metode derivatif, orde polinomial, dan lebar jendela smoothing</li>
    <li>Pemeriksaan ketangguhan (robustness) terhadap pergeseran ±0,2 nm</li>
    <li>Verifikasi selektivitas dengan sampel plasebo/matriks</li>
    <li>Keterbatasan transfer metode antar-merek instrumen akibat perbedaan algoritma perangkat lunak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Robustness: perubahan amplitudo Dⁿ akibat Δλ ±0,2 nm harus berada dalam toleransi metode (mis. ≤ ±2%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji transfer metode pada minimal dua rentang waktu atau instrumen berbeda. Gunakan larutan pembanding yang disiapkan segar setiap kali kalibrasi panjang gelombang berubah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laporan ilmiah yang hanya menulis 'diukur dengan derivatif orde 2' tanpa mencantumkan Δλ = 4 nm dan jendela smoothing 9 titik tidak dapat direproduksi oleh laboratorium lain karena amplitudo D² berbeda drastis. Latihan: Buat tabel parameter instrumentasi lengkap untuk sebuah SOP metode derivatif orde-1.</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan reprodusibilitas analitik (Owen, 2000).</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan protokol validasi metode Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pencatatan satuan derivatif (AU/nm untuk orde-1, AU/nm² untuk orde-2) serta faktor penskalaan perangkat lunak.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Titrasi Spektrofotometrik dan Kesetimbangan Asam-Basa</h2></summary>

<p><strong>Catatan:</strong> Bab ini memanfaatkan UV-Vis untuk memantau jalannya reaksi titrasi, menafsirkan bentuk kurva titrasi, menemukan titik isosbestik, serta menentukan tetapan disosiasi asam (pKₐ).</p>

  <details>
  <summary><h3>A. Prinsip titrasi spektrofotometrik dan koreksi pengenceran</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan absorbansi sebagai indikator titik ekuivalen untuk reaksi kimia sangat encer atau bertetapan kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung absorbansi terkoreksi terhadap efek pengenceran volume titran serta mengidentifikasi titik potong dua segmen garis lurus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengukuran berulang saat titran ditambahkan bertahap ke dalam sel titrasi atau aliran sirkulasi</li>
    <li>Koreksi volume wajib: A_koreksi = A_terukur × [(V₀ + V_t) / V₀]</li>
    <li>Keunggulan dibanding indikator visual: dapat mendeteksi reaksi dengan konstanta kesetimbangan lebih rendah</li>
    <li>Bekerja baik pada larutan keruh atau berwarna alami selama latar stabil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A_koreksi = A_terukur · (V₀ + V_t) / V₀; titik ekuivalen ditentukan dari perpotongan dua garis ekstrapolasi linear.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih panjang gelombang di mana minimal salah satu spesies (analit, titran, atau produk) memiliki perbedaan ε besar. Tambahkan titran dalam porsi kecil, aduk merata, koreksi setiap A terhadap volume total, lalu plot A_koreksi vs V_t.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Volume awal sampel V₀ = 25,0 mL. Setelah penambahan V_t = 5,0 mL titran, A_terukur = 0,400. Maka A_koreksi = 0,400 × (25,0+5,0)/25,0 = 0,480. Mengabaikan koreksi ini memberi galat −16,7% dan membelokkan garis lurus. Latihan: Jika V₀ = 50,0 mL dan ditambahkan 10,0 mL titran dengan A_terukur = 0,550, hitung A_koreksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pemantauan UV-Vis selama titrasi (Skoog, Holler, &amp; Crouch, 2018); teori volumetri umum berada pada rumpun Analisis Kuantitatif dan Volumetri.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan kurva titrasi di Bab 12.B dan stoikiometri kompleks di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menarik garis titik ekuivalen dari A_terukur tanpa mengalikan faktor koreksi pengenceran volume titran.</p>
  </details>

  <details>
  <summary><h3>B. Empat pola kurva titrasi spektrofotometrik</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tanda dan besar absortivitas reaktan, titran, dan produk terhadap bentuk grafik titrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memprediksi bentuk kurva A_koreksi vs V_t untuk keempat kombinasi serapan analit, titran, dan produk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tipe 1: hanya titran yang menyerap (datar lalu naik setelah titik ekuivalen)</li>
    <li>Tipe 2: hanya produk yang menyerap (naik lalu datar setelah titik ekuivalen)</li>
    <li>Tipe 3: hanya analit yang menyerap (turun lalu datar setelah titik ekuivalen)</li>
    <li>Tipe 4: analit dan titran menyerap lebih kuat dari produk (berbentuk huruf V)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kemiringan sebelum ekuivalen ∝ (ε_produk − ε_analit); kemiringan sesudah ekuivalen ∝ ε_titran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa spektrum masing-masing spesies terlebih dahulu sebelum titrasi untuk memilih panjang gelombang yang menghasilkan sudut patah paling tajam di titik ekuivalen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Titrasi Cu²⁺ (ε kecil) dengan EDTA (ε ≈ 0) membentuk kompleks Cu-EDTA (ε besar di 740 nm) memberikan kurva Tipe 2 (naik linear lalu mendatar saat seluruh Cu²⁺ habis terkompleks). Sebaliknya, titrasi iodometrik yang dipantau pada λ iodin (350 nm) membentuk I⁻ tak berwarna memberi kurva Tipe 3 sebelum ekuivalen dan naik lagi sesudahnya (Tipe 4/V). Latihan: Gambarkan kurva titrasi yang diharapkan jika hanya reaktan dan produk yang menyerap dengan ε_produk = 2·ε_reaktan.</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi klasik titrasi fotometrik (Harris &amp; Lucy, 2019).</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari pemilihan titik pengamatan pada penentuan kompleks logam Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pembulatan kurva di sekitar titik ekuivalen dengan memaksakan titik dekat ekuivalen masuk ke regresi linear segmen awal/akhir.</p>
  </details>

  <details>
  <summary><h3>C. Titik isosbestik sebagai bukti dua spesies berkesetimbangan</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi panjang gelombang dengan absorbansi invarian terhadap perubahan pH atau reagen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan syarat fisis terbentuknya titik isosbestik tajam dan menggunakannya untuk memverifikasi ketiadaan spesies antara (intermediat).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi: panjang gelombang tempat ε_spesies1 = ε_spesies2 sehingga A konstan pada konsentrasi total C_T tetap</li>
    <li>Syarat: tepat dua spesies penyerap yang saling berkonversi (A ⇌ B)</li>
    <li>Bukti tidak adanya spesies ketiga berumur panjang selama reaksi atau perubahan pH</li>
    <li>Titik isosbestik kabur menandakan adanya intermediat, agregasi, atau kesalahan pengenceran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A(λ_iso) = b·(ε_A·[A] + ε_B·[B]) = b·ε_iso·([A]+[B]) = b·ε_iso·C_T (konstan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tumpuk seluruh spektrum yang direkam pada variasi pH atau waktu dengan konsentrasi total C_T yang identik. Periksa apakah seluruh kurva berpotongan pada satu titik tajam (toleransi ≈ ±0,002–0,005 AU).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Indikator metil merah menunjukkan titik isosbestik tajam di sekitar ~465 nm antara bentuk asam (merah) dan bentuk basa (kuning) ketika diukur dalam rangkaian buffer berkonsentrasi total sama. Latihan: Mengapa titik isosbestik menghilang jika seseorang lupa menjaga konsentrasi total analit tetap konstan selama variasi pH?</p>
  <h4>Batas Cakupan</h4>
  <p>Konsep fundamental kesetimbangan spektroskopi (Perkampus, 1992).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bukti validitas model dua-spesies sebelum menghitung pKₐ di Bab 12.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut perpotongan dua kurva sembarang tanpa menguji seluruh seri pH sebagai titik isosbestik sejati.</p>
  </details>

  <details>
  <summary><h3>D. Penentuan pKₐ secara spektrofotometrik</h3></summary>
  <p><strong>Catatan:</strong> Mengukur tetapan disosiasi asam senyawa berkromofor pada konsentrasi sangat rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung nilai pKₐ dari data absorbansi pada berbagai nilai pH menggunakan persamaan Henderson-Hasselbalch optik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persyaratan: perbedaan signifikan antara ε_HA dan ε_A⁻ pada λ_analisis</li>
    <li>Pengukuran A_HA (pH &lt;&lt; pKₐ − 2), A_A⁻ (pH &gt;&gt; pKₐ + 2), dan beberapa titik transisi di sekitar pKₐ ± 1,5</li>
    <li>Bentuk rasio: pKₐ = pH − log₁₀[(A − A_HA)/(A_A⁻ − A)]</li>
    <li>Keunggulan untuk senyawa kelarutan rendah yang tidak bisa dititrasi potensiometrik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio [A⁻]/[HA] = (A − A_HA) / (A_A⁻ − A); pKₐ = pH − log₁₀[(A − A_HA)/(A_A⁻ − A)].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Rekam spektrum pada pH sangat asam dan sangat basa untuk menentukan A_HA, A_A⁻, serta λₘₐₖₛ perbedaan terbesar; 2) Siapkan minimal 5 larutan buffer pada kekuatan ion konstan di sekitar pKₐ; 3) Hitung log₁₀[(A−A_HA)/(A_A⁻−A)] dan plot terhadap pH; intersep sumbu-x (saat log = 0) adalah pKₐ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu indikator memiliki A_HA = 0,080 dan A_A⁻ = 0,880 pada 580 nm. Pada buffer pH 5,40, terukur A = 0,560. Maka [A⁻]/[HA] = (0,560−0,080)/(0,880−0,560) = 0,480/0,320 = 1,50. Dengan demikian, pKₐ = 5,40 − log₁₀(1,50) = 5,40 − 0,176 = 5,22. Latihan: Tentukan nilai pH di mana terukur A = 0,480 (50% terionisasi).</p>
  <h4>Batas Cakupan</h4>
  <p>Penentuan pKₐ optik dengan kekuatan ion terkendali (Harris &amp; Lucy, 2019).</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari profil ionisasi obat pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perbedaan kekuatan ion (I) antar-buffer sehingga pKₐ yang diperoleh bergeser dari nilai termodinamika (I → 0).</p>
  </details>

  <details>
  <summary><h3>E. Asam poliprotik dan keterbatasan metode pKₐ UV-Vis</h3></summary>
  <p><strong>Catatan:</strong> Mencakup kasus sistem dengan dua gugus terionisasi serta kondisi di mana metode optik tidak berlaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kapan pKₐ₁ dan pKₐ₂ dapat dipisahkan secara optik serta mengidentifikasi alternatif bila pergeseran spektrum terlalu kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem dua tahap (H₂A ⇌ HA⁻ ⇌ A²⁻): titik isosbestik ganda pada rentang pH berbeda</li>
    <li>Syarat ΔpKₐ &gt; 2 agar transisi tidak bertumpuk kuat</li>
    <li>Penggunaan regresi non-linear penuh bila ΔpKₐ &lt; 2</li>
    <li>Ketidakcocokan untuk asam alifatik tanpa kromofor (mis. asam asetat/sitrat)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A(pH) = b·C_T·[ε₀α₀ + ε₁α₁ + ε₂α₂].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah terdapat dua kelompok titik isosbestik terpisah pada dua rentang pH (mis. pH 1–5 dan pH 7–11). Jika keduanya tumpang tindih kuat, gunakan fitting regresi non-linear multi-panjang gelombang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Asam salisilat memiliki pKₐ₁ (karboksilat, ~2,97) dan pKₐ₂ (fenolat, ~13,82) yang terpisah sangat jauh, sehingga kedua kesetimbangan dapat diamati terpisah secara UV-Vis dengan mudah. Sebaliknya, asam ftalat (pKₐ₁ = 2,95; pKₐ₂ = 5,41) memerlukan kehati-hatian pemodelan di zona pH 3,5–5. Latihan: Jelaskan mengapa pKₐ asam asetat lebih tepat ditentukan dengan titrasi potensiometri dibanding UV-Vis.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup bab kesetimbangan asam-basa UV-Vis (Owen, 2000).</p>
  <h4>Keterkaitan</h4>
  <p>Mengarah ke kesetimbangan kompleks logam-ligan pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus satu-tahap sederhana untuk spesies diprotik yang kedua tahap ionisasinya terjadi berdekatan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Penentuan Stoikiometri Kompleks Logam-Ligan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan penerapan spektroskopi UV-Vis untuk mengkarakterisasi kompleks logam berwarna di larutan, menentukan rasio stoikiometri (metode Job, rasio mol, dan rasio kemiringan), serta menaksir konstanta pembentukan (K_f).</p>

  <details>
  <summary><h3>A. Pemilihan ligan kolorimetrik dan optimasi pH kompleksasi</h3></summary>
  <p><strong>Catatan:</strong> Merancang reaksi derivatisasi warna agar ion logam yang lemah serapan d–d dapat diukur sangat sensitif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih ligan pembentuk kompleks transfer muatan (MLCT/LMCT) beserta kondisi pH, agen pereduksi/pengoksidasi, dan agen penopeng (masking agent).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh ligan klasik: 1,10-fenantrolin untuk Fe²⁺ (510 nm, ε = 11.100), tiosianat untuk Fe³⁺ (480 nm), ditizon untuk logam berat</li>
    <li>Kontrol keadaan oksidasi (mis. hidroksilamina HCl untuk mereduksi Fe³⁺ ke Fe²⁺)</li>
    <li>Penggunaan agen masking (EDTA selektif, F⁻, sitrat, tartrat) untuk mencegah interferensi ion lain</li>
    <li>Waktu pengembangan warna dan stabilitas fotokimia kompleks</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A_kompleks = ε_MLn · b · [ML_n], dengan ε_MLn umumnya 10³–10⁵ L·mol⁻¹·cm⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan pH optimal tempat kompleks terbentuk sempurna tanpa presipitasi hidroksida logam; 2) Tambahkan agen penopeng bila sampel mengandung ion pengganggu; 3) Catat waktu inkubasi hingga absorbansi stabil (biasanya 5–30 menit) sebelum membaca.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada penetapan Fe total dalam air, tambahkan hidroksilamina HCl pada pH 3,5–4,5 (buffer asetat) untuk memastikan seluruh Fe³⁺ tereduksi menjadi Fe²⁺ sebelum menambahkan 1,10-fenantrolin berlebih. Kompleks oranye-merah [Fe(phen)₃]²⁺ stabil berjam-jam pada 510 nm. Latihan: Mengapa pembentukan kompleks Fe³⁺-tiosianat dilakukan dalam suasana asam kuat (HNO₃/HCl) alih-alih pH netral?</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada analisis kompleks logam terlarut UV-Vis (Skoog, Holler, &amp; Crouch, 2018); penetapan unsur logam bebas dengan AAS/ICP-OES dibahas di Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan konsep transfer muatan dari Bab 2.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan keberadaan ion pengoksidasi atau pH terlalu basa yang menyebabkan Fe³⁺ mengendap sebagai Fe(OH)₃ sebelum bereaksi dengan ligan.</p>
  </details>

  <details>
  <summary><h3>B. Metode variasi kontinu (Job's plot)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan nisbah stoikiometri logam-ligan M:L dengan menjaga konsentrasi molar total tetap konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang deret larutan Job, menghitung fraksi mol ligan (X_L), mengoreksi serapan ligan/logam bebas, dan menafsirkan posisi maksimum kurva.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat: [M] + [L] = C_total konstan di seluruh seri larutan</li>
    <li>Fraksi mol ligan X_L = [L] / ([M] + [L]) bervariasi dari 0 hingga 1</li>
    <li>Koreksi absorbansi berlebih: A_koreksi = A_terukur − (ε_M·[M] + ε_L·[L])·b</li>
    <li>Hubungan posisi puncak: n = X_L,maks / (1 − X_L,maks) untuk kompleks ML_n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kompleks tunggal ML_n: n = X_L,maks / (1 − X_L,maks).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Siapkan larutan induk M dan L dengan molaritas identik. Campurkan dengan rasio volume (0:10, 1:9, 2:8, ..., 10:0). Ukur absorbansi pada λₘₐₖₛ kompleks, kurangi serapan aditif M dan L bebas bila tidak nol, lalu plot A_koreksi vs X_L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika puncak kurva Job muncul tepat pada X_L = 0,75, maka n = 0,75 / (1 − 0,75) = 3, sehingga stoikiometri kompleks adalah ML₃ (seperti [Fe(phen)₃]²⁺). Bila puncak muncul di X_L = 0,67, maka n = 0,67 / 0,33 = 2 (ML₂). Latihan: Hitung X_L,maks yang diharapkan jika logam M membentuk kompleks berstoikiometri M₂L₃ (gunakan rasio stoikiometrik molar).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku ideal ketika hanya satu kompleks dominan yang terbentuk di larutan (Harris &amp; Lucy, 2019).</p>
  <h4>Keterkaitan</h4>
  <p>Dibandingkan dengan metode rasio mol pada Bab 13.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan kurva Job pada sistem yang membentuk beberapa kompleks bertahap (ML, ML₂, ML₃) secara bersamaan tanpa memverifikasi keseragaman λₘₐₖₛ.</p>
  </details>

  <details>
  <summary><h3>C. Metode rasio mol (mole-ratio method)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan stoikiometri dengan menjaga konsentrasi logam tetap sambil memvariasikan rasio molar ligan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memplot absorbansi terhadap rasio molar [L]/[M] serta menaksir konstanta pembentukan (K_f) dari pembulatan sudut kurva.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsentrasi total logam C_M dijaga tetap; rasio molar R = C_L / C_M divariasikan (0 hingga ~4–5)</li>
    <li>Dua segmen garis lurus: naik tajam sebelum ekuivalen dan mendatar setelah jenuh</li>
    <li>Perpotongan kedua garis menunjukkan nilai stoikiometri n</li>
    <li>Pembulatan kurva di titik ekuivalen mengukur tingkat disosiasi kompleks (α)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>α = (A_maks − A_aktual) / A_maks (pada titik stoikiometrik R = n); K_f ≈ (1 − α) / (α · [L]_bebasⁿ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pipet volume larutan logam identik ke seri labu takar; 2) Tambahkan larutan ligan berjenjang hingga jauh melampaui titik stoikiometrik; 3) Baca A di λₘₐₖₛ kompleks; 4) Ekstrapolasi bagian linear awal dan datar akhir untuk memperoleh R_potong.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada penetapan kompleks Co²⁺-ligan dengan C_M tetap 5,0 × 10⁻⁵ M, segmen garis naik berpotongan dengan plateau A_maks = 0,900 tepat pada R = 2,00 → stoikiometri ML₂. Jika absorbansi aktual tepat di R = 2,00 adalah A_aktual = 0,810, maka fraksi disosiasi α = (0,900 − 0,810)/0,900 = 0,10. Latihan: Mengapa kurva yang membulat sangat tumpul di sekitar R = n menyulitkan penentuan n secara akurat?</p>
  <h4>Batas Cakupan</h4>
  <p>Metode klasik karakterisasi kompleks di larutan (Perkampus, 1992).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi metode Job Bab 13.B dan menaut ke estimasi K_f Bab 13.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan larutan ligan terlalu encer sehingga reaksi belum mencapai kejenuhan dan plateau datar tidak pernah terbentuk.</p>
  </details>

  <details>
  <summary><h3>D. Metode rasio kemiringan (slope-ratio method)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan rasio stoikiometri kompleks sangat lemah yang tidak menunjukkan titik patah tajam pada metode Job maupun rasio mol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun dua seri larutan dengan kelebihan ekstrem satu pereaksi dan menghitung stoikiometri dari nisbah kemiringan kedua kurva.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Seri 1: ligan dibuat sangat berlebih (C_L &gt;&gt; C_M), variasi C_M → kemiringan m₁ = ε·b / p (untuk M_p L_q)</li>
    <li>Seri 2: logam dibuat sangat berlebih (C_M &gt;&gt; C_L), variasi C_L → kemiringan m₂ = ε·b / q</li>
    <li>Nisbah kemiringan: m₁ / m₂ = q / p</li>
    <li>Keunggulan: mendorong kesetimbangan ke arah pembentukan kompleks penuh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kompleks M_p L_q: m₁ = ε_kompleks·b / p; m₂ = ε_kompleks·b / q → q / p = m₁ / m₂.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan salah satu pereaksi minimal 100× lebih besar dari pereaksi pembatas di tiap seri, sehingga seluruh pereaksi pembatas terkonversi penuh menjadi kompleks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seri 1 (ligan berlebih) menghasilkan kemiringan m₁ = 12.000 AU·M⁻¹ terhadap C_M; Seri 2 (logam berlebih) menghasilkan kemiringan m₂ = 6.000 AU·M⁻¹ terhadap C_L. Rasio m₁/m₂ = 2,0 → q/p = 2/1, sehingga stoikiometri kompleks adalah ML₂. Latihan: Sebutkan satu kelemahan metode rasio kemiringan bila pereaksi yang dibuat berlebih juga menyerap kuat pada λₘₐₖₛ kompleks.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode pelengkap untuk kompleks berkestabilan rendah (Skoog, Holler, &amp; Crouch, 2018).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup trio metode stoikiometri kompleks di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kelebihan pereaksi yang terlalu kecil (mis. hanya 5× lipat) sehingga asumsi konversi kuantitatif gagal.</p>
  </details>

  <details>
  <summary><h3>E. Penaksiran konstanta pembentukan (K_f) dari kurva Benesi-Hildebrand</h3></summary>
  <p><strong>Catatan:</strong> Mengestimasi afinitas ikatan kompleks 1:1 secara kuantitatif menggunakan persamaan linearisasi optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun plot Benesi-Hildebrand untuk kompleks 1:1 (A + B ⇌ AB) guna menghitung K_f dan ε_AB beserta keterbatasannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat: kompleks stoikiometri 1:1 dan [B]₀ &gt;&gt; [A]₀</li>
    <li>Persamaan Benesi-Hildebrand: [A]₀·b / ΔA = 1/(K_f·ε_AB)·(1/[B]₀) + 1/ε_AB</li>
    <li>K_f = intersep / kemiringan; ε_AB = 1 / intersep</li>
    <li>Alternatif modern: regresi non-linear langsung (lebih tahan terhadap bias bobot titik rendah)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>([A]₀ · b) / ΔA = [1 / (K_f · ε_AB)] · (1 / [B]₀) + (1 / ε_AB).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat ΔA = A_campuran − A_A − A_B pada beberapa konsentrasi [B]₀ yang besar. Plot ([A]₀·b)/ΔA terhadap 1/[B]₀; periksa linearitas (R² dan residual). Bila memungkinkan, verifikasi hasil memakai regresi non-linear langsung ΔA vs [B]₀.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari plot Benesi-Hildebrand kompleks 1:1 diperoleh intersep = 2,50 × 10⁻⁴ M·cm/AU dan kemiringan = 1,25 × 10⁻⁶ M²·cm/AU. Maka ε_AB = 1 / (2,50 × 10⁻⁴) = 4.000 M⁻¹·cm⁻¹, dan K_f = (2,50 × 10⁻⁴)/(1,25 × 10⁻⁶) = 200 M⁻¹. Latihan: Jelaskan mengapa regresi linear plot ganda-kebalikan (double reciprocal) terlalu memberi bobot besar pada titik konsentrasi [B]₀ terendah.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk sistem 1:1 lemah hingga sedang (Owen, 2000).</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan pemodelan kinetika Michaelis-Menten Lineweaver-Burk di Bab 14.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan persamaan Benesi-Hildebrand untuk kompleks stoikiometri 1:2 atau ketika [B]₀ hampir sama dengan [A]₀.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Kinetika Reaksi dan Pemantauan Aktivitas Enzim</h2></summary>

<p><strong>Catatan:</strong> Bab ini memanfaatkan pemantauan absorbansi terhadap waktu (mode kinetik) untuk menentukan orde reaksi, tetapan laju (k), energi aktivasi, serta parameter kinetika enzim Michaelis-Menten.</p>

  <details>
  <summary><h3>A. Pemantauan laju reaksi orde nol, satu, dan dua secara UV-Vis</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan langsung antara perubahan absorbansi dA/dt dan laju reaksi kimia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan orde reaksi dan tetapan laju (k) dari data A(t) menggunakan metode diferensial dan integral terpadu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan langsung: laju v = -(1/εb)·dA/dt (reaktan) atau +(1/εb)·dA/dt (produk)</li>
    <li>Orde satu: ln[(A_t − A_∞)/(A₀ − A_∞)] = −k·t; waktu paruh t₁/₂ = 0,693/k</li>
    <li>Orde dua: 1/(A_t − A_∞) − 1/(A₀ − A_∞) = (k/εb)·t</li>
    <li>Pentingnya suhu konstan (thermostated cell holder) selama seluruh durasi reaksi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Orde 1: ln(A_t − A_∞) = ln(A₀ − A_∞) − k·t; jika produk yang menyerap, ganti dengan ln(A_∞ − A_t).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Atur suhu sel ke nilai tetap (mis. 25,0 ± 0,1 °C); 2) Campurkan reaktan langsung di kuvet dan mulai pencatatan A(t) segera; 3) Catat hingga minimal 3–5 waktu paruh atau tentukan A_∞; 4) Bandingkan kelinieran plot orde-0, orde-1, dan orde-2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hidrolisis suatu ester berwarna dipantau pada 400 nm (A_∞ = 0,050). Pada t = 0 s, A = 0,850; pada t = 120 s, A = 0,450. Maka fraksi tersisa = (0,450−0,050)/(0,850−0,050) = 0,500 → tepat satu waktu paruh! Jadi t₁/₂ = 120 s dan k = 0,693/120 = 5,78 × 10⁻³ s⁻¹. Latihan: Tentukan nilai absorbansi yang diharapkan pada t = 360 s.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pemantauan kinetika larutan homogen (Perkampus, 1992).</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan stabilitas suhu dari Bab 8.C dan kecepatan akuisisi PDA/DAD Bab 6.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai A_t langsung ke ln(A_t) tanpa mengurangkan A_∞ ketika produk atau pelarut juga memiliki serapan sisa.</p>
  </details>

  <details>
  <summary><h3>B. Metode laju awal (initial rate) dan reaksi pseudo-orde satu</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan penentuan hukum laju untuk reaksi rumit tanpa menunggu hingga selesai (A_∞).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur kemiringan awal dA/dt pada konversi &lt; 5–10% serta menerapkan kondisi pseudo-orde satu untuk menentukan orde parsial pereaksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa laju awal diukur pada konversi &lt; 5–10%: menghindari reaksi balik dan penghambatan produk</li>
    <li>Konversi laju absorbansi ke satuan M·s⁻¹ menggunakan v₀ = (dA/dt)₀ / (ε·b)</li>
    <li>Penentuan orde parsial m dari plot log(v₀) vs log([A]₀)</li>
    <li>Desain kondisi pseudo-orde satu: [B]₀ ≥ 10–20 × [A]₀</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>v₀ = k·[A]₀ᵐ·[B]₀ⁿ → log(v₀) = log(k') + m·log([A]₀) pada [B]₀ tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rekam data A(t) pada 30–120 detik pertama setelah pencampuran. Pastikan kurva A vs t tampak linear di segmen tersebut sebelum menarik kemiringan dA/dt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pemantauan reduksi senyawa uji (ε = 6.000 M⁻¹·cm⁻¹, b = 1 cm), kemiringan awal ΔA/Δt = +0,180 AU/menit. Laju awal v₀ = 0,180 / (6.000 × 1) = 3,0 × 10⁻⁵ M/menit (0,50 μM/s). Jika [A]₀ digandakan dan ΔA/Δt naik menjadi 0,360 AU/menit, maka orde reaksi terhadap A adalah m = 1. Latihan: Hitung orde parsial m bila penggandaan [A]₀ menyebabkan v₀ naik 4× lipat.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode standar kinetika analitik (Skoog, Holler, &amp; Crouch, 2018).</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari protokol uji enzim Bab 14.C dan 14.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil kemiringan linear di rentang waktu terlalu panjang hingga kurva melengkung karena substrat sudah habis &gt; 30%.</p>
  </details>

  <details>
  <summary><h3>C. Uji aktivitas enzim dengan kofaktor NADH/NADPH (340 nm) dan pNPP (405 nm)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan dua sistem kromofor biokimia paling klasik untuk memantau laju katalisis enzim secara kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung aktivitas enzim (Unit = μmol produk/menit) dari perubahan absorbansi per menit menggunakan ε₃₄₀ NADH atau ε₄₀₅ p-nitrofenol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan NAD⁺/NADH dan NADP⁺/NADPH: hanya bentuk tereduksi menyerap kuat di 340 nm (ε = 6.220 M⁻¹·cm⁻¹)</li>
    <li>Substrat kromogenik p-nitrofenil fosfat (pNPP) untuk fosfatase menghasilkan p-nitrofenol kuning pada 405 nm (ε ≈ 18.500 M⁻¹·cm⁻¹ pada pH basa)</li>
    <li>Definisi Unit Internasional (U): jumlah enzim yang mengonversi 1 μmol substrat per menit</li>
    <li>Koreksi laju non-enzimatik (spontaneous hydrolysis blank)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aktivitas (U/mL) = [(ΔA/menit)_sampel − (ΔA/menit)_blanko] × V_total(mL) / [ε(mM⁻¹·cm⁻¹) × b(cm) × V_enzim(mL)].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Siapkan buffer dan substrat pada suhu uji (25 °C atau 37 °C); 2) Pantau blanko tanpa enzim untuk mencatat laju hidrolisis spontan; 3) Tambahkan enzim, campur cepat, lalu catat ΔA/menit pada fase linear.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji dehidrogenase menggunakan volume total 3,00 mL (kuvet 1,00 cm) dengan 0,10 mL larutan enzim menghasilkan ΔA₃₄₀/menit = 0,1244 (blanko = 0). Dengan ε₃₄₀ = 6,22 mM⁻¹·cm⁻¹, aktivitas = (0,1244 × 3,00)/(6,22 × 1,00 × 0,10) = 0,600 U/mL. Latihan: Jika digunakan 0,05 mL enzim dengan aktivitas 0,600 U/mL, perkirakan nilai ΔA₃₄₀/menit yang teramati.</p>
  <h4>Batas Cakupan</h4>
  <p>Protokol uji enzim UV-Vis standar (Owen, 2000).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan langsung dengan kinetika Michaelis-Menten Bab 14.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan volume total kuvet (V_total) atau membagi volume enzim (V_enzim) saat melaporkan hasil dalam U/mL.</p>
  </details>

  <details>
  <summary><h3>D. Penentuan K_m dan V_maks dengan model Michaelis-Menten</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak parameter afinitas substrat dan laju maksimum enzim dari rangkaian laju awal UV-Vis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan K_m dan V_maks menggunakan regresi non-linear Michaelis-Menten maupun linearisasi Lineweaver-Burk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan Michaelis-Menten: v₀ = (V_maks · [S]) / (K_m + [S])</li>
    <li>Rentang substrat ideal: 0,2·K_m hingga 5·K_m (minimal 6–8 titik konsentrasi)</li>
    <li>Linearisasi Lineweaver-Burk: 1/v₀ = (K_m/V_maks)·(1/[S]) + 1/V_maks</li>
    <li>Keunggulan statistik regresi non-linear dibanding Lineweaver-Burk</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>v₀ = V_maks·[S] / (K_m + [S]); saat v₀ = 0,5·V_maks maka [S] = K_m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur laju awal v₀ (dalam μM/menit atau U/mL) pada variasi [S] yang luas. Gunakan fitting non-linear di perangkat lunak statistik untuk nilai K_m dan V_maks akhir; plot Lineweaver-Burk cukup dipakai sebagai visualisasi diagnostik tipe inhibisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah plot Lineweaver-Burk memberikan persamaan 1/v₀ = 0,20·(1/[S]) + 0,10 (v₀ dalam μM/s, [S] dalam mM). Maka V_maks = 1/0,10 = 10,0 μM/s dan K_m = 0,20 × 10,0 = 2,0 mM. Latihan: Hitung laju reaksi v₀ yang diharapkan pada [S] = 2,0 mM dan [S] = 20,0 mM.</p>
  <h4>Batas Cakupan</h4>
  <p>Kinetika enzim dasar berbasis UV-Vis (Harris &amp; Lucy, 2019).</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 14.C dan analisis protein Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur seluruh titik substrat hanya pada [S] &gt;&gt; K_m sehingga kurva sudah jenuh dan K_m tidak dapat diestimasi dengan tepat.</p>
  </details>

  <details>
  <summary><h3>E. Persamaan Arrhenius dan penentuan energi aktivasi (Eₐ)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan pengukuran tetapan laju pada berbagai suhu untuk memetakan penghalang energi reaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung energi aktivasi (Eₐ) dari kemiringan plot ln(k) terhadap 1/T (dalam Kelvin).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengukuran k pada minimal 4–5 suhu terkendali (mis. 20, 25, 30, 35, 40 °C)</li>
    <li>Bentuk linear Arrhenius: ln(k) = ln(A_pre) − (Eₐ / R)·(1/T)</li>
    <li>Konstanta gas ideal R = 8,314 J·mol⁻¹·K⁻¹</li>
    <li>Waspada denaturasi termal enzim bila suhu terlalu tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ln(k) = ln(A_pre) − (Eₐ / R) · (1 / T); kemiringan m = −Eₐ / R.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi seluruh suhu ke Kelvin (T = t(°C) + 273,15). Ukur k dengan kontrol suhu ±0,1 °C, plot ln(k) vs 1/T, lalu kalikan negatif kemiringan dengan 8,314 J·mol⁻¹·K⁻¹ untuk memperoleh Eₐ dalam J/mol (bagi 1.000 untuk kJ/mol).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika k pada 298 K (25 °C) adalah 2,0 × 10⁻³ s⁻¹ dan pada 308 K (35 °C) adalah 4,0 × 10⁻³ s⁻¹, maka Eₐ = [R·ln(k₂/k₁)] / (1/T₁ − 1/T₂) = [8,314 × ln(2)] / (0,0033557 − 0,0032468) = 5,763 / 0,0001089 = 52.920 J/mol ≈ 52,9 kJ/mol. Latihan: Taksir faktor kenaikan laju bila suhu naik dari 25 °C ke 45 °C dengan Eₐ = 52,9 kJ/mol.</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup bab kinetika UV-Vis (Perkampus, 1992).</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat pentingnya kontrol suhu kuvet pada Bab 8.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan suhu dalam satuan Celsius (°C) langsung ke dalam 1/T alih-alih Kelvin (K).</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Kuantifikasi Protein dan Asam Nukleat secara UV-Vis</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas metode kuantifikasi biomolekul standar di laboratorium biokimia dan biologi molekuler: A₂₈₀ protein, uji kolorimetrik (Bradford, BCA, Lowry), A₂₆₀ DNA/RNA, rasio kemurnian, suhu leleh (T_m), dan platform mikrovolume.</p>

  <details>
  <summary><h3>A. Kuantifikasi protein langsung pada 280 nm (A₂₈₀)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan konsentrasi protein murni tanpa reagen berdasarkan serapan residu asam amino aromatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung konsentrasi protein dari A₂₈₀ menggunakan absortivitas molar teoretis berbasis jumlah triptofan, tirosin, dan ikatan disulfida.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kromofor utama: triptofan (ε ≈ 5.500), tirosin (ε ≈ 1.490), dan sistin/S–S (ε ≈ 125 M⁻¹·cm⁻¹) pada 280 nm</li>
    <li>Keunggulan: cepat, non-destruktif, tidak mengotori sampel berharga</li>
    <li>Keterbatasan: tidak akurat untuk protein tanpa Trp/Tyr atau ekstrak kasar bercampur asam nukleat</li>
    <li>Koreksi hamburan kekeruhan (baseline 320–350 nm)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ε₂₈₀ (M⁻¹·cm⁻¹) ≈ 5.500·n_Trp + 1.490·n_Tyr + 125·n_S-S (metode Pace/Gill-von Hippel).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan blanko buffer persis sama dengan pelarut protein (hati-hati bila mengandung DTT/β-merkaptoetanol atau detergen aromatik Triton X-100). Kurangi nilai A₃₂₀ atau A₃₄₀ bila larutan sedikit keruh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah protein murni (M = 40.000 g/mol) mengandung 4 Trp, 10 Tyr, dan 2 ikatan disulfida. Maka ε₂₈₀ ≈ 4(5.500) + 10(1.490) + 2(125) = 37.150 M⁻¹·cm⁻¹. Jika A₂₈₀ = 0,743 pada kuvet 1,00 cm, maka c = 0,743 / 37.150 = 2,00 × 10⁻⁵ M = 0,80 mg/mL. Latihan: Mengapa BSA tidak selalu menjadi standar ideal jika kita memakai kurva kalibrasi untuk protein yang tidak mengandung triptofan?</p>
  <h4>Batas Cakupan</h4>
  <p>Metode baku kuantifikasi protein murni (Owen, 2000); pelabelan fluoresen sensitivitas pg dibahas di Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Dibandingkan dengan metode kolorimetrik pada Bab 15.B–C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan asumsi kasar '1 mg/mL = 1,0 AU' untuk semua jenis protein, padahal nilai A¹%₁cm protein dapat bervariasi dari 0,3 hingga &gt; 2,0.</p>
  </details>

  <details>
  <summary><h3>B. Uji protein Bradford (595 nm) dan karakter ikatan pewarna</h3></summary>
  <p><strong>Catatan:</strong> Mengukur protein dalam ekstrak kasar atau buffer yang mengandung agen pereduksi menggunakan Coomassie Brilliant Blue G-250.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan dan menafsirkan kurva kalibrasi Bradford serta mengantisipasi ketidaklinearan inheren dan interferensi detergen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergeseran warna pewarna dari merah-cokelat (465 nm) ke biru (595 nm) saat berikatan dengan residu basa/aromatik (Arg, Lys, His)</li>
    <li>Rentang kerja standar ~1–100 μg/mL (mikro) hingga 100–1.000 μg/mL (makro)</li>
    <li>Tahan terhadap agen pereduksi (DTT, BME), namun sangat sensitif terhadap detergen (SDS, Triton)</li>
    <li>Sifat kurva sedikit melengkung karena tumpang tindih spektrum bentuk bebas dan terikat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A₅₉₅ proporsional terhadap konsentrasi protein; alternatif pelinieran: rasio A₅₉₅ / A₄₅₀.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Siapkan deret standar BSA atau IgG dalam buffer yang sama dengan sampel; 2) Inkubasi reagen selama 5–10 menit (jangan &gt; 1 jam karena presipitasi pewarna); 3) Baca pada 595 nm dalam kuvet plastik disposibel atau mikroplat (kuarsa mudah terwarnai).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila deret BSA (0–10 μg/mL) memberi regresi A₅₉₅ = 0,048·c + 0,022 (dalam μg/mL), sampel yang diencerkan 20× memberi A₅₉₅ = 0,310. Maka c_encer = (0,310−0,022)/0,048 = 6,00 μg/mL, sehingga kadar asli = 6,00 × 20 = 120 μg/mL. Latihan: Jelaskan mengapa kuvet plastik disposibel lebih disukai dibanding kuarsa mahal pada uji Bradford.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji biokimia kolorimetrik standar (Harris &amp; Lucy, 2019).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi metode A₂₈₀ (Bab 15.A) dan dibandingkan dengan BCA (Bab 15.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan uji Bradford pada lisat sel yang mengandung SDS 1% sehingga warna berubah biru pekat palsu.</p>
  </details>

  <details>
  <summary><h3>C. Uji protein BCA (562 nm) dan Lowry (750 nm)</h3></summary>
  <p><strong>Catatan:</strong> Memilih metode kolorimetrik berbasis reduksi Cu²⁺ untuk sampel berdetergen tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan toleransi detergen, sensitivitas, dan gangguan agen pereduksi/pengkelat pada uji BCA dan Lowry.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme Biuret/Cu²⁺ → Cu⁺ diikuti pengkelatan oleh asam bikinkoninat (BCA, ungu pada 562 nm) atau pereaksi Folin-Ciocalteu (Lowry, biru pada 750 nm)</li>
    <li>BCA tahan terhadap detergen hingga 5% SDS dan memberi variasi antar-protein lebih seragam</li>
    <li>Sensitif terhadap agen pengkelat Cu²⁺ (EDTA) dan agen pereduksi kuat (DTT, glukosa tinggi)</li>
    <li>Ketergantungan waktu dan suhu inkubasi (mis. 37 °C selama 30 menit untuk BCA)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Intensitas A₅₆₂ (BCA) atau A₇₅₀ (Lowry) meningkat terus perlahan seiring waktu — baca standar dan sampel secara sinkron.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi kompatibilitas seluruh komponen buffer sampel terhadap tabel interferensi reagen sebelum memilih BCA vs Bradford. Selalu sertakan deret standar segar pada setiap batch inkubasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk sampel protein membran dalam buffer RIPA (mengandung 0,1% SDS, 1% Triton X-100), pilih uji BCA karena Bradford akan terganggu berat oleh detergen. Sebaliknya, jika buffer mengandung 5 mM DTT tanpa detergen, pilih uji Bradford. Latihan: Susun tabel keputusan pemilihan antara A₂₈₀, Bradford, dan BCA untuk empat jenis buffer umum.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup blok metode kuantifikasi protein UV-Vis (Skoog, Holler, &amp; Crouch, 2018).</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan pembaca mikroplat pada Bab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai kurva kalibrasi BCA yang disimpan dari bulan lalu padahal inkubasi suhu dan waktu berbeda.</p>
  </details>

  <details>
  <summary><h3>D. Kuantifikasi asam nukleat pada 260 nm (dsDNA, ssDNA, RNA)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan konsentrasi DNA dan RNA secara cepat menggunakan faktor konversi standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung konsentrasi asam nukleat dalam ng/μL dari nilai A₂₆₀ yang dinormalisasi terhadap kuvet 1,00 cm.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Serapan basa purin dan pirimidin (adenin, guanin, sitosin, timin/urasil) berpusat di 260 nm</li>
    <li>Faktor konversi klasik (pada b = 1,00 cm, A₂₆₀ = 1,0): dsDNA = 50 ng/μL; ssDNA = 33 ng/μL; RNA = 40 ng/μL</li>
    <li>Keterbatasan: tidak membedakan DNA dari RNA maupun nukleotida bebas (dNTP)</li>
    <li>Normalisasi wajib terhadap panjang lintasan 10 mm</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>c (ng/μL) = A₂₆₀ (b=1 cm) × F × DF, dengan F = 50 (dsDNA), 40 (RNA), atau 33 (ssDNA), dan DF = faktor pengenceran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan larutan DNA terhomogenisasi baik (vorteks lembut) dan gunakan buffer elusi (TE atau air bebas nuklease) yang identik sebagai blanko. Kurangi serapan A₃₂₀ sebagai koreksi kekeruhan dasar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sampel dsDNA diencerkan 1:50 ke dalam air bebas nuklease, lalu diukur pada kuvet 1,00 cm: A₂₆₀ = 0,420 dan A₃₂₀ = 0,020. Setelah koreksi latar: A₂₆₀,corr = 0,400. Maka c = 0,400 × 50 × 50 = 1.000 ng/μL (1,00 μg/μL). Latihan: Hitung konsentrasi sampel RNA yang memberi A₂₆₀,corr = 0,350 setelah pengenceran 1:20.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode baku laboratorium biologi molekuler (Owen, 2000); kuantifikasi fluoremetrik ultra-sensitif (Qubit/PicoGreen) dibahas di Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan erat dengan rasio kemurnian Bab 15.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca konsentrasi DNA total dari A₂₆₀ untuk persiapan qPCR tanpa menyadari bahwa kontaminasi RNA atau fenol turut menyumbang A₂₆₀.</p>
  </details>

  <details>
  <summary><h3>E. Rasio kemurnian A₂₆₀/A₂₈₀ dan A₂₆₀/A₂₃₀</h3></summary>
  <p><strong>Catatan:</strong> Menilai keberadaan kontaminan protein, fenol, garam guanidinium, dan polisakarida pada ekstrak asam nukleat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menafsirkan deviasi rasio A₂₆₀/A₂₈₀ dan A₂₆₀/A₂₃₀ dari rentang ideal beserta penyebab kimianya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>DNA murni: A₂₆₀/A₂₈₀ ≈ 1,8; RNA murni: A₂₆₀/A₂₈₀ ≈ 2,0</li>
    <li>A₂₆₀/A₂₈₀ rendah (&lt; 1,6) mengindikasikan kontaminasi protein, fenol, atau pH asam terlalu rendah</li>
    <li>Rentang ideal A₂₆₀/A₂₃₀ ≈ 2,0–2,2</li>
    <li>A₂₆₀/A₂₃₀ rendah (&lt; 1,8) mengindikasikan sisa garam guanidinium (TRIzol), EDTA, karbohidrat, atau etanol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio A₂₆₀/A₂₈₀ = (A₂₆₀ − A₃₂₀) / (A₂₈₀ − A₃₂₀); rasio A₂₆₀/A₂₃₀ = (A₂₆₀ − A₃₂₀) / (A₂₃₀ − A₃₂₀).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Inspeksi seluruh bentuk kurva spektrum 220–320 nm, jangan hanya membaca angka rasio. Puncak bergeser ke 270 nm menandakan sisa fenol; bahu tinggi di 225–230 nm menandakan garam chaotropik atau polisakarida tanaman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ekstrak DNA daun menunjukkan A₂₆₀ = 0,600, A₂₈₀ = 0,330, A₂₃₀ = 0,550 (latar A₃₂₀ = 0). Rasio A₂₆₀/A₂₈₀ = 1,82 (bebas protein), tetapi rasio A₂₆₀/A₂₃₀ = 1,09 (sangat rendah), menandakan kontaminasi polisakarida/fenolik tanaman atau sisa garam buffer. Latihan: Mengapa pH larutan elusi yang terlalu asam menurunkan rasio A₂₆₀/A₂₈₀ DNA secara semu?</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan kontrol kualitas asam nukleat UV-Vis (Skoog, Holler, &amp; Crouch, 2018).</p>
  <h4>Keterkaitan</h4>
  <p>Menyokong validitas data molekuler sebelum PCR atau sekuensing.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membuang sampel hanya karena rasio A₂₆₀/A₂₃₀ = 1,5 padahal konsentrasi DNA sangat rendah (&lt; 15 ng/μL) di mana derau 230 nm dominan.</p>
  </details>

  <details>
  <summary><h3>F. Kurva leleh termal DNA (T_m) dan spektrofotometri mikrovolume</h3></summary>
  <p><strong>Catatan:</strong> Memantau transisi denaturasi termal DNA dan penggunaan instrumen volume ultra-kecil (1–2 μL).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan efek hiperkromik saat pemanasan DNA untuk menentukan T_m serta memahami mekanisme tegangan permukaan instrumen mikrovolume.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Profil denaturasi sigmoid A₂₆₀ terhadap suhu (20–95 °C)</li>
    <li>Efek hiperkromik ~30–40% akibat putusnya ikatan hidrogen dan hilangnya base stacking</li>
    <li>T_m sebagai titik tengah transisi (maksimum turunan pertama dA₂₆₀/dT)</li>
    <li>Prinsip mikrovolume (seperti NanoDrop): lintasan variabel 0,03–1,0 mm dengan tegangan permukaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔA% = [(A_denaturasi − A_nativ) / A_nativ] × 100%; T_m = titik maksimum kurva dA₂₆₀/dT.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada instrumen mikrovolume, pipet 1–2 μL sampel tepat di tengah pedestal tanpa gelembung udara, dan pastikan lengan pedestal dibersihkan menggunakan air bebas nuklease dan tisu bebas serat di antara setiap sampel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemindaian DNA dalam buffer salin (25–90 °C) menunjukkan A₂₆₀ awal 0,500 (nativ) naik sigmoid menjadi 0,680 (denaturasi), memberi efek hiperkromik +36%. Titik puncak dA₂₆₀/dT terletak pada 74,5 °C sehingga T_m = 74,5 °C. Latihan: Mengapa larutan DNA sangat pekat (3.000 ng/μL) masih bisa dibaca langsung tanpa pengenceran di alat mikrovolume berlintasan 0,05 mm?</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup bab biomolekul (Owen, 2000).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep efek hiperkromik dari Bab 2.C dan lintasan pendek dari Bab 3.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai air murni bebas garam untuk mengukur T_m atau mengabaikan penguapan pedestal mikrovolume saat sampel dibiarkan terlalu lama sebelum diukur.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Aplikasi Farmasi, Uji Disolusi, dan Analisis Obat</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaplikasikan UV-Vis pada kendali mutu sediaan farmasi sesuai prinsip farmakope (FI VI / USP): penetapan kadar zat aktif, uji disolusi, keseragaman kandungan, dan evaluasi fotostabilitas.</p>

  <details>
  <summary><h3>A. Penetapan kadar zat aktif (assay) sediaan tunggal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung persen kadar obat terhadap klaim label menggunakan pembanding baku atau A¹%₁cm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang preparasi ekstraksi tablet/kapsul, memverifikasi ketiadaan serapan eksipien, dan menghitung % kadar terhadap etiket.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode pembanding baku (reference standard) vs metode absortivitas spesifik (A¹%₁cm)</li>
    <li>Perhitungan bobot rata-rata tablet dan pengenceran kuantitatif</li>
    <li>Pemeriksaan selektivitas eksipien/plasebo pada λ_analisis</li>
    <li>Toleransi umum kadar farmakope (mis. 90,0–110,0% atau 95,0–105,0%)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>% Kadar = (A_uji / A_baku) × (c_baku / c_uji,teoretis) × 100% × kemurnian_baku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Timbang 20 tablet, hitung bobot rata-rata, gerus halus; 2) Timbang serbuk setara dosis target ke labu takar, tambahkan pelarut, sonikasi untuk ekstraksi tuntas; 3) Saring (buang 5–10 mL filtrat pertama untuk kejenuhan kertas saring/membran); 4) Encerkan ke target A ≈ 0,4–0,8 dan ukur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 20 tablet parasetamol 500 mg memiliki bobot rata-rata 600 mg. Serbuk setara 100 mg parasetamol (120 mg serbuk) diekstraksi hingga 100 mL lalu diencerkan 1:100 → c_teoretis = 10,0 μg/mL. Diperoleh A_uji = 0,708 sementara baku murni 10,0 μg/mL memberi A_baku = 0,715. Maka % kadar = (0,708/0,715) × 100% = 99,0% (memenuhi rentang 90,0–110,0%). Latihan: Mengapa filtrat pertama selalu dibuang saat menyaring ekstrak tablet?</p>
  <h4>Batas Cakupan</h4>
  <p>Sesuai prinsip umum monografi Farmakope Indonesia VI &amp; USP (Skoog, Holler, &amp; Crouch, 2018).</p>
  <h4>Keterkaitan</h4>
  <p>Memakai konsep A¹%₁cm dari Bab 3.B dan preparasi larutan Bab 8.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memakai nilai A¹%₁cm dari buku tanpa memverifikasi akurasi fotometrik dan panjang gelombang instrumen pada hari pengukuran.</p>
  </details>

  <details>
  <summary><h3>B. Uji disolusi sediaan padat dengan pembacaan UV-Vis</h3></summary>
  <p><strong>Catatan:</strong> Menentukan profil pelepasan zat aktif obat dari tablet/kapsul dalam media simulasi saluran cerna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung persen obat terdisolusi (%Q) secara kumulatif dengan koreksi volume sampling pada setiap titik waktu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Media disolusi umum: HCl 0,1 N (pH 1,2), buffer asetat pH 4,5, buffer fosfat pH 6,8, atau air</li>
    <li>Sistem sampling manual vs aliran kontinu otomatis (sipper/online flow cell)</li>
    <li>Koreksi jumlah obat yang terambil pada setiap interval sampling sebelumnya</li>
    <li>Kriteria penerimaan tahap S1, S2, S3 (mis. Q + 5%)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah terdisolusi pada titik ke-n = c_n · V_media + Σ(c_i · V_sampling), untuk i = 1 sampai n−1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan media disolusi terdegas sebagai blanko. Saring setiap alikuot saat masih bersuhu 37 °C (atau segera sesudahnya) dengan filter inert agar tidak terjadi adsorpsi obat maupun pelarutan lanjutan partikel tak terlarut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji disolusi tablet 500 mg dalam 900 mL media (t = 15, 30, 45 menit; V_sampling = 10 mL tanpa penggantian atau dengan penggantian media). Bila pada t = 15 menit c₁ = 0,300 mg/mL (jumlah terambil = 3,0 mg), dan pada t = 30 menit c₂ = 0,480 mg/mL, maka total terdisolusi (dengan penggantian media) = (0,480 × 900) + 3,0 = 435,0 mg → 87,0% dari 500 mg. Latihan: Mengapa media disolusi harus disaring melalui membran yang tervalidasi tidak mengadsorpsi zat aktif?</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kuantifikasi UV-Vis pasca-disolusi (Owen, 2000); hidrolisis dan mekanika alat basket/paddle mengikuti monografi resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip kontrol suhu dan blanko matriks dari Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan kembali massa obat yang telah terambil oleh pipet pada titik waktu sebelumnya saat menghitung % disolusi kumulatif.</p>
  </details>

  <details>
  <summary><h3>C. Uji keseragaman kandungan (content uniformity)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan distribusi dosis yang merata di antara unit individual tablet atau kapsul dosis kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur kadar 10 unit sediaan secara terpisah dengan UV-Vis serta menghitung nilai penerimaan (AV) sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan assay komposit vs keseragaman kandungan individual (n = 10 tablet)</li>
    <li>Sangat krusial untuk dosis kecil (&lt; 25 mg atau &lt; 25% bobot unit)</li>
    <li>Perhitungan rata-rata (X̄), simpangan baku (s), dan Acceptance Value (AV)</li>
    <li>Syarat penerimaan tahap 1: AV ≤ 15,0 (dengan k = 2,4 untuk n = 10)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>AV = |M − X̄| + k·s (untuk 98,5% ≤ X̄ ≤ 101,5%, M = X̄ sehingga AV = k·s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Proses setiap tablet secara individual dalam labu takar terpisah dengan volume seragam. Pastikan proses sonikasi cukup lama untuk melarutkan unit secara penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 10 tablet diperoleh rata-rata kadar X̄ = 99,8% dan simpangan baku s = 2,1%. Karena X̄ berada di 98,5–101,5%, maka M = X̄ dan AV = 2,4 × 2,1 = 5,04 ≤ 15,0 → LULUS tahap 1. Latihan: Hitung AV bila X̄ = 96,0% dan s = 1,8% (untuk target T = 100%, maka M = 98,5%).</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan analitik UV-Vis untuk QC sediaan farmasi (Perkampus, 1992).</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan presisi metode pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampurkan 10 tablet menjadi satu lalu membaginya menjadi 10 sampel ulangan, yang hanya mengukur presisi analis bukan keseragaman antar-tablet.</p>
  </details>

  <details>
  <summary><h3>D. Skrining cemaran warna dan studi fotostabilitas obat</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan pemindaian spektrum UV-Vis untuk mendeteksi degradasi obat akibat cahaya atau perubahan rona larutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis perubahan puncak utama dan munculnya pita baru selama uji stres fotostabilitas obat (ICH Q1B).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemantauan hilangnya puncak zat aktif dan naiknya serapan bahu produk degradasi</li>
    <li>Uji kejernihan dan warna larutan injeksi (skala warna EP/BP pada 400–700 nm)</li>
    <li>Pembandingan spektrum sampel terpapar cahaya vs kontrol gelap (dibungkus aluminium foil)</li>
    <li>Keterbatasan: UV-Vis tidak dapat mengidentifikasi struktur produk degradasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>% Sisa obat = (A_terpapar / A_kontrol_gelap) × 100% (hanya bila produk degradasi tidak menyerap di λ_analisis).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu simpan sampel kontrol gelap berdampingan dengan sampel terpapar cahaya untuk memisahkan degradasi termal dari degradasi fotokimia.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Larutan nifedipin yang terpapar cahaya ruang beberapa jam menunjukkan penurunan pita 340 nm disertai pergeseran warna dan pita baru dari turunan nitroso-piridin, menandakan kebutuhan wadah kaca cokelat (amber). Latihan: Mengapa identifikasi produk degradasi spesifik tetap wajib dikonfirmasi dengan HPLC-DAD/MS (Buku 02/03)?</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup aplikasi pemantauan awal fotostabilitas (Harris &amp; Lucy, 2019).</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan batasan selektivitas Bab 10.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan obat tetap utuh 100% hanya karena absorbansi pada λₘₐₖₛ tidak berubah, padahal produk degradasi mungkin memiliki ε mirip.</p>
  </details>

  <details>
  <summary><h3>E. Keterbatasan UV-Vis pada sediaan kombinasi kompleks</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan ambang kewaspadaan saat menganalisis obat multi-zat aktif atau ekstrak obat tradisional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi potensi tumpang tindih eksipien berwarna, pewarna kapsul, dan flavonoid dalam formulasi kompleks sebelum memutuskan metode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tantangan kapsul/tablet salut gula berwarna dan eksipien aromatik (metilparaben, propilparaben)</li>
    <li>Sediaan kombinasi ≥ 3 zat aktif (mis. obat flu multi-komponen)</li>
    <li>Keterbatasan klaim kuantifikasi marker tunggal pada jamu/herbal mentah</li>
    <li>Strategi peralihan: derivatif/multikomponen terbatas atau langsung HPLC</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria kelayakan: interferensi plasebo/matriks pada λ_analisis wajib ≤ 2,0% dari absorbansi standar target.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji plasebo (seluruh komponen selain zat aktif) pada pengenceran uji. Jika serapan plasebo &gt; 2%, terapkan koreksi latar, metode derivatif, atau pindahkan metode ke HPLC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sirup obat yang mengandung pengawet natrium benzoat (λₘₐₖₛ ≈ 225–230 nm) dan pemanis sakarin akan mengganggu kuat analisis zat aktif di bawah 260 nm, sehingga metode UV langsung tidak layak tanpa pemisahan. Latihan: Sebutkan tiga langkah uji kelayakan awal sebelum mengadopsi metode UV-Vis dari literatur ke produk baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga integritas seleksi metode terhadap Buku 02 (HPLC) dan Buku 06 (KLT) (Perkampus, 1992).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab farmasi dan beralih ke aplikasi klinik, pangan, dan industri Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan metode UV-Vis tablet polos langsung pada tablet salut warna tanpa menguji interferensi lapisan penyalut.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Aplikasi Klinik, Pangan, dan Pemantauan Industri</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyoroti penggunaan luas spektrofotometri UV-Vis di luar farmasi: kimia klinik (bilirubin, glukosa, hemoglobin), keamanan pangan dan kualitas air minum/limbah, serta kontrol warna industri.</p>

  <details>
  <summary><h3>A. Parameter kimia klinik: glukosa, kolesterol, dan hemoglobin</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip reaksi enzimatik-kolorimetrik pada penganalisis kimia darah otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan reaksi enzimatik terkopel (GOD-PAP, Drabkin) dengan panjang gelombang deteksi dan koreksi hemolisis/lipemia.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Glukosa GOD-PAP: glukosa oksidase → H₂O₂ → kuinonimin merah (505 nm)</li>
    <li>Hemoglobin metode Drabkin: sianmethemoglobin pada 540 nm</li>
    <li>Indeks serum klinik: hemolisis (415/540 nm), ikterus/bilirubin (450 nm), lipemia/kekeruhan (600–700 nm)</li>
    <li>Penggunaan kalibrator serum bersertifikat dan bahan kontrol mutu (QC level rendah/normal/tinggi)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>c_pasien = (A_pasien / A_kalibrator) × c_kalibrator (setelah koreksi blanko reagen dan sampel).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa visual dan indeks HIL (hemolisis, ikterus, lipemia) serum sebelum pelaporan. Gunakan blanko sampel bila serum sedikit keruh atau berwarna kuning pekat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji glukosa GOD-PAP (505 nm) memakai kalibrator 100 mg/dL yang memberi A_kal = 0,250. Serum pasien memberi A_pasien = 0,320 (blanko = 0). Maka kadar glukosa = (0,320/0,250) × 100 = 128 mg/dL. Latihan: Jelaskan mengapa lipemia tinggi menyebabkan hasil absorbansi tinggi palsu bila tidak dikoreksi pada panjang gelombang sekunder.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada prinsip kimia analitik UV-Vis klinik (Perkampus, 1992); interpretasi diagnosis medis berada di luar lingkup buku ini (Bidang 05).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan metode pembaca mikroplat Bab 6.D dan koreksi latar ganda Bab 10.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan gangguan bilirubin atau hemoglobin bebas dalam serum sehingga pelaporan enzim hati atau elektrolit mengalami bias.</p>
  </details>

  <details>
  <summary><h3>B. Uji kualitas air: nitrat, fosfat, besi, dan klorin bebas</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan metode standar SNI/APHA berbasis spektrofotometri UV-Vis untuk pemantauan air bersih dan limbah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih panjang gelombang dan pereaksi kolorimetrik baku untuk analisis nitrat, ortofosfat, besi total, dan klorin residual.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nitrat langsung pada 220 nm (dengan koreksi bahan organik pada 275 nm: A_koreksi = A₂₂₀ − 2·A₂₇₅)</li>
    <li>Ortofosfat metode biru molibdenum (880 nm atau 690 nm)</li>
    <li>Klorin bebas/total metode DPD (515 nm)</li>
    <li>Kekeruhan dan warna air (Pt-Co pada 455 nm)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koreksi organik nitrat APHA: A_nitrat = A₂₂₀ − 2 × A₂₇₅ (memastikan A₂₇₅ tidak melebihi 10% dari A₂₂₀).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saring sampel air keruh melalui membran 0,45 μm sebelum menambahkan reagen. Simpan sampel sesuai ketentuan pengawetan (mis. pengasaman HNO₃ untuk logam, pendinginan 4 °C untuk fosfat) dan uji dalam batas waktu simpan (holding time).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sampel air sungai yang telah disaring memberi A₂₂₀ = 0,420 dan A₂₇₅ = 0,030. Koreksi bahan organik: A_nitrat = 0,420 − 2(0,030) = 0,360. Jika kemiringan kurva standar nitrat adalah 0,060 AU·L/mg, maka kadar nitrat-N = 0,360/0,060 = 6,0 mg/L. Latihan: Mengapa metode nitrat UV 220 nm tidak berlaku pada air limbah industri tinggi zat organik di mana A₂₇₅ = 0,350?</p>
  <h4>Batas Cakupan</h4>
  <p>Mengacu metode fotometrik standar air lingkungan (Harris &amp; Lucy, 2019); logam berat renik Pb/Cd/Hg wajib memakai AAS/ICP (Buku 10).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan dengan kolorimeter lapangan Bab 6.D dan derivatisasi kompleks Bab 13.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur fosfat dalam botol kaca yang dicuci dengan deterjen berfosfat sehingga blanko selalu tinggi.</p>
  </details>

  <details>
  <summary><h3>C. Pengujian pangan: antioksidan DPPH, total fenolik, dan pewarna</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan protokol skrining pangan fungsional dan bahan tambahan pangan yang lazim di riset Indonesia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung aktivitas peredaman radikal DPPH (% inhibisi, IC₅₀) dan kadar total fenolik (GAE) dengan kehati-hatian terhadap keterbatasannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji DPPH: penurunan absorbansi radikal ungu stabil pada 517 nm</li>
    <li>Uji Folin-Ciocalteu (total fenolik): kompleks biru pada ~760 nm dinyatakan mg GAE/g ekstrak</li>
    <li>Keterbatasan Folin-Ciocalteu: ikut bereaksi dengan gula pereduksi dan vitamin C</li>
    <li>Skrining awal pewarna sintetis pangan (mis. tartrazin 426 nm, ponceau 4R 505 nm)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>% Inhibisi DPPH = [(A_kontrol − A_sampel) / A_kontrol] × 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada uji DPPH, jaga larutan dalam ruang gelap selama inkubasi 30 menit dan selalu sertakan kontrol positif (mis. asam askorbat atau kuersetin). Pada uji Folin-Ciocalteu, nyatakan hasil sebagai kapasitas reduksi total/GAE, bukan kadar fenolik murni spesifik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika kontrol DPPH memberi A₅₁₇ = 0,800 dan ekstrak teh konsentrasi 25 μg/mL memberi A₅₁₇ = 0,400 (blanko ekstrak = 0), maka % inhibisi = (0,800−0,400)/0,800 × 100% = 50,0% (IC₅₀ ≈ 25 μg/mL). Latihan: Mengapa ekstrak daun yang berwarna hijau pekat (klorofil) wajib memakai blanko ekstrak sendiri tanpa DPPH?</p>
  <h4>Batas Cakupan</h4>
  <p>Metode skrining pangan berbasis UV-Vis (Owen, 2000); pemisahan pewarna campuran secara spesifik dibahas di Buku 06 (KLT) dan Buku 02 (HPLC).</p>
  <h4>Keterkaitan</h4>
  <p>Mengingatkan batas selektivitas terhadap reaksi interferensi non-spesifik.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan angka IC₅₀ DPPH dari ekstrak tunggal seolah-olah membuktikan aktivitas antioksidan biologis dalam tubuh manusia.</p>
  </details>

  <details>
  <summary><h3>D. Pemantauan proses industri dan kontrol kekeruhan/biomassa (OD₆₀₀)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan aplikasi cepat UV-Vis untuk memantau pertumbuhan mikroba, kestabilan pigmen, dan konsistensi produk industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan batas linearitas OD₆₀₀ pada kultur bakteri/ragi serta cara menghubungkan OD₆₀₀ dengan jumlah sel (CFU/mL).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>OD₆₀₀ pada kultur mikroba mengukur hamburan cahaya, bukan serapan Beer-Lambert sejati</li>
    <li>Batas linearitas OD₆₀₀ umumnya hanya 0,1–0,6 (atau hingga 0,8 tergantung alat)</li>
    <li>Ketergantungan hasil OD₆₀₀ pada geometri optik alat (perbedaan antar-merek)</li>
    <li>Pemantauan warna industri tekstil, tinta, dan minyak nabati (indeks warna/klorofil)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>OD₆₀₀ hanya berkorelasi linear terhadap kerapatan sel (CFU/mL atau berat kering g/L) pada fase pertumbuhan logaritmik encer.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika kultur sel sudah pekat (OD₆₀₀ &gt; 0,8), encerkan dalam media steril segar agar pembacaan berada di rentang 0,1–0,6 lalu kalikan kembali dengan faktor pengenceran. Buat kurva konversi OD₆₀₀ vs berat kering/CFU untuk instrumen spesifik Anda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kultur E. coli diencerkan 1:10 dengan media LB steril menghasilkan OD₆₀₀ = 0,32 (blanko media LB = 0), sehingga OD₆₀₀ aktual kultur adalah 3,2. Pembacaan langsung tanpa pengenceran mungkin hanya terbaca ~1,9 akibat hamburan ganda (multiple scattering). Latihan: Mengapa angka OD₆₀₀ = 1,0 di spektrofotometer A bisa terbaca 0,8 di spektrofotometer B?</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi industri praktis UV-Vis (Skoog, Holler, &amp; Crouch, 2018).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali dengan fenomena hamburan di Bab 1.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu angka konversi universal 'OD₆₀₀ = 1,0 → 8 × 10⁸ sel/mL' untuk semua jenis bakteri, ragi, dan mikroalga.</p>
  </details>

  <details>
  <summary><h3>E. Pengujian mutu minyak nabati dan nilai oksidasi (K₂₃₂, K₂₇₀)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan koefisien serapan spesifik UV untuk menilai oksidasi dan pemurnian minyak goreng/nabati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung nilai eksitasi spesifik K₂₃₂ (diena terkonjugasi) dan K₂₇₀ (triena terkonjugasi) pada analisis minyak nabati.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pita diena terkonjugasi hasil oksidasi awal hidroperoksida pada 232 nm</li>
    <li>Pita triena terkonjugasi dan produk oksidasi sekunder (keton/aldehida) pada 270 nm</li>
    <li>Pelarut standar: sikloheksana atau isooktana bermutu spektroskopi</li>
    <li>Definisi nilai K sebagai A / (c(g/100 mL) × b(cm))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>K_λ = A_λ / (c × b), dengan c dalam g/100 mL (g/dL) dan b dalam cm (setara A¹%₁cm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Timbang minyak akurat ke labu takar, larutkan dan encerkan dalam isooktana hingga absorbansi di 232 dan 270 nm berada pada 0,2–0,8. Ukur dengan blanko isooktana murni pada kuvet kuarsa 1,00 cm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sampel minyak zaitun seberat 0,250 g dilarutkan dalam 25,0 mL isooktana (c = 1,00 g/100 mL). Jika A₂₃₂ = 1,85 (diencerkan lagi 1:4 → A₂₃₂ = 0,462 pada c = 0,250 g/100 mL), maka K₂₃₂ = 0,462 / (0,250 × 1,00) = 1,85. Latihan: Mengapa minyak yang telah dipanaskan berulang kali menunjukkan kenaikan tajam pada K₂₃₂ dan K₂₇₀?</p>
  <h4>Batas Cakupan</h4>
  <p>Metode baku industri pangan/minyak sesuai standar internasional (IOC/ISO) (Perkampus, 1992).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung dengan efek konjugasi diena Bab 2.B dan satuan A¹%₁cm Bab 3.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pelarut etanol untuk melarutkan trigliserida minyak nabati yang tidak larut homogen dan menimbulkan kekeruhan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kualifikasi Instrumen, Kalibrasi Panjang Gelombang, dan Validasi Metode</h2></summary>

<p><strong>Catatan:</strong> Bab ini memberikan protokol verifikasi kinerja spektrofotometer sesuai standar farmakope (USP &lt;857&gt;, EP 2.2.25) dan parameter validasi metode kuantitatif (ICH Q2(R2)).</p>

  <details>
  <summary><h3>A. Verifikasi akurasi dan presisi panjang gelombang</h3></summary>
  <p><strong>Catatan:</strong> Memastikan skala panjang gelombang instrumen menunjukkan posisi sebenarnya di rentang UV hingga Vis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melakukan uji kalibrasi panjang gelombang menggunakan filter kaca holmium oksida, larutan holmium perklorat, atau garis emisi lampu deuterium.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Standar utama: larutan holmium oksida 4% b/v dalam HClO₄ 10% (241–640 nm), filter didimium, atau garis emisi D₂ (486,0 dan 656,1 nm)</li>
    <li>Toleransi umum farmakope: ±1,0 nm pada rentang UV (200–400 nm) dan ±2,0–3,0 nm pada rentang Vis</li>
    <li>Perbedaan akurasi (deviasi dari nilai sertifikat) vs reproduksibilitas/presisi (sebaran ulangan ≤ 0,5 nm)</li>
    <li>Pengaruh SBW terhadap posisi puncak holmium tersertifikasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Δλ = λ_terukur − λ_sertifikat; syarat lulus: |Δλ| ≤ batas toleransi metode/farmakope.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan SBW ≤ 1 nm (atau sama dengan SBW sertifikat standar acuan) dan kecepatan pindai lambat. Jalankan uji minimal setiap bulan atau setelah pemindahan alat/penggantian lampu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Larutan holmium perklorat bersertifikat memiliki puncak pada 287,2 nm, 361,5 nm, dan 536,5 nm (pada SBW 1 nm). Bila alat mengukur 287,6 nm (+0,4 nm), 361,8 nm (+0,3 nm), dan 536,9 nm (+0,4 nm), seluruh titik memenuhi toleransi ±1,0 nm. Latihan: Mengapa puncak emisi lampu D₂ pada 656,1 nm tidak memerlukan bahan kimia tambahan untuk pengujian cepat?</p>
  <h4>Batas Cakupan</h4>
  <p>Sesuai panduan kualifikasi instrumen spektrofotometer (Owen, 2000; USP &lt;857&gt;).</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin keakuratan analisis derivatif Bab 11 dan analisis multikomponen Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai filter holmium oksida dengan SBW 4 nm lalu mengklaim alat gagal kalibrasi karena puncak bergeser dan melebar.</p>
  </details>

  <details>
  <summary><h3>B. Verifikasi akurasi fotometrik dan linearitas</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketepatan skala absorbansi menggunakan standar cairan maupun kaca densitas netral tersertifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melakukan uji akurasi fotometrik memakai larutan kalium dikromat (K₂Cr₂O₇) di daerah UV dan filter kaca ND di daerah Vis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Larutan standar UV: K₂Cr₂O₇ 60 mg/L dalam H₂SO₄ 0,005 M (puncak 257 nm dan 350 nm; lembah 235 nm dan 313 nm)</li>
    <li>K₂Cr₂O₇ 600 mg/L pada 430 nm untuk uji absorbansi tinggi/linearitas UV</li>
    <li>Filter kaca neutral density (ND) bersertifikat NIST untuk daerah tampak (440–635 nm)</li>
    <li>Toleransi umum: ±0,010 AU (untuk A ≤ 1,0) atau ±1% relatif (untuk A &gt; 1,0)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai A¹%₁cm standar K₂Cr₂O₇ pada 257 nm ≈ 145,0; pada 350 nm ≈ 107,0 (dalam H₂SO₄ 0,005 M pada suhu 23,5 °C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Siapkan larutan blanko H₂SO₄ 0,005 M dari batch pelarut yang sama. Ukur pada kuvet kuarsa terkalibrasi 10,00 mm dan periksa suhu ruang karena absortivitas dikromat bergantung suhu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Larutan K₂Cr₂O₇ 60,06 mg/L (0,006006% b/v) pada 257 nm harus memberi A ≈ 145,0 × 0,006006 = 0,871 AU. Jika alat membaca 0,867 AU (deviasi −0,004 AU), maka akurasi fotometrik LULUS batas ±0,010 AU. Latihan: Mengapa larutan K₂Cr₂O₇ diuji pada 4 titik (dua puncak dan dua lembah)?</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur standar akurasi fotometrik farmakope (Skoog, Holler, &amp; Crouch, 2018).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi verifikasi panjang gelombang Bab 18.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan larutan standar K₂Cr₂O₇ di wadah plastik atau membiarkannya terkontaminasi etanol/organik yang mereduksi Cr(VI) menjadi Cr(III).</p>
  </details>

  <details>
  <summary><h3>C. Pengujian cahaya nyasar (stray light) dan resolusi optik</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kemampuan monokromator menolak cahaya bocor dan memisahkan pita serapan berdekatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan uji cut-off filter (KI, NaNO₂, KCl) untuk stray light dan uji rasio puncak/lembah toluena dalam heksana untuk resolusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>KCl 12 g/L dalam air (200 nm, harus A ≥ 2,0 → f_s &lt; 1%)</li>
    <li>NaI atau KI 10 g/L dalam air (220 nm, harus A ≥ 2,0 atau ≥ 3,0)</li>
    <li>NaNO₂ 50 g/L dalam air (340 nm, harus A ≥ 2,0)</li>
    <li>Uji resolusi toluena 0,02% v/v dalam heksana: rasio A₂₆₉ / A₂₆₆ ≥ 1,3–1,5 (untuk SBW ~1–2 nm)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio resolusi R = A_maks(269 nm) / A_min(266 nm); batas stray light f_s = 10^(-A_cut-off).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan larutan pemotong batas diukur menggunakan blanko air murni dalam kuvet kuarsa bersih 1,00 cm. Untuk toluena/heksana, gunakan blanko heksana murni dan pastikan tidak ada penguapan selama pemindaian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika larutan KI 10 g/L pada 220 nm menghasilkan A = 3,30, maka tingkat cahaya nyasar instrumen ≈ 10⁻³·³⁰ = 0,0005 (0,05%), sangat baik untuk analisis UV jauh. Pada uji toluena/heksana, bila A₂₆₉ = 0,480 dan A₂₆₆ = 0,300, rasio R = 1,60 (resolusi memenuhi syarat ≥ 1,5). Latihan: Sebutkan dua kemungkinan penyebab fisik bila rasio toluena turun dari 1,60 menjadi 1,10.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar kualifikasi instrumen farmakope (Perkampus, 1992; Owen, 2000).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan teori cahaya nyasar Bab 4.D dan lebar celah Bab 5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan air keran atau pelarut lama saat menyiapkan larutan uji KCl/KI untuk uji stray light.</p>
  </details>

  <details>
  <summary><h3>D. Validasi metode: spesifisitas, linearitas, akurasi, dan presisi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa metode analisis UV-Vis sesuai untuk tujuan penggunaannya menurut kerangka ICH Q2(R2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang eksperimen dan menghitung metrik utama validasi metode kuantitatif UV-Vis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Spesifisitas/selektivitas: tidak ada gangguan matriks/plasebo &gt; 2%</li>
    <li>Linearitas dan rentang kerja: minimal 5 tingkat konsentrasi (R², plot residual, uji kemiringan/intersep)</li>
    <li>Akurasi (% perolehan kembali/recovery): 3 tingkat konsentrasi × 3 replikat (umumnya 98–102% untuk obat murni)</li>
    <li>Presisi (keterulangan dan presisi antara): dinyatakan sebagai %RSD (umumnya ≤ 2,0%)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>% Recovery = [(c_terukur − c_awal) / c_ditambahkan] × 100%; %RSD = (s / x̄) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dokumentasikan seluruh protokol validasi sebelum eksperimen dijalankan, sertakan kriteria penerimaan yang jelas, lalu evaluasi semua parameter terhadap data mentah asli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada uji akurasi tablet (target 10 mg/L), penambahan standar ke plasebo pada level 80%, 100%, dan 120% (masing-masing n = 3) memberi rata-rata perolehan kembali 99,4%, 100,2%, dan 99,8% dengan %RSD keseluruhan 0,85% → memenuhi syarat akurasi (98–102%) dan presisi (≤ 2,0%). Latihan: Rancang desain eksperimen presisi antara (intermediate precision) melibatkan dua analis dan dua hari berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengacu pedoman harmonisasi internasional ICH Q2(R2) (Harris &amp; Lucy, 2019).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan teori regresi Bab 9 dan aplikasi farmasi Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji 'akurasi' hanya dengan membaca ulang larutan standar kalibrasi tanpa melibatkan matriks sampel atau plasebo.</p>
  </details>

  <details>
  <summary><h3>E. Batas deteksi (LOD), batas kuantifikasi (LOQ), dan robustness</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kemampuan terendah metode kuantitatif dan ketahanannya terhadap variasi kecil parameter operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung LOD dan LOQ berbasis simpangan baku blanko/residual regresi serta menguji ketangguhan metode terhadap perubahan kecil λ, pH, dan suhu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>LOD = 3,3·σ / S; LOQ = 10·σ / S (σ = SD blanko atau s_y/x regresi; S = kemiringan kurva)</li>
    <li>Verifikasi eksperimental LOQ dengan presisi dan akurasi yang dapat diterima</li>
    <li>Robustness: variasi sengaja λ (±1–2 nm), pH buffer (±0,2 unit), waktu inkubasi, dan stabilitas larutan</li>
    <li>Evaluasi batas kesesuaian sistem (System Suitability Test / SST) harian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>LOD = 3,3 · (σ / m); LOQ = 10 · (σ / m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah menghitung LOQ secara teoretis dari regresi kalibrasi, siapkan 6 replikat sampel nyata pada konsentrasi LOQ tersebut dan buktikan %RSD dan % recovery memenuhi syarat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari kurva kalibrasi UV-Vis diperoleh kemiringan m = 0,0750 AU·L/mg dan simpangan baku residual s_y = 0,00225 AU. Maka LOD = (3,3 × 0,00225)/0,0750 = 0,099 mg/L (~0,10 mg/L), dan LOQ = (10 × 0,00225)/0,0750 = 0,300 mg/L. Latihan: Mengapa nilai LOQ tidak boleh lebih rendah dari standar kalibrasi terendah tanpa verifikasi akurasi?</p>
  <h4>Batas Cakupan</h4>
  <p>Pedoman validasi analitik UV-Vis (Skoog, Holler, &amp; Crouch, 2018).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas konsep IDL instrumen Bab 7.E menjadi batas metode matriks penuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan angka LOD/LOQ hanya dari hitungan rumus regresi rentang tinggi tanpa memverifikasi sinyal nyata pada kadar tersebut.</p>
  </details>

  <details>
  <summary><h3>F. Integritas data, audit trail, dan prinsip ALCOA+</h3></summary>
  <p><strong>Catatan:</strong> Menjamin data spektrum dan hasil perhitungan UV-Vis dapat diaudit, ditelusuri, dan sah secara regulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan prinsip ALCOA+ pada pencatatan elektronik dan logbook laboratorium spektrofotometer UV-Vis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Elemen ALCOA+: Attributable, Legible, Contemporaneous, Original, Accurate + Complete, Consistent, Enduring, Available</li>
    <li>Pengaktifan audit trail, hak akses bertingkat (analis vs supervisor/admin), dan larangan hapus data mentah</li>
    <li>Pengarsipan metadata spektrum lengkap (pelarut, suhu, kuvet, SBW, nomor seri alat, status kalibrasi)</li>
    <li>Kepatuhan terhadap standar ISO/IEC 17025 dan CPOB/21 CFR Part 11</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap file data wajib memuat jejak waktu (timestamp), ID operator, parameter akuisisi, serta alasan jika ada pengolahan ulang/pengukuran ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan data mentah dalam format asli perangkat lunak (bukan sekadar tangkapan layar atau ketikan Excel). Lakukan backup berkala ke server terproteksi dan catat setiap penggunaan alat di logbook instrumen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika seorang analis harus mengulang pembacaan sampel karena ada gelembung udara di kuvet, data awal tidak boleh dihapus; simpan keduanya dan catat alasan pengulangan pada lembar kerja atau audit trail. Latihan: Identifikasi empat pelanggaran ALCOA+ yang sering terjadi pada buku log kertas laboratorium pendidikan maupun industri.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup bab validasi dan penjaminan mutu laboratorium modern (Owen, 2000).</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung tata kelola manajemen mutu di Bab 19.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan data kalibrasi hanya pada satu flashdisk pribadi tanpa cadangan dan tanpa mengunci hak akses penghapusan di perangkat lunak alat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Pemecahan Masalah Spektrum, Artefak Optik, dan Manajemen Mutu Laboratorium</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menyajikan panduan diagnostik cepat untuk mengatasi artefak spektrum nyata, gangguan garis dasar, pemeliharaan preventif, keselamatan radiasi/kimia, serta tata kelola limbah di laboratorium UV-Vis.</p>

  <details>
  <summary><h3>A. Diagnosis spektrum datar, jenuh, atau nilai absorbansi negatif</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan tiga anomali paling sering ditemui oleh pengguna spektrofotometer UV-Vis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelusuri akar masalah ketika spektrum tampak datar di sekitar A = 0, terpotong di A &gt; 3, atau menunjukkan nilai absorbansi negatif signifikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Absorbansi negatif besar: blanko lebih pekat/keruh dari sampel, pelarut tertukar, atau salah memilih panjang gelombang auto-zero</li>
    <li>Puncak terpotong/bergerigi di atas: saturasi cahaya nyasar atau konsentrasi terlalu tinggi</li>
    <li>Spektrum datar di nol: penutup kompartemen tidak terpasang, kuvet kosong, shutter macet, atau detektor saturasi (DAD)</li>
    <li>Pergeseran garis dasar vertikal konstan: kuvet tidak cocok (unmatched) atau posisi duduk kuvet berubah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai negatif kecil (−0,002 hingga −0,005 AU) wajar akibat derau acak pada blanko; negatif &lt; −0,02 AU menandakan galat sistematis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji isolasi 3 langkah: (1) pindai udara-ke-udara (harus datar 0 ± 0,002 AU); (2) pindai blanko-ke-blanko; (3) periksa secara visual sampel di dalam kuvet dan arah orientasi sisi beningnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seorang mahasiswa mendapatkan A = −0,350 di 250 nm saat mengukur ekstrak tanaman. Setelah diperiksa, blanko yang dipakai adalah etanol lama dalam botol terbuka sedangkan sampel diencerkan dalam metanol baru; atau air ditaruh di sel sampel sementara larutan analit tak sengaja dipasang di posisi blanko. Latihan: Susun pohon keputusan singkat untuk membedakan puncak datar karena konsentrasi berlebih vs batas cahaya nyasar.</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan pemecahan masalah operasional harian (Owen, 2000).</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan pemahaman blanko Bab 1, kuvet Bab 8, dan cahaya nyasar Bab 4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menganggap lampu rusak padahal penyebab utamanya adalah orientasi kuvet buram menghadap berkas cahaya.</p>
  </details>

  <details>
  <summary><h3>B. Artefak garis dasar: lonjakan ganti lampu, riak, dan pergeseran termal</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pola cacat spektral yang berasal dari instrumen agar tidak disalahartikan sebagai sinyal analit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan lonjakan mekanis pergantian lampu/filter, riak interferensi kuvet tipis, dan drift pemanasan dari pita serapan kimia nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lonjakan tajam (spike) di 340–380 nm: ketidakcocokan posisi/fluks saat pergantian lampu D₂ ↔ W</li>
    <li>Lonjakan kecil di 500–650 nm: pergantian filter pemotong orde kisi</li>
    <li>Pola gelombang sinus teratur (interference fringes): refleksi ganda pada film tipis atau kuvet ultra-pendek</li>
    <li>Drift naik/turun perlahan: lampu belum cukup panas atau suhu ruang berubah cepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pita molekuler larutan selalu halus dan lebar (FWHM ≥ 5–20 nm); spike 1 piksel atau diskontinuitas vertikal merupakan artefak instrumen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika lonjakan pergantian lampu muncul tepat di daerah analisis, lakukan baseline correction ulang setelah pemanasan penuh 30 menit atau geser titik ganti lampu dalam pengaturan perangkat lunak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pemindaian 250–600 nm, muncul patahan vertikal tajam sebesar 0,012 AU tepat pada 350,0 nm. Ciri ini dapat langsung dikenali sebagai artefak mekanis pergantian cermin lampu D₂ ke tungsten-halogen, bukan puncak serapan molekul. Latihan: Jelaskan gejala spektral bila kuvet mikrovolume tidak kering sempurna sebelum diukur.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup diagnostik artefak optik dan mekanik (Perkampus, 1992).</p>
  <h4>Keterkaitan</h4>
  <p>Menaut kembali ke mekanisme sumber lampu dan filter di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghaluskan diskontinuitas ganti lampu dengan smoothing Savitzky-Golay berat sehingga menghasilkan puncak palsu di sekitarnya.</p>
  </details>

  <details>
  <summary><h3>C. Pengelolaan artefak sampel: kekeruhan, fluoresensi, dan fotodegradasi</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi sifat fisik sampel yang mengganggu keakuratan pengukuran transmitansi UV-Vis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi dan memitigasi efek partikel tersuspensi, emisi fluoresensi sekunder, serta penguraian fotokimia analit oleh berkas cahaya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekeruhan/suspensi: garis dasar menanjak eksponensial ke arah UV pendek (hamburan Rayleigh λ⁻⁴)</li>
    <li>Emisi fluoresensi sampel kuat: dapat mengurangi absorbansi terukur semu terutama di geometri DAD</li>
    <li>Fotodegradasi sampel (riboflavin, bilirubin, kurkumin, nifedipin): A turun seiring waktu pemindaian berulang</li>
    <li>Gelembung gas dan pengendapan lambat di dasar kuvet</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola hamburan murni: log(A) vs log(λ) membentuk garis lurus dengan kemiringan sekitar −4 (Rayleigh) atau lebih landai (Mie).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saring sampel keruh (0,22/0,45 μm) atau sentrifugasi; gunakan koreksi latar dua titik (Bab 10.D) bila filtrasi tidak memungkinkan. Untuk sampel fotosensitif, lakukan pengukuran cepat dalam gelap dengan shutter otomatis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sampel ekstrak berpartikel koloid memberi A = 0,08 di 700 nm, 0,16 di 550 nm, dan 0,65 di 350 nm tanpa puncak jelas — khas hamburan partikel. Setelah sentrifugasi 10.000 rpm 10 menit, serapan 700 nm turun ke 0,002 dan puncak analit di 380 nm terbaca akurat. Latihan: Bagaimana cara membuktikan bahwa penurunan absorbansi berturut-turut setiap 2 menit pada obat cair disebabkan oleh fotodegradasi bukan drift lampu?</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada interaksi sampel UV-Vis (Skoog, Holler, &amp; Crouch, 2018); fenomena fluoresensi kuantitatif dibahas di Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 1.D dan Bab 8.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai penurunan sinyal fotodegradasi selama pengukuran kinetik sebagai laju reaksi kimia termal murni.</p>
  </details>

  <details>
  <summary><h3>D. Pemeliharaan preventif dan perawatan lingkungan tropis</h3></summary>
  <p><strong>Catatan:</strong> Menjaga umur pakai lampu, kisi difraksi, dan keakuratan optik spektrofotometer pada iklim lembap Indonesia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun jadwal pemeliharaan preventif harian, mingguan, bulanan, dan tahunan bagi pengelola laboratorium UV-Vis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Harian: pembersihan ruang kuvet dari tumpahan, tutup penutup debu, matikan lampu D₂ bila tidak dipakai lama</li>
    <li>Bulanan: uji holmium oksida, K₂Cr₂O₇, stray light KI/NaNO₂, periksa silika gel internal</li>
    <li>Tahunan: kalibrasi terakreditasi eksternal (KAN/NIST), pembersihan cermin optik oleh teknisi terlatih</li>
    <li>Perlindungan listrik (UPS/stabilizer) dan pengendalian kelembapan ruang (RH 40–60%, suhu 20–25 °C)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelembapan tinggi (RH &gt; 70%) mempercepat jamur optik (optical fungus) dan oksidasi lapisan cermin aluminium.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang pengukur suhu-kelembapan (hygrometer) di dekat instrumen dan catat setiap hari. Jangan pernah membuka ruang monokromator atau menyentuh kisi difraksi tanpa teknisi tersertifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laboratorium kimia di Indonesia tanpa dehumidifier selama musim hujan sering mengalami pertumbuhan jamur tipis pada lensa/cermin sehingga energi UV &lt; 250 nm merosot drastis dan stray light melonjak &gt; 1%. Menjaga ruang instrumen pada 22–24 °C dan RH &lt; 55% mencegah kerusakan ini. Latihan: Susun ceklis pemeliharaan preventif satu halaman untuk spektrofotometer laboratorium pendidikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan operasional fasilitas laboratorium (Owen, 2000).</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari jadwal kualifikasi instrumen di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan spektrofotometer tepat di sebelah bak cuci, lemari asam korosif, atau terkena sinar matahari langsung dari jendela.</p>
  </details>

  <details>
  <summary><h3>E. Keselamatan radiasi UV, bahan kimia, dan pengelolaan limbah</h3></summary>
  <p><strong>Catatan:</strong> Menjamin operasi laboratorium spektrofotometri yang aman bagi analis dan lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi bahaya radiasi UV, reagen berbahaya (K₂Cr₂O₇, HClO₄, pelarut organik), serta menerapkan prosedur pembuangan limbah sesuai klasifikasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bahaya radiasi UV dari lampu deuterium/xenon (perlindungan mata kacamata UV, interlock penutup)</li>
    <li>Bahaya bahan kimia kalibrasi dan reagen: K₂Cr₂O₇ (karsinogen/oksidator), HClO₄, HNO₃, pelarut volatil (metanol, asetonitril, kloroform)</li>
    <li>Bekerja di lemari asam saat membuat larutan pelarut organik, asam pekat, atau derivatisasi beracun</li>
    <li>Pemilahan limbah: organik non-halogen, organik terhalogenasi, logam berat/Cr(VI), asam/basa, dan limbah infeksius klinik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dilarang keras menatap langsung berkas lampu deuterium menyala; K₂Cr₂O₇ wajib dikumpulkan dalam jerigen limbah Cr(VI)/logam berat B3 terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan APD lengkap (jas lab, sarung tangan nitril, kacamata pelindung). Sediakan wadah limbah berlabel jelas dan lembar data keselamatan (SDS) untuk seluruh reagen kalibrasi dan sampel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah uji akurasi fotometrik selesai, sisa larutan K₂Cr₂O₇ tidak boleh dibuang ke wastafel. Kumpulkan ke wadah limbah B3 kromium heksavalen untuk pengolahan reduksi-presipitasi oleh pengelola limbah berizin. Sisa sampel serum klinik wajib didekontaminasi/autoklaf atau dibuang sebagai limbah infeksius (kantong kuning). Latihan: Kelompokkan lima limbah hasil praktikum UV-Vis berikut ke dalam wadah pembuangan yang tepat: heksana, larutan Bradford, sisa K₂Cr₂O₇, air bilasan NaCl, dan sisa serum pasien.</p>
  <h4>Batas Cakupan</h4>
  <p>Kaidah keselamatan laboratorium Bidang 07 Kimia (Harris &amp; Lucy, 2019; standar K3 laboratorium).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan panduan operasional Blueprint Buku 07 secara aman dan bertanggung jawab.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang sisa larutan standar kromat atau pelarut organik asetonitril langsung ke saluran pembuangan air biasa.</p>
  </details>

</details>

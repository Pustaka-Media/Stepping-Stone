<h1>Kalorimeter dan Pengenalan Partikel: Elektromagnetik vs Hadron</h1>

<h2>Daftar Bab Buku 04</h2>

<p><strong>Identitas Buku:</strong> Bidang 03. FISIKA — Cabang 05. Fisika Nuklir dan Partikel — Rumpun Akselerator dan Detektor Partikel — Buku 04.</p>
<p><strong>Batas Cakupan:</strong> Kalorimeter elektromagnetik (ECAL) untuk elektron dan foton; kalorimeter hadron (HCAL) untuk pion, proton, dan jet; pancuran elektromagnetik vs hadronik; resolusi energi stokastik/derau/konstan; kompensasi e/h; serta identifikasi partikel (PID) melalui dE/dx, Cherenkov, dan profil pancuran. TIDAK membahas detektor neutrino raksasa bawah tanah (dibahas di cabang Astropartikel).</p>

<p><strong>Pustaka Acuan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> Grupen, C., &amp; Shwartz, B. (2023). <em>Particle Detectors</em> (2nd ed.). Cambridge University Press, ISBN <code>978-1-009-40153-1</code>.</li>
  <li><strong>[S2]</strong> Knoll, G. F. (2010). <em>Radiation Detection and Measurement</em> (4th ed.). John Wiley &amp; Sons, ISBN <code>978-0-470-13148-0</code>.</li>
</ul>

<details>
<summary><h2>Bab 1: Peran Kalorimeter dan Identifikasi Partikel</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka memetakan fungsi kalorimeter dalam eksperimen tumbukan energi tinggi untuk mengukur energi total partikel bermuatan maupun netral.</p>
  <details>
  <summary><h3>A. Mengapa Kalorimeter Diperlukan di Samping Tracker</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan kalorimeter dalam mengukur energi partikel netral (foton, neutron) dan memperbaiki ketelitian pada energi sangat tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan skala resolusi tracker ($\sigma_p/p\propto p$) vs kalorimeter ($\sigma_E/E\propto 1/\sqrt{E}$) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pengukuran destruktif energi total; deteksi partikel netral dan jet hadron.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tracker: $\frac{\sigma_p}{p}\propto p$; Kalorimeter: $\frac{\sigma_E}{E}\propto\frac{1}{\sqrt{E}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan energi peralihan di mana kalorimeter lebih akurat daripada tracker magnetik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $E=100$ GeV, kalorimeter ECAL ($\sigma_E/E=10\%/\sqrt{E}$) memberi resolusi $1{,}0\%$, mengungguli tracker yang melebar pada momentum tinggi [S1]. Latihan: berapa resolusi ECAL tersebut pada $E=400$ GeV? (jawaban: $0{,}5\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detektor neutrino (milik cabang Astropartikel).</p>
  <h4>Keterkaitan</h4>
  <p>Peta utama seluruh Bab 2–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tracker magnetik dapat mengukur energi foton atau neutron tanpa konversi.</p>
  </details>
  <details>
  <summary><h3>B. Anatomi Detektor Berlapis (Onion Layout)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan urutan standar eksperimen kolider: tracker $\to$ ECAL $\to$ HCAL $\to$ spektrometer muon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan alasan tiap partikel berhenti pada lapisan berbeda [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Jejak khas: elektron/foton (ECAL), hadron (HCAL), muon (menembus semua), neutrino (energi hilang).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan radial: Vertex/Tracker $\to$ ECAL $\to$ HCAL $\to$ Muon [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel tanda tangan partikel untuk mengidentifikasi jenis partikel dari kombinasi sinyal lapisan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: partikel tanpa jejak di tracker namun membentuk pancuran sempit di ECAL adalah foton ($\gamma$) [S1]. Latihan: partikel apa yang meninggalkan jejak di tracker, tidak berhenti di ECAL/HCAL, dan tetap muncul di lapisan muon? (jawaban: muon, $\mu^\pm$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tinjauan konseptual eksperimen umum (seperti ATLAS/CMS).</p>
  <h4>Keterkaitan</h4>
  <p>Dasar pengenalan partikel Bab 11–13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira elektron dan foton menembus jauh hingga lapisan spektrometer muon.</p>
  </details>
  <details>
  <summary><h3>C. Kalorimeter Homogen vs Kalorimeter Sampling</h3></summary>
  <p><strong>Catatan:</strong> Membedakan blok penyerap aktif penuh (mis. PbWO$_4$, NaI) dari susunan lapis penyerap pasif + aktif (mis. Pb/LAr atau Fe/sintilator).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan resolusi energi vs biaya dan kemudahan segmentasi [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Fraksi sampling $f_{\text{samp}}=E_{\text{aktif}}/E_{\text{total}}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$f_{\text{samp}}=\frac{E_{\text{aktif}}}{E_{\text{aktif}}+E_{\text{pasif}}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kehilangan energi di lapis aktif terhadap total energi yang masuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika dalam satu sel sampling tebal Pb menyerap 85 MeV dan sintilator menyerap 15 MeV, maka $f_{\text{samp}}=0{,}15$ (15%) [S1]. Latihan: jenis mana yang umumnya memiliki resolusi stokastik lebih baik untuk foton—homogen atau sampling? (jawaban: homogen, karena hampir 100% energi terukur di medium aktif).</p>
  <h4>Batas Cakupan</h4>
  <p>Pilihan tergantung anggaran dan kebutuhan segmentasi spasial.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan pada Bab 5 dan Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kalorimeter sampling mengukur seluruh energi pancuran secara langsung tanpa faktor kalibrasi.</p>
  </details>
  <details>
  <summary><h3>D. Energi Hilang (Missing Transverse Energy)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana partikel tak terdeteksi (neutrino) teridentifikasi lewat ketidakseimbangan momentum transversal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\mathbf{p}_T^{\text{miss}}=-\sum_i\mathbf{p}_{T,i}$ pada satu peristiwa tumbukan [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Kekekalan momentum bidang transversal pada kolider proton/elektron.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E_T^{\text{miss}}=\left|-\sum_{i}\mathbf{p}_{T,i}\right|$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan vektor momentum seluruh objek terlihat (elektron, jet, muon) lalu balik tandanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika satu elektron keluar dengan $p_{Tx}=+45$ GeV dan tidak ada objek lain terdeteksi, maka $E_T^{\text{miss}}\approx 45$ GeV ke arah $-x$ (tanda kuat peluruhan $W\to e\nu$) [S1]. Latihan: mengapa digunakan momentum transversal $p_T$ dan bukan momentum longitudinal $p_z$ pada kolider proton? (jawaban: karena fraksi momentum longitudinal parton awal tidak diketahui).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas pada cakupan sudut hermetis kalorimeter.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung Bab 1.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan momentum total 3D pada kolider hadron.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Skala Panjang Radiasi dan Panjang Interaksi</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan dua parameter skala utama: panjang radiasi $X_0$ (untuk EM) dan panjang interaksi nuklir $\lambda_I$ (untuk hadron).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rasio $\lambda_I/X_0$ pada timbal (Pb) dan besi (Fe) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pb: $X_0=0{,}56$ cm, $\lambda_I=17{,}6$ cm; Fe: $X_0=1{,}76$ cm, $\lambda_I=16{,}8$ cm.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio Pb: $\frac{\lambda_I}{X_0}\approx 31{,}4$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan tebal yang dibutuhkan untuk menahan pancuran EM ($25 X_0$) vs hadronik ($10\lambda_I$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada timbal, $25 X_0$ hanya membutuhkan tebal $14$ cm, sedangkan $10\lambda_I$ membutuhkan tebal $1{,}76$ m! [S1]. Latihan: berapa ketebalan besi yang dibutuhkan untuk $10\lambda_I$? (jawaban: $1{,}68$ m).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjelaskan mengapa HCAL jauh lebih besar dan berat dari ECAL.</p>
  <h4>Keterkaitan</h4>
  <p>Fondasi Bab 2–7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $X_0$ untuk merancang ketebalan kalorimeter hadron.</p>
  </details>
  <details>
  <summary><h3>F. Batas Cakupan Buku 04</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan pemisahan Buku 04 (kalorimetri dan PID) dari detektor radiasi laboratorium umum (`Buku 05`) dan detektor neutrino.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali topik inti Buku 04 vs buku tetangga [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Fokus: pancuran EM/hadron, ECAL/HCAL, resolusi energi, $dE/dx$, Cherenkov, TOF, PID; dikecualikan: detektor neutrino bawah tanah dan dosimetri medis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Estafet rumpun: Buku 04 (Kalorimeter &amp; PID) $\to$ Buku 05 (GM/Sintilator/HPGe) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh contoh merujuk pada fisika interaksi energi menengah–tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghitung jari-jari Molière timbal termasuk Buku 04; merancang pencacah Geiger–Müller masuk Buku 05 [S1]. Latihan: apakah detektor Super-Kamiokande neutrino dibahas utama di Buku 04? (jawaban: tidak, milik cabang Astropartikel).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga batas rumpun Akselerator dan Detektor Partikel.</p>
  <h4>Keterkaitan</h4>
  <p>Panduan navigasi buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur fisika kalorimeter kolider dengan terapi radiasi klinis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Interaksi Elektron dan Foton pada Energi Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas proses dominan yang membentuk pancuran elektromagnetik: bremsstrahlung dan produksi pasangan elektron–positron.</p>
  <details>
  <summary><h3>A. Energi Kritis $E_c$ dan Persaingan Ionisasi vs Bremsstrahlung</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ambang energi saat rugi radiasi bremsstrahlung menyamai rugi ionisasi elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $E_c\approx 610/(Z+1{,}24)$ MeV untuk padatan [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Bremsstrahlung $\propto E Z^2$; ionisasi $\propto Z\ln E$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E_c\approx\frac{610\ \text{MeV}}{Z+1{,}24}$ (padat/cair) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi nomor atom $Z$ bahan penyerap untuk menghitung energi kritis $E_c$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: timbal ($Z=82$) memiliki $E_c\approx 7{,}3$ MeV, sedangkan besi ($Z=26$) memiliki $E_c\approx 22{,}4$ MeV [S1]. Latihan: pada bahan ber-$Z$ tinggi, apakah bremsstrahlung mulai mendominasi pada energi lebih rendah atau lebih tinggi? (jawaban: lebih rendah).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus empiris Rossi dengan akurasi beberapa persen.</p>
  <h4>Keterkaitan</h4>
  <p>Input langsung model Heitler Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus padatan pada gas tanpa koreksi ($710/(Z+0{,}92)$).</p>
  </details>
  <details>
  <summary><h3>B. Panjang Radiasi $X_0$ dan Peluruhan Energi Elektron</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan $X_0$ sebagai jarak rata-rata saat energi elektron energi tinggi turun menjadi $1/e$ akibat bremsstrahlung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung sisa energi $E(x)=E_0 e^{-x/X_0}$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Konversi $X_0$ dalam $\text{g/cm}^2$ dibagi rapat massa $\rho$ untuk satuan cm.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\left(\frac{dE}{dx}\right)_{\text{rad}}=-\frac{E}{X_0}\implies E(x)=E_0 e^{-x/X_0}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi tebal bahan $x$ dengan $X_0$ untuk mendapat jumlah panjang radiasi $t=x/X_0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: elektron $10$ GeV yang menembus $3 X_0$ timbal tersisa $E=10 e^{-3}\approx 0{,}50$ GeV (belum termasuk produksi pancuran) [S1]. Latihan: berapa tebal Pb untuk mencapai $t=20 X_0$? (jawaban: $11{,}2$ cm).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada $E\gg E_c$.</p>
  <h4>Keterkaitan</h4>
  <p>Skala longitudinal utama ECAL Bab 3–4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur $X_0$ dalam g/cm² langsung dengan tebal cm.</p>
  </details>
  <details>
  <summary><h3>C. Produksi Pasangan Elektron–Positron</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyerapan foton energi tinggi ($E_\gamma\gg 1{,}022$ MeV) menjadi pasangan $e^+e^-$ di dekat medan inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung panjang konversi foton $\lambda_{\text{conv}}=\frac{9}{7}X_0$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Ambang energi $2 m_e c^2=1{,}022$ MeV; probabilitas lolos $P(x)=e^{-7x/(9X_0)}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\lambda_{\text{conv}}=\frac{9}{7}X_0\approx 1{,}286\,X_0$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi peluang foton mengonversi di dalam satu lapis tipis penyerap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: foton $50$ GeV menembus pelat Pb tebal $1 X_0$ ($0{,}56$ cm) memiliki peluang konversi $1-e^{-7/9}\approx 54\%$ [S1]. Latihan: berapa peluang foton belum mengonversi setelah menembus $9 X_0$? (jawaban: $e^{-7}\approx 0{,}09\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Di bawah beberapa MeV, efek Compton dan fotolistrik mendominasi.</p>
  <h4>Keterkaitan</h4>
  <p>Pasangan simetris bremsstrahlung dalam pancuran EM.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan panjang konversi foton tepat sama dengan $X_0$.</p>
  </details>
  <details>
  <summary><h3>D. Rugi Ionisasi Bethe–Bloch untuk Partikel Bermuatan Berat</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan inti formula Bethe–Bloch untuk menjelaskan kurva $dE/dx$ terhadap $\beta\gamma$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali rezim minimum ionizing particle (MIP) pada $\beta\gamma\approx 3$–$4$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Kurva $1/\beta^2$ (lambat), minimum MIP ($\sim 1{,}5$–$2$ MeV·cm²/g), kenaikan logaritmik relativistik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$-\left\langle\frac{dE}{dx}\right\rangle\propto \frac{z^2}{\beta^2}\frac{Z}{A}\left[\ln(\dots)-\beta^2\right]$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Taksir energi yang ditinggalkan MIP ($1{,}5$–$2$ MeV/(g/cm²)) dengan mengalikan rapat massa $\rho$ dan tebal $t$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: muon MIP menembus pelat silikon $300\ \mu\text{m}$ ($\rho=2{,}33$ g/cm³) meninggalkan energi $\approx 1{,}66\times 2{,}33\times 0{,}03\approx 0{,}116$ MeV ($116$ keV) [S1]. Latihan: jika muatan partikel $z=2$ (partikel alfa) pada $\beta$ yang sama, berapa kali lipat $dE/dx$? (jawaban: $4\times$, karena $z^2$).</p>
  <h4>Batas Cakupan</h4>
  <p>Fluktuasi energi lapis tipis mengikuti distribusi Landau (asimetris berekor panjang).</p>
  <h4>Keterkaitan</h4>
  <p>Dasar PID via $dE/dx$ di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rata-rata Gaussian alih-alih nilai paling mungkin (MPV) Landau pada detektor tipis.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Bremsstrahlung Elektron vs Muon</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa muon 100 GeV tidak membentuk pancuran di ECAL sedangkan elektron 100 GeV berhenti penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan skala laju radiasi berbanding terbalik dengan kuadrat massa ($1/m^2$) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Rasio massa $m_\mu/m_e\approx 207$; rasio bremsstrahlung $(m_e/m_\mu)^2\approx 2{,}3\times 10^{-5}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\left(\frac{dE}{dx}\right)_{\text{rad}}\propto\frac{1}{m^2}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan energi kritis muon di besi ($\sim 300$ GeV) terhadap elektron ($22$ MeV).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bremsstrahlung muon lebih dari $40\,000\times$ lebih lemah dibanding elektron pada energi yang sama [S1]. Latihan: mengapa hadron berat seperti pion dan proton juga tidak memicu pancuran EM? (jawaban: karena massanya ratusan hingga ribuan kali massa elektron).</p>
  <h4>Batas Cakupan</h4>
  <p>Pada energi ultra-tinggi (TeV), muon mulai mengalami rugi radiasi berarti.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan kemampuan tembus muon di Bab 1.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap energi kritis $E_c$ sama untuk elektron dan muon.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Pancuran Elektromagnetik (EM Shower) dan Model Heitler</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan profil longitudinal dan transversal pancuran elektromagnetik menggunakan model pohon biner Heitler dan parameterisasi data.</p>
  <details>
  <summary><h3>A. Model Heitler: Pohon Biner Setiap Panjang X0 ln 2</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan penggandaan jumlah partikel $N(t)=2^t$ (dengan $t=x/X_0$) hingga energi per partikel mencapai $E_c$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kedalaman puncak pancuran $t_{\max}=\ln(E_0/E_c)/\ln 2$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Jumlah partikel puncak $N_{\max}=E_0/E_c$; pertumbuhan logaritmik $t_{\max}\propto\ln E_0$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$t_{\max}\approx\ln\left(\frac{E_0}{E_c}\right)+C_j$ ($C_e=-0{,}5$, $C_\gamma=+0{,}5$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan energi awal $E_0$ dan energi kritis $E_c$ ke rumus empiris Longo untuk menghitung posisi puncak pancuran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: elektron $100$ GeV di timbal ($E_c=7{,}3$ MeV) memiliki puncak di $t_{\max}=\ln(100\,000/7{,}3)-0{,}5\approx 9{,}0\,X_0$ ($\approx 5{,}0$ cm!) [S1]. Latihan: bila energi dinaikkan $10\times$ menjadi $1$ TeV, berapa tambahan $X_0$ untuk kedalaman puncak? (jawaban: hanya $\ln 10\approx 2{,}3\,X_0$).</p>
  <h4>Batas Cakupan</h4>
  <p>Model Heitler menyederhanakan energi dibagi tepat 50:50 tiap langkah.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan kebutuhan tebal ECAL Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ketebalan kalorimeter harus naik linear terhadap energi $E_0$.</p>
  </details>
  <details>
  <summary><h3>B. Total Panjang Jejak Bermuatan (Track Length)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jumlah seluruh panjang lintasan partikel bermuatan di dalam pancuran sebanding linear dengan energi awal $E_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung total track length $T\propto E_0/E_c$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Dasar linearitas kalorimeter: sinyal terkumpul (cahaya/muatan) sebanding $E_0$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$T_{\text{total}}\approx\frac{E_0}{E_c}X_0$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jelaskan mengapa fluktuasi statistik jumlah partikel menghasilkan resolusi $\sigma_E/E\propto 1/\sqrt{E}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika energi elektron digandakan dari 50 GeV menjadi 100 GeV, jumlah partikel bermuatan puncak dan total panjang jejak juga tepat berlipat dua [S1]. Latihan: apa yang terjadi jika ketebalan ECAL tidak cukup menahan ekor pancuran? (jawaban: *rear leakage* merusak linearitas dan resolusi).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya akurat bila kebocoran longitudinal kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3.A dengan Bab 5 (resolusi).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pancuran energi tinggi berhenti jauh lebih lebar secara tak terkendali.</p>
  </details>
  <details>
  <summary><h3>C. Profil Longitudinal Gamma</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan parameterisasi profil energi terdeposit $dE/dt=E_0\,b\frac{(bt)^{a-1}e^{-bt}}{\Gamma(a)}$ dan aturan ketebalan $95\%$–$99\%$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menaksir tebal ECAL $t_{95}$ yang menahan 95% energi pancuran [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Rumus praktis $t_{95}\approx t_{\max}+0{,}08 Z+9{,}6$ (dalam $X_0$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$t_{95}\approx t_{\max}+0{,}08 Z+9{,}6$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $t_{95}$ untuk elektron $100$ GeV di Pb ($Z=82$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $t_{\max}=9{,}0$, diperoleh $t_{95}\approx 9{,}0+6{,}56+9{,}6\approx 25{,}2\,X_0$ ($\approx 14{,}1$ cm Pb) [S1]. Latihan: mengapa ECAL eksperimen modern biasanya dirancang setebal $24$–$27\,X_0$? (jawaban: untuk menahan $>95\%$–$99\%$ energi pancuran hingga skala TeV).</p>
  <h4>Batas Cakupan</h4>
  <p>Ekor eksponensial meluruh lambat akibat foton energi rendah di sekitar minimum atenuasi.</p>
  <h4>Keterkaitan</h4>
  <p>Acuan desain dimensi ECAL.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang tebal ECAL hanya tepat di $t_{\max}$ (kehilangan separuh energi!).</p>
  </details>
  <details>
  <summary><h3>D. Jari-jari Molière $R_M$ dan Lebar Transversal</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan $R_M$ sebagai skala lebar transversal pancuran akibat hamburan Coulomb berganda elektron berenergi rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $R_M\approx 21{,}2\,\text{MeV}\cdot (X_0/E_c)$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Sekitar 90% energi berada di dalam silinder berjari-jari $1 R_M$; 95% di $2 R_M$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R_M\approx\frac{21{,}2\ \text{MeV}}{E_c}X_0$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $R_M$ dalam cm untuk menentukan ukuran sel (*tower*) ECAL.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: timbal ($X_0=0{,}56$ cm, $E_c=7{,}3$ MeV) memiliki $R_M\approx 1{,}63$ cm; kristal PbWO$_4$ ($X_0=0{,}89$ cm) memiliki $R_M\approx 2{,}0$ cm [S1]. Latihan: berapa persen energi pancuran EM yang terkandung di dalam jari-jari $2 R_M$? (jawaban: sekitar $95\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Ukuran sel ECAL biasanya dibuat $\approx 1 R_M$ agar memisahkan dua foton berdekatan (mis. $\pi^0\to\gamma\gamma$).</p>
  <h4>Keterkaitan</h4>
  <p>Penentu resolusi posisi dan pemisahan $\pi^0/\gamma$ Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat ukuran sel ECAL jauh lebih besar dari $R_M$ sehingga dua foton $\pi^0$ menyatu.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan Awal Pancuran Elektron vs Foton</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa foton harus menempuh rata-rata $\frac{9}{7}X_0$ sebelum konversi pertama, sehingga mulai lebih dalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan titik awal interaksi elektron vs foton pada lapis pertama ECAL [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pergeseran puncak $C_\gamma-C_e=+1{,}0\,X_0$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$t_{\max,\gamma}-t_{\max,e}\approx 1{,}0\,X_0$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan selisih kedalaman interaksi pertama dan ketiadaan jejak tracker untuk foton.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kalorimeter bersegmentasi longitudinal halus, puncak pancuran foton $50$ GeV sedikit lebih dalam sekitar $1 X_0$ dibanding elektron $50$ GeV [S1]. Latihan: berapa jarak fisik $1 X_0$ pada kristal PbWO$_4$? (jawaban: $0{,}89$ cm).</p>
  <h4>Batas Cakupan</h4>
  <p>Fluktuasi statistik titik konversi pertama foton cukup lebar.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemisahan $e/\gamma$ Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap profil awal pancuran foton dan elektron selalu identik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Jenis dan Desain Kalorimeter Elektromagnetik (ECAL)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan empat teknologi utama ECAL: kristal sintilator, argon cair (LAr), kaca timbal, dan Pb/sintilator.</p>
  <details>
  <summary><h3>A. Kristal Sintilator Homogen (PbWO4, CsI, NaI)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan sifat kristal padat ber-$Z$ tinggi seperti PbWO$_4$ (CMS) yang cepat dan tahan radiasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan $X_0$, $R_M$, dan waktu luruh cahaya antar-kristal [S1].</p>
  <h4>Poin bahasan</h4>
  <p>PbWO$_4$: $\rho=8{,}28$ g/cm³, $X_0=0{,}89$ cm, waktu luruh $\sim 10$ ns, hasil cahaya rendah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tebal kristal CMS ($25{,}8 X_0$): $L=23\ \text{cm}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kompromi antara kecepatan cahaya, tahan radiasi, dan jumlah foton/MeV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kristal PbWO$_4$ sepanjang 23 cm cukup menahan $25{,}8 X_0$ dengan ukuran sangat ringkas dibanding NaI(Tl) ($X_0=2{,}59$ cm, butuh 67 cm!) [S1]. Latihan: berapa suhu operasi presisi yang dibutuhkan PbWO$_4$ karena sensitivitas suhunya ($-2\\%/^\circ\text{C}$)? (jawaban: stabilitas ketat sekitar $\pm 0{,}1^\circ\text{C}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Detektor cahaya (APD/VPT) harus tahan medan magnet kuat.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh ECAL beresolusi terbaik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kristal ber-$X_0$ kecil selalu menghasilkan cahaya paling terang.</p>
  </details>
  <details>
  <summary><h3>B. Kalorimeter Argon Cair (LAr) Tipe Akordeon</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan teknologi sampling Pb/LAr yang sangat tahan radiasi dan seragam (ATLAS).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai keunggulan ionisasi langsung dalam cairan kriogenik argon [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Tebal celah LAr $\sim 2$ mm; waktu hanyut elektron $\sim 400$ ns; kriostat 87 K.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi stokastik tipikal: $\frac{\sigma_E}{E}\approx\frac{10\%}{\sqrt{E(\text{GeV})}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jelaskan bagaimana geometri lipatan akordeon menghilangkan celah mati (*dead zones*) kabel pembacaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $E=100$ GeV, ECAL LAr mencapai resolusi stokastik $\approx 1{,}0\%$ dengan kestabilan kalibrasi amat tinggi selama bertahun-tahun [S1]. Latihan: mengapa cairan argon dipakai alih-alih gas argon? (jawaban: karena kerapatan jauh lebih tinggi sehingga menghasilkan sinyal ionisasi besar di celah tipis).</p>
  <h4>Batas Cakupan</h4>
  <p>Memerlukan sistem kriostat rumit di sekitar tracker.</p>
  <h4>Keterkaitan</h4>
  <p>Perbandingan langsung dengan ECAL kristal Bab 4.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira cairan argon merusak sinyal akibat rekombinasi total.</p>
  </details>
  <details>
  <summary><h3>C. Kalorimeter Kaca Timbal (Lead Glass) Berbasis Cherenkov</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan prinsip pengumpulan cahaya Cherenkov di dalam blok kaca berindeks bias tinggi tanpa sintilasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kekebalan kaca timbal terhadap neutron latar lambat [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Indeks bias $n\approx 1{,}65$; sinyal cepat; hasil cahaya lebih rendah dari sintilator.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ambang Cherenkov: $\beta_{\min}=\frac{1}{n}\approx 0{,}606$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung energi ambang elektron dan pion untuk memancarkan cahaya Cherenkov di kaca timbal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=1{,}65$, elektron di atas energi total $0{,}64$ MeV ($K\approx 0{,}13$ MeV) sudah memancarkan Cherenkov, sedangkan proton lambat sama sekali tidak terlihat [S1]. Latihan: mengapa sifat itu menguntungkan dalam menolak latar hadron lambat? (jawaban: hanya partikel amat relativistik yang menghasilkan sinyal).</p>
  <h4>Batas Cakupan</h4>
  <p>Kurang tahan terhadap penggelapan radiasi dosis tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitannya dengan PID Cherenkov Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan sinyal cahaya kaca timbal dengan sintilasi fluoresensi.</p>
  </details>
  <details>
  <summary><h3>D. Kalorimeter Sampling Pb/Sintilator (Shashlik)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pelat Pb dan sintilator bergantian yang dibaca oleh serat penggeser panjang gelombang (WLS).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai efisiensi biaya untuk area besar [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Tebal pelat Pb tipis ($1$–$2$ mm); serat WLS menembus vertikal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi tipikal Shashlik: $\frac{\sigma_E}{E}\approx\frac{8\text{–}12\%}{\sqrt{E}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan tebal pelat pasif terhadap energi kritis untuk mengontrol fluktuasi sampling.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memperkecil tebal tiap pelat Pb dari 4 mm menjadi 1 mm (dengan total tebal sama) meningkatkan jumlah lapisan $4\times$ sehingga suku resolusi sampling membaik $\approx 2\times$ [S1]. Latihan: fungsi serat WLS? (jawaban: menyerap cahaya biru sintilator lalu memancarkannya ulang hijau ke fotodetektor).</p>
  <h4>Batas Cakupan</h4>
  <p>Celah kecil akibat serat vertikal harus dikoreksi dalam simulasi.</p>
  <h4>Keterkaitan</h4>
  <p>Alternatif ekonomis ECAL.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tebal total Pb saja yang menentukan resolusi sampling.</p>
  </details>
  <details>
  <summary><h3>E. Kalibrasi Energi ECAL Menggunakan Z → ee</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara menjaga ketelitian skala energi di seluruh ribuan kristal/sel menggunakan puncak massa boson $Z$ ($91{,}2$ GeV).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pergeseran skala energi dari posisi puncak massa invarian $m_{ee}$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Puncak $Z\to e^+e^-$ dan $\pi^0\to\gamma\gamma$ ($135$ MeV).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{\Delta m_{ee}}{m_{ee}}\approx\frac{1}{2}\left(\frac{\Delta E_1}{E_1}+\frac{\Delta E_2}{E_2}\right)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan posisi puncak terukur terhadap massa PDG $91{,}19$ GeV untuk mencari faktor koreksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila puncak $m_{ee}$ terbaca $90{,}28$ GeV ($-1{,}0\%$ dari $91{,}19$ GeV), seluruh sel ECAL dikalibrasi naik sekitar $+1{,}0\%$ [S1]. Latihan: peluruhan netral mana yang dipakai untuk kalibrasi energi rendah ($\sim 1$–$5$ GeV)? (jawaban: $\pi^0\to\gamma\gamma$).</p>
  <h4>Batas Cakupan</h4>
  <p>Kalibrasi awal selalu memakai berkas uji (*test beam*) elektron.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga suku konstan resolusi Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengandalkan kalibrasi awal sebelum radiasi merusak kristal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Resolusi Energi Kalorimeter</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan tiga suku standar resolusi energi kalorimeter: stokastik, derau elektronik, dan suku konstan.</p>
  <details>
  <summary><h3>A. Tiga Suku Persamaan Resolusi Energi</h3></summary>
  <p><strong>Catatan:</strong> Menulis rumus kuadratur $\frac{\sigma_E}{E}=\frac{a}{\sqrt{E}}\oplus\frac{b}{E}\oplus c$ dan arti fisis masing-masing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung resolusi total pada energi 1, 10, dan 100 GeV [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Suku $a$ (stokastik/sampling), $b$ (derau elektronik/pile-up), $c$ (konstan/ketidakseragaman).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{\sigma_E}{E}=\sqrt{\frac{a^2}{E}+\frac{b^2}{E^2}+c^2}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi ketiga suku secara terpisah untuk mengetahui mana yang mendominasi pada tiap rentang energi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $a=10\%$, $b=0{,}3$ GeV, dan $c=0{,}5\%$, pada $E=100$ GeV didapat $\sqrt{0{,}01^2+0{,}003^2+0{,}005^2}\approx 1{,}16\%$ [S1]. Latihan: suku mana yang menjadi batas mutlak resolusi pada energi 1 TeV? (jawaban: suku konstan $c=0{,}5\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Satuan energi $E$ wajib dalam GeV jika $a$ dinyatakan dalam $\%\cdot\text{GeV}^{1/2}$.</p>
  <h4>Keterkaitan</h4>
  <p>Rumus paling sering dipakai di seluruh Buku 04.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan ketiga suku secara linear alih-alih kuadratur.</p>
  </details>
  <details>
  <summary><h3>B. Suku Stokastik ($a/\sqrt{E}$) dan Fluktuasi Sampling</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan akar statistik Poisson dari jumlah lintasan partikel bermuatan $N\propto E/t_{\text{lapis}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa memperkecil tebal lapis pasif $t$ memperbaiki $a\propto\sqrt{t}$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Fluktuasi statistik Landau dan jumlah persilangan lapisan aktif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{\sigma_{\text{samp}}}{E}\propto\sqrt{\frac{\Delta E_{\text{lapis}}}{E}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai $a$ untuk kristal homogen ($\sim 2$–$3\%$) vs sampling ECAL ($\sim 10\%$) vs HCAL ($\sim 50$–$100\%$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika tebal pelat absorber digandakan tanpa mengubah energi, fluktuasi sampling naik faktor $\sqrt{2}\approx 1{,}41$ [S1]. Latihan: mengapa $a$ pada HCAL ($50\%$) jauh lebih besar dibanding ECAL ($10\%$)? (jawaban: akibat fluktuasi besar fraksi energi nuklir tak terlihat dan $\pi^0$).</p>
  <h4>Batas Cakupan</h4>
  <p>Kontribusi fotostatistik juga ikut masuk ke suku $a$.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar kompensasi Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira resolusi persen ECAL memburuk saat energi $E$ naik.</p>
  </details>
  <details>
  <summary><h3>C. Suku Derau ($b/E$) dari Elektronik dan Pile-Up</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengaruh derau amplifier elektronik dan tumpukan peristiwa tumbukan ganda (*pile-up*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan energi di bawah mana suku $b/E$ mendominasi [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Derau elektronik ekivalen (GeV); efek penggabungan banyak sel dalam jendela klaster.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas dominasi derau: $E<\frac{b^2}{a^2}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kontribusi derau pada klaster $N_{\text{sel}}$: $b_{\text{klaster}}=\sqrt{N_{\text{sel}}}\,b_{\text{sel}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila derau satu sel $b_{\text{sel}}=40$ MeV dan klaster menjumlahkan $25$ sel, maka derau klaster adalah $b=5(40)=200$ MeV; pada $E=2$ GeV menyumbang $10\%$ [S1]. Latihan: mengapa klaster terlalu besar merusak resolusi energi rendah? (jawaban: karena menambah derau dari banyak sel kosong).</p>
  <h4>Batas Cakupan</h4>
  <p>Menuntut optimasi ukuran klaster dinamis.</p>
  <h4>Keterkaitan</h4>
  <p>Praktik analisis data kalorimeter.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan derau antar sel secara linear ($25\times 40=1000$ MeV).</p>
  </details>
  <details>
  <summary><h3>D. Suku Konstan ($c$) dan Ketidakseragaman Kalibrasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyebab munculnya batas bawah resolusi yang tidak pernah mengecil meski energi $E\to\infty$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi kontribusi ketidakseragaman antar-sel, kebocoran belakang, dan non-kompensasi $e/h\neq 1$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Target ECAL: $c<0{,}5$–$1\%$; target HCAL: $c<3$–$5\%$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $E\to\infty$: $\frac{\sigma_E}{E}\to c$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan kalibrasi presisi antar-sel ditekan jauh di bawah $c$ target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika kalibrasi antar-sel ECAL meleset acak 1%, tidak mungkin mencapai resolusi total di bawah 1% pada energi berapa pun [S1]. Latihan: sumber fisika apa yang membuat suku konstan HCAL non-kompensasi jauh lebih besar daripada ECAL? (jawaban: fluktuasi fraksi $\pi^0$ kejadian-demi-kejadian).</p>
  <h4>Batas Cakupan</h4>
  <p>Non-linearitas respon memperburuk $c$.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan langsung ke Bab 6–7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap menaikkan energi kolider selalu memperbaiki resolusi tanpa batas.</p>
  </details>
  <details>
  <summary><h3>E. Peran Kebocoran Energi Longitudinal dan Transversal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung bagaimana kebocoran kecil 2% ke belakang merusak simetri puncak energi dan memperlebar resolusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan efek *front leakage* (material mati di depan ECAL) vs *rear leakage* [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Koreksi *preshower* untuk material mati tracker.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tebal aman ECAL: $\ge 25 X_0$; HCAL: $\ge 9\text{–}10\lambda_I$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ekor kiri (*low-energy tail*) distribusi energi rekonstruksi sebagai tanda kebocoran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila material mati di depan ECAL bernilai $2 X_0$, elektron energi rendah kehilangan energi signifikan sebelum menyentuh kristal pertama [S1]. Latihan: bagaimana desain eksperimen mengoreksi rugi di depan ECAL? (jawaban: menggunakan detektor *preshower* tipis).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan Bab 6 (pancuran hadronik).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan ketebalan kabel dan sistem pendingin tracker di depan ECAL.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pancuran Hadronik (Hadronic Shower)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mengapa pancuran hadronik (pion, proton, neutron) jauh lebih kompleks, panjang, dan berfluktuasi daripada pancuran EM.</p>
  <details>
  <summary><h3>A. Panjang Interaksi Nuklir $\lambda_I$ dan Skala Ruang</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan $\lambda_I$ sebagai jarak bebas rata-rata hadron sebelum mengalami tumbukan inelastis nuklir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung fraksi energi yang belum berinteraksi $e^{-x/\lambda_I}$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan empiris $\lambda_I\approx 35\,A^{1/3}\,\text{g/cm}^2$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\lambda_I\approx 35\,A^{1/3}\ \text{g/cm}^2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\lambda_I$ dalam cm dengan membagi rapat massa $\rho$ (besi $\approx 16{,}8$ cm, timbal $\approx 17{,}6$ cm).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hadron yang menembus pelat besi tebal $33{,}6$ cm ($2\lambda_I$) masih memiliki peluang $e^{-2}\approx 13{,}5\%$ lolos tanpa berinteraksi nuklir [S1]. Latihan: berapa ketebalan besi untuk mencapai $9\lambda_I$? (jawaban: $\approx 1{,}51$ m).</p>
  <h4>Batas Cakupan</h4>
  <p>Berbeda jauh dari $X_0$ yang bergantung kuat pada $Z^2$.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar dimensi HCAL Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahan ber-$Z$ paling tinggi selalu memiliki $\lambda_I$ jauh lebih pendek dari besi.</p>
  </details>
  <details>
  <summary><h3>B. Komponen Elektromagnetik dalam Pancuran Hadron ($f_{\text{em}}$)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana produksi $\pi^0\to\gamma\gamma$ menyalurkan sekitar sepertiga energi interaksi ke pancuran EM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menaksir fraksi energi EM rata-rata $f_{\text{em}}(E)\approx 1-(E/E_0)^{-0{,}18}$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Simetri isospin: rata-rata $1/3$ pion berupa $\pi^0$, $2/3$ berupa $\pi^\pm$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$f_{\text{em}}\approx 1-\left(\frac{E}{1\ \text{GeV}}\right)^{-0{,}18}$ (estimasi kasar) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bagaimana $f_{\text{em}}$ perlahan meningkat seiring naiknya energi hadron $E$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $E=10$ GeV, $f_{\text{em}}\approx 1-10^{-0{,}18}\approx 34\%$; pada $E=100$ GeV naik menjadi $\approx 56\%$ [S1]. Latihan: mengapa fluktuasi $\pi^0$ pada tumbukan pertama sangat memengaruhi sinyal total HCAL? (jawaban: karena begitu menjadi $\pi^0\to\gamma\gamma$, energinya terkunci di respon EM dan tidak kembali ke kanal hadron).</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai eksak bervariasi sedikit menurut bahan absorber.</p>
  <h4>Keterkaitan</h4>
  <p>Kunci utama masalah non-kompensasi Bab 7.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pancuran hadronik tidak mengandung komponen elektromagnetik sama sekali.</p>
  </details>
  <details>
  <summary><h3>C. Energi Tak Terlihat (Invisible Energy) dari Inti Atom</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa sekitar 20%–40% energi bukan-EM habis untuk memecah ikatan nuklir, rekoil inti, dan neutron lambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan respon intrinsik $e$ (EM) terhadap $h$ (hadron) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Rasio $e/h$; energi ikat nuklir yang tidak menghasilkan cahaya maupun ionisasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Respon hadron: $h=(1-f_{\text{inv}})\,e_{\text{biasa}}\implies e/h>1$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jelaskan mengapa untuk sebagian besar bahan biasa ($\text{Fe, Pb}$), respon terhadap hadron lebih kecil daripada terhadap elektron ($e/h\approx 1{,}3$–$1{,}5$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika sebuah kalorimeter besi memiliki $e/h=1{,}4$, pion 100 GeV dengan $f_{\text{em}}=0{,}5$ memberi sinyal rata-rata $0{,}5(100)+0{,}5(100/1{,}4)\approx 85{,}7$ GeV (dibanding 100 GeV untuk elektron!) [S1]. Latihan: berapa nilai $e/h$ ideal agar sinyal tidak bergantung pada $f_{\text{em}}$? (jawaban: $e/h=1{,}00$, kompensasi sempurna).</p>
  <h4>Batas Cakupan</h4>
  <p>Dasar perancangan HCAL kompensasi Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan non-linearitas respon hadronik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan sinyal mentah elektron dan pion berenergi sama tepat identik pada HCAL besi.</p>
  </details>
  <details>
  <summary><h3>D. Dimensi Longitudinal dan Transversal Pancuran Hadron</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa pancuran hadron jauh lebih lebar ($\sim 1\lambda_I$) dan dalam ($\sim 9$–$10\lambda_I$) daripada EM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menaksir kedalaman $L_{95}$ yang diperlukan untuk menahan 95% energi hadron [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Rumus empiris: $L_{95}\approx (0{,}9\ln E + 5{,}8)\,\lambda_I$ (dengan $E$ dalam GeV).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$L_{95}\approx (0{,}9\ln E(\text{GeV})+5{,}8)\,\lambda_I$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $L_{95}$ untuk hadron $100$ GeV di besi ($\lambda_I=16{,}8$ cm).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $E=100$ GeV, $L_{95}\approx 0{,}9(4{,}6)+5{,}8\approx 9{,}9\,\lambda_I\approx 1{,}67$ m besi [S1]. Latihan: berapa lebar sel khas HCAL dibanding ECAL? (jawaban: jauh lebih kasar, orde $\sim 10$–$20$ cm dibanding $\sim 2$ cm pada ECAL).</p>
  <h4>Batas Cakupan</h4>
  <p>Tebal total sering ditambah solenoid atau *tail catcher*.</p>
  <h4>Keterkaitan</h4>
  <p>Acuan desain HCAL Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan dua pion berdekatan terpisah setajam dua foton pada ECAL.</p>
  </details>
  <details>
  <summary><h3>E. Peran Jet Hadron dan Rekonstruksi Energi Jet</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kuark/gluon energi tinggi yang mengalami hadronisasi menjadi seberkas puluhan partikel (jet).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa kalibrasi energi jet berbeda dari kalibrasi satu pion tunggal [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Komposisi tipikal jet: ~60% hadron bermuatan, ~30% foton ($\pi^0$), ~10% hadron netral.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E_{\text{jet}}=E_{\text{ECAL}}+E_{\text{HCAL}}$ (dengan bobot kalibrasi) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan peran *Particle Flow Algorithm* (PFA) menggabungkan momentum tracker untuk hadron bermuatan dengan ECAL/HCAL.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika jet 100 GeV terdiri atas 60 GeV hadron bermuatan (diukur tracker akurat), 30 GeV foton (ECAL), dan 10 GeV neutron (HCAL), resolusi jet jauh membaik dibanding mengandalkan HCAL saja [S1]. Latihan: bagian jet mana yang diukur terbaik oleh tracker? (jawaban: hadron bermuatan ber-momentum rendah–menengah).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail algoritma clustering jet (anti-$k_T$) dibahas di komputasi fisika partikel.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi puncak Bab 6–7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan satu hadron tunggal dengan jet multi-partikel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Kalorimeter Hadron (HCAL) dan Kompensasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik desain HCAL untuk menanggulangi energi tak terlihat dan mencapai kompensasi $e/h\approx 1$.</p>
  <details>
  <summary><h3>A. Strategi Kompensasi e/h = 1</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dua cara mencapai kompensasi: meningkatkan respon $h$ (menangkap neutron) atau menekan respon $e$ (sampling tinggi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai dampak $e/h=1$ terhadap suku konstan $c$ dan linearitas energi [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Uranium terdeplesi ($^{238}$U) menghasilkan fisi tambahan dari neutron cepat; sintilator plastik kaya hidrogen peka neutron.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kompensasi ideal: $\frac{e}{h}=1{,}00\implies c\to 0$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bagaimana penangkapan neutron lambat di plastik hidrogen menaikkan respon $h$ mendekati $e$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kalorimeter $^{238}$U/sintilator (ZEUS) mencapai $e/h\approx 1{,}00$ dan resolusi hadronik amat baik $\approx 35\%/\sqrt{E}$ dengan suku konstan amat kecil [S1]. Latihan: mengapa bahan kaya hidrogen (plastik) membantu kompensasi dibanding LAr? (jawaban: karena neutron mudah mentransfer energi lewat tumbukan elastis dengan proton inti hidrogen).</p>
  <h4>Batas Cakupan</h4>
  <p>Uranium menimbulkan radioaktivitas latar alami yang harus disaring.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab masalah Bab 6.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $e/h$ hanya dapat diubah dengan mengganti rangkaian elektronik.</p>
  </details>
  <details>
  <summary><h3>B. Kalorimeter Pembacaan Ganda (Dual-Readout)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan teknik modern mengukur cahaya sintilasi ($S$, peka semua bermuatan) dan cahaya Cherenkov ($C$, terutama peka elektron $\pi^0$) secara bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung fraksi $f_{\text{em}}$ peristiwa-demi-peristiwa dari rasio $C/S$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Dua jenis serat optik berselang-seling: sintilator + kuarsa jernih.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$S=E[f_{\text{em}}+(1-f_{\text{em}})(h/e)_S];\quad C=E[f_{\text{em}}+(1-f_{\text{em}})(h/e)_C]$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Eliminasi $f_{\text{em}}$ dari dua persamaan linear tersebut untuk menemukan energi sejati $E$ tiap peristiwa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan mengukur rasio $C/S$ pada setiap pancuran tunggal, ketidakpastian akibat fluktuasi $\pi^0$ awal dapat dikoreksi secara eksak tanpa bahan uranium [S1]. Latihan: jenis cahaya mana yang jauh lebih selektif terhadap elektron pancuran EM dibanding proton lambat? (jawaban: cahaya Cherenkov).</p>
  <h4>Batas Cakupan</h4>
  <p>Riset unggulan untuk kolider masa depan (FCC/ILC).</p>
  <h4>Keterkaitan</h4>
  <p>Solusi modern terhadap non-kompensasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua serat tersebut membaca komponen energi yang identik.</p>
  </details>
  <details>
  <summary><h3>C. Arsitektur HCAL Besi/Sintilator dan Kuningan/Sintilator</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pilihan praktis eksperimen besar (Fe/Tile di ATLAS, Kuningan/Sintilator di CMS).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan $\lambda_I$, non-magnetisme kuningan, dan kemudahan fabrikasi [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Besi bersifat feromagnetik (mengubah medan magnet); kuningan non-magnetik cocok di dalam solenoid.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuningan ($70\%$ Cu, $30\%$ Zn): $\lambda_I\approx 16{,}4$ cm [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan posisi HCAL (di dalam vs di luar solenoid magnet) dengan sifat magnetik bahan absorber.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: HCAL CMS ditempatkan di dalam solenoid 3,8 T sehingga memilih kuningan non-magnetik agar medan tidak terdistorsi [S1]. Latihan: berapa tebal 10 pelat kuningan masing-masing 5 cm dalam satuan $\lambda_I$? (jawaban: $50/16{,}4\approx 3{,}05\,\lambda_I$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tampilan praktis desain eksperimen kolider.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan besi masif di dalam solenoid tanpa perhitungan medan balik.</p>
  </details>
  <details>
  <summary><h3>D. Pembobotan Perangkat Lunak (Software Compensation)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan teknik koreksi pasca-pengukuran dengan memberi bobot lebih besar pada sel berkerapatan energi rendah (ciri hadron) dibanding sel padat (ciri $\pi^0$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan ciri profil energi $\pi^0$ padat vs hadron tersebar [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Algoritma pembobotan lokal $w(\rho_E)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E_{\text{koreksi}}=\sum_i w(\rho_{E,i})\,E_i$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan bobot $w\approx 1$ untuk sel padat (EM) dan $w\approx 1{,}3$–$1{,}5$ untuk sel jarang (hadronik).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tanpa mengganti perangkat keras, pembobotan perangkat lunak mampu memperbaiki resolusi HCAL besi dari $70\%/\sqrt{E}$ menjadi sekitar $50\%/\sqrt{E}$ [S1]. Latihan: sel mana yang diberi bobot lebih tinggi—puncak $\pi^0$ sangat padat atau ekor neutron jarang? (jawaban: ekor jarang).</p>
  <h4>Batas Cakupan</h4>
  <p>Memerlukan segmentasi sel halus 3D.</p>
  <h4>Keterkaitan</h4>
  <p>Pendukung algoritma *Particle Flow*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kalibrasi perangkat lunak bisa menggantikan kekurangan tebal $\lambda_I$.</p>
  </details>
  <details>
  <summary><h3>E. Kalorimeter Segmentasi Tinggi (HGCAL / Imaging Calorimetry)</h3></summary>
  <p><strong>Catatan:</strong> Menyinggung tren mutakhir kalorimeter silikon ultra-halus yang merekam 'citra 3D' penuh setiap pancuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan manfaat informasi waktu (ps) dan ruang (mm) dalam lingkungan *pile-up* tinggi [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Sensor silikon berpadat tinggi; resolusi waktu puluhan pikodetik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keunggulan utama: pemisahan tumpang tindih dua pancuran berdekatan [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungkan ketajaman spasial HGCAL dengan peningkatan kinerja *Particle Flow*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat 140–200 tumbukan proton terjadi bersamaan di LHC luminositas tinggi, segmen 3D dan waktu 50 ps membantu membuang partikel latar [S1]. Latihan: mengapa sensor berbasis silikon menuntut pendinginan $-30^\circ$C setelah radiasi berat? (jawaban: untuk menekan arus bocor akibat kerusakan radiasi).</p>
  <h4>Batas Cakupan</h4>
  <p>Gambaran teknologi mutakhir.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian kalorimetri Bab 1–7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira segmentasi halus meniadakan kebutuhan total tebal $\lambda_I$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Identifikasi Partikel (PID) Melalui Energi Ionisasi (dE/dx)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana pengukuran serentak momentum $p$ (dari kelengkungan magnet) dan laju rugi ionisasi $dE/dx$ memisahkan pion, kaon, dan proton.</p>
  <details>
  <summary><h3>A. Pemetaan Kurva Bethe–Bloch sebagai Sidik Jari Massa</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa $dE/dx$ bergantung hanya pada kecepatan $\beta=v/c$, bukan momentum langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa pada momentum tetap $p=\gamma m\beta c$, partikel berbeda massa memiliki $dE/dx$ berbeda [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Kurva $dE/dx$ vs $p$ untuk $e, \pi, K, p$; pemisahan jelas di bawah $\sim 1$–$2$ GeV/$c$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\beta\gamma=\frac{p}{mc}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan momentum $p$ dan massa masing-masing partikel untuk membaca posisi $\beta\gamma$ di kurva Bethe–Bloch.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $p=0{,}5$ GeV/$c$, pion ($\beta\gamma=3{,}58$) berada di minimum MIP, sedangkan proton ($\beta\gamma=0{,}53$) mengalami ionisasi sekitar $5\times$ lebih tinggi! [S1]. Latihan: pada momentum berapa semua partikel bermuatan tunggal mulai sulit dibedakan lewat $dE/dx$? (jawaban: di daerah perpotongan ~1,5–2 GeV/$c$ dan dataran Fermi tinggi).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas pada momentum rendah–menengah.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar PID tracker gas (TPC) dan silikon.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $dE/dx$ bergantung langsung pada energi kinetik tanpa melihat $\beta$.</p>
  </details>
  <details>
  <summary><h3>B. Metode Rata-rata Terpotong (Truncated Mean) untuk Landau</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi ekor panjang kanan distribusi Landau yang mengacaukan nilai rata-rata biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rata-rata terpotong dengan membuang 30%–40% pembacaan tertinggi sepanjang jejak [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Fluktuasi sinar delta (*delta rays*); puluhan hingga ratusan lapisan sampel di TPC.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Estimasi stabil: $\langle dE/dx\rangle_{\text{trunc}}$ (60%–70% sampel terendah) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan seluruh sampel $dE/dx$ satu jejak dari terkecil ke terbesar, buang 30% tertinggi, lalu rata-ratakan sisanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika 10 sampel berurutan bernilai $[1{,}8;1{,}9;2{,}0;2{,}0;2{,}1;2{,}2;2{,}3;5{,}8;7{,}2;12{,}0]$, rata-rata biasa adalah $3{,}93$ (terdistorsi!), sedangkan rata-rata terpotong 70% terendah adalah $2{,}04$ [S1]. Latihan: mengapa sampel tertinggi dibuang? (jawaban: untuk menekan efek *outlier* sinar delta langka).</p>
  <h4>Batas Cakupan</h4>
  <p>Resolusi membaik seiring banyaknya lapisan ukur ($N\sim 50$–$150$).</p>
  <h4>Keterkaitan</h4>
  <p>Praktik standar TPC (ALICE, STAR).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rata-rata aritmetika penuh pada data tipis Landau.</p>
  </details>
  <details>
  <summary><h3>C. Daya Pisah (Separation Power) dalam Satuan Sigma</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan $n_\sigma=\frac{|(dE/dx)_1-(dE/dx)_2|}{\sigma_{dE/dx}}$ untuk menilai kualitas pemisahan dua spesies.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $n_\sigma$ pemisahan pion vs kaon pada resolusi TPC 5% [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Target pemisahan bersih: $n_\sigma\ge 3$ ($3\sigma$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$n_\sigma=\frac{|\mu_1-\mu_2|}{\sigma}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi selisih nilai rata-rata terpotong kedua spesies dengan simpangan baku pengukuran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika pion memberi sinyal $1{,}00$ dan kaon memberi $1{,}25$ dengan resolusi $\sigma=0{,}05$ (5%), maka pemisahannya adalah $n_\sigma=0{,}25/0{,}05=5{,}0\sigma$ (sangat bersih!) [S1]. Latihan: berapa $n_\sigma$ bila resolusi memburuk menjadi $10\%$? (jawaban: $2{,}5\sigma$).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas pada asumsi distribusi terpotong mendekati Gaussian.</p>
  <h4>Keterkaitan</h4>
  <p>Metrik standar seluruh metode PID.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membandingkan selisih sinyal tanpa menormalkan terhadap lebar resolusi $\sigma$.</p>
  </details>
  <details>
  <summary><h3>D. Efek Kenaikan Relativistik (Relativistic Rise)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa di atas $\beta\gamma>4$, $dE/dx$ kembali naik perlahan secara logaritmik pada medium gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan kenaikan relativistik untuk memisahkan elektron dari pion pada $p=1$–$10$ GeV/$c$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Efek densitas Fermi membatasi kenaikan di padatan/cairan, namun kuat di gas (hingga $+50\%$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan logaritmik: $\propto\ln(\beta\gamma)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kurva *relativistic rise* gas TPC (tinggi) vs silikon padat (datar).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di gas argon, elektron $2$ GeV ($\beta\gamma\approx 4000$) sudah berada di dataran tinggi Fermi, memberi sinyal $dE/dx$ ~40% lebih tinggi dari pion $2$ GeV ($\beta\gamma\approx 14$) [S1]. Latihan: mengapa efek ini jauh lebih lemah pada detektor silikon? (jawaban: karena polarisasi dielektrik rapat pada padatan menyaring medan listrik jauh).</p>
  <h4>Batas Cakupan</h4>
  <p>Berguna pada momentum menengah.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup PID via $dE/dx$.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kurva $dE/dx$ selalu mendatar di atas titik MIP di dalam gas.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan PID via dE/dx vs Detektor Lain</h3></summary>
  <p><strong>Catatan:</strong> Merangkum rentang momentum optimal untuk $dE/dx$, Time-of-Flight (TOF), Cherenkov, dan TRD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih detektor PID tambahan ketika $dE/dx$ mengalami persilangan kurva [S1].</p>
  <h4>Poin bahasan</h4>
  <p>TOF ($<2$ GeV/$c$), $dE/dx$ ($<1$ GeV/$c$ dan dataran tinggi), RICH ($2$–$100$ GeV/$c$), TRD (elektron $>1$ GeV).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi multi-detektor menutup seluruh rentang momentum [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan peta momentum untuk memasangkan dua teknologi PID yang saling melengkapi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di eksperimen LHCb, detektor RICH menutup celah momentum $2$–$100$ GeV/$c$ di mana pemisahan $dE/dx$ sudah bertumpuk [S1]. Latihan: metode PID mana yang terbaik untuk memisahkan pion dan kaon pada $p=50$ GeV/$c$? (jawaban: detektor Cherenkov cincin / RICH).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 8 ke Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan hanya satu metode PID untuk rentang 0,1 GeV hingga 100 GeV.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: PID Pelengkap: Cherenkov, Time-of-Flight, dan TRD</h2></summary>
<p><strong>Catatan:</strong> Bab ini melengkapi pengenalan partikel di luar kalorimeter dan $dE/dx$ dengan tiga teknik cepat energi menengah–tinggi.</p>
  <details>
  <summary><h3>A. Efek Cherenkov dan Detektor RICH</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pancaran cahaya biru membentuk kerucut pada sudut $\cos\theta_c=1/(n\beta)$ saat partikel lebih cepat dari cahaya di medium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung sudut Cherenkov dan ambang energi pion vs kaon [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Indeks bias radiator $n$ (gas, aerogel, cairan); detektor cincin RICH.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\cos\theta_c=\frac{1}{n\beta};\quad \beta_{\text{th}}=\frac{1}{n}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur jari-jari cincin foton di bidang fokus untuk menentukan $\beta$, lalu gabungkan dengan $p$ untuk mendapat massa $m$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam radiator aerogel ($n=1{,}03$), syarat $\beta>0{,}971$ dipenuhi pion di atas $p\approx 0{,}56$ GeV/$c$, sedangkan kaon baru memancarkan di atas $p\approx 2{,}0$ GeV/$c$ [S1]. Latihan: bila partikel sangat relativistik ($\beta\to 1$), berapa sudut jenuh $\theta_{\max}$? (jawaban: $\arccos(1/1{,}03)\approx 13{,}9^\circ$).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas pada jumlah foton Cherenkov yang kecil (Frank–Tamm).</p>
  <h4>Keterkaitan</h4>
  <p>Pelengkap langsung $dE/dx$ Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira partikel melampaui kecepatan cahaya vakum $c$ (hanya melampaui $c/n$).</p>
  </details>
  <details>
  <summary><h3>B. Pengukuran Waktu Terbang (Time-of-Flight / TOF)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kecepatan $\beta=L/(ct)$ dari selisih waktu antara titik tumbukan dan pelat sintilator cepat berjarak $L$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung selisih waktu tiba $\Delta t$ antara pion dan kaon pada $p=2$ GeV/$c$ dan $L=3$ m [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Resolusi waktu $\sigma_t$ (MRPC/LGAD $\sim 30$–$100$ ps).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta t\approx\frac{L}{2cp^2}\left(m_K^2-m_\pi^2\right)c^4$ (pendekatan $p\gg m$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan $\Delta t$ dengan resolusi waktu $\sigma_t$ untuk menghitung $n_\sigma=\Delta t/\sigma_t$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $L=3$ m dan $p=2{,}0$ GeV/$c$, dengan $m_K=0{,}494$ GeV and $m_\pi=0{,}140$ GeV, didapat $\Delta t\approx 280$ ps; dengan $\sigma_t=70$ ps memberi pemisahan $4{,}0\sigma$ [S1]. Latihan: jika momentum naik menjadi $4$ GeV/$c$, berapa $\Delta t$ baru? (jawaban: turun $4\times$ ke $70$ ps, hanya $1\sigma$).</p>
  <h4>Batas Cakupan</h4>
  <p>Sangat efektif pada momentum rendah ($<2$–$3$ GeV/$c$).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 8–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan TOF pada $p=50$ GeV/$c$ di mana semua partikel bergerak hampir persis $c$.</p>
  </details>
  <details>
  <summary><h3>C. Detektor Radiasi Transisi (TRD) untuk Elektron</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pancaran sinar-X lemah ketika partikel ultra-relativistik ($\gamma>1000$) melintasi ratusan batas foil plastik/udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung faktor Lorentz $\gamma=E/(mc^2)$ elektron vs pion pada $E=10$ GeV [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Energi radiasi transisi $\propto\gamma$; ambang praktis $\gamma\gtrsim 1000$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\gamma=\frac{E}{mc^2}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan $\gamma$ elektron terhadap pion untuk melihat mengapa hanya elektron memancarkan foton X-ray.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $E=10$ GeV, elektron memiliki $\gamma\approx 19\,600\gg 1000$ (banyak foton TR!), sedangkan pion hanya $\gamma\approx 71$ (nol TR!) [S1]. Latihan: berapa energi minimum agar pion mencapai $\gamma=1000$? (jawaban: $\approx 140$ GeV).</p>
  <h4>Batas Cakupan</h4>
  <p>Membantu identifikasi elektron di dalam jet hadron padat.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan bersama ECAL untuk pemisahan $e/\pi$.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira radiasi transisi bekerja dengan mekanisme sama seperti Cherenkov.</p>
  </details>
  <details>
  <summary><h3>D. Gabungan Probabilitas Likelihood PID Multi-Detektor</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan sinyal independen dari $dE/dx$, TOF, RICH, dan kalorimeter menjadi satu skor identifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rasio *likelihood* Bayes $\mathcal{L}_e/\mathcal{L}_\pi$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Perkalian peluang bersyarat independen atau penjumlahan $\Delta\ln\mathcal{L}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\ln\mathcal{L}_i=\ln\mathcal{L}_{i,\text{dE/dx}}+\ln\mathcal{L}_{i,\text{TOF}}+\ln\mathcal{L}_{i,\text{ECAL}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi masing-masing $n_\sigma$ ke $\Delta\ln\mathcal{L}=-\frac{1}{2}n_\sigma^2$ sebelum dijumlahkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika $dE/dx$ menolak hipotesis pion sebesar $2\sigma$ dan ECAL menolaknya $3\sigma$, total penolakan gabungan adalah $\sqrt{4+9}\approx 3{,}6\sigma$ [S1]. Latihan: mengapa menggabungkan beberapa metode lemah bisa memberi pemisahan kuat? (jawaban: karena galat antar-metode bersifat independen).</p>
  <h4>Batas Cakupan</h4>
  <p>Sistem modern memakai jaringan saraf (*BDT/NN*) untuk korelasi non-linear.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup jajaran teknik PID.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai $n_\sigma$ secara linear ($2+3=5\sigma$) alih-alih kuadratur.</p>
  </details>
  <details>
  <summary><h3>E. Pemisahan Elektron vs Pion dengan Rasio E/p</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan energi kalorimeter ECAL ($E$) dan momentum tracker ($p$) untuk menyaring elektron dari latar pion.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa elektron memberi puncak tajam di $E/p\approx 1$ sedangkan pion tersebar di $E/p<1$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Rasio $E/p$ untuk partikel ultra-relativistik ($E\approx p$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Elektron: $\frac{E_{\text{ECAL}}}{p}\approx 1{,}00$; Pion: umumnya $\frac{E_{\text{ECAL}}}{p}<0{,}7$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio $E_{\text{ECAL}}/p$ dan tolak kandidat dengan nilai jauh di bawah 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pion $50$ GeV yang hanya berinteraksi awal meninggalkan $12$ GeV di ECAL sehingga $E/p=0{,}24$ (mudah ditolak dari sinyal elektron $E/p=0{,}99$) [S1]. Latihan: kapan pion dapat meniru elektron ($E/p\approx 1$)? (jawaban: jika pion bertukar muatan menghasilkan $\pi^0\to\gamma\gamma$ sangat awal di depan ECAL).</p>
  <h4>Batas Cakupan</h4>
  <p>Latar $\pi^0$ juga disaring menggunakan profil lebar pancuran transversal.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan langsung ke Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap uji $E/p=1$ seorang diri sudah 100% bebas latar pion.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pemisahan Elektron, Foton, Pion, dan Hadron</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan ciri pancuran ECAL, kebocoran HCAL, dan jejak tracker dalam kasus klasifikasi partikel nyata.</p>
  <details>
  <summary><h3>A. Membedakan Elektron vs Foton</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pencocokan jejak tracker di depan ECAL serta pergeseran kedalaman puncak $1 X_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kriteria $\Delta\eta, \Delta\phi$ dan ada-tidaknya *hit* lapisan piksel terdalam [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Foton konversi dini ($e^+e^-$) vs elektron primer.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Elektron: 1 jejak cocok ke klaster ECAL; Foton: 0 jejak (atau pasangan $e^+e^-$ dari titik sekunder) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa *vertex* produksi pasangan bila dua jejak berlawanan muatan menuju satu klaster.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: foton yang mengonversi di lapisan penopang tracker menghasilkan dua jejak berlawanan muatan ber-massa invarian mendekati nol [S1]. Latihan: lapisan mana yang paling membantu memisahkan elektron primer dari foton konversi? (jawaban: lapisan piksel silikon terdalam dekat titik tumbukan).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas pada efisiensi pelacakan tracker.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 1.B dan Bab 3.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menganggap setiap pasangan $e^+e^-$ berasal dari partikel berat baru.</p>
  </details>
  <details>
  <summary><h3>B. Membedakan Foton Tunggal vs Pion Netral (π0 → γγ)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan segmentasi halus strip lapisan pertama ECAL untuk memisahkan dua puncak foton amat dekat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung sudut buka minimum $\theta_{\min}\approx 2 m_{\pi^0}/E_{\pi^0}$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Massa $\pi^0=135$ MeV; jarak dua foton di permukaan ECAL $d=R\,\theta_{\min}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\theta_{\min}\approx\frac{2 m_{\pi^0} c^2}{E_{\pi^0}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jarak fisik $d$ kedua foton di jari-jari ECAL ($R\approx 1{,}5$ m) lalu bandingkan dengan lebar strip ECAL.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\pi^0$ $50$ GeV, sudut buka minimum adalah $2(0{,}135)/50=5{,}4$ mrad; pada $R=1{,}5$ m, kedua foton terpisah hanya $d\approx 8{,}1$ mm! [S1]. Latihan: pada energi $100$ GeV, berapa jarak pisah minimum keduanya? (jawaban: $\approx 4{,}05$ mm).</p>
  <h4>Batas Cakupan</h4>
  <p>Salah satu tugas tersulit di pencarian peluruhan $H\to\gamma\gamma$.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua foton dari $\pi^0$ selalu terpisah beberapa sentimeter.</p>
  </details>
  <details>
  <summary><h3>C. Membedakan Elektron vs Pion Bermuatan</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan tiga peubah: rasio $E/p$, lebar transversal $R_M$, dan rasio kebocoran $E_{\text{HCAL}}/E_{\text{ECAL}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai tingkat penolakan pion (*pion rejection factor*) dari kombinasi ketiganya [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Elektron: $E_{\text{HCAL}}/E_{\text{ECAL}}<0{,}05$, $E/p\approx 1$, pancuran sempit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kebocoran HCAL elektron: $f_{\text{had}}=\frac{E_{\text{HCAL}}}{E_{\text{ECAL}}}\ll 1$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ketiga peubah berurutan untuk menyaring 1 elektron di antara 1000 pion latar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika pemisahan profil ECAL menolak $95\%$ pion dan kebocoran HCAL menolak $90\%$ sisanya, faktor penolakan gabungan mencapai $200\times$ (hanya $0{,}5\%$ pion lolos!) [S1]. Latihan: apakah $E_{\text{HCAL}}/E_{\text{ECAL}}$ tinggi mendukung hipotesis elektron atau pion? (jawaban: pion).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas pada efisiensi sinyal elektron (biasanya dijaga $>90\%$).</p>
  <h4>Keterkaitan</h4>
  <p>Integrasi Bab 3, 6, dan 9.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hanya satu ambang $E_{\text{HCAL}}$ tanpa mengecek $E/p$.</p>
  </details>
  <details>
  <summary><h3>D. Mengidentifikasi Muon dan Menolak Punch-Through Hadron</h3></summary>
  <p><strong>Catatan:</strong> Membedakan muon sejati yang menembus seluruh $10\lambda_I$ dari ekor hadron yang lolos (*punch-through*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung peluang hadron tidak berinteraksi menembus $12\lambda_I$ besi [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Peluang lolos $e^{-12}\approx 6\times 10^{-6}$; uji keselarasan jejak dalam–luar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P_{\text{lolos}}=e^{-L/\lambda_I}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan syarat jejak muon cocok dengan jejak tracker dalam hal momentum dan sudut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ketebalan total $10\lambda_I$, sekitar $e^{-10}\approx 4{,}5\times 10^{-5}$ hadron masih bisa mencapai lapisan muon [S1]. Latihan: jika ditambah absorber menjadi $13\lambda_I$, berapa kali lebih kecil peluang *punch-through*? (jawaban: $e^3\approx 20\times$ lebih kecil).</p>
  <h4>Batas Cakupan</h4>
  <p>Peluruhan dalam terbang $\pi^\pm\to\mu^\pm\nu$ menjadi latar muon kedua.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 1.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh sinyal di kamar muon pasti muon primer dari titik tumbukan.</p>
  </details>
  <details>
  <summary><h3>E. Tabel Ringkasan Tanda Tangan Partikel Utama</h3></summary>
  <p><strong>Catatan:</strong> Merangkum respons enam partikel ($e, \gamma, \pi^\pm, \pi^0, \mu, \nu$) pada tracker, ECAL, HCAL, dan kamar muon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendiagnosis jenis partikel dari kombinasi sinyal empat lapis detektor [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Matriks $6\times 4$ tanda tangan partikel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kunci utama: jejak (bermuatan) + ECAL (EM) + HCAL (hadron) + Muon (tembus) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel ini sebagai latihan klasifikasi cepat peristiwa kolider.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 0 jejak + pancuran ECAL lebar + 0 HCAL + 0 Muon merupakan tanda khas $\pi^0\to\gamma\gamma$ energi tinggi [S1]. Latihan: partikel apa yang tidak meninggalkan sinyal di keempat lapisan? (jawaban: neutrino atau partikel netral stabil tak berinteraksi).</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan operasional Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup alur PID.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa neutron netral tetap meninggalkan pancuran di HCAL.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Sistem Pembacaan Sinyal dan Trigger (Ringkas)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyinggung rantai elektronik dasar yang mengubah pulsa cahaya/muatan kalorimeter menjadi data digital tersimpan.</p>
  <details>
  <summary><h3>A. Pembentukan Pulsa dan Waktu Shaping</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kompromi waktu *shaping* pendek (mencegah *pile-up*) vs panjang (menekan derau elektronik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai waktu *shaping* tipikal LAr ($\sim 40$ ns) vs sintilator ($\sim 15$ ns) [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Frekuensi tumbukan kolider (LHC: 40 MHz / tiap 25 ns).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Periode antar-tumbukan LHC: $T=25$ ns [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan waktu luruh sinyal terhadap selang 25 ns untuk menilai besar tumpang tindih *pile-up*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika sinyal sintilator PbWO$_4$ meluruh 80% dalam 25 ns, tumpang tindih ke tumbukan berikutnya amat kecil dibanding LAr 400 ns yang membutuhkan *bipolar shaping* [S2]. Latihan: berapa juta peristiwa per detik terjadi pada jarak 25 ns? (jawaban: $40$ juta/detik).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain PCB atau penguat analog rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung pemahaman suku derau Bab 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sinyal kalorimeter selesai tepat dalam 1 ns.</p>
  </details>
  <details>
  <summary><h3>B. Rentang Dinamis ADC (MeV hingga TeV)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah bit ADC yang dibutuhkan untuk membaca sinyal MIP ($\sim 100$ MeV) sekaligus pancuran $2$ TeV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rasio dinamis $E_{\max}/E_{\min}$ dan konversi ke bit $\log_2$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Rasio dinamis $2\times 10^4$ membutuhkan $\ge 15$–$16$ bit (sering memakai *multi-gain* 12-bit).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$N_{\text{bit}}=\lceil\log_2(E_{\max}/E_{\min})\rceil$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi energi maksimum dengan resolusi LSB yang diinginkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk membaca dari $50$ MeV hingga $1$ TeV (rasio $20\,000$), diperlukan minimal $\log_2(20\,000)\approx 14{,}3\implies 15$ bit [S2]. Latihan: berapa rasio dinamis ADC 12-bit murni? (jawaban: $2^{12}=4096$).</p>
  <h4>Batas Cakupan</h4>
  <p>Solusi praktis: dual/triple-gain preamplifier.</p>
  <h4>Keterkaitan</h4>
  <p>Praktik instrumentasi dasar.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira satu ADC 8-bit cukup untuk kalorimeter kolider.</p>
  </details>
  <details>
  <summary><h3>C. Arsitektur Trigger Bertingkat (L1 dan HLT)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana laju data 40 MHz disaring menjadi ~1 kHz untuk disimpan permanen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung faktor penolakan total $40\text{ MHz}/1\text{ kHz}=40\,000$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Level-1 (perangkat keras FPGA, latensi $\sim 2\text{–}10\ \mu\text{s}$); HLT (komputer farm).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio saring L1: $40\text{ MHz}\to 100\text{ kHz}$ ($400\times$); HLT: $100\text{ kHz}\to 1\text{ kHz}$ ($100\times$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bagaimana kalorimeter menyediakan sinyal penjumlahan sel cepat (*trigger tower*) bagi L1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tanpa *trigger*, penyimpanan data mentah LHC akan menghasilkan puluhan petabyte per detik—jauh melampaui kapasitas penyimpanan dunia [S1]. Latihan: kriteria cepat apa di ECAL yang dipakai L1 untuk menangkap elektron? (jawaban: satu klaster padat melebihi ambang $E_T$, mis. $25$ GeV).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya gambaran arsitektur umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan peran waktu nyata kalorimeter.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh tumbukan proton di LHC direkam ke hard drive.</p>
  </details>
  <details>
  <summary><h3>D. Kerusakan Radiasi pada Kristal dan Sensor</h3></summary>
  <p><strong>Catatan:</strong> Menyinggung penurunan transparansi optik kristal akibat dosis radiasi tinggi dan pemantauannya dengan laser kalibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memantau pergeseran faktor respons $R(t)$ terhadap waktu operasi [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pembentukan *color centers* yang menyerap cahaya sintilasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koreksi respons: $E_{\text{benar}}=E_{\text{ukur}}/T_{\text{laser}}(t)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Suntikkan pulsa laser tetap ke tiap kristal setiap beberapa jam untuk melacak transparansi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila transparansi kristal turun menjadi $0{,}85$ akibat radiasi, faktor koreksi kalibrasi laser mengalikan pembacaan sebesar $1/0{,}85\approx 1{,}18$ [S1]. Latihan: apakah kerusakan radiasi mengubah nilai $X_0$ inti timbal? (jawaban: tidak, yang berubah adalah transmisi optiknya).</p>
  <h4>Batas Cakupan</h4>
  <p>Beberapa kristal pulih sebagian saat tidak ada berkas (*annealing*).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 4.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kalibrasi kristal tahan selamanya di lingkungan radiasi kolider.</p>
  </details>
  <details>
  <summary><h3>E. Keselamatan Radiasi dan Penanganan Bahan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum standar K3 dasar pada laboratorium uji berkas dan sumber kalibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi tiga prinsip proteksi radiasi (waktu, jarak, perisai) [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Hukum kuadrat terbalik jarak; pemantauan dosimeter.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$D\propto\frac{1}{r^2}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gandakan jarak dari sumber untuk menurunkan laju dosis menjadi seperempat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menjauh dari jarak $0{,}5$ m ke $2{,}0$ m ($4\times$ lebih jauh) menurunkan laju paparan menjadi $1/16$ kali semula [S2]. Latihan: tiga prinsip utama proteksi radiasi? (jawaban: meminimalkan waktu, memaksimalkan jarak, dan memasang perisai sesuai jenis radiasi).</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan edukatif umum; bukan izin kerja radiasi resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap perisai timbal selalu terbaik untuk neutron cepat (justru butuh bahan kaya hidrogen seperti polietilen/parafin).</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Studi Kasus Numerik Kalorimetri dan PID</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan lima kasus hitungan menyeluruh dari desain dimensi ECAL/HCAL hingga pemisahan $\pi/K$.</p>
  <details>
  <summary><h3>A. Kasus 1: Desain Tebal ECAL Timbal untuk 200 GeV</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $t_{\max}$, $t_{95}$, tebal fisik cm, dan ukuran sel $R_M$ untuk $E_0=200$ GeV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan rumus Bab 3 pada Pb ($Z=82$, $E_c=7{,}3$ MeV, $X_0=0{,}56$ cm) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan $t_{\max}=\ln(E_0/E_c)-0{,}5$ dan $t_{95}=t_{\max}+0{,}08 Z+9{,}6$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$t_{\max}=\ln(200\,000/7{,}3)-0{,}5\approx 9{,}72\,X_0$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $t_{95}$ lalu kalikan $X_0=0{,}56$ cm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $t_{95}\approx 9{,}72+6{,}56+9{,}6=25{,}9\,X_0\approx 14{,}5$ cm Pb; ukuran sel optimal $\approx 1 R_M\approx 1{,}63$ cm [S1]. Latihan: berapa tebal bila menggunakan besi ($Z=26, E_c=22{,}4$ MeV, $X_0=1{,}76$ cm)? (jawaban: $t_{95}\approx 20{,}3\,X_0\approx 35{,}7$ cm).</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi orde desain.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 2 dan Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengonversi GeV ke MeV pada rasio $E_0/E_c$.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2: Evaluasi Resolusi ECAL LAr vs HCAL Besi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan $\sigma_E/E$ pada 20 GeV dan 200 GeV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>ECAL ($a=10\%, b=0{,}3$ GeV, $c=0{,}5\%$) vs HCAL ($a=50\%, b=0{,}5$ GeV, $c=3\%$) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Rumus kuadratur Bab 5.A.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{\sigma_E}{E}=\sqrt{\frac{a^2}{E}+\frac{b^2}{E^2}+c^2}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai persen resolusi masing-masing detektor di kedua energi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di 20 GeV, ECAL $=2{,}74\%$ dan HCAL $=11{,}8\%$; di 200 GeV, ECAL $=0{,}88\%$ dan HCAL $=4{,}64\%$ [S1]. Latihan: di energi 200 GeV, suku mana yang paling besar di HCAL? (jawaban: $a/\sqrt{200}=3{,}54\%$ sedikit di atas $c=3\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan tipikal.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan $a/\sqrt{E}+c$ linear.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 3: Dampak Non-Kompensasi e/h = 1,35</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sinyal rekonstruksi pion 50 GeV vs 200 GeV pada HCAL non-kompensasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Gunakan $f_{\text{em}}(E)=1-E^{-0{,}18}$ dan $h/e=1/1{,}35\approx 0{,}741$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Rumus $R_\pi/e = f_{\text{em}} + (1-f_{\text{em}})(h/e)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{S_\pi}{E}=f_{\text{em}}+(1-f_{\text{em}})(0{,}741)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi $f_{\text{em}}$ lalu hitung rasio respon $S_\pi/E$ di kedua energi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada 50 GeV ($f_{\text{em}}=0{,}506$), $S_\pi/E=0{,}872$; pada 200 GeV ($f_{\text{em}}=0{,}615$), $S_\pi/E=0{,}900$ (non-linear $+3{,}2\%$!) [S1]. Latihan: berapa $S_\pi/E$ jika kompensasi sempurna ($h/e=1$)? (jawaban: selalu $1{,}00$ di semua energi).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjelaskan perlunya koreksi skala energi hadron.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 6.B–C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira rasio $S_\pi/E$ tetap konstan terhadap energi saat $e/h\neq 1$.</p>
  </details>
  <details>
  <summary><h3>D. Kasus 4: Pemisahan Sudut Dua Foton π0 pada 80 GeV</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jarak fisik dua foton di permukaan ECAL ($R=1{,}5$ m).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan $\theta_{\min}=2 m_{\pi^0}/E$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Massa $\pi^0=0{,}135$ GeV.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$d_{\min}=R\frac{2m_{\pi^0}}{E}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan $d_{\min}$ terhadap ukuran kristal CMS ($2{,}2$ cm).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $E=80$ GeV, $\theta_{\min}=3{,}38$ mrad dan $d_{\min}=1{,}5(0{,}00338)=5{,}06$ mm (lebih kecil dari lebar 1 kristal!) [S1]. Latihan: berapa energi maksimum $\pi^0$ agar kedua fotonnya masih terpisah selebar $2{,}2$ cm? (jawaban: $\approx 18{,}4$ GeV).</p>
  <h4>Batas Cakupan</h4>
  <p>Keterbatasan resolusi posisi ECAL.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 10.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 2 untuk dua foton simetris.</p>
  </details>
  <details>
  <summary><h3>E. Kasus 5: Pemisahan Pion–Kaon dengan TOF vs RICH</h3></summary>
  <p><strong>Catatan:</strong> Memilih detektor yang tepat untuk $p=1{,}5$ GeV/$c$ dan $p=15$ GeV/$c$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\Delta t$ TOF ($L=2{,}5$ m, $\sigma_t=60$ ps) dan ambang radiator RICH ($n=1{,}0014$) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Gas C$_4$F$_{10}$ ($n=1{,}0014$); TOF $\Delta t\propto 1/p^2$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta t=\frac{L}{2cp^2}(m_K^2-m_\pi^2)c^4$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi $n_\sigma$ TOF di $1{,}5$ GeV/$c$ dan cek ambang Cherenkov di $15$ GeV/$c$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $1{,}5$ GeV/$c$, TOF memberi $\Delta t\approx 415$ ps ($6{,}9\sigma$—sangat bersih!); di $15$ GeV/$c$, TOF hanya $4{,}2$ ps ($0{,}07\sigma$, gagal), namun pada C$_4$F$_{10}$ pion sudah memancar sejak $2{,}6$ GeV/$c$ sedangkan kaon baru di $9{,}3$ GeV/$c$ [S1]. Latihan: mana yang lebih baik untuk $p=15$ GeV/$c$? (jawaban: RICH).</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan praktis desain detektor.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 9.A–B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira satu detektor TOF bisa menangani seluruh rentang momentum hingga puluhan GeV.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kesalahan Konseptual yang Sering Terjadi</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum lima kesalahan umum dalam perancangan kalorimeter dan analisis identifikasi partikel.</p>
  <details>
  <summary><h3>A. Memakai Parameter X0 untuk Merancang HCAL</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan kebingungan antara skala radiasi EM ($X_0$) dan skala interaksi nuklir ($\lambda_I$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan $25 X_0$ vs $10\lambda_I$ di timbal [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Timbal: $25 X_0=14$ cm vs $10\lambda_I=176$ cm.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan skala: faktor $\lambda_I/X_0\approx 31$ di Pb [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu cek apakah partikel target berinteraksi EM ($e,\gamma$) atau kuat (hadron).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika HCAL timbal hanya dibuat setebal $14$ cm ($0{,}8\lambda_I$), lebih dari $45\%$ hadron bahkan lewat tanpa berinteraksi nuklir sekali pun! [S1]. Latihan: berapa tebal Pb untuk $10\lambda_I$? (jawaban: $1{,}76$ m).</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi dasar Bab 1.E dan Bab 6.A.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan fatal desain.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur tabel $X_0$ dan $\lambda_I$.</p>
  </details>
  <details>
  <summary><h3>B. Mengira Kalorimeter Mengukur Partikel Tanpa Fluktuasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas statistik intrinsik ($a/\sqrt{E}$) dan non-kompensasi ($e/h\neq 1$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan ketidakpastian statistik vs bias skala energi [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Fluktuasi sampling, energi tak terlihat, dan *leakage*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas ideal: bahkan kalorimeter sempurna pun tetap dibatasi fotostatistik [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu sertakan pita resolusi $\sigma_E/E$ saat melaporkan energi rekonstruksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jet 100 GeV di HCAL dengan resolusi 10% memiliki ketidakpastian $\pm 10$ GeV pada tiap peristiwa tunggal [S1]. Latihan: bagaimana menurunkan bias rata-rata pada HCAL non-kompensasi? (jawaban: melalui kalibrasi energi dan pembobotan perangkat lunak).</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi Bab 5–7.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga ketelitian pelaporan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap angka keluaran ADC langsung sama dengan energi sejati tanpa ketidakpastian.</p>
  </details>
  <details>
  <summary><h3>C. Menggunakan Rata-rata Biasa pada Sinyal dE/dx Tipis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa satu *delta ray* berenergi besar langsung menarik rata-rata aritmetika naik drastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan *truncated mean* vs rata-rata penuh pada distribusi Landau [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Ekor asimetris kanan pada detektor tipis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan 60%–70% sampel terendah [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buang selalu 30% pembacaan tertinggi sebelum merata-ratakan jejak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu sinar delta langka bisa menyuntikkan energi $10\times$ MIP dan merusak identifikasi pion menjadi terlihat seperti proton [S1]. Latihan: metrik pusat apa selain *truncated mean* yang tahan terhadap *outlier*? (jawaban: median atau MPV Landau).</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi Bab 8.B.</p>
  <h4>Keterkaitan</h4>
  <p>Praktik rutin TPC.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata penuh tanpa memeriksa distribusi sampel.</p>
  </details>
  <details>
  <summary><h3>D. Mengabaikan Material Mati di Depan ECAL</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana kabel, pipa pendingin, dan penopang tracker menyebabkan elektron ber-bremsstrahlung terlalu dini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai dampak $1$–$2 X_0$ material mati terhadap resolusi energi rendah [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Anggaran material (*material budget*) tracker dalam satuan $X_0$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Target tracker modern: $<0{,}5\text{–}1\,X_0$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan detektor *preshower* atau koreksi regresi untuk memulihkan energi hilang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kehilangan $2 X_0$ di depan ECAL melebarkan ekor kiri spektrum elektron 5 GeV secara nyata [S1]. Latihan: mengapa tracker dibuat dari silikon tipis dan karbon ringan? (jawaban: untuk meminimalkan $X_0$ material mati).</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi Bab 5.E.</p>
  <h4>Keterkaitan</h4>
  <p>Penting dalam integrasi detektor.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendesain ECAL terbaik tanpa mempedulikan material tracker di depannya.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Cek Validasi Desain Kalorimeter</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan 5 cek cepat: (1) ketebalan $X_0/\lambda_I$, (2) ukuran sel $R_M$, (3) $e/h$, (4) suku $a,b,c$, (5) kalibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan checklist pada proposal detektor sederhana [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Checklist 5 langkah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Target umum: $>95\%$ penahanan energi + kalibrasi $<1\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan lima pemeriksaan sebelum menyimpulkan desain memenuhi spesifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proposal ECAL 200 GeV yang hanya memiliki $12 X_0$ langsung gagal di cek poin (1) karena butuh $\approx 25 X_0$ [S1]. Latihan: cek poin mana yang menjaga suku konstan $c$ tetap kecil? (jawaban: poin 3 dan 5, kompensasi &amp; kalibrasi).</p>
  <h4>Batas Cakupan</h4>
  <p>Alat evaluasi mandiri.</p>
  <h4>Keterkaitan</h4>
  <p>Transisi menuju Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan salah satu dari lima parameter utama tersebut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Perbandingan Eksperimen Besar (ATLAS, CMS, LHCb, ALICE)</h2></summary>
<p><strong>Catatan:</strong> Bab ini meninjau secara ringkas perbedaan strategi kalorimetri dan PID pada empat eksperimen utama LHC.</p>
  <details>
  <summary><h3>A. ATLAS: ECAL LAr Akordeon dan HCAL Tile</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan pilihan ATLAS yang mengutamakan kestabilan radiasi LAr dan segmentasi longitudinal halus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyebutkan parameter kunci: $a\approx 10\%$, 3 lapisan longitudinal ECAL [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Arsitektur di luar solenoid tipis; segmen *strip* halus pemisah $\pi^0$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tebal ECAL: $>22\,X_0$; HCAL: $\approx 9{,}7\,\lambda_I$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan keuntungan segmentasi longitudinal 3 lapis untuk melacak arah foton (*pointing*).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lapisan pertama ECAL ATLAS berstrip tipis ~4 mm khusus dirancang untuk memisahkan dua foton $\pi^0$ dari foton tunggal Higgs [S1]. Latihan: apa keunggulan utama argon cair dibanding kristal dalam dosis radiasi ekstrem? (jawaban: tidak mengalami penggelapan kristal permanen).</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan ilustratif.</p>
  <h4>Keterkaitan</h4>
  <p>Membandingkan Bab 4.B dan Bab 7.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh eksperimen LHC memakai teknologi ECAL yang sama.</p>
  </details>
  <details>
  <summary><h3>B. CMS: Kristal PbWO4 dan HCAL Kuningan dalam Solenoid</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pilihan CMS yang mengejar resolusi energi foton/elektron terbaik melalui kristal homogen padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyebutkan keunggulan $a\approx 2{,}8\%$ dan $R_M\approx 2{,}0$ cm [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Seluruh ECAL dan HCAL berada di dalam magnet solenoid raksasa 3,8 T.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tebal ECAL barrel: $25{,}8\,X_0$ ($23$ cm PbWO$_4$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan trade-off resolusi kristal unggul CMS vs segmentasi longitudinal halus ATLAS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: resolusi stokastik ECAL CMS ($2{,}8\%/\sqrt{E}$) menghasilkan puncak $H\to\gamma\gamma$ yang sangat tajam [S1]. Latihan: mengapa CMS memilih kuningan untuk HCAL-nya? (jawaban: bersifat non-magnetik sehingga aman di dalam medan 3,8 T).</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan ilustratif.</p>
  <h4>Keterkaitan</h4>
  <p>Pasangan Bab 14.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira PbWO$_4$ tahan suhu ruang tanpa stabilisasi ketat.</p>
  </details>
  <details>
  <summary><h3>C. ALICE: Spesialis dE/dx TPC dan TOF untuk Ion Berat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fokus ALICE memisahkan ribuan partikel bermuatan ber-momentum rendah–menengah dari tumbukan Pb–Pb.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan peran kombinasi TPC ($dE/dx$) dan TOF (MRPC) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Resolusi $dE/dx\approx 5\%$; resolusi waktu TOF $\approx 60$–$80$ ps.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jangkauan PID bersih: $0{,}1\text{–}3\ \text{GeV/}c$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan prioritas ALICE (multiplisitas tinggi, PID lengkap) vs ATLAS/CMS (energi transversal ekstrem).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: TPC gas raksasa ALICE merekam hingga 159 titik sampel per jejak sehingga *truncated mean* $dE/dx$ mencapai presisi tinggi [S1]. Latihan: metode apa yang menutupi daerah persilangan kurva $dE/dx$ di ~1–2 GeV/$c$? (jawaban: detektor TOF).</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan ilustratif.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 8–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ALICE dirancang utama untuk pencarian bosonik energi TeV.</p>
  </details>
  <details>
  <summary><h3>D. LHCb: Spesialis RICH untuk Fisika Flavor</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keunggulan dua detektor RICH (aerogel/C$_4$F$_{10}$ dan CF$_4$) dalam memisahkan pion dan kaon hingga 100 GeV/$c$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan peran geometri *forward* pada kolider $b$-quark [S1].</p>
  <h4>Poin bahasan</h4>
  <p>RICH1 ($2$–$40$ GeV/$c$) dan RICH2 ($15$–$100$ GeV/$c$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua indeks bias berbeda menutup dua rentang momentum [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bagaimana PID bersih memisahkan peluruhan langka $B\to K\pi$ dari $B\to\pi\pi$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tanpa RICH, puncak massa invarian $B\to K\pi$ dan $B\to\pi\pi$ akan saling bertumpuk dan mengaburkan pengukuran pelanggaran CP [S1]. Latihan: mengapa LHCb membutuhkan dua radiator gas berbeda? (jawaban: untuk mencakup rentang momentum rendah dan tinggi sekaligus).</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan ilustratif.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 9.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira satu jenis radiator RICH cukup untuk 1–100 GeV/$c$.</p>
  </details>
  <details>
  <summary><h3>E. Prinsip Desain: Tidak Ada Satu Detektor Terbaik untuk Semua</h3></summary>
  <p><strong>Catatan:</strong> Merangkum filosofi optimasi: setiap eksperimen menukar resolusi, biaya, tahan radiasi, dan PID sesuai target fisikanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih arsitektur yang tepat untuk skenario fisika hipotetis [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Kompromi klasik: kecepatan vs resolusi; biaya vs kompensasi; radiasi vs hasil cahaya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria utama: *physics-driven design* [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau kembali empat contoh eksperimen untuk menarik pola keputusan desain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: eksperimen fisika *flavor* mengorbankan cakupan sudut penuh demi PID RICH ultra-bersih di arah depan [S1]. Latihan: arsitektur ECAL mana yang Anda pilih untuk kolider elektron–positron bersih ber-radiasi rendah? (jawaban: kristal homogen beresolusi energi tinggi).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup perbandingan eksperimen.</p>
  <h4>Keterkaitan</h4>
  <p>Transisi ke latihan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai detektor hanya dari satu angka resolusi stokastik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Latihan Terpadu dan Soal Uji Pemahaman</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan lima paket latihan numerik lengkap beserta kunci jawaban eksplisit yang merangkum seluruh topik Buku 04.</p>
  <details>
  <summary><h3>A. Latihan 1: Skala Radiasi, Energi Kritis, dan R_M</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $E_c$, $R_M$, dan $t_{95}$ untuk tungsten ($Z=74, X_0=0{,}35$ cm) pada elektron $50$ GeV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan rumus Bab 2–3 [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan $E_c=610/(Z+1{,}24)$ MeV dan $R_M=21{,}2 X_0/E_c$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E_c\approx 8{,}11\ \text{MeV};\quad R_M\approx 0{,}915\ \text{cm}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $t_{\max}$, $t_{95}$, dan tebal fisik tungsten dalam cm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh &amp; kunci: $t_{\max}=\ln(50\,000/8{,}11)-0{,}5\approx 8{,}23\,X_0$; $t_{95}\approx 8{,}23+5{,}92+9{,}6=23{,}8\,X_0\approx 8{,}31$ cm [S1]. Latihan: berapa tebal tungsten untuk $25 X_0$? (jawaban: $8{,}75$ cm).</p>
  <h4>Batas Cakupan</h4>
  <p>Bahan padat energi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 2–3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan $X_0=0{,}35$ cm pada hasil akhir.</p>
  </details>
  <details>
  <summary><h3>B. Latihan 2: Resolusi Kuadratur ECAL</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $\sigma_E/E$ dan $\sigma_E$ mutlak (GeV) pada $E=10$ GeV dan $E=100$ GeV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Diberikan $a=5\%$, $b=0{,}2$ GeV, $c=0{,}4\%$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Rumus $\sigma_E/E=\sqrt{a^2/E+b^2/E^2+c^2}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $10$ GeV: $\sqrt{(0{,}0158)^2+(0{,}02)^2+(0{,}004)^2}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi ketiga suku di kedua energi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh &amp; kunci: pada $10$ GeV didapat $2{,}58\%$ ($0{,}258$ GeV); pada $100$ GeV didapat $0{,}67\%$ ($0{,}67$ GeV) [S1]. Latihan: perhatikan apakah ketidakpastian mutlak (GeV) ikut mengecil? (jawaban: tidak, $\sigma_E$ naik dari 0,26 ke 0,67 GeV meski persennya membaik!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tiga suku independen.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka $\sigma_E$ (GeV) mengecil saat energi naik.</p>
  </details>
  <details>
  <summary><h3>C. Latihan 3: Panjang Interaksi dan Punch-Through</h3></summary>
  <p><strong>Catatan:</strong> Menghitung fraksi hadron lolos menembus besi $1{,}34$ m ($\lambda_I=16{,}8$ cm).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan $P_{\text{lolos}}=e^{-L/\lambda_I}$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Hitung $L/\lambda_I=134/16{,}8\approx 8{,}0$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P_{\text{lolos}}=e^{-8}\approx 3{,}35\times 10^{-4}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi eksponensial untuk mengetahui fraksi hadron tanpa interaksi nuklir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh &amp; kunci: sekitar $0{,}034\%$ hadron lolos tanpa berinteraksi nuklir menembus $1{,}34$ m besi [S1]. Latihan: berapa ketebalan besi agar peluang turun menjadi $e^{-10}$? (jawaban: $1{,}68$ m).</p>
  <h4>Batas Cakupan</h4>
  <p>Hadron tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 6.A dan Bab 10.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah mengubah meter ke cm.</p>
  </details>
  <details>
  <summary><h3>D. Latihan 4: Rata-rata Terpotong dE/dx dan Separation Power</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $n_\sigma$ pemisahan $K/\pi$ dan rata-rata terpotong sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Diberikan 5 sampel $[1{,}0; 1{,}1; 1{,}2; 1{,}2; 4{,}5]$ dan $\sigma=0{,}06$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Buang 1 sampel tertinggi (20% atas).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rata-rata terpotong: $\frac{1{,}0+1{,}1+1{,}2+1{,}2}{4}=1{,}125$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dengan rata-rata penuh dan hitung $n_\sigma$ terhadap sinyal kaon $1{,}365$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh &amp; kunci: rata-rata penuh $=1{,}80$ (terdistorsi!), terpotong $=1{,}125$; $n_\sigma=(1{,}365-1{,}125)/0{,}06=4{,}0\sigma$ [S1]. Latihan: jika $\sigma=0{,}12$, berapa $n_\sigma$? (jawaban: $2{,}0\sigma$).</p>
  <h4>Batas Cakupan</h4>
  <p>Ilustrasi kecil dari metode TPC.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 8.B–C.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak mengurutkan data sebelum membuang ekor kanan.</p>
  </details>
  <details>
  <summary><h3>E. Latihan 5: Sudut Cherenkov dan Rasio E/p</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $\theta_c$ di kuarsa ($n=1{,}46$) dan menentukan identitas partikel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Partikel bermuatan dengan $p=20$ GeV/$c$, $E_{\text{ECAL}}=19{,}8$ GeV, $E_{\text{HCAL}}=0{,}2$ GeV, 1 jejak tracker [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan $\cos\theta_c=1/(n\beta)$ ($\beta\to 1$) dan cek tanda tangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\theta_{\max}=\arccos(1/1{,}46)\approx 46{,}8^\circ$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi $E/p$ dan kebocoran HCAL.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh &amp; kunci: $\theta_c\approx 46{,}8^\circ$; rasio $E/p=0{,}99$ dan $E_{\text{HCAL}}/E_{\text{ECAL}}=0{,}01$ dengan 1 jejak tracker $\implies$ **elektron** [S1]. Latihan: apa identitasnya bila semua nilai ECAL/HCAL sama tetapi tanpa jejak tracker? (jawaban: foton).</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi peristiwa standar.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 9 dan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek keberadaan jejak tracker.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Rangkuman Rumus Kunci dan Glosarium Istilah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun persamaan inti kalorimetri dan PID serta glosarium resmi Bahasa Indonesia–Inggris.</p>
  <details>
  <summary><h3>A. Lembar Rumus Ringkas Kalorimetri & PID</h3></summary>
  <p><strong>Catatan:</strong> Menghimpun delapan rumus paling penting dari Bab 1 hingga Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengelompokkan rumus EM, hadronik, resolusi, dan PID [S1].</p>
  <h4>Poin bahasan</h4>
  <p>$E_c, t_{\max}, R_M, \sigma_E/E, \lambda_I, e/h, \cos\theta_c, n_\sigma$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{\sigma_E}{E}=\sqrt{\frac{a^2}{E}+\frac{b^2}{E^2}+c^2};\quad \cos\theta_c=\frac{1}{n\beta}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan lembar ini sebagai acuan cepat saat mengulas kembali Buku 04.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: periksa cepat $R_M\approx 21{,}2 X_0/E_c$ untuk estimasi lebar sel ECAL [S1]. Latihan: rumus mana yang dipakai menentukan tebal HCAL? (jawaban: $L_{95}$ dalam satuan $\lambda_I$).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti pemahaman fisis bab isi.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 1–15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $E$ dalam MeV saat $a$ berdimensi $\%\cdot\text{GeV}^{1/2}$.</p>
  </details>
  <details>
  <summary><h3>B. Glosarium Istilah Inti Bahasa Indonesia–Inggris</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan padanan baku istilah detektor energi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan *radiation length*, *Molière radius*, *compensation*, *punch-through*, dan *truncated mean* [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Panjang radiasi, jari-jari Molière, kompensasi, tembus hadron, rata-rata terpotong, energi transversal hilang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format: istilah baku — <em>istilah Inggris</em> — simbol/satuan [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rujuk glosarium secara konsisten dalam naskah buku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: *punch-through* adalah kebocoran hadron yang menembus seluruh HCAL hingga kamar muon. Latihan: apa padanan Inggris untuk 'panjang interaksi nuklir'? (jawaban: <em>nuclear interaction length</em>, $\lambda_I$).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada istilah utama Buku 04.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung seluruh bab buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerjemahkan *radiation length* sebagai 'panjang pancaran' alih-alih panjang radiasi.</p>
  </details>
  <details>
  <summary><h3>C. Daftar Periksa Kesiapan Pembaca</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan 5 tolok ukur penguasaan sebelum melangkah ke `Buku 05` (GM, Sintilator, dan Semikonduktor).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengecek kemampuan menghitung $t_{95}$, $\sigma_E/E$, $L_{95}$, $E/p$, dan *truncated mean* [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Ambang kesiapan: minimal 4 dari 5 soal Bab 15 terjawab benar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor = jumlah soal Bab 15 benar (0–5) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ulangi bab terkait bila masih bingung membedakan $X_0$ dan $\lambda_I$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika keliru menghitung rasio $S_\pi/E$ non-kompensasi, tinjau kembali Bab 6.C dan 12.C. Latihan: konsep mana yang paling penting dibawa ke Buku 05? (jawaban: interaksi ionisasi Bethe–Bloch dan fluktuasi energi statistik).</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi mandiri.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan menuju Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Lanjut ke spektroskopi gamma resolusi tinggi tanpa memahami mekanisme konversi energi.</p>
  </details>
  <details>
  <summary><h3>D. Tabel Referensi Cepat Bahan Absorber Utama</h3></summary>
  <p><strong>Catatan:</strong> Merangkum $Z, \rho, X_0, \lambda_I, E_c, R_M$ untuk Fe, Cu/Kuningan, Pb, W, dan PbWO$_4$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kelebihan tiap bahan untuk desain ECAL vs HCAL [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pb ($X_0=0{,}56$ cm), W ($X_0=0{,}35$ cm), PbWO$_4$ ($X_0=0{,}89$ cm), Fe ($\lambda_I=16{,}8$ cm).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio $\lambda_I/X_0$: terbesar di W ($\approx 28$) dan Pb ($\approx 31$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel ini untuk cek cepat desain dimensi detektor baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tungsten (W) memberikan ECAL paling ringkas ($X_0=0{,}35$ cm, $R_M=0{,}92$ cm) namun harganya jauh lebih mahal daripada Pb [S1]. Latihan: bahan mana yang paling umum untuk HCAL murah berukuran raksasa? (jawaban: besi / baja).</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai referensi standar PDG.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung Bab 2–7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap besi dan timbal memiliki nilai $X_0$ sama.</p>
  </details>
  <details>
  <summary><h3>E. Tiga Mini-Proyek Komputasi/Analisis Mandiri</h3></summary>
  <p><strong>Catatan:</strong> Menyarankan tiga proyek kecil untuk memperdalam intuisi kalorimetri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuat kurva $t_{\max}(E)$, resolusi $\sigma_E/E$, dan pemisahan $\pi/K$ TOF vs RICH [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Proyek 1: plot $t_{\max}$ &amp; $t_{95}$ ($1$–$1000$ GeV); Proyek 2: perbandingan ECAL kristal vs sampling; Proyek 3: kurva $\Delta t$ TOF.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Target luaran: laporan 2 halaman dilengkapi grafik berlabel satuan [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih satu proyek sesuai minat (ECAL, HCAL, atau PID).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Proyek 2, plot $\sigma_E/E$ dari 1 GeV hingga 500 GeV untuk melihat titik di mana suku konstan mulai mendominasi [S1]. Latihan: apa sumbu terbaik untuk plot resolusi kalorimeter? (jawaban: log–log atau linear terhadap $1/\sqrt{E}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Proyek edukatif mandiri.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat kesiapan praktis pembaca.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar grafik tanpa mencantumkan parameter $a, b, c$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Jembatan ke Detektor Radiasi Laboratorium (Buku 05)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan dunia kolider energi GeV–TeV menuju detektor radiasi laboratorium energi keV–MeV pada `Buku 05`.</p>
  <details>
  <summary><h3>A. Pergeseran Skala Energi: GeV–TeV ke keV–MeV</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perubahan mekanisme dominan saat energi foton turun dari GeV (produksi pasangan) ke keV–MeV (fotolistrik &amp; Compton).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kebutuhan tebal detektor: meter (HCAL) vs sentimeter (NaI/HPGe) [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Domain Buku 04: $E\sim$ GeV–TeV; domain Buku 05: $E\sim$ keV–MeV.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ambang produksi pasangan: $2 m_e c^2=1{,}022$ MeV [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bagaimana semua pancuran besar menghilang di bawah ratusan keV sehingga detektor berfokus pada satu interaksi utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu foton gamma $^{137}$Cs ($662$ keV) sama sekali tidak membentuk pancuran produksi pasangan, melainkan terukur lewat efek fotolistrik dan Compton [S2]. Latihan: di bawah energi berapa efek fotolistrik biasanya mendominasi di kristal padat ber-$Z$ tinggi? (jawaban: sekitar $100$–$300$ keV).</p>
  <h4>Batas Cakupan</h4>
  <p>Transisi mulus ke Buku 05.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas rumpun Akselerator &amp; Detektor.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan model Heitler pada foton gamma $662$ keV.</p>
  </details>
  <details>
  <summary><h3>B. Sintilator dari Kolider ke Spektroskopi Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan PbWO$_4$ (cepat, redup, GeV) dengan NaI(Tl) dan CsI(Tl) (sangat terang, lambat, keV–MeV).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai hasil cahaya (*light yield*) foton/MeV kedua kelompok kristal [S2].</p>
  <h4>Poin bahasan</h4>
  <p>NaI(Tl): $\sim 38\,000$ foton/MeV; PbWO$_4$: $\sim 100$ foton/MeV.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi energi NaI(Tl) di 662 keV: $\approx 6\text{–}7\%$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jelaskan mengapa PbWO$_4$ tetap ideal di 100 GeV (menghasilkan 10 juta foton) meski amat redup di 662 keV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $E=100$ GeV, kristal PbWO$_4$ menghasilkan $\sim 10^7$ foton (cukup untuk resolusi tajam), tetapi di $662$ keV hanya $\sim 66$ foton (kalah jauh oleh NaI(Tl)) [S2]. Latihan: kristal mana yang unggul untuk spektroskopi sumber radioaktif meja? (jawaban: NaI(Tl) atau HPGe).</p>
  <h4>Batas Cakupan</h4>
  <p>Menghubungkan Buku 04 dan Buku 05.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah salah pilih detektor.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih PbWO$_4$ untuk mengukur isotop gamma energi rendah.</p>
  </details>
  <details>
  <summary><h3>C. Semikonduktor dari Tracker ke Spektrometer HPGe</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan sensor piksel silikon tipis (tracker) dengan kristal germanium murni tebal (HPGe) untuk energi gamma presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan energi penciptaan pasangan $e$–$h$: gas ($\sim 30$ eV) vs silikon ($3{,}6$ eV) vs germanium ($2{,}96$ eV) [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Faktor Fano; resolusi tajam HPGe ($\sim 0{,}2\%$ di 662 keV).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah pasangan di Ge (1 MeV): $\frac{10^6}{2{,}96}\approx 3{,}38\times 10^5$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bagaimana energi ionisasi kecil menghasilkan jumlah pembawa muatan amat besar sehingga fluktuasi statistik mengecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk foton $662$ keV, HPGe menghasilkan $\sim 2{,}2\times 10^5$ pasangan elektron–hole sehingga puncak gamma amat tajam dibanding sintilator NaI(Tl) [S2]. Latihan: mengapa HPGe harus didinginkan pada suhu nitrogen cair 77 K? (jawaban: karena celah pita Ge kecil $0{,}67$ eV sehingga arus termal 300 K akan menutupi sinyal).</p>
  <h4>Batas Cakupan</h4>
  <p>Diulas lengkap di Buku 05.</p>
  <h4>Keterkaitan</h4>
  <p>Transisi menuju Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua semikonduktor harus didinginkan ke 77 K (silikon bisa beroperasi di suhu ruang).</p>
  </details>
  <details>
  <summary><h3>D. Peran Detektor Gas dari TPC ke Geiger–Müller</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan rezim proporsional TPC kolider dengan rezim avalanche Geiger–Müller pencacah meja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menempatkan ruang ionisasi, proporsional, dan GM pada kurva tegangan kerja [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Mode proporsional (amplitudo $\propto E$) vs mode GM (semua pulsa sama tinggi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip: GM menghitung *jumlah*, proporsional mengukur *energi* [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi mengapa TPC harus bekerja di daerah proporsional untuk mengukur $dE/dx$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tabung GM dapat mendeteksi satu elektron dengan sangat murah tanpa penguat rumit, tetapi tidak dapat membedakan partikel alfa 5 MeV dari beta 1 MeV lewat tinggi pulsa [S2]. Latihan: mode kerja apa yang dibutuhkan untuk mengukur $dE/dx$? (jawaban: rezim proporsional).</p>
  <h4>Batas Cakupan</h4>
  <p>Diulas lengkap di Buku 05.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi jembatan lintas buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengukur spektrum energi gamma menggunakan tabung GM.</p>
  </details>
  <details>
  <summary><h3>E. Pemisahan Tegas dengan Cabang Astropartikel</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan kembali bahwa detektor neutrino raksasa (Super-K, IceCube) berada di cabang Astropartikel, bukan Buku 04.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan kesamaan prinsip Cherenkov namun perbedaan skala massa (kiloton/megaton) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Cakupan kolider vs observatorium bawah tanah/es.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas tegas: Buku 04 fokus pada ECAL/HCAL/PID akselerator [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rujuk cabang Astropartikel bila memerlukan rincian osilasi dan deteksi neutrino.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: detektor RICH di LHCb dan Super-Kamiokande sama-sama memanfaatkan cahaya Cherenkov, namun target partikel dan volumenya amat berbeda [S1]. Latihan: apakah desain IceCube dibahas utama di Buku 04? (jawaban: tidak, sesuai Batas Cakupan awal).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga batas cabang 03. FISIKA.</p>
  <h4>Keterkaitan</h4>
  <p>Menuju Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengulang bab detektor neutrino di dalam buku kalorimeter kolider.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis, Estafet ke Buku 05, dan Pustaka Primer</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum seluruh peta kalorimetri dan PID, transisi ke `Buku 05`, serta pustaka primer terverifikasi.</p>
  <details>
  <summary><h3>A. Sintesis Utama: Memilih dan Merancang Rantai Detektor</h3></summary>
  <p><strong>Catatan:</strong> Merangkum alur dari interaksi ($X_0, \lambda_I$, Bethe–Bloch) hingga klasifikasi partikel dan trigger.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keterpaduan tracker, ECAL, HCAL, PID, dan kamar muon dalam satu detektor modern [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pilar: akurasi energi ($\sigma_E/E$), segmentasi ($R_M$), kompensasi ($e/h$), dan PID multi-metode.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur desain: Target Fisika $\to$ Absorber $\to$ Resolusi $\to$ PID $\to$ Trigger [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ringkasan ini sebagai peta belajar akhir Buku 04.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tanpa kalorimeter, energi foton dan hadron netral hilang; tanpa PID, pion dan kaon tak terbedakan [S1]. Latihan: sebutkan satu besaran kunci untuk menilai ketahanan HCAL terhadap kebocoran belakang (jawaban: jumlah panjang interaksi nuklir $\lambda_I$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup isi utama Buku 04.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Memandang kalorimeter sebagai kotak hitam tanpa memahami fisika pancuran.</p>
  </details>
  <details>
  <summary><h3>B. Estafet Resmi ke Buku 05</h3></summary>
  <p><strong>Catatan:</strong> Menandai perpindahan estafet menuju `Blueprint Buku 05.md` (*Detektor Radiasi: Geiger-Muller, Scintillator, dan Semikonduktor*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan peralihan skala dari energi tinggi akselerator ke spektroskopi laboratorium keV–MeV [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Buku 05: pencacah GM, sintilator NaI(Tl)/CsI(Tl), HPGe, Si(Li), dan spektrum gamma.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Estafet rumpun: Buku 04 $\to$ Buku 05 [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Siapkan pemahaman tentang ionisasi gas dan efisiensi sintilasi sebelum membuka Buku 05.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: konsep perbandingan hasil cahaya yang dikenalkan di Bab 17.B menjadi pintu masuk langsung bab sintilator Buku 05 [S2]. Latihan: apakah aplikasi pencitraan medis (CT/PET) dibahas utama di Buku 05? (jawaban: tidak, milik bidang 05 KEDOKTERAN).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga batas rumpun dan bidang.</p>
  <h4>Keterkaitan</h4>
  <p>Penanda kelanjutan estafet.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengulang pembahasan panjang pancuran EM 100 GeV di Buku 05.</p>
  </details>
  <details>
  <summary><h3>C. Pratinjau Buku 06 (Akselerator Linear / Linac)</h3></summary>
  <p><strong>Catatan:</strong> Menyinggung sekilas bahwa sesudah detektor (Buku 04–05), seri berlanjut ke mesin penghasil berkasnya (`Buku 06`).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menempatkan detektor dan akselerator sebagai dua sisi pasangan eksperimen fisika partikel [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Akselerator (Buku 06) $\to$ Tumbukan $\to$ Detektor (Buku 04–05).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumpun lengkap: Akselerator dan Detektor Partikel [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pahami bagaimana energi berkas dari linac menentukan pilihan ketebalan $X_0$ dan $\lambda_I$ di detektor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: berkas elektron SLAC 50 GeV membutuhkan ECAL dengan $t_{95}\approx 24\,X_0$ untuk menahan seluruh energinya [S1]. Latihan: apakah detail modulator RF klystron dibahas di Buku 04? (jawaban: tidak, dibahas di Buku 06).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pratinjau singkat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keutuhan seri rumpun.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur fisika akselerator RF ke dalam buku kalorimeter.</p>
  </details>
  <details>
  <summary><h3>D. Panduan Penggunaan Soal Bab 15</h3></summary>
  <p><strong>Catatan:</strong> Memberikan tips mengulang latihan desain ECAL/HCAL dan PID dengan mengganti parameter bahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuat variasi latihan mandiri memakai Fe, Cu, Pb, dan W [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Uji ulang: ganti bahan, energi $E_0$, dan resolusi $a,b,c$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Target: mampu menghitung $t_{95}, R_M, L_{95}, \sigma_E/E$, dan $n_\sigma$ tanpa ragu [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa selalu konsistensi satuan (cm vs g/cm², MeV vs GeV).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ulangi Kasus 1 Bab 12 dengan kristal PbWO$_4$ ($X_0=0{,}89$ cm, $E_c=9{,}6$ MeV) untuk memverifikasi panjang ~23 cm CMS [S1]. Latihan: satuan apa yang paling sering salah dicampur pada soal $X_0$? (jawaban: cm dan g/cm²).</p>
  <h4>Batas Cakupan</h4>
  <p>Saran pedagogis penutup.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat penguasaan praktis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghafal angka desain satu detektor tanpa menguasai rumusnya.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Pustaka Primer Terverifikasi</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan dua pustaka utama terverifikasi yang menopang seluruh Buku 04.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keterlacakan penuh sitasi [S1] dan [S2] [S1][S2].</p>
  <h4>Poin bahasan</h4>
  <p>[S1] Grupen &amp; Shwartz (2023) untuk kalorimetri, pancuran EM/hadron, PID, dan detektor energi tinggi; [S2] Knoll (2010) untuk interaksi radiasi, pemrosesan pulsa, dan proteksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pustaka: [S1] ISBN <code>978-1-009-40153-1</code>; [S2] ISBN <code>978-0-470-13148-0</code> [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rujuk [S1] untuk desain kalorimeter energi tinggi dan [S2] untuk dasar detektor radiasi dan statistik pencacahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seluruh pembahasan kompensasi $e/h$, *dual-readout*, dan PID RICH/TOF bersandar pada [S1]. Latihan: buku mana yang paling tepat untuk mendalami pembentukan pulsa dan statistik pencacahan? (jawaban: [S2] Knoll edisi ke-4).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memuat sumber yang benar-benar disitasi di dalam berkas.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Blueprint Buku 04.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan nomor ISBN atau tahun terbit yang tidak terverifikasi.</p>
  </details>
</details>

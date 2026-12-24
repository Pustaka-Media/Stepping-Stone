<h1>Spektrometri Massa: Ionisasi dan Analisator</h1>
<h2>Daftar Bab Buku 03</h2>
<p><strong>Batas Cakupan:</strong> MS (ionisasi: EI, CI, ESI, APCI, APPI, MALDI; analisator: sektor magnetik, quadrupole, tripel quadrupole, TOF, ion trap, Orbitrap, FT-ICR); detektor ion; spektrum isotop dan aturan nitrogen; fragmentasi tandem (CID, HCD, ETD); aplikasi proteomik dan forensik; serta kalibrasi dan kuantifikasi dasar MS. TIDAK membahas GC detail (dibahas di Buku 01).</p>
<p><strong>Arsitektur Buku:</strong> 19 bab dan 97 subbab berjenjang (17 bab dengan 5 subbab serta 2 bab inti—Bab 5 dan Bab 11—dengan 6 subbab) yang disusun dari prinsip dasar <em>m/z</em> dan vakum menuju sumber ion, analisator, detektor, elusidasi struktur, proteomik, dan aplikasi forensik.</p>

<details>
<summary><h2>Bab 1: Prinsip Dasar Spektrometri Massa dan Notasi m/z</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan fondasi fisis pengukuran massa-terhadap-muatan pada fase gas tanpa mengulas kromatografi gas secara rinci (dibahas di Buku 01).</p>

  <details>
  <summary><h3>A. Arsitektur dasar spektrometer massa dan alur ionisasi hingga deteksi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan fungsi sistem pemasukan sampel, sumber ion, analisator massa, detektor, dan sistem akuisisi data.</p>
  <h4>Poin bahasan</h4>
  <p>Alur kerja spektrometer massa terdiri atas lima blok fungsional berurutan: inlet, sumber ion, analisator, detektor, serta pengolah data. Molekul netral diubah menjadi ion fase gas agar dapat dimanipulasi medan listrik dan magnet.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ionisasi mengubah analit $M$ menjadi spesi bermuatan $M^{+\bullet}$, $[M+H]^+$, atau $[M-H]^-$; $z$ menyatakan bilangan muatan elementer $e = 1{,}602 \times 10^{-19}\,\mathrm{C}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap operasi standar mengikuti urutan: pemasukan sampel ke zona tekanan terkendali, pembentukan ion di sumber, pemisahan berdasarkan $m/z$ di analisator, penguatan arus ion di detektor, dan visualisasi spektrum intensitas relatif terhadap $m/z$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah ion bermuatan tunggal ($z=1$) dengan massa $180{,}0634\,\mathrm{u}$ muncul pada $m/z = 180{,}0634/1 = 180{,}0634$, sedangkan pada $z=2$ muncul di $m/z = 90{,}0317$. Latihan: tentukan posisi $m/z$ untuk ion bermassa $400{,}2000\,\mathrm{u}$ jika membawa muatan $z=1$, $z=2$, dan $z=4$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas arsitektur umum instrumen MS dalam konteks Buku 03 dan tidak menguraikan injektor atau kolom GC (Buku 01). Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan konseptual untuk pembahasan sistem vakum (Bab 4), sumber ion (Bab 5–9), dan analisator (Bab 10–14).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap spektrometer massa mengukur massa langsung; instrumen selalu mengukur rasio $m/z$ bukan massa $m$ semata.</p>
  </details>

  <details>
  <summary><h3>B. Konsep rasio massa-terhadap-muatan dan satuan massa atom terpadu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan satuan dalton (Da), satuan massa atom terpadu (u), serta makna tak-berdimensi rasio m/z.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi standar IUPAC menetapkan $1\,\mathrm{u} = 1\,\mathrm{Da} = \frac{1}{12} m(^{12}\mathrm{C}) = 1{,}660539 \times 10^{-27}\,\mathrm{kg}$. Rasio $m/z$ menyatakan massa ion dalam Da dibagi jumlah muatan elementer $z$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi $m/z$ ditulis miring; $z = |q|/e$ bernilai bulat positif. Massa molar rata-rata ($M_r$) berbeda dari massa monoisotopik ($M_{\mathrm{mono}}$) yang dihitung dari isotop paling melimpah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung massa monoisotopik dengan menjumlahkan massa isotop paling melimpah tiap unsur: $M_{\mathrm{mono}} = \sum_i n_i m_{i,\mathrm{utama}}$. Untuk ion protonasi, $m/z = (M_{\mathrm{mono}} + z m_{H^+})/z$ dengan $m_{H^+} = 1{,}007276\,\mathrm{u}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk kafein $\mathrm{C_8H_{10}N_4O_2}$: $M_{\mathrm{mono}} = 8(12{,}0000) + 10(1{,}007825) + 4(14{,}003074) + 2(15{,}994915) = 194{,}080376\,\mathrm{u}$, sehingga $[M+H]^+$ terukur pada $m/z = 195{,}0877$. Latihan: hitung massa monoisotopik dan $m/z$ $[M+H]^+$ untuk aspirin $\mathrm{C_9H_8O_4}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada definisi massa monoisotopik dan $m/z$ menurut IUPAC; kalkulasi pola distribusi isotop penuh dibahas pada Bab 16. Sumber: de Hoffmann & Stroobant (2007), Mass Spectrometry: Principles and Applications, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada analisis defek massa (Bab 2) dan penentuan rumus molekul (Bab 16).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan massa atom rata-rata tabel periodik untuk menghitung posisi puncak monoisotopik pada spektrometer resolusi tinggi.</p>
  </details>

  <details>
  <summary><h3>C. Anatomi spektrum massa: puncak dasar, ion molekuler, dan intensitas relatif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi puncak dasar (base peak), ion molekuler, ion fragmen, serta normalisasi sumbu vertikal.</p>
  <h4>Poin bahasan</h4>
  <p>Sumbu mendatar menampilkan $m/z$ dan sumbu tegak menampilkan kelimpahan relatif ($0\text{–}100\%$) terhadap puncak paling tinggi (base peak). Puncak ion molekuler $M^{+\bullet}$ menunjukkan bobot molekul analit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Intensitas relatif $I_{\mathrm{rel}}(i) = \frac{I_i}{I_{\max}} \times 100\%$, di mana $I_{\max}$ adalah intensitas puncak dasar. Total ion current ($TIC$) merupakan jumlah seluruh intensitas ion dalam satu pindaian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan puncak dari kelimpahan tertinggi ke terendah, tetapkan $I_{\max}$ sebagai $100\%$, normalisasi seluruh puncak lain, lalu periksa kandidat puncak $m/z$ tertinggi non-isotop sebagai ion molekuler.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu spektrum merekam intensitas $I_{43} = 8200$, $I_{58} = 4100$, dan $I_{86} = 1640$, maka base peak berada di $m/z\,43$ ($100\%$), sedangkan $m/z\,58$ bernilai $50\%$ dan $m/z\,86$ bernilai $20\%$. Latihan: hitung intensitas relatif jika $I_{91} = 12500$ dan $I_{120} = 3750$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup konvensi pembacaan spektrum MS 1D; analisis puncak ko-elusi kromatografi gas dibahas pada Buku 01. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat sebelum mempelajari fragmentasi EI (Bab 5) dan interpretasi spektrum tandem (Bab 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira puncak tertinggi (base peak) selalu identik dengan puncak ion molekuler padahal sering berupa fragmen paling stabil.</p>
  </details>

  <details>
  <summary><h3>D. Mode ion positif, mode ion negatif, dan pemilihan polaritas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kapan mode ion positif atau ion negatif memberikan sensitivitas dan selektivitas optimal.</p>
  <h4>Poin bahasan</h4>
  <p>Mode positif menguntungkan senyawa basa dan netral kaya pasangan elektron bebas seperti amina, peptida, dan ester. Mode negatif menguntungkan senyawa asam seperti asam karboksilat, fenol, sulfonat, serta organofosfat terhalogenasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ionisasi positif: $M + H^+ \to [M+H]^+$ atau $M \to M^{+\bullet} + e^-$. Ionisasi negatif: $M \to [M-H]^- + H^+$ atau $M + e^- \to M^{-\bullet}$ (tangkapan elektron).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi nilai $\mathrm{p}K_a$ analit dan afinitas proton atau afinitas elektron fase gas. Gunakan fase gerak/aditif asam lemah (mis. asam format $0{,}1\%$) untuk positif dan amonium asetat atau amonia encer untuk negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Asam salisilat ($\mathrm{p}K_a \approx 2{,}97$) berdeprotonasi efisien dalam mode negatif membentuk $[M-H]^-$ di $m/z = 138{,}0317 - 1{,}0073 = 137{,}0244$. Latihan: tentukan mode polaritas prioritas dan prediksi $m/z$ ion pseudo-molekuler untuk propanolol ($\mathrm{C_{16}H_{21}NO_2}$, $\mathrm{p}K_a \approx 9{,}5$).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pemilihan polaritas sumber ion MS modern; optimasi kolom pemisahan sebelum sumber ion tidak dirinci. Sumber: Dass (2007), Fundamentals of Contemporary Mass Spectrometry.</p>
  <h4>Keterkaitan</h4>
  <p>Relevan erat dengan mekanisme ESI (Bab 7), APCI (Bab 8), serta aplikasi toksikologi forensik (Bab 19).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan mode positif pada analit sangat asam atau terfluorinasi berat sehingga sinyal $[M+H]^+$ hilang di bawah derau latar.</p>
  </details>

  <details>
  <summary><h3>E. Hubungan kinerja MS: sensitivitas, rentang dinamis, dan batas deteksi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rasio sinyal terhadap derau (S/N) serta menjelaskan batas deteksi (LOD) dan rentang dinamis linear.</p>
  <h4>Poin bahasan</h4>
  <p>Sensitivitas adalah kemiringan kurva kalibrasi $dS/dC$. Rentang dinamis linear sering mencapai $10^3\text{–}10^6$ bergantung pada desain analisator dan kejenuhan detektor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$S/N = \frac{I_{\mathrm{sinyal}} - \bar{I}_{\mathrm{derau}}}{\sigma_{\mathrm{derau}}}$. Kriteria umum menetapkan $LOD$ pada $S/N \ge 3$ dan $LOQ$ pada $S/N \ge 10$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur standar serial di sekitar konsentrasi rendah, ekstrak rerata dan simpangan baku derau latar di jendela $m/z$ bebas analit, hitung $S/N$, lalu verifikasi linearitas dengan koefisien determinasi $R^2 \ge 0{,}995$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika tinggi sinyal analit $4500$ hitungan, rerata derau $150$, dan simpangan baku derau $\sigma = 100$, maka $S/N = (4500-150)/100 = 43{,}5$, melampaui syarat $LOQ$. Latihan: hitung $S/N$ bila sinyal $620$, derau rerata $140$, dan $\sigma = 120$, lalu tentukan status LOD/LOQ.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas metrik kinerja analitik instrumen MS umum; validasi metode GC kuantitatif lengkap dibahas di Buku 01. Sumber: Skoog et al. (2018), Principles of Instrumental Analysis, Ed. 7.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung ke optimasi detektor (Bab 15) dan kalibrasi kuantitatif akhir (Bab 19).</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan konsentrasi di bawah $LOQ$ dengan presisi tinggi padahal variasi derau sudah mendominasi sinyal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Massa Isotopik, Defek Massa, dan Akurasi Massa</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan basis fisis massa eksak isotopik serta cara membedakan spesi isobarik menggunakan kesalahan massa dalam ppm.</p>

  <details>
  <summary><h3>A. Energi ikat inti dan asal-usul defek massa unsur kimia</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa hanya karbon-12 yang memiliki massa isotopik bilangan bulat eksak.</p>
  <h4>Poin bahasan</h4>
  <p>Massa inti atom selalu lebih kecil daripada jumlah massa proton dan neutron bebas karena sebagian massa berubah menjadi energi ikat inti sesuai $E = \Delta m c^2$. Konvensi modern menetapkan $m(^{12}\mathrm{C}) = 12{,}000000\,\mathrm{u}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Defek massa $\Delta m = M_{\mathrm{eksak}} - M_{\mathrm{nominal}}$. Hidrogen memiliki defek massa positif ($+0{,}007825\,\mathrm{u}$), sedangkan oksigen ($-0{,}005085\,\mathrm{u}$) dan klorin ($-0{,}031147\,\mathrm{u}$) bernilai negatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan defek massa atom penyusun rumus kandidat untuk memperkirakan apakah ion berada di atas atau di bawah bilangan bulat nominalnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $\mathrm{CH_4}$ ($M_{\mathrm{nominal}} = 16$): $\Delta m = 0 + 4(+0{,}007825) = +0{,}031300\,\mathrm{u}$, sehingga $M_{\mathrm{eksak}} = 16{,}031300\,\mathrm{u}$. Latihan: hitung defek massa total dan massa eksak molekul oksigen $^{16}\mathrm{O_2}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup fisika inti dasar yang relevan bagi identifikasi massa akurat; tidak membahas spektrometri massa nuklir atau AMS. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemisahan isobar (subbab B) dan koreksi massa Kendrick (subbab D).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap massa isotop $^{1}\mathrm{H}$ tepat $1{,}0000\,\mathrm{u}$ sehingga menimbulkan galat ratusan ppm pada molekul organik.</p>
  </details>

  <details>
  <summary><h3>B. Massa nominal, massa monoisotopik, massa rata-rata, dan isobar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan ketiga jenis massa molekul serta menghitung selisih massa antara dua spesi isobarik.</p>
  <h4>Poin bahasan</h4>
  <p>Dua molekul berbeda yang memiliki massa nominal sama tetapi rumus unsur berbeda disebut isobar, misalnya $\mathrm{CO}$, $\mathrm{N_2}$, dan $\mathrm{C_2H_4}$ yang seluruhnya bermassa nominal $28\,\mathrm{u}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih massa isobarik $\Delta M = |M_1 - M_2|$. Untuk memisahkan isobar, daya pisah minimum yang diperlukan adalah $R_{\min} = M / \Delta M$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $M_{\mathrm{eksak}}$ masing-masing spesi dengan enam angka di belakang koma, cari $\Delta M$, lalu bandingkan terhadap spesifikasi resolusi analisator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Massa eksak $\mathrm{N_2} = 28{,}006148\,\mathrm{u}$ dan $\mathrm{CO} = 27{,}994915\,\mathrm{u}$, sehingga $\Delta M = 0{,}011233\,\mathrm{u}$ dan $R_{\min} = 28 / 0{,}011233 \approx 2493$. Latihan: hitung $\Delta M$ dan $R_{\min}$ untuk memisahkan $\mathrm{C_2H_4}$ ($28{,}031300\,\mathrm{u}$) dan $\mathrm{N_2}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Difokuskan pada analisis isobar molekul kecil hingga sedang dalam kimia analitik dan proteomik. Sumber: de Hoffmann & Stroobant (2007), Mass Spectrometry: Principles and Applications, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung menentukan pilihan analisator beresolusi tinggi (Bab 12 dan Bab 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai massa rata-rata tabel periodik untuk menentukan kebutuhan daya pisah isobar.</p>
  </details>

  <details>
  <summary><h3>C. Kesalahan massa relatif dalam ppm dan akurasi massa</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kesalahan massa absolut (mDa) dan relatif (ppm) serta menilai kesesuaian kandidat rumus molekul.</p>
  <h4>Poin bahasan</h4>
  <p>Akurasi massa menyatakan seberapa dekat nilai $m/z$ terukur terhadap nilai teoretisnya. Instrumen resolusi tinggi modern (Orbitrap, FT-ICR, Q-TOF) umumnya menuntut kesalahan di bawah $5\,\mathrm{ppm}$ (bahkan di bawah $1\,\mathrm{ppm}$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta m_{\mathrm{mDa}} = (m_{\mathrm{ukur}} - m_{\mathrm{teori}}) \times 1000$, dan $\varepsilon_{\mathrm{ppm}} = \frac{m_{\mathrm{ukur}} - m_{\mathrm{teori}}}{m_{\mathrm{teori}}} \times 10^6$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu perhitungkan massa elektron ($m_e = 0{,}000549\,\mathrm{u}$) saat menghitung $m_{\mathrm{teori}}$ ion bermuatan tunggal agar tidak terjadi bias sistematis pada massa kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika ion $[M+H]^+$ memiliki $m_{\mathrm{teori}} = 300{,}1594\,\mathrm{u}$ dan terukur $300{,}1603\,\mathrm{u}$, maka $\Delta m = +0{,}9\,\mathrm{mDa}$ dan $\varepsilon_{\mathrm{ppm}} = (0{,}0009/300{,}1594)\times 10^6 = +3{,}00\,\mathrm{ppm}$. Latihan: hitung galat mDa dan ppm bila $m_{\mathrm{ukur}} = 500{,}2490\,\mathrm{u}$ untuk $m_{\mathrm{teori}} = 500{,}2500\,\mathrm{u}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas definisi metrologi akurasi massa instrumen MS; prosedur kalibrasi internal lengkap dirinci pada Bab 19. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kriteria penyaringan rumus molekul (Bab 16) dan verifikasi peptida (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan massa elektron ($0{,}000549\,\mathrm{u}$) saat menghitung massa teoretis ion radikal $M^{+\bullet}$ pada $m/z$ rendah.</p>
  </details>

  <details>
  <summary><h3>D. Skala massa Kendrick dan analisis seri homolog</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah massa IUPAC ke skala massa Kendrick untuk mengelompokkan senyawa homolog.</p>
  <h4>Poin bahasan</h4>
  <p>Massa Kendrick menetapkan $\mathrm{CH_2} = 14{,}00000\,\mathrm{u}$ tepat sehingga seluruh anggota seri homolog $\mathrm{CH_2}$ memiliki defek massa Kendrick ($KMD$) identik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$KM = M_{\mathrm{IUPAC}} \times \frac{14{,}00000}{14{,}01565}$ dan $KMD = KM_{\mathrm{nominal}} - KM$, di mana $KM_{\mathrm{nominal}}$ adalah pembulatan ke bilangan bulat terdekat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversikan daftar puncak spektrum kompleks (minyak bumi, lipid, polimer) ke koordinat $(KM_{\mathrm{nominal}}, KMD)$, lalu identifikasi deret horizontal sebagai seri homolog berulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $\mathrm{C_4H_{10}}$ ($M_{\mathrm{IUPAC}} = 58{,}07825\,\mathrm{u}$): $KM = 58{,}07825 \times (14{,}00000/14{,}01565) = 58{,}01339$, sehingga $KMD = 58 - 58{,}01339 = -0{,}01339$. Latihan: hitung $KM$ dan $KMD$ untuk $\mathrm{C_5H_{12}}$ ($72{,}09390\,\mathrm{u}$) dan bandingkan hasilnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada skala standar berbasis $\mathrm{CH_2}$ untuk molekul organik kompleks; tidak mengulas perangkat lunak pengolahan data berpemilik. Sumber: Dass (2007), Fundamentals of Contemporary Mass Spectrometry.</p>
  <h4>Keterkaitan</h4>
  <p>Bermanfaat dalam pemetaan spektrum resolusi ultra-tinggi dari Orbitrap dan FT-ICR (Bab 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan faktor skala $\mathrm{CH_2}$ pada polimer etilen oksida tanpa menyesuaikan basis satuan berulang $\mathrm{C_2H_4O}$.</p>
  </details>

  <details>
  <summary><h3>E. Pengaruh massa elektron dan ionisasi berlipat terhadap akurasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengkoreksi perhitungan massa teoretis untuk ion radikal, ion protonasi, serta ion bermuatan ganda.</p>
  <h4>Poin bahasan</h4>
  <p>Kehilangan satu elektron mengurangi massa sebesar $0{,}000549\,\mathrm{u}$. Pada massa $m/z\,200$, mengabaikan massa elektron memicu galat $+2{,}74\,\mathrm{ppm}$ yang dapat melebihi batas toleransi instrumen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $[M]^{z+}$ radikal: $m/z = (M_{\mathrm{mono}} - z m_e)/z$. Untuk $[M+zH]^{z+}$: $m/z = (M_{\mathrm{mono}} + z(m_H - m_e))/z$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan jenis ion terlebih dahulu (radikal vs aduk genap-elektron), pilih persamaan koreksi elektron yang sesuai, lalu bandingkan nilai hasil dengan spektrum kalibrasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk benzena $\mathrm{C_6H_6}$ ($M_{\mathrm{mono}} = 78{,}046950\,\mathrm{u}$), ion $M^{+\bullet}$ berada di $78{,}046950 - 0{,}000549 = 78{,}046401\,\mathrm{u}$, berbeda $7{,}03\,\mathrm{ppm}$ dari massa netral. Latihan: hitung $m/z$ tepat untuk ion $[M+2H]^{2+}$ dari molekul bermassa $1000{,}5000\,\mathrm{u}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menegaskan ketepatan perhitungan teoretis ion dalam spektrometri massa resolusi tinggi. Sumber: Skoog et al. (2022), Fundamentals of Analytical Chemistry, Ed. 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan analisis massa isotop (Bab 16) dan identifikasi prekursor proteomik (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan massa atom hidrogen ($1{,}007825\,\mathrm{u}$) bukan massa proton ($1{,}007276\,\mathrm{u}$) saat menghitung $[M+H]^+$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Daya Pisah, Resolusi, dan Lebar Puncak Spektrometri Massa</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan konvensi pengukuran resolusi MS (FWHM dan lembah 10%) serta dampaknya terhadap bentuk puncak dan kecepatan pindai.</p>

  <details>
  <summary><h3>A. Definisi daya pisah (resolving power) dan resolusi berdasarkan FWHM</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung daya pisah instrumen menggunakan definisi lebar puncak pada setengah maksimum (FWHM).</p>
  <h4>Poin bahasan</h4>
  <p>Daya pisah ($RP$ atau $R$) mengukur ketajaman puncak tunggal pada $m/z$ tertentu. Definisi modern IUPAC untuk Orbitrap, TOF, dan quadrupole menggunakan lebar puncak pada ketinggian $50\%$ ($FWHM$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R_{\mathrm{FWHM}} = \frac{m}{\Delta m_{50\%}}$, dengan $\Delta m_{50\%}$ adalah lebar puncak pada separuh tinggi maksimum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur puncak tunggal yang simetris dan tidak jenuh, tentukan posisi puncak $m$ serta batas kiri-kanan pada $50\%$ tinggi puncak, hitung $\Delta m_{50\%}$, lalu bagi $m$ dengan nilai tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $m/z = 500{,}000$ dengan lebar puncak setengah tinggi $\Delta m_{50\%} = 0{,}0080\,\mathrm{u}$, maka $R_{\mathrm{FWHM}} = 500{,}000 / 0{,}0080 = 62\,500$. Latihan: hitung $R_{\mathrm{FWHM}}$ bila puncak di $m/z = 200{,}0$ memiliki $\Delta m_{50\%} = 0{,}0020\,\mathrm{u}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Difokuskan pada definisi IUPAC terkini; spesifikasi pindai instrumen tiap vendor tidak dirinci. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi ukuran perbandingan utama antar analisator pada Bab 10–14.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan langsung nilai $R_{\mathrm{FWHM}}$ satu instrumen dengan nilai $R_{10\%\,\mathrm{valley}}$ instrumen lain tanpa konversi.</p>
  </details>

  <details>
  <summary><h3>B. Konvensi lembah 10% dan konversi praktis antar definisi resolusi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan definisi lembah 10% (10% valley) dari FWHM serta melakukan konversi perkiraan pada puncak Gaussian.</p>
  <h4>Poin bahasan</h4>
  <p>Analisator sektor magnetik tradisional menggunakan definisi dua puncak sama tinggi yang dipisahkan lembah setinggi $10\%$ dari tinggi puncak. Untuk puncak Gaussian murni, lebar di $5\%$ tinggi setara $2{,}08$ kali $FWHM$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada puncak Gaussian identik: $R_{10\%\,\mathrm{valley}} \approx \frac{1}{2{,}08} R_{\mathrm{FWHM}} \approx 0{,}48\,R_{\mathrm{FWHM}}$ (aturan praktis $\approx 0{,}5$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah puncak berbentuk Gaussian atau Lorentzian sebelum mengonversi definisi resolusi agar perbandingan spesifikasi tidak bias.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah Orbitrap mencantumkan $R_{\mathrm{FWHM}} = 120\,000$ pada $m/z = 200$, nilai setara lembah $10\%$ perkiraannya adalah $120\,000 \times 0{,}48 \approx 57\,600$. Latihan: perkirakan $R_{\mathrm{FWHM}}$ setara untuk instrumen sektor dengan spesifikasi $R_{10\%} = 10\,000$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup konversi matematis puncak Gaussian ideal; puncak ber-ekor akibat kejenuhan muatan dibahas di Bab 13 dan Bab 14. Sumber: de Hoffmann & Stroobant (2007), Mass Spectrometry: Principles and Applications, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis perbandingan sektor magnetik (Bab 10) dan FT-ICR/Orbitrap (Bab 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $R_{\mathrm{FWHM}}$ sama nilainya dengan $R_{10\%}$, sehingga melebih-lebihkan kapasitas pisah puncak hingga dua kali lipat.</p>
  </details>

  <details>
  <summary><h3>C. Ketergantungan daya pisah terhadap m/z pada tiap analisator</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan profil perubahan resolusi terhadap kenaikan m/z pada quadrupole, TOF, Orbitrap, dan FT-ICR.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap analisator memiliki hukum fisika unik: quadrupole menjaga $\Delta m$ konstan ($R \propto m$), TOF ideal menjaga $R$ hampir konstan, Orbitrap memiliki $R \propto 1/\sqrt{m/z}$, dan FT-ICR memiliki $R \propto 1/(m/z)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada waktu transien tetap $T$: $R_{\mathrm{Orbitrap}} \propto T / \sqrt{m/z}$ dan $R_{\mathrm{FT-ICR}} \propto T B_0 / (m/z)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu catat nilai $m/z$ acuan ketika mengutip spesifikasi resolusi instrumen (misalnya $R = 60\,000$ pada $m/z = 200$ untuk Orbitrap).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika Orbitrap memiliki $R = 120\,000$ pada $m/z = 200$, maka pada $m/z = 800$ resolusinya turun menjadi $120\,000 \times \sqrt{200/800} = 60\,000$. Latihan: hitung resolusi FT-ICR di $m/z = 1000$ jika pada $m/z = 400$ tercatat $R = 250\,000$ dengan transien sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas hukum penskalaan teoretis ideal tiap analisator; keterbatasan elektronika dan kevakuman dibahas terpisah. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan pilihan analisator untuk molekul kecil vs protein utuh pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira spesifikasi resolusi di $m/z = 200$ tetap berlaku penuh saat menganalisis ion protein pada $m/z = 1600$.</p>
  </details>

  <details>
  <summary><h3>D. Kompromi antara daya pisah, transmisi ion, dan waktu akuisisi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan trade-off fisika antara peningkatan resolusi dengan penurunan sensitivitas atau kecepatan pindai.</p>
  <h4>Poin bahasan</h4>
  <p>Pada instrumen berbasis transien (Orbitrap/FT-ICR), menaikkan resolusi dua kali lipat menuntut waktu akuisisi dua kali lebih lama. Pada quadrupole dan sektor magnetik, mempersempit celah atau jendela $\Delta m$ menurunkan jumlah ion yang lolos ke detektor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk FT-ICR/Orbitrap: $R \propto T_{\mathrm{transien}}$, sehingga laju pindai $f_{\mathrm{scan}} \approx 1 / (T_{\mathrm{transien}} + T_{\mathrm{overhead}})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah titik data minimum per puncak masuk (biasanya $10\text{–}15$ titik) guna menetapkan batas atas waktu akuisisi tiap pindaian tanpa mengorbankan kuantifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika transien dinaikkan dari $128\,\mathrm{ms}$ menjadi $512\,\mathrm{ms}$, resolusi Orbitrap meningkat $4\times$, tetapi laju pindai turun dari sekitar $6{,}5\,\mathrm{Hz}$ menjadi $1{,}8\,\mathrm{Hz}$ (dengan overhead $25\,\mathrm{ms}$). Latihan: hitung laju pindai maksimum jika $T_{\mathrm{transien}} = 256\,\mathrm{ms}$ dan overhead $30\,\mathrm{ms}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas kompromi akuisisi sinyal di sisi MS; optimasi lebar puncak kromatografi di depan MS dirinci pada Buku 01 dan Buku 02. Sumber: Dass (2007), Fundamentals of Contemporary Mass Spectrometry.</p>
  <h4>Keterkaitan</h4>
  <p>Krusial saat menyusun metode proteomik berkecepatan tinggi (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengatur resolusi maksimum pada seluruh eksperimen tanpa menyadari berkurangnya titik sampel pada puncak analit sempit.</p>
  </details>

  <details>
  <summary><h3>E. Mode profil (profile mode) dibandingkan mode sentroid (centroid mode)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih antara perekaman spektrum profil lengkap dan sentroid untuk efisiensi penyimpanan serta verifikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Mode profil merekam kurva intensitas kontinu pada banyak titik $m/z$ per puncak, sehingga memungkinkan pemeriksaan bahu isobarik dan asimetri. Mode sentroid mereduksi tiap puncak menjadi satu pasangan $(m/z, I)$ tunggal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Reduksi ukuran data mode sentroid sering mencapai $10\times\text{–}50\times$ lebih kecil dibandingkan mode profil untuk pindaian beresolusi tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan mode profil saat diagnostik instrumen, optimasi resolusi, dan penalaan bentuk puncak; gunakan mode sentroid untuk penyimpanan pustaka massal dan pencarian basis data proteomik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu pindaian profil berukuran $4{,}2\,\mathrm{MB}$ terkompresi menjadi $0{,}14\,\mathrm{MB}$ pada mode sentroid, maka rasio kompresi mencapai $30\times$. Latihan: hitung total ruang simpan $1000$ pindaian profil vs sentroid jika tiap profil $3{,}0\,\mathrm{MB}$ dan sentroid $0{,}12\,\mathrm{MB}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada struktur representasi data spektral; format file spesifik vendor tidak diuraikan. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung memengaruhi pemrosesan spektrum pada detektor (Bab 15) dan pencarian basis data (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Merekam hanya mode sentroid saat memecahkan masalah puncak ganda isobarik atau efek ruang-muatan sehingga bentuk puncak asli hilang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Sistem Vakum dan Pemasukan Sampel pada Spektrometer Massa</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas dasar mekanika vakum dan lintasan bebas rata-rata ion untuk menjaga stabilitas berkas ion di dalam analisator.</p>

  <details>
  <summary><h3>A. Lintasan bebas rata-rata dan kebutuhan tekanan kerja tiap analisator</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung lintasan bebas rata-rata gas residu serta mengaitkannya dengan kebutuhan vakum analisator.</p>
  <h4>Poin bahasan</h4>
  <p>Ion harus menempuh jarak dari sumber hingga detektor tanpa bertumbukan acak dengan molekul gas latar. Orbitrap dan FT-ICR membutuhkan vakum ultra-tinggi ($10^{-10}\text{–}10^{-9}\,\mathrm{mbar}$), TOF dan sektor memerlukan vakum tinggi ($10^{-7}\text{–}10^{-6}\,\mathrm{mbar}$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan bebas rata-rata udara pada $298\,\mathrm{K}$: $\lambda \approx \frac{6{,}6 \times 10^{-3}}{P_{\mathrm{Pa}}}\,\mathrm{m}$ (atau $\lambda \approx \frac{6{,}6 \times 10^{-5}}{P_{\mathrm{mbar}}}\,\mathrm{m}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah tekanan terukur ke satuan Pascal ($1\,\mathrm{mbar} = 100\,\mathrm{Pa}$), hitung $\lambda$, dan pastikan $\lambda$ jauh melebihi panjang lintasan ion total instrumen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tekanan $1{,}0 \times 10^{-6}\,\mathrm{mbar}$ ($1{,}0 \times 10^{-4}\,\mathrm{Pa}$), $\lambda \approx 6{,}6 \times 10^{-3} / 10^{-4} = 66\,\mathrm{m}$, sangat aman bagi TOF berlintasan $2\,\mathrm{m}$. Latihan: hitung $\lambda$ pada tekanan $5{,}0 \times 10^{-5}\,\mathrm{mbar}$ dan nilai kelayakannya bagi lintasan $1{,}5\,\mathrm{m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas aspek vakum fundamental instrumen MS; pemeliharaan rutin ruang vakum dibahas singkat di Bab 19. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat operasi seluruh analisator massa (Bab 10–14).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan tekanan analisator naik akibat kebocoran kecil sehingga intensitas ion anjlok dan puncak mengalami pelebaran kolisional.</p>
  </details>

  <details>
  <summary><h3>B. Arsitektur pemompaan bertahap: pompa mekanik dan turbomolekuler</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami kerja sama pompa pendahulu (roughing pump) dan pompa vakum tinggi (turbomolekuler).</p>
  <h4>Poin bahasan</h4>
  <p>Pompa turbomolekuler tidak dapat membuang gas langsung ke tekanan atmosfer sehingga harus didukung pompa pendahulu (rotary vane atau scroll pump) pada tekanan buang sekitar $10^{-2}\text{–}1\,\mathrm{mbar}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kompresi pompa $K = P_{\mathrm{buang}} / P_{\mathrm{hisap}}$ menentukan tekanan akhir yang dapat dicapai sistem vakum bertingkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan menyalakan sistem: jalankan pompa pendahulu hingga tekanan mencapai ambang aman ($<10\,\mathrm{mbar}$), lalu aktifkan pompa turbomolekuler hingga kecepatan rotasi penuh tercapai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika pompa pendahulu menjaga tekanan buang $0{,}05\,\mathrm{mbar}$ dan pompa turbomolekuler memiliki rasio kompresi efektif $5 \times 10^5$, tekanan hisap teoretisnya sekitar $1{,}0 \times 10^{-7}\,\mathrm{mbar}$. Latihan: hitung rasio kompresi yang diperlukan jika tekanan buang $0{,}1\,\mathrm{mbar}$ dan target hisap $2 \times 10^{-8}\,\mathrm{mbar}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada prinsip vakum laboratorium umum; diagram perpipaan pabrik pembuat instrumen tidak dibahas. Sumber: de Hoffmann & Stroobant (2007), Mass Spectrometry: Principles and Applications, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan stabilitas sumber tekanan atmosfer seperti ESI (Bab 7) dan APCI (Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalakan tegangan tinggi sumber atau filamen EI saat tekanan ruang belum turun, sehingga memicu loncatan busur listrik.</p>
  </details>

  <details>
  <summary><h3>C. Pemompaan diferensial dari sumber tekanan atmosfer ke vakum tinggi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana antarmuka kapiler dan skimmer menurunkan tekanan secara bertahap.</p>
  <h4>Poin bahasan</h4>
  <p>Sumber ESI, APCI, dan APPI bekerja di tekanan atmosfer ($1013\,\mathrm{mbar}$), sedangkan analisator memerlukan $10^{-6}\text{–}10^{-10}\,\mathrm{mbar}$. Pemompaan diferensial memisahkan beberapa ruang melalui lubang kecil (orifice/skimmer).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aliran gas melalui lubang tajam mengikuti rezim tersedak (choked flow): $Q \propto P_{\mathrm{hulu}} A_{\mathrm{lubang}}$, sehingga tekanan tiap tahap turun bertingkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan ukuran lubang transfer kapiler dan kecepatan pompa tahap pertama cukup untuk menahan beban gas pengering tanpa menaikkan tekanan ruang analisator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penurunan dari $1000\,\mathrm{mbar}$ ke $1\,\mathrm{mbar}$ (tahap 1), $10^{-2}\,\mathrm{mbar}$ (tahap 2), dan $10^{-6}\,\mathrm{mbar}$ (tahap 3) menghasilkan faktor atenuasi total $10^9$. Latihan: hitung faktor penurunan tekanan tiap tahap jika tekanan berturut-turut $1013$, $2{,}0$, $4{,}0 \times 10^{-3}$, dan $8{,}0 \times 10^{-7}\,\mathrm{mbar}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup konsep antarmuka atmosfer-ke-vakum MS; geometri paten vendor spesifik tidak dirinci. Sumber: Dass (2007), Fundamentals of Contemporary Mass Spectrometry.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7–8 (sumber API) dengan analisator ion (Bab 11–14).</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup saluran gas pengering atau menyemprotkan pelarut berlebihan sehingga tahap pertama kewalahan dan sensitivitas turun drastis.</p>
  </details>

  <details>
  <summary><h3>D. Optika ion: lensa elektrostatik, skimmer, dan pemandu ion RF</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan cara memfokuskan dan mengarahkan berkas ion melewati gradien tekanan tanpa kehilangan transmisi.</p>
  <h4>Poin bahasan</h4>
  <p>Lensa elektrostatik mengarahkan ion menggunakan medan DC berdasarkan energi kinetik. Di zona tekanan menengah ($10^{-3}\text{–}1\,\mathrm{mbar}$), pemandu ion RF (quadrupole/hexapole/octapole) mengurung ion secara radial dengan efisiensi tinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju alir ion yang dipandu bergantung pada potensi efektif pseudopotensial $V^* \propto \frac{q^2 V_{\mathrm{RF}}^2}{m \omega^2 r_0^2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Optimasi tegangan DC lensa dan amplitudo RF secara bertahap (auto-tune atau manual) sambil memantau sinyal kalibran pada rentang $m/z$ rendah, tengah, dan tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika massa ion dinaikkan $4\times$ pada frekuensi $\omega$ tetap, tegangan $V_{\mathrm{RF}}$ perlu dinaikkan $2\times$ agar potensi efektif pengurungan $V^*$ tetap sama. Latihan: berapa faktor perubahan $V^*$ jika $V_{\mathrm{RF}}$ dinaikkan $1{,}5\times$ pada massa dan frekuensi tetap?</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada konsep pemandu ion umum instrumen MS; rancangan mekanik detail tidak dibahas. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan optik menuju analisator quadrupole (Bab 11) dan perangkap ion (Bab 13).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengatur tegangan skimmer terlalu tinggi sehingga menyebabkan fragmentasi dini di sumber (in-source CID) yang tak diinginkan.</p>
  </details>

  <details>
  <summary><h3>E. Jenis pemasukan sampel non-kromatografis: infusi langsung dan probe padat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih antara infusi langsung syringe, probe pemasukan langsung (DIP), dan reservoir gas.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk sampel murni atau pengujian cepat tanpa pemisahan kromatografi, infusi langsung (ESI) maupun probe padat (EI/CI) memungkinkan pengenalan sampel langsung ke zona ionisasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju alir infusi ESI tipikal berkisar $1\text{–}20\,\mu\mathrm{L/min}$ (mikro-infusi), sedangkan nanoESI dapat beroperasi pada $10\text{–}500\,\mathrm{nL/min}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bilas jalur infusi dengan pelarut bersih hingga latar belakang bersih, atur laju alir stabil, dan pantau stabilitas TIC selama minimal $1\text{–}2\,\mathrm{menit}$ sebelum merata-ratakan spektrum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada konsentrasi $10\,\mu\mathrm{M}$ dan laju alir $5\,\mu\mathrm{L/min}$, konsumsi analit selama $2\,\mathrm{menit}$ hanya $10\times 10^{-6}\,\mathrm{mol/L} \times 10\times 10^{-6}\,\mathrm{L} = 100\,\mathrm{pmol}$. Latihan: hitung jumlah mol analit yang dikonsumsi pada infusi $1\,\mu\mathrm{M}$ selama $5\,\mathrm{menit}$ pada $200\,\mathrm{nL/min}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi pembahasan pada pemasukan sampel langsung MS; antarmuka GC-MS rinci dibahas di Buku 01. Sumber: Skoog et al. (2018), Principles of Instrumental Analysis, Ed. 7.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan dalam kalibrasi instrumen (Bab 19) dan penalaan sumber ion (Bab 5–8).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan larutan sampel terlalu pekat saat infusi langsung sehingga meninggalkan carryover berkepanjangan pada kapiler sumber.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Ionisasi Elektron (EI) dan Fragmentasi Molekul Fase Gas</h2></summary>
<p><strong>Catatan:</strong> Bab ini merupakan bab utama ber-6 subbab mengenai mekanisme ionisasi keras 70 eV, reproduksibilitas spektrum, dan aturan fragmentasi dasar.</p>

  <details>
  <summary><h3>A. Mekanisme tumbukan elektron 70 eV dan pembentukan ion radikal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip emisi termionik filamen dan pembentukan ion radikal $M^{+\bullet}$ pada energi elektron standar 70 eV.</p>
  <h4>Poin bahasan</h4>
  <p>Elektron yang dipancarkan filamen wolfram atau renium panas dipercepat melintasi potensial $70\,\mathrm{V}$ sehingga berinteraksi dengan molekul fase gas bertekanan rendah ($10^{-6}\text{–}10^{-5}\,\mathrm{mbar}$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$M + e^- (70\,\mathrm{eV}) \to M^{+\bullet} + 2e^-$. Energi ionisasi organik umumnya $7\text{–}12\,\mathrm{eV}$, sehingga $70\,\mathrm{eV}$ memberi kelebihan energi untuk fragmentasi yang konsisten.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jaga suhu sumber ion stabil ($200\text{–}250\,^\circ\mathrm{C}$), vakum tinggi, dan arus emisi terkendali agar rasio fragmen stabil terhadap waktu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika energi ionisasi suatu alkana adalah $10{,}5\,\mathrm{eV}$ dan elektron mentransfer energi total $15{,}5\,\mathrm{eV}$, sisa energi internal ion radikal sekitar $5{,}0\,\mathrm{eV}$ untuk memicu pemutusan ikatan ($\sim 3\text{–}4\,\mathrm{eV}$). Latihan: hitung selisih energi internal jika energi ionisasi $9{,}2\,\mathrm{eV}$ dan energi transfer $13{,}0\,\mathrm{eV}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada fisika sumber EI standar 70 eV; detail injeksi sampel GC tidak diuraikan (Buku 01). Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding utama ionisasi lembut CI (Bab 6) dan dasar perpustakaan spektrum.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira energi $70\,\mathrm{eV}$ seluruhnya diserap molekul, padahal sebagian besar hanya lewat atau dibawa kembali oleh elektron hamburan.</p>
  </details>

  <details>
  <summary><h3>B. Reproduksibilitas spektrum EI dan pencocokan pustaka referensi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan alasan mengapa spektrum EI 70 eV dapat dibandingkan lintas instrumen dan vendor melalui pustaka standar.</p>
  <h4>Poin bahasan</h4>
  <p>Pada energi elektron $70\,\mathrm{eV}$, penampang lintang ionisasi berada di daerah datar (plateau) sehingga variasi kecil tegangan elektron tidak mengubah pola fragmentasi secara drastis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor kemiripan kosinus (dot product) mengukur kecocokan vektor intensitas: $\cos \theta = \frac{\sum I_{1,i} I_{2,i}}{\sqrt{\sum I_{1,i}^2 \sum I_{2,i}^2}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalibrasi massa dan penyetelan rasio puncak acuan (seperti PFTBA di $m/z\,69, 219, 502$) sebelum melakukan pencocokan spektrum terhadap basis data.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk dua spektrum sederhana dengan vektor $(100, 50)$ dan $(98, 52)$: dot product ternormalisasi $\cos \theta = (9800+2600)/\sqrt{12500 \times 12308} \approx 0{,}9997$. Latihan: hitung skor kemiripan kosinus antara vektor $(100, 0)$ dan $(80, 60)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas konsep reproduksibilitas dan skor kemiripan pustaka EI; detail prosedur penelusuran basis data forensik diperluas di Bab 19. Sumber: McLafferty & Turecek (1993), Interpretation of Mass Spectra, Ed. 4.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan dalam identifikasi analit tidak dikenal pada toksikologi forensik (Bab 19).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan skor kecocokan pustaka tinggi tanpa memeriksa apakah ion molekuler dan urutan kehilangan netral masuk akal secara kimia.</p>
  </details>

  <details>
  <summary><h3>C. Pemutusan homolitik (alfa-cleavage) dan pemutusan heterolitik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan mekanisme pemutusan ikatan $\alpha$ oleh situs radikal dari pemutusan heterolitik oleh situs muatan.</p>
  <h4>Poin bahasan</h4>
  <p>Pemutusan alfa ($\alpha$-cleavage) dimulai oleh elektron tak berpasangan pada heteroatom (O, N, S) yang membentuk ikatan $\pi$ baru sambil melepas radikal bebas. Pemutusan heterolitik dipicu oleh muatan positif yang menarik sepasang elektron.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh $\alpha$-cleavage pada keton: $[R_1\text{-}C(=O)\text{-}R_2]^{+\bullet} \to R_1\text{-}C\equiv O^+ + R_2^\bullet$. Kehilangan radikal terbesar cenderung lebih disukai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi heteroatom dengan energi ionisasi terendah, tentukan lokasi radikal/muatan, uji kemungkinan pemutusan $\alpha$, dan bandingkan kestabilan radikal yang dilepas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 2-butanon ($M = 72$), pelepasan radikal etil ($29\,\mathrm{u}$) menghasilkan ion asilium $m/z\,43$ ($\mathrm{CH_3CO^+}$) jauh lebih kuat daripada pelepasan metil ($15\,\mathrm{u}$) ke $m/z\,57$. Latihan: prediksi dua puncak utama hasil $\alpha$-cleavage dari 3-pentanon ($M = 86$).</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup aturan mekanistik dasar pemutusan ikatan tunggal EI; reaksi tandem fase gas dibahas pada Bab 17. Sumber: McLafferty & Turecek (1993), Interpretation of Mass Spectra, Ed. 4.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi inti penafsiran spektrum EI untuk senyawa organik ber-heteroatom.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar pergerakan satu elektron dengan panah berkepala penuh, alih-alih panah kait ikan (fishhook arrow).</p>
  </details>

  <details>
  <summary><h3>D. Penataan ulang McLafferty pada senyawa karbonil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali syarat struktural dan memprediksi massa fragmen hasil penataan ulang McLafferty.</p>
  <h4>Poin bahasan</h4>
  <p>Penataan ulang McLafferty terjadi pada senyawa karbonil yang memiliki setidaknya satu atom hidrogen pada posisi $\gamma$. Proses transfer hidrogen melalui keadaan transisi siklik 6-anggota ini menghasilkan alkena netral dan ion radikal enol bermassa genap.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keton metil $\mathrm{CH_3COCH_2CH_2CH_2R}$ ($M$) melepas alkena $R\text{-}CH=CH_2$ dan menghasilkan ion enol $[\mathrm{CH_3C(OH)=CH_2}]^{+\bullet}$ pada $m/z = 58$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa keberadaan gugus karbonil dan atom H-$\gamma$; hitung massa alkena netral yang dilepas (genap), sehingga fragmen yang tersisa tetap memiliki $m/z$ genap (selisih genap dari $M$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 2-heksanon ($M = 100$), pelepasan propena ($42\,\mathrm{u}$) menghasilkan puncak McLafferty di $m/z = 100 - 42 = 58$. Latihan: prediksi $m/z$ ion McLafferty dari asam pentanoat ($M = 102$).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada penataan ulang McLafferty klasik senyawa karbonil alifatik; penataan ulang kompleks polisiklik tidak dibahas. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi aturan nitrogen dan paritas elektron pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan penataan ulang McLafferty pada butanon atau aseton yang tidak memiliki hidrogen pada posisi $\gamma$.</p>
  </details>

  <details>
  <summary><h3>E. Efek kation tropilium, asilium, dan iminium yang menstabilkan fragmen</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaitkan kestabilan resonansi atau aromatisitas ion fragmen terhadap tingginya puncak spektrum.</p>
  <h4>Poin bahasan</h4>
  <p>Senyawa aromatik tersubstitusi alkil sering menghasilkan puncak kuat di $m/z\,91$ (kation tropilium $\mathrm{C_7H_7^+}$). Eter dan amina alifatik masing-masing didominasi oleh seri oksonium ($31, 45, 59, \dots$) dan iminium ($30, 44, 58, \dots$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan tiap gugus $\mathrm{CH_2}$ menggeser seri fragmen sebesar $14\,\mathrm{u}$: seri alkil $m/z\,43, 57, 71$; seri asilium $m/z\,43, 57, 71$ (berbeda defek massa); seri fenil $m/z\,77$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan selisih $14\,\mathrm{u}$ antar puncak kuat untuk menentukan deret homolog fragmen dan periksa puncak diagnostik kunci ($m/z\,77, 91, 105$) guna memastikan cincin aromatik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu alkilbenzena memperlihatkan puncak kuat di $m/z\,91$ dan ion molekuler di $m/z\,134$, maka substituen tambahan setelah $\mathrm{C_7H_7}$ bermassa $134 - 91 = 43\,\mathrm{u}$ ($\mathrm{C_3H_7}$). Latihan: tentukan massa fragmen tersisa jika ion $m/z\,105$ berasal dari pemutusan $\alpha$ keton aromatik dengan $M = 134$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas fragmen diagnostik EI standar; tidak menggantikan verifikasi NMR atau IR. Sumber: de Hoffmann & Stroobant (2007), Mass Spectrometry: Principles and Applications, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat kemampuan identifikasi cepat senyawa forensik dan hidrokarbon aromatik (Bab 19).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan semua puncak $m/z\,43$ sebagai $\mathrm{C_3H_7^+}$ tanpa mempertimbangkan kemungkinan $\mathrm{CH_3CO^+}$ pada resolusi satuan.</p>
  </details>

  <details>
  <summary><h3>F. Optimasi parameter EI dan penanganan hilangnya puncak ion molekuler</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyesuaikan tegangan elektron, suhu sumber, dan waktu tinggal untuk mempertahankan informasi bobot molekul.</p>
  <h4>Poin bahasan</h4>
  <p>Sekitar $15\text{–}20\%$ senyawa organik tidak menampilkan puncak $M^{+\bullet}$ yang terukur jelas pada EI $70\,\mathrm{eV}$ akibat fragmentasi cepat (misalnya alkohol tersier, polinitro, ester bercabang panjang).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Menurunkan energi elektron dari $70\,\mathrm{eV}$ ke $15\text{–}20\,\mathrm{eV}$ mengurangi fragmentasi tetapi dapat menurunkan efisiensi ionisasi hingga faktor $10\times\text{–}50\times$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat $M^{+\bullet}$ hilang: periksa suhu sumber (turunkan bila terjadi dekomposisi termal), turunkan energi elektron sementara, atau beralih ke ionisasi lembut CI (Bab 6).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila intensitas $M^{+\bullet}$ pada $70\,\mathrm{eV}$ hanya $0{,}2\%$ dari base peak dan ambang deteksi latar $0{,}5\%$, puncak tersebut lenyap secara praktis. Latihan: jelaskan mengapa peralihan ke CI lebih unggul dibandingkan hanya menurunkan energi EI menjadi $12\,\mathrm{eV}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada strategi praktis di sisi sumber ion EI tanpa mengulas derivatisasi kimia GC (Buku 01). Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi langsung untuk mempelajari ionisasi kimia (Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan puncak $m/z$ tertinggi yang terlihat pasti merupakan $M^{+\bullet}$ padahal sering kali merupakan $[M-\mathrm{H_2O}]^{+\bullet}$ atau $[M-\mathrm{CH_3}]^+$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Ionisasi Kimia (CI) dan Pembentukan Ion Molekuler Lembut</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas ionisasi kimia bertekanan menengah yang memanfaatkan gas pereaksi untuk mempertahankan puncak bobot molekul utuh.</p>

  <details>
  <summary><h3>A. Prinsip ionisasi kimia dan perbedaan tekanan terhadap EI</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan peran gas pereaksi berlebih pada tekanan sekitar 1 mbar dalam mengubah energi ionisasi menjadi transfer proton lembut.</p>
  <h4>Poin bahasan</h4>
  <p>Dalam sumber CI, ruang ionisasi lebih tertutup agar tekanan gas pereaksi (metana, isobutana, atau amonia) mencapai sekitar $0{,}5\text{–}2\,\mathrm{mbar}$ dengan rasio $[R]/[M] \ge 10^3\text{–}10^4$. Elektron $100\text{–}200\,\mathrm{eV}$ mengionisasi gas pereaksi terlebih dahulu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk metana: $\mathrm{CH_4} + e^- \to \mathrm{CH_4^{+\bullet}} + 2e^-$, lalu $\mathrm{CH_4^{+\bullet}} + \mathrm{CH_4} \to \mathrm{CH_5^+} + \mathrm{CH_3^\bullet}$. Ion $\mathrm{CH_5^+}$ kemudian memprotonasi analit $M$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan aliran gas pereaksi stabil dan volume bukaan sumber rapat agar reaksi ion-molekul berlangsung sempurna sebelum ion keluar ke analisator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika tekanan gas pereaksi $1{,}0\,\mathrm{mbar}$ ($\sim 2{,}4 \times 10^{16}\,\mathrm{molekul/cm^3}$) dan tekanan parsial analit $1{,}0 \times 10^{-4}\,\mathrm{mbar}$, rasio tumbukan elektron terhadap gas pereaksi adalah $10\,000:1$. Latihan: hitung fraksi ionisasi langsung analit bila $[R]/[M] = 5000$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas fisika sumber CI klasik; ionisasi kimia tekanan atmosfer (APCI) diuraikan terpisah di Bab 8. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan erat dengan kelemahan fragmentasi berat pada EI (Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan aliran gas pereaksi terlalu rendah sehingga spektrum berubah menjadi campuran EI dan CI yang membingungkan.</p>
  </details>

  <details>
  <summary><h3>B. Peran afinitas proton dalam pemilihan gas pereaksi CI</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih antara metana, isobutana, dan amonia berdasarkan kesesuaian afinitas proton ($PA$) analit.</p>
  <h4>Poin bahasan</h4>
  <p>Transfer proton $BH^+ + M \to [M+H]^+ + B$ hanya berlangsung spontan (eksotermis) jika $PA(M) > PA(B)$. Semakin besar selisih $\Delta PA$, semakin banyak energi berlebih yang memicu fragmentasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai acuan $PA$: $\mathrm{CH_4} = 543{,}5\,\mathrm{kJ/mol}$, isobutana $\mathrm{C_4H_{10}} = 808\,\mathrm{kJ/mol}$, dan $\mathrm{NH_3} = 853{,}6\,\mathrm{kJ/mol}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih metana untuk ionisasi luas hampir semua molekul organik; pilih isobutana untuk meminimalkan fragmentasi; pilih amonia untuk selektivitas tinggi terhadap amina, amida, dan gula.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk amina alifatik dengan $PA = 910\,\mathrm{kJ/mol}$, penggunaan isobutana melepas energi berlebih $910 - 808 = 102\,\mathrm{kJ/mol}$, sedangkan amonia hanya $56{,}4\,\mathrm{kJ/mol}$ sehingga spektrum lebih bersih. Latihan: prediksi apakah transfer proton spontan terjadi untuk ester ($PA \approx 835\,\mathrm{kJ/mol}$) dengan gas pereaksi $\mathrm{NH_3}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada termodinamika fase gas CI positif; tidak membahas kinetika suhu tinggi khusus. Sumber: de Hoffmann & Stroobant (2007), Mass Spectrometry: Principles and Applications, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Prinsip afinitas proton ini kembali dipakai pada ESI (Bab 7) dan APCI (Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan amonia untuk molekul non-polar ber-afinitas proton rendah lalu mengira sampel tidak terelusi atau rusak.</p>
  </details>

  <details>
  <summary><h3>C. Ion aduk khas pada spektrum CI positif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi puncak aduk gas pereaksi seperti $[M+29]^+$ dan $[M+41]^+$ pada metana untuk memastikan massa molekul.</p>
  <h4>Poin bahasan</h4>
  <p>Selain $[M+H]^+$, gas pereaksi metana menghasilkan ion aduk karakteristik $[M+\mathrm{C_2H_5}]^+$ ($[M+29]^+$) dan $[M+\mathrm{C_3H_5}]^+$ ($[M+41]^+$). Isobutana dapat menghasilkan $[M+57]^+$, sedangkan amonia menghasilkan $[M+\mathrm{NH_4}]^+$ ($[M+18]^+$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola tiga serangkai pada CI metana: selisih puncak $M+1$, $M+29$, dan $M+41$ berturut-turut terpaut $+28\,\mathrm{u}$ dan $+40\,\mathrm{u}$ dari $[M+H]^+$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari pasangan puncak terpisah $+28\,\mathrm{u}$ dan $+40\,\mathrm{u}$ di wilayah $m/z$ atas; kurangi $1$ dari puncak pertama untuk mengonfirmasi bobot molekul netral $M$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika spektrum CI metana menunjukkan puncak di $m/z\,181$, $209$, dan $221$, selisih $209-181 = 28$ dan $221-181 = 40$ mengonfirmasi $M = 180\,\mathrm{u}$. Latihan: prediksi posisi tiga puncak khas CI metana dan satu puncak aduk utama CI amonia untuk senyawa bermassa $M = 240\,\mathrm{u}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup pola ion aduk gas pereaksi standar; pembentukan aduk natrium/kalium fase larutan dibahas di Bab 7. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Memudahkan verifikasi silang dengan puncak fragmen EI (Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap puncak $[M+29]^+$ sebagai impuritas etil atau puncak senyawa lain bermassa lebih tinggi.</p>
  </details>

  <details>
  <summary><h3>D. Ionisasi kimia negatif (NCI) dan tangkapan elektron (ECNI)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan sensitivitas luar biasa mode NCI untuk senyawa terhalogenasi, nitro, dan elektrofilik kuat.</p>
  <h4>Poin bahasan</h4>
  <p>Dalam ECNI, gas penyangga (metana/isobutana) memperlambat elektron sekunder menjadi elektron termal berenergi rendah ($<1\,\mathrm{eV}$). Molekul elektrofilik tinggi menangkap elektron tersebut dengan efisiensi hingga $100\text{–}1000\times$ lebih tinggi dibanding EI.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tangkapan non-disosiatif: $M + e^-_{\mathrm{termal}} \to M^{-\bullet}$; tangkapan disosiatif: $RX + e^-_{\mathrm{termal}} \to R^\bullet + X^-$ (misalnya $\mathrm{Cl}^-$ di $m/z\,35/37$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Optimasi tekanan gas moderator dan suhu sumber agar energi elektron turun ke rentang termal tanpa meningkatkan fragmentasi disosiatif berlebih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pestisida organoklorin pada konsentrasi $1\,\mathrm{pg/\mu L}$ sering memberi $S/N > 100$ dalam NCI dibandingkan $S/N < 5$ pada EI penuh. Latihan: prediksi apakah heksana atau lindana ($\mathrm{C_6H_6Cl_6}$) akan memberikan sinyal kuat pada mode ECNI dan jelaskan alasannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada prinsip ECNI sumber tertutup MS; detektor ECD kromatografi gas dibahas di Buku 01. Sumber: Dass (2007), Fundamentals of Contemporary Mass Spectrometry.</p>
  <h4>Keterkaitan</h4>
  <p>Krusial untuk analisis residu pestisida, bahan peledak nitro, dan forensik lingkungan (Bab 19).</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan suhu sumber terlalu tinggi pada ECNI sehingga menyebabkan dekomposisi disosiatif total menjadi ion halida tunggal non-spesifik.</p>
  </details>

  <details>
  <summary><h3>E. Strategi gabungan EI dan CI untuk elusidasi struktur lengkap</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memadukan informasi massa molekul dari CI dengan pola fragmentasi diagnostik dari EI.</p>
  <h4>Poin bahasan</h4>
  <p>Pendekatan komplementer menggunakan CI untuk mengunci massa molekul tepat ($[M+H]^+$, $[M-H]^-$) dan EI untuk memetakan gugus fungsi serta konektivitas kerangka karbon.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih $\Delta m = [M+H]^+_{\mathrm{CI}} - m_{\mathrm{frag,EI}}$ mengungkapkan massa total gugus netral yang hilang dalam proses fragmentasi EI.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan EI terlebih dahulu untuk identifikasi awal pustaka; jika puncak tertinggi meragukan atau tidak ada kecocokan tinggi, konfirmasi massa molekul dengan CI positif/negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Suatu ester tidak menunjukkan $M^{+\bullet}$ pada EI dan puncak tertingginya $m/z\,115$. Spektrum CI metana menampilkan puncak $m/z\,175, 203, 215$, menandakan $M = 174$ dan kehilangan $174 - 115 = 59\,\mathrm{u}$ ($\mathrm{COOCH_3}$). Latihan: hitung massa gugus yang hilang jika EI berhenti di $m/z\,101$ dan CI isobutana menampilkan $[M+H]^+ = 147$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyimpulkan alur kerja EI/CI untuk senyawa volatil; senyawa non-volatil polar dilanjutkan pada Bab 7–9. Sumber: McLafferty & Turecek (1993), Interpretation of Mass Spectra, Ed. 4.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan sebelum mempelajari ionisasi fase cair (ESI/APCI) pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan hanya satu mode ionisasi lembut CI lalu berharap dapat membedakan isomer posisi tanpa bantuan data fragmentasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Ionisasi Semprotan Elektro (ESI) untuk Molekul Polar dan Makromolekul</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme ionisasi tekanan atmosfer ESI, pembentukan ion bermuatan ganda, dan gejala penekanan ion.</p>

  <details>
  <summary><h3>A. Mekanisme pembentukan kerucut Taylor dan tetesan bermuatan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana tegangan tinggi menghasilkan kerucut Taylor, penguapan pelarut, dan batas Rayleigh.</p>
  <h4>Poin bahasan</h4>
  <p>Larutan analit dialirkan melalui kapiler bertegangan $2\text{–}5\,\mathrm{kV}$ terhadap pelat lawan. Medan listrik kuat menarik ion sejenis ke permukaan cairan membentuk kerucut Taylor yang memancarkan semprotan halus tetesan bermuatan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Muatan maksimum tetesan bulat sebelum pecah (ledakan Coulomb) mengikuti batas Rayleigh: $q_R = 8\pi \sqrt{\varepsilon_0 \gamma R^3}$, dengan $\gamma$ tegangan permukaan dan $R$ jejari tetesan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pelarut organik volatil (metanol atau asetonitril) bertegangan permukaan lebih rendah daripada air murni serta gas nebulisasi/pengering $\mathrm{N_2}$ panas agar desolvasi berjalan lancar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika jejari tetesan menyusut dari $1{,}0\,\mu\mathrm{m}$ menjadi $0{,}25\,\mu\mathrm{m}$ (faktor $1/4$) akibat evaporasi, batas muatan Rayleigh turun sebesar $(1/4)^{3/2} = 1/8$. Latihan: hitung rasio perubahan $q_R$ bila jejari tetesan mengecil dari $500\,\mathrm{nm}$ menjadi $100\,\mathrm{nm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas fisika electrospray fase larutan ke gas; optimasi pemisahan HPLC sebelumnya dibahas di Buku 02. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Berbeda secara mendasar dari mekanisme gas-fase APCI (Bab 8) dan desorpsi laser MALDI (Bab 9).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalirkan air $100\%$ pada laju tinggi dengan tegangan rendah sehingga tegangan permukaan tinggi menghambat semprotan stabil.</p>
  </details>

  <details>
  <summary><h3>B. Model residu bermuatan (CRM) dan model penguapan ion (IEM)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan mekanisme pelepasan ion untuk molekul kecil (IEM) dibandingkan makromolekul globular (CRM).</p>
  <h4>Poin bahasan</h4>
  <p>Pada Ion Evaporation Model (IEM), medan listrik di permukaan tetesan nano ($R < 10\,\mathrm{nm}$) cukup kuat untuk melontarkan ion kecil terdesolvasi langsung ke fase gas. Pada Charge Residue Model (CRM), tetesan menguap hingga tersisa satu makromolekul yang membawa muatan residu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran kritis transisi IEM ke CRM terletak di sekitar massa $5\text{–}10\,\mathrm{kDa}$; molekul kecil dan peptida pendek cenderung lewat IEM, sedangkan protein terlipat lewat CRM.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sesuaikan suhu kapiler transfer dan energi aktivasi kerucut (cone voltage) dengan jenis model: lembut untuk menjaga konformasi CRM protein asli, sedang untuk melepas aduk pelarut IEM.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Peptida bermassa $1{,}2\,\mathrm{kDa}$ berada di bawah ambang transisi $5\,\mathrm{kDa}$ ($1{,}2 / 5 = 0{,}24\times$) sehingga terionisasi dominan melalui IEM, sementara kompleks hemoglobin tetramer ($64\,\mathrm{kDa}$, yaitu $64 / 10 = 6{,}4\times$ di atas ambang atas) mengikuti mekanisme CRM. Latihan: prediksi model dominan bagi kafein ($194\,\mathrm{Da}$) dan antibodi monoklonal IgG ($150\,\mathrm{kDa}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada dua model klasik ionisasi ESI; tidak mengulas simulasi dinamika molekuler atomistik. Sumber: de Hoffmann & Stroobant (2007), Mass Spectrometry: Principles and Applications, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari analisis protein utuh dan native MS pada aplikasi proteomik (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan suhu sumber terlalu tinggi untuk analisis protein natif sehingga protein terdenaturasi sebelum deteksi.</p>
  </details>

  <details>
  <summary><h3>C. Distribusi muatan ganda (charge-state envelope) dan dekonvolusi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung massa molekul rata-rata protein dari sepasang puncak muatan ganda bersebelahan pada spektrum ESI.</p>
  <h4>Poin bahasan</h4>
  <p>Makromolekul seperti peptida dan protein memiliki banyak situs protonasi sehingga membentuk amplop puncak $[M+zH]^{z+}$. Hal ini menurunkan posisi $m/z$ protein $50\,\mathrm{kDa}$ ke rentang kerja quadrupole atau Orbitrap ($m/z\,500\text{–}2500$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua puncak berurutan $m_1$ (muatan $z$) dan $m_2$ (muatan $z-1$ dengan $m_2 > m_1$): $z = \frac{m_2 - m_H}{m_2 - m_1}$, dan massa netral $M = z(m_1 - m_H)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi dua puncak dominan bersebelahan dalam amplop, substitusikan nilai $m/z$ ke persamaan $z$ (bulatkan ke bilangan bulat terdekat), lalu hitung rerata $M$ dari beberapa pasangan puncak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua puncak protein terukur pada $m_1 = 941{,}8$ dan $m_2 = 1046{,}3$: $z = (1046{,}3 - 1{,}0)/(1046{,}3 - 941{,}8) = 1045{,}3 / 104{,}5 \approx 10$. Maka $M = 10(941{,}8 - 1{,}0) = 9408\,\mathrm{Da}$. Latihan: hitung $z$ dan $M$ bila pasangan puncak berada di $m_1 = 1001{,}0$ dan $m_2 = 1112{,}1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada perhitungan aljabar dekonvolusi manual dua puncak; algoritma dekonvolusi otomatis entropi maksimum tidak diuraikan. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat hitung wajib pada karakterisasi protein dan peptida (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira puncak-puncak amplop bermuatan ganda pada protein murni sebagai campuran beberapa pengotor berbeda bobot molekul.</p>
  </details>

  <details>
  <summary><h3>D. Ionisasi semprotan nano (nanoESI) dan toleransi matriks garam</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keunggulan laju alir nanoliter per menit pada nanoESI dalam menurunkan penekanan ion.</p>
  <h4>Poin bahasan</h4>
  <p>Jarum nanoESI berujung kapiler sempit ($1\text{–}5\,\mu\mathrm{m}$) bekerja pada laju alir $10\text{–}500\,\mathrm{nL/min}$ sehingga membentuk tetesan awal jauh lebih kecil ($<200\,\mathrm{nm}$) tanpa bantuan gas nebulisasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena volume tetesan awal $\sim 10^3\times$ lebih kecil, jumlah garam non-volatil per tetesan jauh berkurang sebelum mencapai batas Rayleigh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan emitter nanoESI terkalibrasi, tegangan semprot lebih rendah ($0{,}8\text{–}1{,}8\,\mathrm{kV}$), dan jarak dekat terhadap lubang transfer MS untuk efisiensi transfer ion hingga puluhan persen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika ESI konvensional membutuhkan $20\,\mu\mathrm{L}$ sampel untuk pembacaan $2\,\mathrm{menit}$ pada $10\,\mu\mathrm{L/min}$, nanoESI pada $200\,\mathrm{nL/min}$ hanya memakai $0{,}4\,\mu\mathrm{L}$ ($50\times$ lebih hemat). Latihan: berapa lama waktu analisis yang tersedia dari $1\,\mu\mathrm{L}$ sampel pada laju nanoESI $100\,\mathrm{nL/min}$?</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup prinsip fisis nanoESI; teknik pengemasan kolom nanoLC tidak dibahas (Buku 02). Sumber: Dass (2007), Fundamentals of Contemporary Mass Spectrometry.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan standar emas dalam proteomik bottom-up berkapasitas tinggi (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang tegangan $4\text{–}5\,\mathrm{kV}$ pada ujung nanoESI sehingga memicu pelepasan korona dan merusak ujung emitter.</p>
  </details>

  <details>
  <summary><h3>E. Penekanan ion (ion suppression), pembentukan aduk logam, dan efek matriks</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi dan mengendalikan penurunan sinyal ESI akibat ko-elusi garam, surfaktan, atau matriks biologis.</p>
  <h4>Poin bahasan</h4>
  <p>ESI merupakan detektor sensitif konsentrasi yang rentan terhadap kompetisi muatan di permukaan tetesan. Garam non-volatil (fosfat, sulfat), surfaktan (PEG, SDS), serta fosfolipid menurunkan efisiensi desolvasi analit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Efek matriks ($ME$) kuantitatif: $ME(\%) = \left(\frac{A_{\mathrm{matriks}}}{A_{\mathrm{pelarut}}} - 1\right) \times 100\%$; nilai negatif menandakan penekanan ion.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti buffer non-volatil (fosfat/Tris) dengan buffer volatil (amonium format/asetat), minimalkan surfaktan, dan gunakan standar internal berlabel isotop stabil (SIL-IS) saat kuantifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika luas puncak standar murni dalam pelarut adalah $100\,000$ dan dalam ekstrak plasma pasca-ekstraksi turun menjadi $62\,000$, maka $ME = (62000/100000 - 1)\times 100\% = -38\%$ (penekanan ion $38\%$). Latihan: hitung nilai $ME$ bila sinyal dalam matriks menjadi $112\,000$ dibandingkan standar $100\,000$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pengendalian efek matriks di sisi sumber ion ESI; protokol SPE laboratorium penuh tidak diuraikan. Sumber: Skoog et al. (2018), Principles of Instrumental Analysis, Ed. 7.</p>
  <h4>Keterkaitan</h4>
  <p>Kritis bagi akurasi kuantifikasi forensik dan klinis (Bab 19).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan buffer natrium fosfat untuk elusi langsung ke ESI yang menyumbat kapiler dan menghasilkan aduk $[M+Na]^+$ dominan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Ionisasi Kimia Tekanan Atmosfer (APCI) dan Fotoionisasi (APPI)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas dua sumber ionisasi tekanan atmosfer komplementer bagi senyawa kurang polar hingga non-polar.</p>

  <details>
  <summary><h3>A. Mekanisme APCI: penguapan termal, pelepasan korona, dan reaksi fase gas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan urutan pembentukan ion pada APCI mulai dari nebulisasi panas hingga pelepasan korona.</p>
  <h4>Poin bahasan</h4>
  <p>Berbeda dengan ESI, APCI menguapkan seluruh larutan analit dan pelarut menjadi gas di dalam penguap keramik panas ($300\text{–}500\,^\circ\mathrm{C}$). Jarum pelepasan korona ($3\text{–}6\,\mathrm{kV}$, arus $2\text{–}5\,\mu\mathrm{A}$) mengionisasi molekul pelarut yang selanjutnya memprotonasi analit di fase gas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk air/metanol di udara: $\mathrm{N_2^{+\bullet}} \to \mathrm{H_2O^{+\bullet}} \to \mathrm{H_3O^+(H_2O)_n}$, diikuti transfer proton $\mathrm{H_3O^+} + M \to [M+H]^+ + \mathrm{H_2O}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sesuaikan suhu vaporizer dengan kestabilan termal analit: cukup tinggi untuk menguapkan pelarut dan analit tanpa memicu pirolisis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada laju alir cair $1{,}0\,\mathrm{mL/min}$ ($1000\,\mu\mathrm{L/min}$), APCI menangani beban pelarut $100\times$ lebih besar daripada mikro-ESI ($10\,\mu\mathrm{L/min}$), dengan rentang optimal $0{,}2\text{–}2{,}0\,\mathrm{mL/min}$. Latihan: bandingkan jumlah ion aduk bermuatan ganda khas yang terbentuk pada APCI dibandingkan ESI untuk molekul $M = 350\,\mathrm{Da}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada mekanisme sumber APCI tekanan atmosfer; perbandingan rinci terhadap CI vakum menengah merujuk ke Bab 6. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi ESI (Bab 7) untuk rentang polaritas sedang hingga rendah.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan protein atau senyawa termolabil ke APCI bersuhu $450\,^\circ\mathrm{C}$ sehingga terdegradasi sebelum terionisasi.</p>
  </details>

  <details>
  <summary><h3>B. Perbandingan jendela kerja polaritas dan bobot molekul ESI vs APCI</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih secara tepat antara ESI dan APCI berdasarkan sifat fisikokimia analit.</p>
  <h4>Poin bahasan</h4>
  <p>ESI unggul untuk molekul sangat polar, ionik, termolabil, serta makromolekul (hingga $>100\,\mathrm{kDa}$). APCI unggul untuk molekul kecil ($<1500\,\mathrm{Da}$), netral hingga agak non-polar, dan lebih tahan terhadap garam buffer.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan praktis: analit bermassa $<1500\,\mathrm{Da}$ dengan $\log P > 2$ dan stabil secara termal sering memberikan sinyal lebih bersih pada APCI.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan diagram peta polaritas-massa: jika analit memiliki gugus ionik permanen atau massa di atas $2\,\mathrm{kDa}$ pilih ESI; jika berupa steroid, vitamin larut lemak, atau lipid netral pilih APCI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Vitamin D3 ($M = 384{,}6\,\mathrm{Da}$, yaitu $384{,}6/1500 = 25{,}6\%$ dari batas atas massa APCI; sangat hidrofobik) menghasilkan ion $[M+H]^+$ di $m/z = 385{,}6$ dan kolesterol ($386{,}7\,\mathrm{Da}$) menghasilkan $[M+H-\mathrm{H_2O}]^+$ di $m/z = 369{,}7$ dengan lebih sensitif pada APCI dibanding ESI. Latihan: tentukan sumber pilihan antara ESI dan APCI untuk (a) insulin ($5{,}8\,\mathrm{kDa}$) dan (b) bisfenol A netral.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyajikan panduan pemilihan sumber berdasarkan literatur standar tanpa membahas konfigurasi duospray paten. Sumber: de Hoffmann & Stroobant (2007), Mass Spectrometry: Principles and Applications, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Memandu desain metode analisis pada toksikologi forensik (Bab 19).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan ESI secara bawaan untuk seluruh sampel tanpa menguji apakah analit non-polar memberi sinyal jauh lebih kuat di APCI.</p>
  </details>

  <details>
  <summary><h3>C. Prinsip fotoionisasi tekanan atmosfer (APPI) dan lampu UV krypton</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana foton VUV $10{,}0\text{–}10{,}6\,\mathrm{eV}$ mengionisasi senyawa aromatik dan non-polar tanpa pelepasan korona.</p>
  <h4>Poin bahasan</h4>
  <p>APPI mengganti jarum korona dengan lampu lucutan kripton yang memancarkan foton ultraviolet vakum berenergi $10{,}0\,\mathrm{eV}$ dan $10{,}6\,\mathrm{eV}$. Ionisasi langsung terjadi jika energi ionisasi analit $IE(M) < 10{,}6\,\mathrm{eV}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fotoionisasi langsung: $M + h\nu (10{,}6\,\mathrm{eV}) \to M^{+\bullet} + e^-$. Sebagian besar pelarut umum (air $12{,}6\,\mathrm{eV}$, metanol $10{,}8\,\mathrm{eV}$, asetonitril $12{,}2\,\mathrm{eV}$) tidak terionisasi sehingga derau latar sangat rendah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan jendela $\mathrm{MgF_2}$ lampu UV bersih dari kerak karbon dan periksa kesesuaian nilai $IE$ analit terhadap energi foton $10{,}6\,\mathrm{eV}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Antrasena memiliki $IE = 7{,}44\,\mathrm{eV}$ sehingga terionisasi langsung oleh foton $10{,}0\,\mathrm{eV}$ dengan kelebihan energi $2{,}56\,\mathrm{eV}$, sedangkan air ($12{,}6\,\mathrm{eV}$) tetap netral. Latihan: tentukan apakah naftalena ($IE = 8{,}14\,\mathrm{eV}$) dan metana ($IE = 12{,}6\,\mathrm{eV}$) dapat terionisasi langsung oleh lampu kripton.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup fisika sumber APPI standar; penggunaan lampu xenon atau argon khusus tidak diuraikan. Sumber: Dass (2007), Fundamentals of Contemporary Mass Spectrometry.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pelengkap penting untuk PAH dan hidrokarbon aromatik yang sulit terionisasi di ESI maupun APCI.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan kotoran atau endapan pelarut melapisi jendela lampu UV sehingga fluks foton anjlok secara diam-diam.</p>
  </details>

  <details>
  <summary><h3>D. Penggunaan dopan pada APPI untuk meningkatkan efisiensi ionisasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mekanisme transfer muatan dan transfer proton berbantuan dopan (toluena atau aseton).</p>
  <h4>Poin bahasan</h4>
  <p>Penambahan aliran kecil dopan aromatik (toluena, $IE = 8{,}83\,\mathrm{eV}$, atau anisol/aseton) pada konsentrasi tinggi menghasilkan kation radikal dopan $D^{+\bullet}$ dalam jumlah besar yang kemudian mentransfer muatan atau proton ke analit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Transfer muatan: $D^{+\bullet} + M \to D + M^{+\bullet}$ (spontan bila $IE(M) < IE(D)$). Transfer proton: $D^{+\bullet} + S \to [D-H]^\bullet + [S+H]^+$, lalu $[S+H]^+ + M \to [M+H]^+ + S$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan dopan $5\text{–}10\%$ dari laju alir utama melalui tee pasca-kolom; pilih toluena untuk PAH non-polar dan aseton untuk molekul ber-afinitas proton sedang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika laju alir fase gerak $200\,\mu\mathrm{L/min}$ dan dopan toluena diinjeksikan $20\,\mu\mathrm{L/min}$, rasio aliran dopan adalah $20/(200+20) = 9{,}1\%$. Latihan: hitung fraksi laju alir dopan jika digunakan $15\,\mu\mathrm{L/min}$ aseton ke aliran $300\,\mu\mathrm{L/min}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Difokuskan pada peran dopan kimia dalam meningkatkan rendemen ion APPI; aspek keselamatan penanganan pelarut mudah terbakar diasumsikan mengikuti SOP laboratorium. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan identifikasi ion radikal vs ion protonasi pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan bahwa APPI berdopan dapat menghasilkan campuran $M^{+\bullet}$ dan $[M+H]^+$ secara bersamaan sehingga menyulitkan identifikasi massa nominal.</p>
  </details>

  <details>
  <summary><h3>E. Efek matriks dan toleransi garam pada APCI/APPI dibandingkan ESI</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi ketahanan sinyal APCI dan APPI terhadap penekanan ion matriks kompleks.</p>
  <h4>Poin bahasan</h4>
  <p>Karena ionisasi APCI/APPI terjadi di fase gas pasca-penguapan (bukan di permukaan tetesan elektrostatik), kedua metode jauh lebih tahan terhadap penekanan ion akibat fosfolipid dan garam dibandingkan ESI.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sampel serum atau minyak mentah, pengurangan rasio sinyal karena efek matriks pada APCI sering kali berada di bawah $15\%$, berbanding $30\text{–}70\%$ pada ESI.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika validasi ESI menunjukkan penekanan ion parah akibat matriks biologis atau petrokimia, lakukan uji silang metode APCI atau APPI sebelum merombak preparasi sampel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila luas puncak analit di matriks pada ESI turun dari $100\,000$ menjadi $45\,000$ ($ME = -55\%$) namun di APCI tercatat $92\,000$ dari $100\,000$ ($ME = -8\%$), APCI memberi presisi matriks jauh lebih baik. Latihan: hitung selisih besaran mutlak efek matriks antara kedua sumber tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada evaluasi komparatif efek matriks di tingkat sumber ion; metode statistik validasi lengkap dibahas pada Bab 19. Sumber: Skoog et al. (2018), Principles of Instrumental Analysis, Ed. 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pertimbangan praktis penting untuk analisis forensik dan lingkungan (Bab 19).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap APCI/APPI sepenuhnya kebal terhadap efek matriks, padahal pengotor menguap dalam jumlah berlebih tetap dapat berkompetisi dalam reaksi transfer proton.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Desorpsi/Ionisasi Laser Berbantuan Matriks (MALDI)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme desorpsi laser lembut untuk makromolekul padat serta pemilihan matriks yang tepat.</p>

  <details>
  <summary><h3>A. Mekanisme desorpsi dan ionisasi laser berdenyut dalam kristal matriks</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan peran matriks organik dalam menyerap energi foton laser UV dan mentransfer proton ke analit.</p>
  <h4>Poin bahasan</h4>
  <p>Analit diko-kristalisasi bersama matriks penyerap UV berlebih (rasio molar matriks:analit sekitar $10^3\text{–}10^5:1$). Pulsa laser pendek ($\mathrm{N_2}$ $337\,\mathrm{nm}$ atau Nd:YAG $355\,\mathrm{nm}$, durasi $1\text{–}10\,\mathrm{ns}$) mengablasi plume gas panas berisi matriks dan analit utuh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerapatan energi laser (fluence) dijaga sedikit di atas ambang desorpsi (tipikal $100\text{–}500\,\mathrm{J/m^2}$) agar ionisasi efektif tanpa fragmentasi termal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Campurkan larutan analit dan matriks di atas pelat target logam, keringkan merata hingga terbentuk kristal homogen, lalu tembakkan pulsa laser sambil mencari titik produktif (sweet spot).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika energi pulsa laser $10\,\mu\mathrm{J}$ difokuskan pada bercak melingkar berluas $1{,}0 \times 10^{-7}\,\mathrm{m^2}$ (diameter $\sim 357\,\mu\mathrm{m}$), maka fluence sebesar $10\times 10^{-6}/10^{-7} = 100\,\mathrm{J/m^2}$. Latihan: hitung fluence jika energi dinaikkan menjadi $25\,\mu\mathrm{J}$ pada luas bercak yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas fisika MALDI UV klasik; MALDI inframerah dan pencitraan jaringan resolusi tinggi dibatasi pada gambaran umum. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Secara alami dipasangkan dengan analisator waktu terbang berdenyut (TOF, Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan daya laser terlalu tinggi sehingga matriks dan analit mengalami fragmentasi masif dan resolusi puncak merosot.</p>
  </details>

  <details>
  <summary><h3>B. Pemilihan matriks MALDI untuk peptida, protein, lipid, dan polimer</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih matriks standar seperti CHCA, SA, dan DHB sesuai kelas molekul target.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga matriks klasik paling luas: asam $\alpha$-siano-4-hidroksisinamat (CHCA) untuk peptida ($<5\,\mathrm{kDa}$), asam sinapinat (SA) untuk protein utuh ($>10\,\mathrm{kDa}$), dan asam 2,5-dihidroksibenzoat (DHB) untuk glikan, lipid, serta polimer sintetis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio molar matriks terhadap analit umumnya $1000:1$ hingga $10\,000:1$; kelebihan matriks mengisolasi molekul analit agar tidak saling beragregasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Larutkan matriks hingga konsentrasi jenuh atau standar ($10\text{–}20\,\mathrm{mg/mL}$) dalam campuran air/asetonitril dengan asam trifluoroasetat (TFA) $0{,}1\%$ untuk membantu protonasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menganalisis peptida $1500\,\mathrm{Da}$ pada konsentrasi $1\,\mu\mathrm{M}$ dalam volume $1\,\mu\mathrm{L}$ ($1\,\mathrm{pmol}$), larutan CHCA $10\,\mathrm{mg/mL}$ ($BM = 189{,}2\,\mathrm{g/mol}$, sekitar $53\,\mathrm{mM}$) memberi rasio molar matriks:analit $53\,000:1$. Latihan: hitung rasio molar jika menggunakan DHB ($BM = 154{,}1\,\mathrm{g/mol}$) pada $10\,\mathrm{mg/mL}$ untuk analit $5\,\mu\mathrm{M}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pemilihan matriks UV umum; sintesis matriks nanopartikel anorganik (SALDI) tidak dibahas. Sumber: de Hoffmann & Stroobant (2007), Mass Spectrometry: Principles and Applications, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Relevan langsung dengan pemetaan peptida pada proteomik (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan matriks CHCA untuk protein besar $80\,\mathrm{kDa}$ alih-alih asam sinapinat sehingga sinyal ion utuh sangat lemah.</p>
  </details>

  <details>
  <summary><h3>C. Dominasi ion bermuatan tunggal dan perbandingan terhadap ESI</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa MALDI menghasilkan puncak $[M+H]^+$ dominan dan kemudahan membaca spektrum campuran.</p>
  <h4>Poin bahasan</h4>
  <p>Berbeda dengan ESI yang menghasilkan amplop bermuatan ganda panjang, MALDI terutama memproduksi ion bermuatan tunggal ($[M+H]^+$). Hal ini mempermudah pembacaan langsung bobot molekul dalam campuran peptida kompleks (PMF).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk protein $M = 15\,000\,\mathrm{Da}$, MALDI menampilkannya di $m/z \approx 15\,001$ ($z=1$), dengan puncak minor $z=2$ di $m/z \approx 7501$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih MALDI saat menganalisis campuran kompleks sederhana secara cepat, sampel toleran garam sedang, atau polimer; pilih ESI saat memerlukan pemisahan LC daring dan fragmentasi MS/MS sangat efisien.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk protein tunggal bermassa $10\,000\,\mathrm{Da}$, MALDI menghasilkan satu puncak utama di $m/z = 10\,001$ ($z=1$) dan puncak minor di $m/z = 5001$ ($z=2$); akibatnya campuran 3 protein hanya menghasilkan 3 puncak utama di MALDI dibandingkan $30+$ puncak ($>10$ keadaan muatan per protein) pada ESI. Latihan: tentukan posisi $m/z$ puncak $z=1$ dan $z=2$ MALDI untuk sitokrom c bermassa rata-rata $12\,360\,\mathrm{Da}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membandingkan karakteristik ionisasi MALDI terhadap ESI secara fungsional; rincian ESI dibahas di Bab 7. Sumber: Dass (2007), Fundamentals of Contemporary Mass Spectrometry.</p>
  <h4>Keterkaitan</h4>
  <p>Mempermudah strategi identifikasi protein melalui Peptide Mass Fingerprinting (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan rentang deteksi MALDI-TOF pada $m/z\,100\text{–}400$ bersih tanpa gangguan puncak klaster ion matriks.</p>
  </details>

  <details>
  <summary><h3>D. Gangguan puncak matriks pada massa rendah dan teknik bebas matriks</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali puncak latar belakang matriks di bawah m/z 500 serta metode meminimalkannya.</p>
  <h4>Poin bahasan</h4>
  <p>Klaster matriks organik terionisasi (monomer, dimer, aduk alkali, dan fragmen) mendominasi daerah $m/z < 500\text{–}700$. Hal ini membatasi penggunaan MALDI konvensional bagi metabolit kecil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk CHCA ($M = 189\,\mathrm{Da}$), puncak interferensi tipikal mencakup $m/z\,190$ ($[M+H]^+$), $m/z\,172$ ($[M+H-\mathrm{H_2O}]^+$), dan $m/z\,379$ ($[2M+H]^+$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan defleksi ion massa rendah (low-mass gate) saat menganalisis makromolekul agar detektor tidak jenuh oleh ion matriks, atau gunakan matriks berat/permukaan terstruktur untuk molekul kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika matriks DHB ($M = 154\,\mathrm{Da}$) membentuk ion dimer terprotonasi $[2M+H]^+$ dan aduk $[2M+Na]^+$, puncak pengganggu muncul di $m/z = 309$ dan $m/z = 331$. Latihan: prediksi posisi $[M+H]^+$ dan $[2M+H]^+$ dari asam sinapinat ($M = 224\,\mathrm{Da}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas interferensi matriks UV konvensional; optimasi fabrikasi cip silikon DIOS tidak dirinci. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Penting dalam pengamanan detektor MCP agar tidak cepat mengalami degradasi (Bab 15).</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan puncak latar $m/z\,379$ pada spektrum peptida CHCA sebagai peptida sampel yang tidak dikenal.</p>
  </details>

  <details>
  <summary><h3>E. Toleransi garam dan strategi persiapan target MALDI (dried droplet)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menangani keberadaan garam/buffer dalam sampel MALDI menggunakan metode preparasi yang tepat.</p>
  <h4>Poin bahasan</h4>
  <p>MALDI secara alami lebih toleran terhadap garam dan detergen rendah dibanding ESI, namun konsentrasi NaCl atau urea berlebih tetap mengacaukan kristalisasi dan membentuk seri aduk $[M+Na]^+$ atau $[M+K]^+$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Adanya $\mathrm{Na^+}$ menggeser puncak sebesar $+21{,}982\,\mathrm{u}$ relatif terhadap $[M+H]^+$, sedangkan $\mathrm{K^+}$ menggeser sebesar $+37{,}956\,\mathrm{u}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pencucian singkat kristal pada pelat target dengan air dingin asam (cold water wash), atau lakukan desalt cepat menggunakan ujung pipet berisi fase C18 sebelum meneteskan matriks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Suatu peptida dengan $[M+H]^+ = 1200{,}62\,\mathrm{u}$ akan memunculkan puncak aduk natrium di $1200{,}62 + 21{,}98 = 1222{,}60\,\mathrm{u}$ dan kalium di $1238{,}58\,\mathrm{u}$. Latihan: hitung posisi aduk $[M+Na]^+$ dan $[M+K]^+$ bila $[M+H]^+$ terukur di $m/z\,1542{,}78$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada penanganan sampel dasar MALDI metode dried droplet dan thin-layer; pencitraan MS jaringan tidak dibahas. Sumber: Skoog et al. (2018), Principles of Instrumental Analysis, Ed. 7.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung keberhasilan eksperimen proteomik MALDI (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan keberadaan aduk $[M+Na]^+$ dan $[M+K]^+$ yang terlewat sehingga massa teoretis tergeser puluhan dalton.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Analisator Massa Sektor Magnetik dan Fokus Ganda</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan dasar pemisahan ion berdasarkan momentum dan energi kinetik pada instrumen sektor magnetik klasik.</p>

  <details>
  <summary><h3>A. Persamaan gerak ion dalam medan magnet seragam dan pemilihan m/z</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan hubungan antara rasio m/z, tegangan percepatan, kekuatan medan magnet, dan jejari lintasan.</p>
  <h4>Poin bahasan</h4>
  <p>Ion bermuatan $q = ze$ dipercepat melalui tegangan $V$ sehingga memperoleh energi kinetik $E_k = zeV = \frac{1}{2}mv^2$. Saat memasuki medan magnet tegak lurus $B$, gaya Lorentz membelokkan ion pada lintasan melingkar berjejari $r$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Menyamakan gaya Lorentz dan sentripetal menghasilkan persamaan dasar sektor magnetik: $\frac{m}{z} = \frac{B^2 r^2 e}{2V}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memindai spektrum $m/z$ pada jejari celah kolektor $r$ tetap, pindai besar medan magnet $B$ (magnetic scan) atau turunkan tegangan percepatan $V$ (voltage scan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah ion pada $m/z = 100$ melewati celah pada $B = 0{,}50\,\mathrm{T}$ dengan $V$ dan $r$ tetap, maka untuk melewatkan $m/z = 400$ medan magnet harus dinaikkan menjadi $B = 0{,}50\sqrt{400/100} = 1{,}00\,\mathrm{T}$. Latihan: hitung tegangan $V$ baru agar $m/z = 200$ terdeteksi pada $B$ tetap bila $m/z = 100$ terdeteksi pada $V = 4000\,\mathrm{V}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada fisika dasar analisator sektor magnetik; teknik pindai terhubung (linked scan) dijelaskan singkat di subbab D. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan kontras fisik terhadap pemisahan listrik murni pada quadrupole (Bab 11) dan TOF (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sektor magnetik memisahkan ion semata berdasarkan massa, padahal ia bertindak sebagai pemisah momentum ($mv$).</p>
  </details>

  <details>
  <summary><h3>B. Sektor elektrostatik (ESA) dan fungsi fokus energi kinetik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa sektor magnetik tunggal terbatas resolusinya akibat sebaran energi awal ion.</p>
  <h4>Poin bahasan</h4>
  <p>Ion yang keluar dari sumber memiliki sedikit sebaran energi kinetik ($\Delta E$). Sektor elektrostatik (ESA) terdiri atas dua pelat lengkung bertegangan berlawanan yang menyeleksi ion berdasarkan rasio energi kinetik terhadap muatan ($E_k/z$) tanpa bergantung pada massa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jejari lintasan dalam medan listrik radial $E$: $r_e = \frac{2V}{E} = \frac{mv^2}{zeE}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan celah sempit setelah ESA untuk menyaring ion yang memiliki energi terlalu tinggi atau rendah sebelum memasuki analisator magnet.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk tegangan percepatan $V = 8000\,\mathrm{V}$ dan jejari ESA $r_e = 0{,}25\,\mathrm{m}$, kuat medan listrik radial yang diperlukan adalah $E = 2(8000)/0{,}25 = 64\,000\,\mathrm{V/m}$. Latihan: hitung jejari $r_e$ bila $V = 5000\,\mathrm{V}$ dan $E = 50\,000\,\mathrm{V/m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup fungsi dispersi energi ESA; desain geometri ion-optik tingkat lanjut tidak diuraikan. Sumber: de Hoffmann & Stroobant (2007), Mass Spectrometry: Principles and Applications, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi komponen esensial konfigurasi fokus ganda (subbab C).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ESA mampu memisahkan dua spesi berbeda massa yang memiliki energi kinetik sama.</p>
  </details>

  <details>
  <summary><h3>C. Geometri fokus ganda Nier-Johnson dan Mattauch-Herzog</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan konfigurasi sektor listrik dan magnet untuk memperoleh resolusi tinggi dan pemfokusan simultan.</p>
  <h4>Poin bahasan</h4>
  <p>Menggabungkan ESA dan sektor magnetik sehingga dispersi energi saling meniadakan menghasilkan instrumen fokus ganda ($R_{10\%}$ dapat mencapai $50\,000\text{–}100\,000$). Geometri Nier-Johnson memfokuskan satu $m/z$ pada celah kolektor; Mattauch-Herzog memfokuskan semua $m/z$ pada satu bidang datar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fokus ganda dicapai bila sudut defleksi dan panjang lintasan ESA-magnet memenuhi kondisi kompensasi dispersi kecepatan dan dispersi sudut secara simultan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih geometri Nier-Johnson terbalik (BE) untuk eksperimen pemindaian massa beresolusi tinggi dan MIKE; pilih Mattauch-Herzog untuk detektor array simultan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu instrumen sektor tunggal terbatas pada $R_{10\%} = 2000$ akibat sebaran energi $0{,}1\%$, penambahan ESA dengan fokus ganda meningkatkan resolusi operasional di atas $R_{10\%} = 20\,000$ pada celah setara. Latihan: sebutkan perbedaan utama bidang fokus antara geometri Nier-Johnson dan Mattauch-Herzog.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada dua geometri fokus ganda klasik; tidak membahas instrumen multi-kolektor isotop rasio (IRMS). Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan dasar historis pengukuran massa akurat sebelum era Orbitrap dan FT-ICR (Bab 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan bahwa peningkatan resolusi dengan mempersempit celah sumber/kolektor di sektor magnetik akan menurunkan transmisi ion secara drastis.</p>
  </details>

  <details>
  <summary><h3>D. Kecepatan pindai, histeresis magnet, dan ion metastabil (MIKE)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keterbatasan kecepatan pindai akibat induktansi magnet serta fenomena peluruhan ion metastabil.</p>
  <h4>Poin bahasan</h4>
  <p>Berbeda dengan quadrupole atau TOF, perubahan kuat medan magnet $B$ dibatasi oleh arus pusar dan histeresis inti besi sehingga waktu pindai berkisar $0{,}5\text{–}2\,\mathrm{detik/dekade}$. Ion yang pecah di ruang bebas medan membentuk puncak metastabil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Posisi puncak semu ion metastabil $m^*$ dari transisi $m_1^+ \to m_2^+ + (m_1-m_2)$ terukur pada $m^* = \frac{m_2^2}{m_1}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan magnet terlaminasi untuk menekan histeresis saat pindai cepat; amati puncak lebar metastabil untuk mengonfirmasi hubungan induk-anak secara langsung tanpa sel tumbukan tambahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika ion induk $m_1 = 120$ terurai menjadi fragmen $m_2 = 90$ di daerah bebas medan pertama, puncak metastabil muncul di $m^* = 90^2 / 120 = 67{,}5$. Latihan: hitung posisi $m^*$ untuk transisi metastabil dari $m_1 = 180$ menuju $m_2 = 135$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup konsep dasar histeresis dan MIKE; rincian eksperimen linked scan B/E tidak diperdalam. Sumber: Dass (2007), Fundamentals of Contemporary Mass Spectrometry.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi cikal bakal analisis tandem modern (Bab 11 dan Bab 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira puncak metastabil yang melebar di nilai $m/z$ pecahan non-bulat merupakan artefak derau elektronik.</p>
  </details>

  <details>
  <summary><h3>E. Kelebihan dan keterbatasan sektor magnetik dibandingkan instrumen modern</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kapan sektor magnetik masih dipertahankan untuk analisis spesifik (misalnya dioksin/furan).</p>
  <h4>Poin bahasan</h4>
  <p>Instrumen sektor magnetik unggul dalam stabilitas kuantitatif jangka panjang, presisi rasio isotop, dan ketiadaan batas muatan ruang (space charge) seperti pada perangkap ion. Kekurangannya meliputi ukuran besar, biaya tinggi, dan kecepatan pindai lambat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pemantauan ion terpilih (SIM) dengan fokus ganda ($R_{10\%} = 10\,000$), sensitivitas sektor magnetik mencapai batas deteksi femtogram untuk dioksin (TCDD).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertimbangkan alternatif modern (GC-MS/MS tripel quadrupole atau HRMS Orbitrap) kecuali standar regulasi spesifik mewajibkan sektor fokus ganda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk memisahkan $2{,}3{,}7{,}8$-TCDD ($321{,}8936\,\mathrm{u}$) dari interferensi isobar ($321{,}9250\,\mathrm{u}$), $\Delta M = 0{,}0314\,\mathrm{u}$ sehingga dibutuhkan $R \ge 321{,}9 / 0{,}0314 \approx 10\,252$. Latihan: hitung daya pisah minimum jika dua isobar pada $m/z\,400$ terpaut $0{,}020\,\mathrm{u}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Memberikan penilaian objektif perbandingan teknologi; rincian metode ekstraksi dioksin tidak dibahas. Sumber: Skoog et al. (2018), Principles of Instrumental Analysis, Ed. 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca membandingkan sektor magnetik dengan quadrupole (Bab 11) dan Orbitrap/FT-ICR (Bab 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sektor magnetik sudah usang sepenuhnya padahal masih menjadi instrumen rujukan regulasi pada beberapa analisis residu ultra-kelumit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Analisator Quadrupole Tunggal dan Tripel Quadrupole (MS/MS)</h2></summary>
<p><strong>Catatan:</strong> Bab ini merupakan bab utama ber-6 subbab tentang filter massa stabilitas Mathieu serta arsitektur kuantifikasi emas tripel quadrupole.</p>

  <details>
  <summary><h3>A. Geometri empat batang dan persamaan stabilitas Mathieu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana kombinasi tegangan DC ($U$) dan RF ($V\cos\omega t$) menyaring satu nilai m/z stabil.</p>
  <h4>Poin bahasan</h4>
  <p>Analisator quadrupole tersusun atas empat batang logam sejajar berpasangan yang diberi potensial $+[U + V\cos(\omega t)]$ dan $-[U + V\cos(\omega t)]$. Hanya ion dengan lintasan stabil pada sumbu $x$ dan $y$ sekaligus yang lolos ke detektor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter tak-berdimensi Mathieu: $a = \frac{8zeU}{m r_0^2 \omega^2}$ dan $q = \frac{4zeV}{m r_0^2 \omega^2}$, dengan rasio garis kerja $a/q = 2U/V$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pindai nilai $U$ dan $V$ secara serentak sambil menjaga rasio $U/V$ konstan (sedikit di bawah $0{,}1678$) agar puncak puncak Mathieu terpotong rapi dengan lebar puncak konstan ($\Delta m \approx 0{,}7\,\mathrm{u}$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada puncak daerah stabilitas pertama ($a = 0{,}237$, $q = 0{,}706$), rasio tegangan teoritis adalah $U/V = a/(2q) = 0{,}237/1{,}412 \approx 0{,}1678$. Latihan: hitung nilai $a$ bila $q = 0{,}706$ dan instrumen disetel pada $U/V = 0{,}165$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas teori stabilitas Mathieu dasar untuk batang hiperbolik ideal; koreksi efek tepi (fringing field) hanya disebutkan secara konseptual. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar mekanika gelombang RF ini juga diterapkan pada pemandu ion (Bab 4) dan perangkap ion (Bab 13).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira quadrupole memisahkan ion dalam ruang seperti magnet; quadrupole adalah filter massa sekuensial berdasarkan kestabilan lintasan.</p>
  </details>

  <details>
  <summary><h3>B. Mode pindai penuh (Full Scan) dibandingkan pemantauan ion terpilih (SIM)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung peningkatan sensitivitas siklus tugas (duty cycle) pada mode SIM dibandingkan Full Scan.</p>
  <h4>Poin bahasan</h4>
  <p>Pada mode Full Scan, quadrupole melewatkan satu $m/z$ tiap saat sehingga sebagian besar ion lain hilang mengenai batang. Mode SIM mengunci $U$ dan $V$ hanya pada beberapa $m/z$ diagnostik sehingga meningkatkan waktu pengamatan analit drastis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Duty cycle per $m/z$ pada pindai: $DC_{\mathrm{scan}} \approx \frac{\Delta m}{m_{\mathrm{akhir}} - m_{\mathrm{awal}}}$; pada SIM dengan $n$ ion: $DC_{\mathrm{SIM}} \approx \frac{1}{n}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Full Scan untuk penapisan awal senyawa tak dikenal dan SIM untuk kuantifikasi rutin analit target dengan matriks bersih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memindai rentang $m/z\,50\text{–}550$ (lebar $500\,\mathrm{u}$) dengan jendela $1\,\mathrm{u}$ memberi duty cycle $0{,}2\%$, sedangkan SIM untuk 4 ion memberi $25\%$ ($125\times$ lebih lama). Latihan: hitung rasio peningkatan waktu observasi bila beralih dari Full Scan $m/z\,100\text{–}700$ ke SIM 3 ion.</p>
  <h4>Batas Cakupan</h4>
  <p>Difokuskan pada logika akuisisi quadrupole tunggal; peningkatan selektivitas tandem dibahas pada subbab C–E. Sumber: de Hoffmann & Stroobant (2007), Mass Spectrometry: Principles and Applications, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Relevan terhadap parameter waktu dwell dan titik per puncak pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan SIM tunggal pada matriks biologis kotor tanpa mempertimbangkan ko-elusi isobar ber-massa nominal sama.</p>
  </details>

  <details>
  <summary><h3>C. Arsitektur tripel quadrupole (QqQ) dan fungsi sel tumbukan (q2)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan peran Q1 sebagai filter prekursor, q2 sebagai sel tumbukan RF-saja, dan Q3 sebagai filter produk.</p>
  <h4>Poin bahasan</h4>
  <p>Tripel quadrupole menghubungkan tiga quadrupole secara seri: Q1 menyeleksi ion prekursor, q2 beroperasi dalam mode RF-saja ($U=0$) berisi gas inert ($\mathrm{N_2}$ atau $\mathrm{Ar}$, tekanan $\sim 10^{-3}\,\mathrm{mbar}$) untuk fragmentasi CID, dan Q3 menyeleksi ion produk.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena $U=0$ pada q2, parameter $a=0$ sehingga seluruh rentang massa ion fragmen terperangkap secara radial dan tertransmisi menuju Q3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Optimasi energi tumbukan (CE) yang dinyatakan dalam voltase selisih potensial antara Q1 dan q2 (tipikal $10\text{–}50\,\mathrm{eV}$) agar rasio transisi prekursor ke produk optimal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika Q1 bermuatan $+5\,\mathrm{V}$ dan sel tumbukan q2 berada di $-25\,\mathrm{V}$, ion bermuatan tunggal ($z=1$) mengalami energi tumbukan laboratorium $E_{\mathrm{lab}} = 30\,\mathrm{eV}$. Latihan: hitung $E_{\mathrm{lab}}$ untuk ion bermuatan ganda ($z=2$) pada selisih tegangan yang sama ($30\,\mathrm{V}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada arsitektur QqQ konvensional; fisika energi pusat massa CID diperdalam pada Bab 17. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi perangkat utama untuk kuantifikasi forensik dan klinis (Bab 19).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan tekanan gas tumbukan nol atau terlalu rendah sehingga prekursor meluncur utuh ke Q3 tanpa terfragmentasi.</p>
  </details>

  <details>
  <summary><h3>D. Empat mode pindai utama QqQ: Product, Precursor, Neutral Loss, dan SRM/MRM</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih mode pindai MS/MS yang paling tepat sesuai tujuan identifikasi atau kuantifikasi.</p>
  <h4>Poin bahasan</h4>
  <p>QqQ mendukung empat mode utama: Product Ion Scan (Q1 tetap, Q3 pindai) untuk elusidasi struktur; Precursor Ion Scan (Q1 pindai, Q3 tetap) untuk mendeteksi gugus fungsi umum; Neutral Loss Scan (Q1 dan Q3 pindai serentak dengan selisih $\Delta m$ tetap); serta SRM/MRM (Q1 dan Q3 tetap) untuk kuantifikasi ultra-selektif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada Neutral Loss Scan untuk kehilangan air ($18\,\mathrm{u}$), posisi filter dijaga agar $m_{Q1}(t) - m_{Q3}(t) = 18$ sepanjang pindaian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan minimal dua transisi MRM per analit: satu transisi quantifier (paling intens) dan satu atau lebih transisi qualifier dengan rasio ion (ion ratio) terverifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pindai fosfatidilkolin dengan ion produk khas fosfokolin di $m/z\,184$, mode Precursor Ion Scan mengatur Q3 tetap di $184$ sembari memindai Q1 pada $m/z\,600\text{–}900$. Latihan: tentukan pengaturan Q1 dan Q3 untuk Neutral Loss Scan kehilangan $\mathrm{CO_2}$ ($44\,\mathrm{u}$) pada rentang prekursor $200\text{–}500$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup empat mode klasik MS/MS berbasis ruang (tandem in space); perbandingan MS$^n$ dalam waktu dibahas di Bab 13. Sumber: de Hoffmann & Stroobant (2007), Mass Spectrometry: Principles and Applications, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tulang punggung aplikasi skrining obat dan proteomik terarah (Bab 18 dan Bab 19).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memantau satu transisi MRM tunggal sehingga positif palsu akibat interferensi isobarik di matriks tidak terdeteksi.</p>
  </details>

  <details>
  <summary><h3>E. Optimasi waktu dwell, penjadwalan MRM, dan siklus pindai</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung waktu siklus total dan memastikan minimal 12–15 titik data per puncak analit.</p>
  <h4>Poin bahasan</h4>
  <p>Waktu siklus ($T_{\mathrm{cycle}}$) adalah jumlah seluruh waktu dwell ditambah waktu tunda peralihan (inter-channel delay/pause) semua transisi MRM yang dipantau dalam satu jendela.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$T_{\mathrm{cycle}} = \sum_{i=1}^{N} (t_{\mathrm{dwell},i} + t_{\mathrm{pause}})$. Jumlah titik per puncak $n_{\mathrm{pts}} = W_{\mathrm{puncak}} / T_{\mathrm{cycle}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aktifkan penjadwalan MRM berdasarkan jendela waktu retensi (scheduled MRM) sehingga instrumen hanya memantau transisi analit yang sedang terelusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan 40 transisi MRM bertime dwell $10\,\mathrm{ms}$ dan jeda $2\,\mathrm{ms}$, $T_{\mathrm{cycle}} = 40 \times 12\,\mathrm{ms} = 480\,\mathrm{ms}$. Pada lebar puncak $6\,\mathrm{s}$, jumlah titik adalah $6 / 0{,}48 = 12{,}5$ titik. Latihan: hitung $T_{\mathrm{cycle}}$ dan jumlah titik pada lebar puncak $5\,\mathrm{s}$ jika ada 50 transisi dengan dwell $15\,\mathrm{ms}$ dan jeda $3\,\mathrm{ms}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada optimasi penjadwalan MS/MS QqQ; optimasi lebar puncak kromatografi di depan MS dibahas di Buku 01 dan 02. Sumber: Dass (2007), Fundamentals of Contemporary Mass Spectrometry.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin keakuratan integrasi luas puncak pada kuantifikasi rutin (Bab 19).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan ratusan transisi MRM tanpa penjadwalan sehingga waktu siklus membengkak dan puncak analit sempit terpotong atau meleset.</p>
  </details>

  <details>
  <summary><h3>F. Resolusi satuan, keterbatasan massa akurat, dan kontaminasi batang quadrupole</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali batasan intrinsik resolusi quadrupole serta dampak endapan pengotor pada sensitivitas.</p>
  <h4>Poin bahasan</h4>
  <p>Quadrupole standar bekerja pada resolusi satuan ($\Delta m \approx 0{,}7\,\mathrm{u}$). Meskipun ada versi triple-quad ber-resolusi diperketat ($\Delta m \approx 0{,}3\text{–}0{,}4\,\mathrm{u}$), ia tetap tidak dapat menggantikan Orbitrap/TOF untuk penentuan rumus molekul unsur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengotor dielektrik yang menempel pada batang dapat mengalami pengisian muatan elektrostatik (charging) sehingga menurunkan transmisi dan merusak bentuk puncak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pembersihan berkala sumber ion dan pra-filter (pre-filter), serta pantau hasil auto-tune (lebar puncak dan rasio sensitivitas) menggunakan larutan kalibrasi PPG atau reserpin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $m/z\,500$ dengan resolusi satuan $\Delta m = 0{,}7\,\mathrm{u}$, daya pisahnya hanya $R = 500/0{,}7 \approx 714$, tidak cukup untuk memisahkan isobar $\Delta M = 0{,}03\,\mathrm{u}$ ($R_{\min} \approx 16\,667$). Latihan: hitung daya pisah maksimum quadrupole satuan pada $m/z\,280$ dan $m/z\,1000$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup bahasan analisator quadrupole sebelum beralih ke TOF resolusi tinggi (Bab 12). Sumber: Skoog et al. (2018), Principles of Instrumental Analysis, Ed. 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan perlunya analisator beresolusi tinggi (Bab 12 dan Bab 14) untuk elusidasi struktur.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan QqQ untuk mengonfirmasi rumus molekul senyawa tak dikenal padahal ia hanya mengukur massa nominal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Analisator Waktu Terbang (TOF) dan Reflektron</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pemisahan ion berdasarkan waktu tempuh ruang bebas medan, akselerasi ortogonal, dan kompensasi energi oleh reflektron.</p>

  <details>
  <summary><h3>A. Persamaan dasar waktu terbang dan hubungan terhadap akar kuadrat m/z</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan hubungan waktu tempuh ion terhadap m/z, panjang tabung terbang, dan tegangan percepatan.</p>
  <h4>Poin bahasan</h4>
  <p>Seluruh ion yang dibentuk serentak dalam paket singkat dipercepat melintasi potensial $V$ menuju tabung bebas medan sepanjang $L$. Ion ringan bergerak lebih cepat dan tiba di detektor lebih awal daripada ion berat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari $zeV = \frac{1}{2}m(L/t)^2$ diperoleh $t = L\sqrt{\frac{m}{2zeV}} = k\sqrt{\frac{m}{z}}$, sehingga resolusi dasar $R = \frac{t}{2\Delta t}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jaga panjang lintasan terbang $L$ presisi (dan terkendali termal) serta tegangan percepatan $V$ sangat stabil agar waktu tempuh dapat dikonversi ke $m/z$ dengan akurat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika ion $m/z = 100$ membutuhkan waktu $10{,}0\,\mu\mathrm{s}$ menempuh tabung terbang, maka ion $m/z = 400$ tiba pada $t = 10{,}0\sqrt{400/100} = 20{,}0\,\mu\mathrm{s}$. Latihan: hitung waktu tiba ion $m/z = 900$ dan $m/z = 2500$ pada instrumen yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kinematika non-relativistik standar TOF; koreksi elektronika TDC dibahas pada Bab 15. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat selaras dengan sumber ion berdenyut MALDI (Bab 9).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap selisih waktu terbang sebanding linear dengan $m/z$, bukan terhadap akar kuadrat $\sqrt{m/z}$.</p>
  </details>

  <details>
  <summary><h3>B. Ekstraksi tertunda (delayed extraction) pada MALDI-TOF</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana jeda ratusan nanodetik sebelum percepatan memfokuskan sebaran kecepatan awal ion.</p>
  <h4>Poin bahasan</h4>
  <p>Dalam MALDI, ion dilepaskan dalam plume berkecepatan awal acak. Pada ekstraksi tertunda, pulsa tegangan tinggi ditunda sekitar $100\text{–}500\,\mathrm{ns}$ setelah tembakan laser sehingga ion yang lebih cepat bergerak lebih jauh dan menerima potensial percepatan lebih kecil, lalu mengejar ion lambat tepat di bidang detektor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan waktu tunda optimal, lebar puncak waktu $\Delta t$ berkurang drastis sehingga daya pisah MALDI-TOF linear meningkat dari ratusan menjadi ribuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Optimasi waktu tunda (extraction delay) sesuai rentang massa target; massa lebih tinggi memerlukan waktu tunda lebih panjang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu puncak peptida memiliki $t = 20{,}0\,\mu\mathrm{s}$ dan ekstraksi tertunda mempersempit $\Delta t$ dari $20\,\mathrm{ns}$ menjadi $2{,}0\,\mathrm{ns}$, daya pisah $R = t/(2\Delta t)$ melonjak dari $500$ menjadi $5000$. Latihan: hitung $R$ jika $t = 32{,}0\,\mu\mathrm{s}$ dan $\Delta t = 1{,}6\,\mathrm{ns}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada prinsip ekstraksi tertunda MALDI; tidak membahas protokol pengoperasian laser spesifik vendor. Sumber: de Hoffmann & Stroobant (2007), Mass Spectrometry: Principles and Applications, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Pelengkap utama metode ionisasi MALDI (Bab 9).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan waktu tunda tunggal hasil optimasi $m/z\,1000$ untuk menganalisis protein besar di $m/z\,50\,000$.</p>
  </details>

  <details>
  <summary><h3>C. Prinsip kerja cermin ion (reflektron) dan fokus energi kinetik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan cara reflektron membalik lintasan ion dan mengompensasi sebaran energi kinetik awal.</p>
  <h4>Poin bahasan</h4>
  <p>Reflektron adalah serangkaian cincin elektroda bergradien tegangan di ujung tabung terbang yang bertindak sebagai cermin elektrostatik. Ion berenergi lebih tinggi menembus lebih dalam ke dalam reflektron sehingga menempuh jarak lebih jauh dan tiba bersamaan dengan ion berenergi lebih rendah bermassa sama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selain mengompensasi sebaran energi, reflektron hampir menggandakan panjang lintasan efektif $L_{\mathrm{eff}}$ sehingga daya pisah $R_{\mathrm{FWHM}}$ meningkat hingga $20\,000\text{–}60\,000+$ (atau $>100\,000$ pada multi-refleksi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan mode reflektron untuk massa kecil hingga menengah ($m/z < 5000\text{–}10\,000$) yang memerlukan akurasi tinggi; beralihlah ke mode linear untuk protein sangat besar yang mudah terurai metastabil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika penambahan reflektron memperpanjang lintasan dari $1{,}0\,\mathrm{m}$ menjadi $2{,}2\,\mathrm{m}$ sekaligus memotong $\Delta t$ hingga separuhnya, daya pisah meningkat faktor $2{,}2 \times 2 = 4{,}4\times$. Latihan: jelaskan mengapa protein $100\,\mathrm{kDa}$ sering diukur lebih sensitif pada mode linear dibanding reflektron.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup fisika dasar reflektron satu dan dua tahap; instrumen multi-turn spiraling dibahas secara konseptual. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan lompatan akurasi massa TOF dibandingkan instrumen sektor (Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan bahwa ion fragmen metastabil pasca-sumber (PSD) dapat mengubah fokus energi reflektron dan membentuk puncak palsu.</p>
  </details>

  <details>
  <summary><h3>D. Akselerasi ortogonal (oa-TOF) untuk sumber ion kontinu ESI</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana sumber kontinu ESI dipasangkan dengan analisator berdenyut TOF.</p>
  <h4>Poin bahasan</h4>
  <p>Ion kontinu dari ESI diarahkan membentuk berkas kolimasi lambat yang masuk ke zona pulser secara tegak lurus terhadap sumbu terbang. Pulsa tegangan pendek mendorong segmen berkas tersebut secara ortogonal menuju reflektron pada frekuensi $5\text{–}20\,\mathrm{kHz}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu tunggu antara pulsa ditentukan oleh waktu tiba ion terberat: $T_{\mathrm{pulsa}} \ge t_{\max}$, sehingga frekuensi pulsa maksimum $f_{\max} = 1 / t_{\max}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan rentang $m/z$ atas tidak ditetapkan berlebihan karena menaikkan $m_{\max}$ menurunkan frekuensi pulsa dan menurunkan duty cycle.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika ion terberat di $m/z\,2000$ memerlukan waktu terbang $100\,\mu\mathrm{s}$, frekuensi pulsa maksimum adalah $1 / 10^{-4}\,\mathrm{s} = 10\,\mathrm{kHz}$. Latihan: hitung frekuensi pulsa maksimum bila waktu terbang ion terberat mencapai $125\,\mu\mathrm{s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada konsep oa-TOF yang digunakan pada hibrida Q-TOF; perancangan mekanik pulser tidak diuraikan. Sumber: Dass (2007), Fundamentals of Contemporary Mass Spectrometry.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ionisasi kontinu ESI (Bab 7) dengan kecepatan deteksi TOF pada hibrida Q-TOF (subbab E).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh ion dari sumber kontinu terdeteksi $100\%$ di oa-TOF; pada kenyataannya duty cycle terbatas oleh panjang pengisian pulser.</p>
  </details>

  <details>
  <summary><h3>E. Arsitektur hibrida Q-TOF dan kelebihan kecepatan akuisisi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keunggulan gabungan selektivitas quadrupole dengan resolusi serta kecepatan pindai TOF.</p>
  <h4>Poin bahasan</h4>
  <p>Instrumen Q-TOF mengganti Q3 pada tripel quadrupole dengan analisator oa-TOF. Hal ini memungkinkan perolehan spektrum MS dan MS/MS beresolusi tinggi ($R = 20\,000\text{–}60\,000$) dan akurasi $<5\,\mathrm{ppm}$ secara serentak pada seluruh rentang $m/z$ tanpa kehilangan kecepatan pindai.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan spektral tipikal Q-TOF mencapai $10\text{–}100$ spektrum MS/MS per detik tanpa mengorbankan resolusi dasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Q-TOF untuk pemetaan metabolomik, skrining forensik non-target, serta akuisisi data-independen (DIA/SWATH) dalam proteomik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu spektrum Q-TOF diperoleh dalam $25\,\mathrm{ms}$ ($40\,\mathrm{Hz}$), dalam puncak selebar $5\,\mathrm{detik}$ instrumen dapat memperoleh $200$ spektrum lengkap. Latihan: bandingkan jumlah spektrum yang diperoleh dalam $2\,\mathrm{detik}$ oleh Q-TOF ($20\,\mathrm{Hz}$) vs Orbitrap transien $256\,\mathrm{ms}$ ($\sim 3{,}6\,\mathrm{Hz}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup konsep arsitektur hibrida Q-TOF; pembahasan lengkap alur proteomik ada pada Bab 18. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pesaing utama instrumen hibrida Orbitrap (Bab 14) di laboratorium analitik modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap akurasi massa TOF tetap stabil tanpa koreksi termal; pergeseran suhu ruang sebesar beberapa derajat mampu menggeser kalibrasi hingga puluhan ppm.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Perangkap Ion Kuadrupol 3D dan Perangkap Ion Linear (LIT)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pengurungan ion dalam ruang waktu terbatas (tandem in time), efek ruang-muatan, dan fragmentasi bertingkat MSn.</p>

  <details>
  <summary><h3>A. Geometri perangkap ion 3D (Paul trap) dan pengurungan stabil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan struktur elektroda cincin dan dua tutup ujung hiperbolik dalam memerangkap ion.</p>
  <h4>Poin bahasan</h4>
  <p>Perangkap ion 3D terdiri atas satu elektroda cincin di tengah dan dua elektroda tutup ujung (end-caps) berlubang. Tegangan RF pada elektroda cincin bersama gas peredam helium ($\sim 10^{-3}\,\mathrm{mbar}$) mendinginkan energi kinetik ion sehingga berkumpul di pusat perangkap.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Stabilitas ion dikendalikan oleh diagram Mathieu tiga dimensi ($a_z, q_z$) dengan batas ejeksi sumbu $z$ pada $q_z = 0{,}908$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan gas penyangga helium bertekanan stabil untuk meningkatkan efisiensi penjebakan dan menekan difusi termal ion ke dinding elektroda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika parameter $q_z$ dari ion $m/z\,200$ adalah $0{,}454$ pada suatu tegangan RF, maka ejeksi resonansi pada $q_z = 0{,}908$ tercapai saat tegangan RF digandakan menjadi $2\times$. Latihan: hitung nilai $q_z$ bagi ion $m/z\,400$ pada kondisi tegangan awal yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas fisika dasar Paul trap 3D; perbandingan kapasitas ion terhadap perangkap linear diuraikan di subbab C. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Berakar pada persamaan Mathieu yang sama dengan quadrupole linear (Bab 11).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap helium dalam perangkap ion berfungsi sebagai gas tumbukan fragmentasi utama tanpa memahami peran utamanya sebagai gas pendingin.</p>
  </details>

  <details>
  <summary><h3>B. Metode ejeksi ketidakstabilan massa-selektif dan ejeksi resonansi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan cara memindai ion keluar dari perangkap menggunakan kenaikan amplitudo RF dan frekuensi eksitasi tambahan.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk membaca spektrum, amplitudo RF dinaikkan secara ramp agar ion dengan $m/z$ meningkat berurutan melampaui batas stabilitas $q_z = 0{,}908$ dan terlempar keluar menuju detektor. Ejeksi resonansi menerapkan sinyal AC kecil pada end-cap untuk meningkatkan batas massa atas secara signifikan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi sekuler ion dalam perangkap: $\omega_z = \frac{\beta_z \omega_{\mathrm{RF}}}{2}$, dengan $\beta_z$ fungsi dari $q_z$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sesuaikan amplitudo dan frekuensi sinyal tambahan AC saat melakukan isolasi ion prekursor atau eksitasi resonansi untuk fragmentasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada frekuensi RF $1{,}0\,\mathrm{MHz}$ dan $\beta_z = 0{,}50$, frekuensi sekuler ion adalah $\omega_z = (0{,}50 \times 1{,}0)/2 = 0{,}25\,\mathrm{MHz}$ ($250\,\mathrm{kHz}$). Latihan: hitung frekuensi sekuler jika $\beta_z = 0{,}64$ pada frekuensi RF $1{,}2\,\mathrm{MHz}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada prinsip ejeksi dan eksitasi sekuler standar perangkap ion; sirkuit pembangkit RF tidak dirinci. Sumber: de Hoffmann & Stroobant (2007), Mass Spectrometry: Principles and Applications, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi mekanisme utama dalam isolasi prekursor eksperimen MS$^n$ (subbab D).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan rentang $m/z$ rendah di bawah $1/3$ massa prekursor (aturan 1/3) tetap terperangkap saat fragmentasi perangkap ion.</p>
  </details>

  <details>
  <summary><h3>C. Perangkap ion linear (LIT / LTQ) dan peningkatan kapasitas muatan ruang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keunggulan volume pengurungan memanjang LIT dibandingkan perangkap 3D klasik.</p>
  <h4>Poin bahasan</h4>
  <p>Perangkap ion linear (LIT) memerangkap ion secara radial menggunakan empat batang kuadrupol RF dan secara aksial memakai tegangan DC pada elektroda ujung. Volume pengurungan jauh lebih besar sehingga kapasitas muatan sebelum terjadi space charge meningkat $10\text{–}30\times$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi injeksi dan ejeksi radial LIT juga dapat mencapai $>50\text{–}80\%$, jauh melampaui perangkap 3D ($\sim 5\text{–}10\%$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pengaturan kontrol pengisian otomatis (Automatic Gain Control / AGC) untuk membatasi jumlah total ion yang masuk agar resolusi tidak jatuh akibat tolak-menolak elektrostatik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika perangkap 3D jenuh pada sekitar $10^4$ ion per pindaian sementara LIT mampu menampung $10^5\text{–}3 \times 10^5$ ion tanpa pelebaran puncak bermakna, rentang dinamis meningkat lebih dari satu orde magnitudo. Latihan: sebutkan dua keuntungan mekanis utama LIT dibandingkan perangkap 3D.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada prinsip kerja LIT; integrasi LIT di depan Orbitrap dirinci pada Bab 14. Sumber: Dass (2007), Fundamentals of Contemporary Mass Spectrometry.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan komponen pra-pemilah penting pada instrumen hibrida Orbitrap modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Mematikan AGC pada sampel berkepekatan tinggi sehingga terjadi pergeseran massa dan pelebaran puncak akibat muatan ruang.</p>
  </details>

  <details>
  <summary><h3>D. Fragmentasi bertingkat (MS^n) dan batasan potongan massa rendah (1/3 rule)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan alur kerja tandem dalam waktu (tandem in time) hingga MS^n serta aturan batas bawah massa fragmen.</p>
  <h4>Poin bahasan</h4>
  <p>Karena seluruh tahap isolasi, eksitasi, dan deteksi berlangsung di ruang yang sama secara berurutan, perangkap ion memungkinkan fragmentasi bertingkat MS$^2$, MS$^3$, hingga MS$^n$. Kelemahan utamanya adalah hilangnya ion fragmen dengan $m/z$ di bawah kira-kira $27\text{–}33\%$ dari massa prekursor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan 1/3: saat prekursor $m_p$ dieksitasi pada $q_z = 0{,}25$, fragmen teringan yang masih stabil di $q_z \le 0{,}908$ adalah $m_{\min} \approx m_p \times \frac{0{,}25}{0{,}908} \approx 0{,}275\,m_p$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan teknik PQD atau beralihlah ke sel tumbukan luar (HCD pada Orbitrap atau CID pada QqQ) bila fragmen diagnostik penting (seperti ion imonium atau pelapor TMT) berada di bawah batas 1/3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada prekursor $m/z\,900$ yang difragmentasi pada $q_z = 0{,}25$, fragmen di bawah $900 \times 0{,}275 \approx 248\,\mathrm{u}$ tidak stabil dan langsung terbuang. Latihan: hitung batas bawah fragmen yang hilang jika prekursor berada di $m/z\,600$ pada $q_z = 0{,}25$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup fisika tandem-in-time dan aturan 1/3; mekanisme kimia pemutusan ikatan peptida dibahas di Bab 17. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas mengapa instrumen modern sering menggabungkan LIT dengan sel tumbukan HCD eksternal (Bab 14 dan Bab 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik kesimpulan bahwa analit tidak memiliki ion fragmen massa rendah padahal ion tersebut hilang terpotong oleh aturan 1/3 perangkap ion.</p>
  </details>

  <details>
  <summary><h3>E. Efek muatan ruang (space charge) dan pengendalian AGC</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan dampak kepadatan ion berlebih di dalam perangkap dan cara kerja pra-pindaian AGC.</p>
  <h4>Poin bahasan</h4>
  <p>Ketika terlalu banyak ion terkurung dalam ruang kecil, gaya tolak Coulomb antarsesama ion mengganggu medan kuadrupol ideal, menyebabkan puncak melebar, asimetris, dan posisi $m/z$ bergeser naik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu injeksi maksimum ($IT$) dikendalikan oleh AGC: $t_{\mathrm{inj}} = \frac{N_{\mathrm{target}}}{I_{\mathrm{ion}}}$, dibatasi oleh ambang $IT_{\max}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Atur target AGC seimbang (misalnya $10^4\text{–}10^6$ ion) sesuai kebutuhan resolusi dan sensitivitas agar sinyal latar tidak menghabiskan seluruh kapasitas perangkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika target AGC $1 \times 10^5$ ion dan arus ion terukur dari pra-pindaian sebesar $5 \times 10^6\,\mathrm{ion/detik}$, maka waktu injeksi yang ditetapkan adalah $10^5 / (5 \times 10^6) = 0{,}020\,\mathrm{s} = 20\,\mathrm{ms}$. Latihan: hitung waktu injeksi jika arus ion turun menjadi $4 \times 10^5\,\mathrm{ion/detik}$ dengan $IT_{\max} = 100\,\mathrm{ms}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup konsep AGC untuk perangkap ion dan pengumpan Orbitrap. Sumber: Skoog et al. (2018), Principles of Instrumental Analysis, Ed. 7.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat berpengaruh pada kualitas dan akurasi spektrum Orbitrap (Bab 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan waktu injeksi sangat lama pada pelarut kotor sehingga perangkap dipenuhi ion latar belakang dan analit minor tertekan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Analisator Orbitrap dan Resonansi Siklotron Ion Transformasi Fourier (FT-ICR)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas dua analisator beresolusi ultra-tinggi berbasis deteksi arus citra dan Transformasi Fourier.</p>

  <details>
  <summary><h3>A. Prinsip osilasi aksial ion di dalam elektroda spindel Orbitrap</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana ion mengorbit elektroda pusat berbentuk spindel sembari berosilasi harmonik sepanjang sumbu z.</p>
  <h4>Poin bahasan</h4>
  <p>Orbitrap terdiri atas elektroda pusat berbentuk spindel (kumparan) dan dua elektroda luar berbentuk barel terbelah tanpa memerlukan medan magnet. Ion yang disuntikkan secara tangensial dari C-trap terjebak mengorbit spindel sembari berosilasi bolak-balik pada sumbu aksial $z$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi osilasi aksial murni bergantung pada $m/z$: $\omega_z = \sqrt{\frac{k}{m/z}}$, dengan $k$ konstanta kelengkungan medan elektrostatik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Suntikkan paket ion terkompresi dari C-trap dengan tegangan injeksi presisi agar seluruh ion bermassa sama berosilasi serentak dalam fase koheren.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah ion pada $m/z = 200$ memiliki frekuensi osilasi aksial $f_z = 500\,\mathrm{kHz}$, maka ion pada $m/z = 800$ berosilasi pada $f_z = 500\sqrt{200/800} = 250\,\mathrm{kHz}$. Latihan: hitung frekuensi osilasi aksial ion $m/z = 500$ bila $m/z = 200$ memiliki $f_z = 480\,\mathrm{kHz}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas fisika elektrostatik dasar Orbitrap; rancangan C-trap dan HCD diuraikan di subbab D dan Bab 17. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan alternatif non-kriogenik bagi FT-ICR (subbab B).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira frekuensi orbital melingkar di sekitar spindel digunakan untuk menghitung $m/z$, padahal hanya frekuensi osilasi aksial $z$ yang bebas dari energi awal.</p>
  </details>

  <details>
  <summary><h3>B. Prinsip FT-ICR: frekuensi siklotron dan medan magnet superkonduktor</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan hubungan antara kuat medan magnet, frekuensi siklotron ion, serta kebutuhan vakum ultra-tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Dalam FT-ICR, ion terperangkap di dalam sel Penning yang berada di jantung magnet superkonduktor berpendingin kriogenik ($7\text{–}15\,\mathrm{T}$ atau lebih tinggi). Ion bergerak melingkar dengan frekuensi siklotron yang berbanding terbalik terhadap $m/z$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi siklotron sudut: $\omega_c = \frac{zeB}{m}$, atau $f_c = \frac{zeB}{2\pi m}$. Daya pisah teoritis $R \propto \frac{B T}{m/z}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertahankan tekanan vakum ultra-tinggi ($<10^{-10}\,\mathrm{mbar}$) di dalam sel ICR agar tumbukan gas tidak meredam osilasi koheren ion terlalu cepat sebelum transien berakhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada medan magnet $B = 7{,}0\,\mathrm{T}$, ion bermuatan tunggal $m/z = 100$ ($m \approx 1{,}6605 \times 10^{-25}\,\mathrm{kg}$) berputar dengan $f_c = (1{,}602\times 10^{-19} \times 7{,}0)/(2\pi \times 1{,}6605\times 10^{-25}) \approx 1{,}075\,\mathrm{MHz}$. Latihan: hitung $f_c$ untuk ion $m/z = 500$ pada medan magnet $7{,}0\,\mathrm{T}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada fisika frekuensi siklotron FT-ICR; tidak membahas operasi pengisian helium cair magnet superkonduktor. Sumber: de Hoffmann & Stroobant (2007), Mass Spectrometry: Principles and Applications, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur resolusi tertinggi untuk minyak bumi (petroleomik) dan metabolomik kompleks.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan spesifikasi resolusi FT-ICR dan Orbitrap tanpa mencatat bahwa resolusi FT-ICR turun lebih cepat ($1/(m/z)$) daripada Orbitrap ($1/\sqrt{m/z}$).</p>
  </details>

  <details>
  <summary><h3>C. Deteksi arus citra (image current) dan Transformasi Fourier</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan deteksi non-destruktif arus citra dan konversi domain waktu ke spektrum domain frekuensi.</p>
  <h4>Poin bahasan</h4>
  <p>Berbeda dari detektor penumbuk ion destruktif (Bab 15), paket ion koheren pada Orbitrap dan FT-ICR menginduksi arus citra lemah secara berulang pada pelat elektroda luar. Sinyal waktu (transien) diperkuat lalu diubah oleh Transformasi Fourier (FT) menjadi puncak frekuensi dan akhirnya $m/z$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk transien berdurasi $T$, lebar puncak frekuensi teoritis $\Delta f \approx 1/T$, sehingga menaikkan waktu akuisisi dua kali lipat menggandakan daya pisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan fungsi jendela (apodization, seperti Hann atau Blackman-Harris) sebelum FT guna meredam pita samping (side lobes) akibat pemotongan akhir sinyal transien.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika panjang transien yang direkam adalah $T = 0{,}512\,\mathrm{s}$, resolusi frekuensi dasar $\Delta f \approx 1/0{,}512 \approx 1{,}95\,\mathrm{Hz}$. Pada $f = 500\,\mathrm{kHz}$, nilai $R$ berada di kisaran ratusan ribu (untuk Orbitrap $R = f/(2\Delta f)$). Latihan: hitung $\Delta f$ jika waktu transien dinaikkan menjadi $1{,}024\,\mathrm{s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada prinsip sinyal domain waktu-ke-frekuensi; algoritma enhanced FT (eFT) lanjutan tidak diuraikan. Sumber: Dass (2007), Fundamentals of Contemporary Mass Spectrometry.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan trade-off laju pindai dan resolusi yang telah dirumuskan pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ion hilang setelah terdeteksi pada Orbitrap/FT-ICR; sifat deteksi non-destruktif memungkinkan pencatatan transien hingga beberapa detik.</p>
  </details>

  <details>
  <summary><h3>D. Arsitektur hibrida quadrupole-Orbitrap dan pengumpan C-trap</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan alur injeksi dari quadrupole pemilih prekursor menuju C-trap, sel HCD, dan Orbitrap.</p>
  <h4>Poin bahasan</h4>
  <p>Instrumen hibrida modern menempatkan filter quadrupole di depan C-trap (perangkap melengkung berisi gas $\mathrm{N_2}$). Dari C-trap, ion dapat diarahkan langsung ke Orbitrap (MS1) atau dilempar terlebih dahulu ke sel tumbukan HCD untuk fragmentasi (MS/MS) lalu dikembalikan ke C-trap sebelum disuntikkan serentak ke Orbitrap.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kompresi paket ion di C-trap berlangsung dalam waktu sangat singkat ($<1\,\mathrm{ms}$), menjamin injeksi koheren berakurasi massa di bawah $1\text{–}3\,\mathrm{ppm}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Atur target AGC dan $IT_{\max}$ untuk MS1 serta MS2 secara terpisah agar puncak melimpah terukur akurat dan prekursor lemah tetap memperoleh spektrum MS/MS yang bersih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika waktu siklus penuh mencakup satu MS1 ($R=60\,000$, transien $128\,\mathrm{ms}$) diikuti 10 pindaian MS2 ($R=15\,000$, transien $32\,\mathrm{ms}$ per pindai), total waktu siklus minimal sekitar $128 + 10(32) = 448\,\mathrm{ms}$ (di luar overhead). Latihan: hitung total waktu transien untuk satu siklus top-15 dengan MS1 $256\,\mathrm{ms}$ dan MS2 $32\,\mathrm{ms}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas arsitektur hibrida Q-Orbitrap standar; tidak merinci model komersial tertentu. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi instrumen andalan untuk proteomik kuantitatif dan penapisan forensik (Bab 18 dan Bab 19).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan efek koalesensi puncak (peak coalescence) ketika dua ion isobarik bermuatan sangat padat terperangkap bersama di dalam Orbitrap.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan menyeluruh lima keluarga analisator massa utama</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan quadrupole, TOF, ion trap, Orbitrap, dan FT-ICR dari segi resolusi, akurasi, kecepatan, dan biaya.</p>
  <h4>Poin bahasan</h4>
  <p>Pemilihan analisator ditentukan oleh prioritas aplikasi: QqQ unggul dalam kuantifikasi target MRM berkecepatan tinggi; Q-TOF unggul dalam kecepatan akuisisi HRMS; LIT unggul dalam MS$^n$; Orbitrap menyeimbangkan resolusi ultra-tinggi tanpa magnet; FT-ICR tak tertandingi pada resolusi puncak untuk campuran super kompleks.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang akurasi massa tipikal: Quadrupole/LIT $\sim 50\text{–}500\,\mathrm{ppm}$ (resolusi satuan); Q-TOF $1\text{–}5\,\mathrm{ppm}$; Orbitrap $1\text{–}3\,\mathrm{ppm}$; FT-ICR $<1\,\mathrm{ppm}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan matriks keputusan berdasarkan pertanyaan analitik: kuantifikasi target rutin (QqQ), skrining cepat & DIA (Q-TOF), konfirmasi rumus molekul & proteomik (Orbitrap), serta petroleomik (FT-ICR).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk memisahkan dua spesi isobarik di $m/z\,400$ dengan selisih massa $0{,}004\,\mathrm{u}$, diperlukan $R_{\min} = 400/0{,}004 = 100\,000$. Dalam kasus ini Orbitrap atau FT-ICR memenuhi syarat, sedangkan QqQ ($R\sim 600$) dan TOF standar ($R\sim 30\,000$) tidak memadai. Latihan: pilih analisator paling tepat untuk kuantifikasi 100 pestisida target dengan standar bersertifikat.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyimpulkan seluruh bahasan analisator (Bab 10–14) secara komparatif. Sumber: Skoog et al. (2018), Principles of Instrumental Analysis, Ed. 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pedoman memilih perangkat untuk aplikasi proteomik (Bab 18) dan forensik (Bab 19).</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli analisator beresolusi paling tinggi untuk seluruh tugas tanpa mempertimbangkan bahwa QqQ jauh lebih murah dan sensitif untuk kuantifikasi target MRM.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Detektor Ion, Penguatan Sinyal, dan Akuisisi Data</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme penguatan arus ion lemah menjadi sinyal digital pada detektor penumbuk maupun deteksi non-destruktif.</p>

  <details>
  <summary><h3>A. Prinsip Electron Multiplier (EM) diskrit dan kontinu (channeltron)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan fenomena emisi elektron sekunder berantai dalam penguatan sinyal arus ion.</p>
  <h4>Poin bahasan</h4>
  <p>Ketika ion berkecepatan tinggi menumbuk dinoda pertama (conversion dynode) berlapis oksida logam/semikonduktor, beberapa elektron sekunder dipancarkan. Elektron ini dipercepat menuju dinoda berikutnya sehingga terjadi penggandaan beruntun (avalanche) dengan gain total mencapai $10^5\text{–}10^7$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gain total untuk $n$ tahap dinoda diskrit dengan faktor emisi sekunder $\delta$ per tahap adalah $G = \delta^n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan tegangan penguat EM dinaikkan secara bertahap seiring penuaan permukaan dinoda guna menjaga sensitivitas tanpa memperpendek umur pakai detektor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pengganda elektron 12 tahap dengan rerata $\delta = 3{,}2$ elektron sekunder per tumbukan, penguatan total adalah $G = 3{,}2^{12} \approx 1{,}15 \times 10^6$. Latihan: hitung gain total bila terdapat 10 tahap dinoda dengan $\delta = 3{,}5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas fisika detektor EM standar pada quadrupole dan perangkap ion; tidak merinci rangkaian penguat analog internal. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Dipasangkan erat dengan keluaran ion dari analisator quadrupole (Bab 11) dan LIT (Bab 13).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan tegangan EM disetel terlalu tinggi secara permanen saat terdapat puncak pelarut atau latar belakang pekat sehingga mempercepat keausan dinoda.</p>
  </details>

  <details>
  <summary><h3>B. Dinoda konversi (conversion dynode) untuk deteksi ion positif dan negatif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan alasan penggunaan dinoda konversi bertegangan tinggi ($\pm 10\text{–}20\,\mathrm{kV}$) di depan detektor.</p>
  <h4>Poin bahasan</h4>
  <p>Ion negatif sulit menghasilkan elektron sekunder langsung pada EM karena tolak-menolak elektrostatik terhadap permukaan masuk EM. Dinoda konversi berpotensial positif tinggi menarik ion negatif dan melepaskan ion positif sekunder atau foton yang kemudian diperkuat secara efisien oleh EM.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ion positif, dinoda konversi diberi tegangan negatif ($-10$ hingga $-20\,\mathrm{kV}$); untuk ion negatif diberi tegangan positif ($+10$ hingga $+20\,\mathrm{kV}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan polaritas dinoda konversi tersinkronisasi sempurna saat melakukan pergantian polaritas cepat (fast polarity switching) pada QqQ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada perpindahan polaritas dari $+15\,\mathrm{kV}$ ke $-15\,\mathrm{kV}$, loncatan tegangan total mencapai $30\,\mathrm{kV}$ yang memerlukan waktu stabilisasi puluhan milidetik. Latihan: jelaskan mengapa efisiensi deteksi ion bermassa tinggi ($m/z > 2000$) membaik saat tegangan dinoda konversi diperbesar.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada peran fisis dinoda konversi; rincian sistem isolasi tegangan tinggi vendor tidak diuraikan. Sumber: de Hoffmann & Stroobant (2007), Mass Spectrometry: Principles and Applications, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kemampuan mode positif dan negatif yang telah dikenalkan pada Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan bahwa efisiensi EM terhadap ion besar berkecepatan rendah jauh menurun tanpa tambahan akselerasi pasca-analisator dari dinoda konversi.</p>
  </details>

  <details>
  <summary><h3>C. Pelat mikrokanal (MCP) pada analisator waktu terbang (TOF)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keunggulan waktu respons sub-nanodetik dan susunan array kanal mikro MCP.</p>
  <h4>Poin bahasan</h4>
  <p>Analisator TOF memerlukan detektor berluas permukaan besar dengan waktu pulih sangat cepat untuk mempertahankan ketajaman puncak waktu ($\sim 1\,\mathrm{ns}$). Pelat mikrokanal (MCP) tersusun atas jutaan saluran kaca mikroskopis berdiameter $5\text{–}25\,\mu\mathrm{m}$ yang masing-masing bertindak sebagai pengganda elektron kontinu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konfigurasi chevron (dua MCP bertumpuk dengan sudut kanal miring berlawanan) menghasilkan gain $10^6\text{–}10^7$ sembari menekan umpan balik ion.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lindungi MCP dari kejenuhan ion matriks (Bab 9) dan ion pelarut menggunakan gerbang massa rendah (low-mass deflection gate) serta vakum tinggi ($<10^{-6}\,\mathrm{mbar}$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah puncak TOF berlebar $\Delta t = 2{,}0\,\mathrm{ns}$, maka waktu naik pulsa detektor (rise time) harus lebih kecil dari sekitar $0{,}5\text{–}0{,}8\,\mathrm{ns}$ agar tidak mendistorsi resolusi. Latihan: sebutkan alasan dua pelat MCP disusun miring membentuk sudut chevron.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas detektor TOF standar; detektor kriogenik khusus untuk protein ultra-besar tidak dibahas. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan ketajaman resolusi TOF dan Q-TOF (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghidupkan tegangan tinggi MCP ketika tekanan tabung terbang masih buruk sehingga memicu lucutan listrik yang merusak kanal permanen.</p>
  </details>

  <details>
  <summary><h3>D. Akuisisi digital pada TOF: TDC vs ADC dan efek waktu mati (dead time)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan pencacah ion waktu-ke-digital (TDC) dan konverter analog-ke-digital (ADC) dalam hal rentang dinamis.</p>
  <h4>Poin bahasan</h4>
  <p>TDC mencatat waktu kedatangan setiap kejadian ion tunggal dengan presisi pikodetik tetapi memiliki waktu mati (dead time) beberapa nanodetik: ion kedua yang tiba saat waktu mati tidak terhitung sehingga puncak pekat terpotong dan bergeser ke kiri. ADC mengukur amplitudo arus analog secara berkala sehingga rentang dinamisnya jauh lebih besar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koreksi waktu mati Poisson untuk TDC pada laju hitungan terukur $n$ dan waktu mati $\tau$: $N_{\mathrm{benar}} \approx \frac{n}{1 - n\tau}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan instrumen berbasis ADC cepat (GHz) saat membutuhkan rentang dinamis kuantitatif luas dan akurasi massa konsisten pada puncak sangat pekat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika detektor TDC memiliki waktu mati $\tau = 5\,\mathrm{ns}$ dan probabilitas deteksi per pulsa mendekati $100\%$ dalam jendela sempit, koreksi hitungan menjadi tidak linear dan wajib dikalibrasi. Pada $n\tau = 0{,}20$, laju hitungan sejati sudah $1/(1-0{,}20) = 1{,}25\times$ nilai terukur. Latihan: hitung faktor koreksi bila $n\tau = 0{,}35$.</p>
  <h4>Batas Cakupan</h4>
  <p>Difokuskan pada perbedaan konseptual TDC dan ADC dalam instrumen TOF modern. Sumber: Dass (2007), Fundamentals of Contemporary Mass Spectrometry.</p>
  <h4>Keterkaitan</h4>
  <p>Memengaruhi langsung keakuratan perbandingan kelimpahan isotop (Bab 16) pada instrumen Q-TOF.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan data rasio isotop $M+1/M$ dari puncak TDC yang mengalami kejenuhan sehingga penentuan jumlah karbon menjadi meleset.</p>
  </details>

  <details>
  <summary><h3>E. Cawan Faraday untuk presisi rasio isotop tinggi dan kejenuhan detektor</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kapan detektor cawan Faraday dipilih menggantikan EM/MCP.</p>
  <h4>Poin bahasan</h4>
  <p>Cawan Faraday adalah kolektor logam sederhana tanpa amplifikasi elektronik berantai. Walaupun tidak sesensitif EM untuk sinyal arus sangat lemah ($<10^{-15}\,\mathrm{A}$), ia kebal terhadap efek diskriminasi massa dan memiliki stabilitas linear luar biasa untuk arus ion besar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus ion $I = n e$, dengan $n$ jumlah ion bermuatan tunggal per detik ($1\,\mathrm{pA} \approx 6{,}24 \times 10^6\,\mathrm{ion/detik}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa batas atas arus linier detektor EM/MCP selama validasi metode; encerkan sampel bila tinggi puncak menunjukkan pendataran atas (flat-topping) akibat saturasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah arus ion sebesar $1{,}6\,\mathrm{pA}$ ($1{,}6 \times 10^{-12}\,\mathrm{A}$) setara dengan $1{,}6\times 10^{-12} / 1{,}602\times 10^{-19} \approx 1{,}0 \times 10^7\,\mathrm{ion/detik}$. Latihan: berapa arus ion dalam pA jika sebanyak $2{,}5 \times 10^6$ ion bermuatan tunggal tiba tiap detik?</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas peran klasik cawan Faraday dan batasan saturasi detektor; tidak menguraikan protokol IRMS geokimia penuh. Sumber: Skoog et al. (2018), Principles of Instrumental Analysis, Ed. 7.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi evaluasi rentang dinamis linear yang dibahas pada Bab 1 dan Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh sinyal puncak tinggi selalu proporsional dengan konsentrasi tanpa memeriksa tanda-tanda kejenuhan detektor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Spektrum Isotop, Aturan Nitrogen, dan Penentuan Rumus Molekul</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu penentuan rumus unsur secara sistematis dari pola kelimpahan isotop alami, aturan nitrogen, dan indeks kekurangan hidrogen.</p>

  <details>
  <summary><h3>A. Kelimpahan isotop alami unsur organik: C, H, N, O, S, Si, Cl, dan Br</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi puncak M+1 dan M+2 diagnostik dari distribusi isotop unsur-unsur umum.</p>
  <h4>Poin bahasan</h4>
  <p>Karbon-13 ($1{,}07\%$) dan nitrogen-15 ($0{,}364\%$) menyumbang terutama ke puncak $M+1$. Belerang-34 ($4{,}25\%$), klorin-37 ($24{,}24\%$), dan bromin-79/81 ($50{,}69\%$ dan $49{,}31\%$) menciptakan pola $M+2$ yang sangat mencolok.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Puncak $M+2$ relatif khas: $1\,\mathrm{Cl}$ memberi rasio $M:M+2 \approx 3:1$ ($100:32{,}4$); $1\,\mathrm{Br}$ memberi rasio $M:M+2 \approx 1:1$ ($100:97{,}3$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa wilayah $M+1$ dan $M+2$ sebelum menghitung rumus molekul; temukan pola khas halogen terlebih dahulu karena hal tersebut langsung membatasi ruang pencarian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk satu atom klorin, rasio $^{37}\mathrm{Cl}/^{35}\mathrm{Cl} = 24{,}24/75{,}76 = 0{,}320$ ($32\%$). Untuk dua atom klorin ($\mathrm{Cl_2}$), ekspansi binomial $(0{,}7576+0{,}2424)^2$ memberi rasio $M:M+2:M+4 \approx 100:64:10{,}2$. Latihan: hitung rasio puncak $M:M+2:M+4$ untuk senyawa mengandung dua atom bromin ($\mathrm{Br_2}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada unsur organik standar dalam kimia analitik; isotop logam transisi dibahas sebatas pengenalan. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkaya verifikasi ion molekuler EI (Bab 5) dan konfirmasi rumus molekul HRMS (subbab E).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kontribusi $^{13}\mathrm{C}$ dan $^{34}\mathrm{S}$ sehingga salah mengira puncak $M+2$ sedang sebagai adanya oksigen berlebih atau pengotor.</p>
  </details>

  <details>
  <summary><h3>B. Estimasi jumlah atom karbon dari rasio puncak M+1 terhadap M</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung perkiraan jumlah maksimum atom karbon dalam suatu molekul menggunakan kelimpahan $^{13}\mathrm{C}$.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap atom karbon dalam molekul organik menyumbang peluang $1{,}07\%$ (aturan cepat $\approx 1{,}1\%$) munculnya isotop $^{13}\mathrm{C}$ pada posisi $M+1$. Kontribusi $^{15}\mathrm{N}$ dan $^{2}\mathrm{H}$ jauh lebih kecil per atom.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$n_C \approx \frac{I_{M+1}/I_M \times 100\%}{1{,}1\%}$ (sebelum dikoreksi kontribusi unsur N, Si, atau S).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur rasio intensitas $I_{M+1}/I_M$ secara akurat dari spektrum bersih (hindari puncak jenuh), bagi dengan $1{,}1\%$, dan gunakan hasilnya sebagai batas atas jumlah atom karbon kandidat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu senyawa memiliki $I_M = 100\%$ dan $I_{M+1} = 11{,}0\%$, jumlah karbon diperkirakan sekitar $11{,}0/1{,}1 = 10$ atom C. Bila ada $2$ atom N ($2\times 0{,}37\% = 0{,}74\%$), kontribusi karbon tersisa $\approx 10{,}3\%$ ($9\text{–}10$ atom C). Latihan: estimasi jumlah atom karbon maksimum jika $I_M = 8000$ dan $I_{M+1} = 1232$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyajikan aturan estimasi praktis; perhitungan binomial/multinomial eksak diperlukan pada molekul bermassa besar ($>50$ C). Sumber: McLafferty & Turecek (1993), Interpretation of Mass Spectra, Ed. 4.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung membantu penyaringan rumus molekul kandidat pada subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan aturan pembagi $1{,}1\%$ secara membuta pada senyawa kaya silikon ($^{29}\mathrm{Si} = 4{,}68\%$) hasil derivatisasi silil.</p>
  </details>

  <details>
  <summary><h3>C. Aturan nitrogen (nitrogen rule) untuk ion radikal dan ion protonasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan paritas massa nominal (genap atau ganjil) untuk menyimpulkan paritas jumlah atom nitrogen.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk molekul organik netral (terdiri atas C, H, N, O, S, Si, P, halogen), massa nominal bernilai **genap** bila jumlah atom nitrogennya genap ($0, 2, 4, \dots$) dan bernilai **ganjil** bila jumlah atom nitrogennya ganjil ($1, 3, 5, \dots$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan berbalik pada ion terprotonasi $[M+H]^+$ atau deprotonasi $[M-H]^-$: massa nominal **ganjil** berarti jumlah N genap ($0, 2, 4, \dots$), sedangkan **genap** berarti jumlah N ganjil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan terlebih dahulu jenis ion yang diamati (radikal $M^{+\bullet}$ dari EI vs genap-elektron $[M+H]^+$ dari ESI/CI), baru terapkan paritas aturan nitrogen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kafein ($\mathrm{C_8H_{10}N_4O_2}$, 4 atom N = genap) memiliki $M^{+\bullet}$ pada $m/z\,194$ (genap) dan $[M+H]^+$ pada $m/z\,195$ (ganjil). Latihan: tentukan apakah jumlah atom nitrogen genap atau ganjil untuk (a) $M^{+\bullet} = 121$ (EI) dan (b) $[M+H]^+ = 180$ (ESI).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada molekul kovalen netral bermuatan tunggal; tidak berlaku pada kation kuaterner permanen atau logam. Sumber: de Hoffmann & Stroobant (2007), Mass Spectrometry: Principles and Applications, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan besar saat memverifikasi puncak ion molekuler EI (Bab 5) dan CI (Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan aturan nitrogen versi $M^{+\bullet}$ langsung pada puncak $[M+H]^+$ ESI tanpa mengurangi $1\,\mathrm{u}$ terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>D. Derajat ketidakjenuhan (RDB / IHD) dan aturan ion genap/ganjil elektron</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung jumlah cincin dan ikatan rangkap (RDB) dari rumus molekul kandidat serta memverifikasi kelayakannya secara kimia.</p>
  <h4>Poin bahasan</h4>
  <p>Nilai Ring and Double Bond Equivalents ($RDB$) atau Indeks Kekurangan Hidrogen ($IHD$) menunjukkan jumlah gabungan cincin dan ikatan $\pi$ dalam molekul netral.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk rumus $\mathrm{C_c H_h N_n O_o X_x}$ (X = halogen monovalen): $RDB = c - \frac{h+x}{2} + \frac{n}{2} + 1$. Molekul netral stabil memiliki $RDB$ bulat tak negatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $RDB$ untuk setiap rumus molekul kandidat: nilai pecahan $\times{,}5$ menandakan ion genap-elektron ($EE^+$), sedangkan nilai bulat menandakan molekul netral atau ion radikal ganjil-elektron ($OE^{+\bullet}$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk aspirin $\mathrm{C_9H_8O_4}$: $RDB = 9 - 8/2 + 0 + 1 = 6$ (1 cincin benzena = 4, plus 2 ikatan rangkap $\mathrm{C=O}$). Untuk ion asilium $\mathrm{C_2H_3O^+}$: $RDB = 2 - 1{,}5 + 1 = 1{,}5$ (ion genap-elektron valid). Latihan: hitung $RDB$ untuk dopamin $\mathrm{C_8H_{11}NO_2}$ dan benzena $\mathrm{C_6H_6}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Difokuskan pada unsur organik divalen/trivalen/tetravalen standar; atom hipervalen (seperti P/S bervalensi tinggi) perlu konvensi koreksi khusus. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke mekanisme pemutusan ion ganjil vs genap elektron pada Bab 5 dan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan sebuah rumus kandidat dengan $RDB = -0{,}5$ atau $-1$ sebagai molekul netral yang sah.</p>
  </details>

  <details>
  <summary><h3>E. Alur kerja sistematis penentuan rumus molekul dari data HRMS</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan akurasi massa ppm, pola isotop, aturan nitrogen, dan RDB untuk mengunci satu rumus unsur tunggal.</p>
  <h4>Poin bahasan</h4>
  <p>Bahkan pada kesalahan massa $\pm 2\,\mathrm{ppm}$, sebuah ion di $m/z\,500$ masih dapat memiliki puluhan kombinasi unsur yang cocok secara matematis. Menggabungkan saringan pola isotop (terutama $M+1$ dan $M+2$ beresolusi halus) memangkas kandidat hingga $90\text{–}99\%$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Langkah filter berurutan: (1) tetapkan galat ppm (mis. $\pm 3\,\mathrm{ppm}$), (2) terapkan batas unsur realistis (aturan tujuh emas/Seven Golden Rules), (3) cocokkan intensitas $M+1/M+2$, (4) periksa $RDB$ dan aturan nitrogen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu verifikasi hasil peringkat pertama dengan fragmen MS/MS: rumus unsur fragmen harus merupakan himpunan bagian (subset) dari rumus unsur prekursor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ion $[M+H]^+$ terukur pada $m/z = 195{,}0878$ (selisih $+0{,}1\,\mathrm{mDa}$ atau $+0{,}5\,\mathrm{ppm}$ dari $\mathrm{C_8H_{11}N_4O_2^+}$). Aturan nitrogen menyatakan N genap (4 memenuhi syarat), dan $RDB_{\mathrm{netral}} = 6$ cocok dengan struktur kafein. Latihan: sebutkan mengapa rumus kandidat $\mathrm{C_9H_{15}N_4O^+}$ ($m/z\,195{,}1240$) ditolak oleh Orbitrap berakurasi $\pm 5\,\mathrm{ppm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada logika penyaringan rumus molekul; detail kode algoritma vendor tidak dibahas. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan keterampilan inti analis MS modern untuk metabolomik, proteomik (Bab 18), dan forensik (Bab 19).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengambil rumus kandidat peringkat #1 berdasar galat ppm terkecil tanpa memeriksa kecocokan pola isotop dan kimia fragmen MS/MS.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Fragmentasi Ion Tandem (CID, HCD, ETD) dan Interpretasi Spektrum</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas mekanisme aktivasi disosiasi ion tandem dalam sel tumbukan dan transfer elektron serta cara membaca urutan fragmen peptida.</p>

  <details>
  <summary><h3>A. Energi tumbukan pusat massa pada CID energi rendah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung fraksi energi tumbukan laboratorium yang benar-benar berubah menjadi energi internal pemecah ikatan.</p>
  <h4>Poin bahasan</h4>
  <p>Ketika ion prekursor bermassa $m_p$ menumbuk molekul gas target inert bermassa $m_g$ (seperti $\mathrm{N_2}$ atau $\mathrm{Ar}$), hanya sebagian energi laboratorium ($E_{\mathrm{lab}}$) yang tersedia sebagai energi pusat massa ($E_{\mathrm{cm}}$) untuk aktivasi getaran ion.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E_{\mathrm{cm}} = E_{\mathrm{lab}} \left(\frac{m_g}{m_p + m_g}\right)$. Gas lebih berat seperti argon ($40\,\mathrm{u}$) mentransfer energi lebih besar per tumbukan dibanding helium ($4\,\mathrm{u}$) atau nitrogen ($28\,\mathrm{u}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan gas argon atau nitrogen untuk disosiasi molekul besar di sel tumbukan; naikkan $E_{\mathrm{lab}}$ sebanding massa prekursor agar efisiensi fragmentasi terjaga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk ion $m_p = 500\,\mathrm{u}$ pada $E_{\mathrm{lab}} = 30\,\mathrm{eV}$, tumbukan dengan argon ($40\,\mathrm{u}$) memberi $E_{\mathrm{cm}} = 30 \times (40/540) = 2{,}22\,\mathrm{eV}$, sedangkan dengan helium ($4\,\mathrm{u}$) hanya $0{,}24\,\mathrm{eV}$. Latihan: hitung $E_{\mathrm{cm}}$ bagi prekursor $m_p = 800\,\mathrm{u}$ pada $E_{\mathrm{lab}} = 40\,\mathrm{eV}$ dengan gas target nitrogen ($28\,\mathrm{u}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kinematika tumbukan non-reaktif klasik CID energi rendah; CID energi tinggi (keV) sektor/TOF-TOF hanya disebut singkat. Sumber: de Hoffmann & Stroobant (2007), Mass Spectrometry: Principles and Applications, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan pengaturan voltase sel tumbukan q2 pada QqQ (Bab 11) dan HCD pada Orbitrap (Bab 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap energi $E_{\mathrm{lab}} = 30\,\mathrm{eV}$ seluruhnya diubah menjadi energi pemutusan ikatan ion prekursor.</p>
  </details>

  <details>
  <summary><h3>B. Perbandingan CID perangkap ion, HCD (beam-type CID), dan ETD</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih teknik fragmentasi yang tepat berdasarkan jenis modifikasi pasca-translasi dan kebutuhan massa rendah.</p>
  <h4>Poin bahasan</h4>
  <p>CID resonansi pada perangkap ion memutus ikatan terlemah (sering melepas gugus fosfat/glikan sebelum tulang punggung peptida). HCD (beam-type CID) tanpa batas 1/3 menangkap seluruh fragmen massa rendah termasuk ion pelapor TMT/iTRAQ. ETD mentransfer elektron dari anion radikal untuk memutus ikatan $\mathrm{N\text{-}C_\alpha}$ sembari menjaga modifikasi labil (fosforilasi, glikosilasi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CID/HCD terutama memproduksi seri ion **b dan y** (ikatan amida); ETD/ECD terutama memproduksi seri ion **c dan z** (ikatan $\mathrm{N\text{-}C_\alpha}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih HCD untuk proteomik bottom-up standar dan kuantifikasi TMT; pilih ETD atau hibrida EThcD saat memetakan lokasi fosforilasi, glikosilasi, atau protein utuh (top-down).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Peptida terfosforilasi sering kehilangan $\mathrm{H_3PO_4}$ ($98\,\mathrm{u}$) pada CID sehingga lokasi fosfat sulit dipastikan; pada ETD ikatan fosfoester tetap utuh pada fragmen $c$ dan $z$. Latihan: sebutkan dua alasan mengapa HCD lebih unggul daripada CID perangkap ion untuk eksperimen pelabelan isobarik TMT ($m/z\,126\text{–}131$).</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup perbandingan tiga mekanisme aktivasi utama MS/MS modern; fotodisosiasi UVPD disinggung singkat sebagai tren. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penentu kualitas identifikasi protein dan modifikasi pasca-translasi di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan CID resonansi dengan aturan 1/3 untuk menganalisis ion pelapor isobarik di $m/z\,126\text{–}131$ sehingga puncak kuantitatif lenyap.</p>
  </details>

  <details>
  <summary><h3>C. Nomenklatur Roepstorff-Fohlman-Biemann untuk fragmentasi peptida</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali dan memberi label ion fragmen a, b, c (ujung-N) serta x, y, z (ujung-C) sepanjang tulang punggung peptida.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga jenis ikatan berulang di tulang punggung peptida dapat putus: $\mathrm{C_\alpha\text{-}C}$ menghasilkan ion $a/x$, ikatan peptida $\mathrm{C\text{-}N}$ menghasilkan ion $b/y$, dan ikatan $\mathrm{N\text{-}C_\alpha}$ menghasilkan ion $c/z$. Ion yang mempertahankan ujung-N diberi huruf $a, b, c$; ujung-C diberi huruf $x, y, z$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hubungan selisih massa antara ion $b_i$ dan $y_{n-i}$ komplementer dari peptida bermassa protonasi $[M+H]^+$ adalah: $b_i + y_{n-i} = [M+H]^+ + 1{,}0073\,\mathrm{u}$ (atau $b_i + y_{n-i} = M + 2\,\mathrm{u}$ nominal).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulailah penelusuran urutan dari daerah $m/z$ tinggi (seri $y$) ke bawah; selisih massa antar dua puncak $y$ berturutan menunjukkan massa residu asam amino spesifik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk tripeptida Ala-Gly-Lys ($M = 274{,}16\,\mathrm{u}$, $[M+H]^+ = 275{,}17$): asam amino bebas ujung-C Lys bermassa $146{,}11\,\mathrm{u}$ (residu $128{,}09\,\mathrm{u}$ ditambah $\mathrm{H_2O}$ $18{,}01\,\mathrm{u}$) menghasilkan $y_1 = 147{,}11\,\mathrm{u}$, sedangkan pasangan komplementernya adalah $b_2 = 275{,}17 + 1{,}01 - 147{,}11 = 129{,}07\,\mathrm{u}$. Latihan: hitung massa residu asam amino jika selisih $y_5 - y_4 = 113{,}084\,\mathrm{u}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada aturan pemutusan tulang punggung peptida linear; peptida siklik kompleks tidak diuraikan. Sumber: de Hoffmann & Stroobant (2007), Mass Spectrometry: Principles and Applications, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar langsung penentuan urutan peptida (de novo sequencing) pada proteomik (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar pasangan komplementer $b_i$ dengan $y_i$ alih-alih $y_{n-i}$ saat memverifikasi urutan peptida.</p>
  </details>

  <details>
  <summary><h3>D. Kehilangan netral khas dan ion imonium diagnostik pada spektrum MS/MS</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan puncak kehilangan air, amonia, dan ion imonium untuk memastikan keberadaan asam amino tertentu.</p>
  <h4>Poin bahasan</h4>
  <p>Selain seri $b$ dan $y$, fragmentasi CID/HCD memunculkan kehilangan netral karakteristik seperti $\mathrm{H_2O}$ ($18\,\mathrm{u}$, khas Ser/Thr/Asp/Glu) dan $\mathrm{NH_3}$ ($17\,\mathrm{u}$, khas Arg/Lys/Gln/Asn), serta ion imonium bermassa rendah ($m/z\,60\text{–}160$) untuk residu spesifik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ion imonium penanda: His di $m/z\,110{,}07$, Phe di $m/z\,120{,}08$, Tyr di $m/z\,136{,}08$, dan Trp di $m/z\,159{,}09$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa daerah $m/z\,100\text{–}170$ pada spektrum HCD atau Q-TOF untuk mengonfirmasi cepat keberadaan asam amino aromatik maupun histidin sebelum menetapkan urutan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada peptida dengan ion $b_3 = 312{,}16\,\mathrm{u}$, munculnya puncak pendamping di $m/z\,294{,}15$ ($-18{,}01$) mendukung adanya Ser/Thr, sedangkan puncak di $m/z\,136{,}08$ mendukung adanya residu tirosin (Tyr). Latihan: sebutkan kemungkinan residu asam amino bila ditemukan puncak $m/z\,120{,}08$ dan kehilangan netral $17{,}03\,\mathrm{u}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup diagnostik fragmentasi peptida standar; identifikasi glikan diagnostik (oksonium) disebutkan secara singkat. Sumber: Dass (2007), Fundamentals of Contemporary Mass Spectrometry.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat validasi manual hasil pencarian basis data proteomik (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan keberadaan ion imonium $m/z\,120$ sebagai pasti fenilalanin tanpa memeriksa puncak komplementer lain dan akurasi massa.</p>
  </details>

  <details>
  <summary><h3>E. Aturan elektron genap dan penafsiran MS/MS molekul kecil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan aturan paritas elektron dalam memprediksi fragmen dari ion $[M+H]^+$ pada skrining obat/forensik.</p>
  <h4>Poin bahasan</h4>
  <p>Berbeda dengan EI yang melibatkan ion radikal ganjil-elektron ($OE^{+\bullet}$), MS/MS dari ESI/CI bermula dari ion genap-elektron ($EE^+$). Ion $EE^+$ sangat cenderung membelah menjadi pasangan ion $EE^+$ baru dan molekul netral ($EE^+ \to EE^+ + N$), sehingga pelepasan radikal bebas relatif jarang terjadi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh pelanggaran umum (pengecualian): pelepasan radikal metil ($15\,\mathrm{u}$) atau $\mathrm{NO_2^\bullet}$ ($46\,\mathrm{u}$) pada senyawa aromatik tersubstitusi metoksi/nitro yang stabil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menafsirkan MS/MS obat: catat kehilangan netral klasik ($18\,\mathrm{H_2O}$, $28\,\mathrm{CO}$, $44\,\mathrm{CO_2}$, $46\,\mathrm{CH_2O_2}$, $36\,\mathrm{HCl}$) lalu hubungkan ke gugus fungsi molekul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $[M+H]^+$ asam karboksilat di $m/z\,201$, kehilangan netral $\mathrm{H_2O}$ ($18$) diikuti $\mathrm{CO}$ ($28$) menghasilkan puncak $m/z\,183$ dan $155$ (total $-46\,\mathrm{u}$, kehilangan asam format). Latihan: prediksi selisih kehilangan netral jika gugus ester metil melepaskan metanol ($\mathrm{CH_3OH}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada logika elusidasi molekul kecil MS/MS; tidak menggantikan standar pembanding tersertifikasi. Sumber: McLafferty & Turecek (1993), Interpretation of Mass Spectra, Ed. 4.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat aplikatif pada konfirmasi obat dan metabolit di laboratorium forensik (Bab 19).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan langsung aturan fragmentasi radikal EI $70\,\mathrm{eV}$ pada spektrum MS/MS $[M+H]^+$ ESI tanpa memperhatikan sifat genap-elektronnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Aplikasi Spektrometri Massa dalam Proteomik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas alur kerja bottom-up dan top-down, strategi akuisisi DDA/DIA, serta kuantifikasi protein berbasis MS.</p>

  <details>
  <summary><h3>A. Pendekatan bottom-up (shotgun) dibandingkan top-down proteomics</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan alur pencernaan enzimatik peptida (bottom-up) dengan analisis protein utuh (top-down).</p>
  <h4>Poin bahasan</h4>
  <p>Pada proteomik bottom-up, protein diekstraksi, direduksi/alkilasi, lalu dipotong secara enzimatik (umumnya tripsin) menjadi peptida pendek ($7\text{–}25$ asam amino) yang mudah terionisasi dan difragmentasi. Pada top-down, protein utuh dianalisis langsung untuk memetakan proteoform dan kombinasi PTM secara menyeluruh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tripsin memotong sisi karboksil (ujung-C) dari arginin (R) dan lisin (K), kecuali jika diikuti prolin (P), sehingga hampir semua peptida triptik memiliki minimal dua muatan ($+2$ atau $+3$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan bottom-up untuk identifikasi proteom berskala ribuan protein dan sensitivitas tinggi; gunakan top-down untuk karakterisasi antibodi, histon, dan varian genetik utuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Protein berjumlah $500$ residu yang memiliki $40$ situs potong tripsin menghasilkan sekitar $41$ peptida triptik berukuran ideal ($m/z\,400\text{–}1500$). Latihan: prediksi urutan pemotongan tripsin pada sekuens `ALGKPDERFVT` dan hitung jumlah fragmen yang dihasilkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas konsep strategis proteomik berbasis MS; rincian protokol gel 2D atau preparasi sampel seluler lengkap tidak diuraikan. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan ionisasi ESI (Bab 7), MALDI (Bab 9), dan fragmentasi b/y/c/z (Bab 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan digesti tanpa langkah alkilasi sistein sehingga jembatan disulfida membentuk kembali dan merusak efisiensi identifikasi peptida.</p>
  </details>

  <details>
  <summary><h3>B. Identifikasi protein: PMF vs pencarian basis data MS/MS dan FDR</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan konsep Peptide Mass Fingerprinting (PMF), pencarian skor MS/MS, serta pengendalian False Discovery Rate.</p>
  <h4>Poin bahasan</h4>
  <p>PMF mencocokkan daftar massa peptida tunggal (biasanya dari MALDI-TOF) terhadap daftar potong teoritis protein. Untuk sampel kompleks, pencarian basis data MS/MS membandingkan spektrum fragmen terukur terhadap spektrum teoritis lalu menggunakan basis data target-decoy untuk menghitung False Discovery Rate (FDR).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$FDR \approx \frac{N_{\mathrm{decoy}}}{N_{\mathrm{target}}}$, dengan ambang standar proteomik sebesar $FDR \le 1\%$ pada tingkat PSM maupun protein.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu aktifkan pencarian basis data umpan balik (decoy) dan catat batas kesalahan massa prekursor ($\pm 10\,\mathrm{ppm}$ untuk Orbitrap) serta fragmen guna menjaga kepercayaan statistik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika hasil pencarian mengidentifikasi $4500$ kecocokan target dan $45$ kecocokan decoy di atas ambang skor tertentu, maka estimasi $FDR = 45/4500 = 1{,}0\%$. Latihan: hitung batas maksimum jumlah decoy yang diizinkan bila ditemukan $3200$ target pada $FDR \le 1\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada prinsip validasi statistik identifikasi; kode perangkat lunak spesifik (Sequest, Mascot, MaxQuant) tidak dibahas. Sumber: de Hoffmann & Stroobant (2007), Mass Spectrometry: Principles and Applications, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan langsung akurasi massa ppm (Bab 2) dan pemetaan ion fragmen (Bab 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan seluruh hasil identifikasi tanpa penyaringan FDR decoy sehingga dipenuhi kecocokan positif palsu.</p>
  </details>

  <details>
  <summary><h3>C. Strategi akuisisi data: DDA, DIA, dan PRM/SRM</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih mode akuisisi yang sesuai untuk penemuan eksploratif, kuantifikasi bebas-bias, maupun validasi target.</p>
  <h4>Poin bahasan</h4>
  <p>Data-Dependent Acquisition (DDA) memilih $N$ puncak prekursor paling kuat pada MS1 untuk diisolasi dan difragmentasi. Data-Independent Acquisition (DIA/SWATH) memfragmentasi seluruh ion di dalam jendela massa lebar berurutan sehingga mengurangi data hilang (missing values). PRM/SRM menargetkan daftar kecil peptida spesifik dengan sensitivitas tertinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh DIA: jendela isolasi $10\,\mathrm{u}$ memindai $m/z\,400\text{–}900$ secara berurutan menghasilkan $50$ spektrum MS2 komposit per siklus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan DDA untuk eksplorasi awal dan pembangunan pustaka spektrum; gunakan DIA untuk kohort besar dengan reproduksibilitas tinggi; gunakan SRM/PRM untuk validasi biomarker klinis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu siklus DIA terdiri atas 1 MS1 dan 40 jendela MS2 berdurasi masing-masing $50\,\mathrm{ms}$, total waktu siklus $2{,}05\,\mathrm{s}$. Untuk lebar puncak kromatografi $20\,\mathrm{s}$, diperoleh sekitar $9{,}8$ titik per puncak. Latihan: hitung lebar jendela seragam yang dibutuhkan untuk mencakup rentang $m/z\,400\text{–}1000$ dalam 30 jendela DIA.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas arsitektur strategi akuisisi MS proteomik; optimasi gradien LC panjang dibahas di Buku 02. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan pemanfaatan keunggulan kecepatan Q-TOF (Bab 12) dan resolusi Orbitrap (Bab 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan jendela isolasi DIA terlalu lebar pada sampel plasma ultra-kompleks sehingga spektrum MS2 menjadi terlalu penuh dan dekonvolusi gagal.</p>
  </details>

  <details>
  <summary><h3>D. Kuantifikasi proteomik: label-free (LFQ), SILAC, dan TMT</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan pendekatan kuantifikasi relatif dan absolut dalam eksperimen proteomik modern.</p>
  <h4>Poin bahasan</h4>
  <p>Label-Free Quantification (LFQ) membandingkan luas puncak kromatografi ion (XIC) antar injeksi. SILAC memberi label isotop stabil di dalam kultur sel sehingga sampel dicampur sejak awal. TMT menggunakan label kimia isobarik yang memiliki massa MS1 identik tetapi memunculkan ion pelapor berbeda pada MS2/HCD.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelebihan TMT mencakup kemampuan multiplexing hingga $16\text{–}18+$ sampel dalam satu injeksi, memangkas waktu instrumen dan mengurangi variasi antar-run.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih SILAC untuk perbandingan kultur sel presisi tinggi; pilih TMT untuk sampel jaringan/klinis dalam jumlah besar; pilih LFQ saat biaya label dibatasi atau sampel sangat beragam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika eksperimen membandingkan 16 pasien dengan 3 ulangan teknis, metode LFQ membutuhkan $48$ injeksi terpisah, sedangkan TMT-16plex hanya membutuhkan $3$ injeksi gabungan (penghematan waktu $16\times$). Latihan: sebutkan mengapa TMT memerlukan HCD atau MS3 agar kuantifikasi rasio ion pelapor akurat.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada prinsip perbandingan kuantifikasi MS; analisis bioinformatika lanjutan tidak diuraikan. Sumber: Dass (2007), Fundamentals of Contemporary Mass Spectrometry.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan kemampuan deteksi massa rendah HCD (Bab 17) dan pengamatan intensitas MS1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan efek kompresi rasio (ratio compression) akibat ko-isolasi prekursor latar saat menganalisis data TMT hanya pada MS2 tanpa pemisahan memadai.</p>
  </details>

  <details>
  <summary><h3>E. Pemetaan modifikasi pasca-translasi (PTM) utama</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan pergeseran massa khas dan tantangan pengayaan analit untuk fosforilasi, asetilasi, dan glikosilasi.</p>
  <h4>Poin bahasan</h4>
  <p>Modifikasi pasca-translasi menggeser massa residu asam amino secara tepat: fosforilasi ($+79{,}9663\,\mathrm{u}$ pada Ser/Thr/Tyr), asetilasi ($+42{,}0106\,\mathrm{u}$ pada Lys), oksidasi Met ($+15{,}9949\,\mathrm{u}$), serta metilasi ($+14{,}0157\,\mathrm{u}$). Karena stoikiometrinya rendah, pengayaan khusus (IMAC/TiO$_2$ untuk fosfopeptida) sering kali wajib.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jangan menyamakan asetilasi Lys ($+42{,}0106\,\mathrm{u}$) dengan trimetilasi Lys ($+42{,}0470\,\mathrm{u}$): selisihnya hanya $0{,}0364\,\mathrm{u}$ dan wajib dibedakan oleh HRMS.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aktifkan pencarian modifikasi variabel yang relevan saja agar ruang pencarian tidak membengkak dan menurunkan sensitivitas FDR; verifikasi lokasi residu PTM menggunakan fragmen penentu situs.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk membedakan peptida terasetilasi vs tertri-metilasi pada $m/z\,1000$ ($\Delta M = 0{,}0364\,\mathrm{u}$), daya pisah minimum adalah $R = 1000 / 0{,}0364 \approx 27\,473$. Latihan: hitung selisih massa eksak antara oksidasi metionin ($+15{,}9949\,\mathrm{u}$) dan penambahan gugus metil ($+14{,}0157\,\mathrm{u}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas identifikasi PTM di sisi perhitungan dan fragmentasi MS; protokol kimia pengayaan IMAC tidak dirinci. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan sinergi resolusi tinggi Orbitrap/FT-ICR (Bab 14) dengan fragmentasi ETD (Bab 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan sepuluh jenis modifikasi variabel sekaligus ke dalam mesin pencari sehingga memperbanyak positif palsu dan memperlama komputasi drastis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Aplikasi Forensik, Kalibrasi, Kuantifikasi, dan Penjaminan Mutu MS</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum penerapan spektrometri massa pada forensik, penjaminan mutu kalibrasi massa, kuantifikasi berbasis SIL-IS, dan pemeliharaan dasar.</p>

  <details>
  <summary><h3>A. Skrining toksikologi forensik, penyalahgunaan zat, dan ion ratio</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kriteria konfirmasi hukum identitas obat dan metabolit melalui waktu retensi serta rasio ion diagnostik.</p>
  <h4>Poin bahasan</h4>
  <p>Dalam forensik dan uji doping, hasil skrining awal wajib dikonfirmasi dengan MS (biasanya QqQ MRM atau HRMS). Kriteria konfirmasi umumnya menuntut kesesuaian waktu retensi serta minimal satu rasio ion qualifier/quantifier yang masuk dalam rentang toleransi terhadap standar acuan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi rasio ion (mis. pedoman WADA/ANSI): jika rasio ion acuan $>50\%$, penyimpangan maksimum umumnya $\pm 20\%$ relatif; untuk rasio $20\text{–}50\%$, toleransi $\pm 25\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau minimal dua transisi MRM (satu quantifier, satu qualifier) atau spektrum HRMS dengan minimal 2 fragmen diagnostik akurat ($<5\,\mathrm{ppm}$) untuk setiap analit forensik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika standar acuan memiliki rasio ion qualifier/quantifier $40\%$, dengan toleransi relatif $\pm 25\%$, rentang yang diterima pada sampel adalah $40\% \pm 10\%$ ($30\%\text{–}50\%$). Latihan: tentukan rentang penerimaan bila rasio ion acuan sebesar $60\%$ dengan toleransi $\pm 20\%$ relatif.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kriteria analitik MS forensik; prosedur hukum rantai bukti (chain of custody) tidak dibahas rinci. Sumber: Skoog et al. (2018), Principles of Instrumental Analysis, Ed. 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan mode MRM QqQ (Bab 11) dan konfirmasi massa akurat (Bab 2 dan Bab 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil positif forensik hanya dari kecocokan satu transisi MRM tanpa memeriksa rasio ion qualifier.</p>
  </details>

  <details>
  <summary><h3>B. Analisis residu bahan peledak, akselerator kebakaran, dan tinta</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali pemilihan mode ionisasi optimal untuk berbagai kelas bukti fisik forensik.</p>
  <h4>Poin bahasan</h4>
  <p>Senyawa bahan peledak nitro (TNT, RDX, PETN) memberi sinyal sangat sensitif dalam mode negatif APCI/ESI atau ECNI (Bab 6) sebagai ion radikal $M^{-\bullet}$ atau aduk nitrat/format $[M+\mathrm{NO_3}]^-$. Hidrokarbon akselerator kebakaran umumnya disaring dengan EI (tanpa mengulas kolom GC di sini).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh aduk diagnostik RDX ($M = 222\,\mathrm{Da}$): dalam ESI/APCI negatif dengan aditif format terbentuk $[M+\mathrm{HCOO}]^-$ pada $m/z\,267$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pelarut pengumpul swab bersih bebas ftalat/siloksan dan jalankan blangko instrumen serta blangko matriks sebelum membaca sampel barang bukti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sampel swab menampilkan puncak pada $m/z\,267$ (format aduk RDX) dan transisi MRM $267 \to 46$ ($\mathrm{NO_2^-}$), hal ini mengindikasikan kuat adanya nitroamina RDX. Latihan: prediksi $m/z$ ion aduk nitrat $[M+\mathrm{NO_3}]^-$ (massa $\mathrm{NO_3^-} = 62\,\mathrm{u}$) bagi PETN ($M = 316\,\mathrm{Da}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup pilihan mode MS bagi analit forensik umum; detail kromatografi gas untuk akselerator kebakaran dibahas di Buku 01. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kemampuan ECNI (Bab 6) dan APCI (Bab 8) ke kebutuhan laboratorium forensik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan hanya mode ion positif ESI untuk mendeteksi RDX/PETN sehingga sinyal bahan peledak terlewat total.</p>
  </details>

  <details>
  <summary><h3>C. Kuantifikasi presisi tinggi menggunakan standar internal berlabel isotop stabil (SIL-IS)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa standar internal berlabel isotop ($^2\mathrm{H}, ^{13}\mathrm{C}, ^{15}\mathrm{N}$) mengompensasi kehilangan preparasi dan efek matriks.</p>
  <h4>Poin bahasan</h4>
  <p>SIL-IS memiliki sifat fisikokimia, waktu retensi, dan efisiensi ionisasi yang hampir identik dengan analit asli tetapi berbeda beberapa satuan massa sehingga dapat dibedakan oleh analisator MS. Rasio luas puncak analit terhadap SIL-IS meniadakan variasi volume injeksi, pemulihan ekstraksi, dan penekanan ion.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva kalibrasi dibuat dengan memplot rasio luas puncak $A_{\mathrm{analit}} / A_{\mathrm{SIL\text{-}IS}}$ terhadap rasio konsentrasi $C_{\mathrm{analit}} / C_{\mathrm{SIL\text{-}IS}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih SIL-IS dengan pergeseran massa minimal $+3$ hingga $+5\,\mathrm{u}$ (lebih baik label $^{13}\mathrm{C}$ atau $^{15}\mathrm{N}$ daripada deuterasi berlebih) agar puncak tidak tumpang tindih dengan isotop alami $M+1/M+2$ analit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika konsentrasi analit dalam sampel menghasilkan rasio $A_{\mathrm{analit}}/A_{\mathrm{IS}} = 1{,}45$ dan persamaan garis kalibrasi adalah $y = 0{,}020 x + 0{,}05$ (dengan $x$ dalam $\mathrm{ng/mL}$), maka $x = (1{,}45 - 0{,}05)/0{,}020 = 70{,}0\,\mathrm{ng/mL}$. Latihan: hitung konsentrasi bila $y = 0{,}85$ pada kurva yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penggunaan SIL-IS dalam kuantifikasi MS; tidak mengulas perhitungan statistik regresi berbobot lengkap ($1/x^2$). Sumber: de Hoffmann & Stroobant (2007), Mass Spectrometry: Principles and Applications, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi solusi utama mengatasi penekanan ion ESI (Bab 7) dalam analisis klinis dan forensik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai label deuterasi terlalu banyak (mis. $d_{10}$) pada kromatografi fase terbalik sehingga terjadi pergeseran waktu retensi antara analit dan SIL-IS.</p>
  </details>

  <details>
  <summary><h3>D. Kalibrasi eksternal, kalibrasi internal (lock mass), dan pemantauan galat ppm</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan kalibrasi eksternal berkala dengan koreksi internal real-time untuk menjaga akurasi massa di bawah 2 ppm.</p>
  <h4>Poin bahasan</h4>
  <p>Kalibrasi eksternal menggunakan larutan standar multifungsi (mis. natrium format, CsI, PPG, atau PFTBA) untuk memetakan sinyal instrumen ke sumbu $m/z$. Kalibrasi internal (lock mass) menambahkan ion acuan berintensitas konstan pada setiap pindaian guna mengompensasi pergeseran termal maupun fluktuasi tegangan secara real-time.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika ion lock mass acuan memiliki massa teori $445{,}1200\,\mathrm{u}$ dan terukur $445{,}1218\,\mathrm{u}$ (galat $+4{,}0\,\mathrm{ppm}$), seluruh spektrum pada pindaian tersebut dikoreksi sebesar $-4{,}0\,\mathrm{ppm}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan kalibrasi eksternal saat awal rangkaian analisis (atau sesuai jadwal QC harian), serta aktifkan lock mass pada Q-TOF/Orbitrap untuk rangkaian injeksi panjang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika puncak analit terukur di $m/z = 300{,}1612$ sementara lock mass terukur bergeser $+4{,}0\,\mathrm{ppm}$, koreksi proporsional menggeser puncak analit sebesar $-300{,}1612 \times 4{,}0\times 10^{-6} = -0{,}0012\,\mathrm{u}$ ke $300{,}1600\,\mathrm{u}$. Latihan: hitung massa terkoreksi untuk analit terukur $m/z\,500{,}2500$ bila lock mass menunjukkan bias $+2{,}5\,\mathrm{ppm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada prosedur umum kalibrasi sumbu $m/z$ instrumen MS modern. Sumber: Gross (2017), Mass Spectrometry: A Textbook, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keandalan identifikasi rumus molekul (Bab 16) dan pemetaan proteomik (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan analisis massa akurat HRMS selama berminggu-minggu tanpa kalibrasi ulang atau pemeriksaan lock mass.</p>
  </details>

  <details>
  <summary><h3>E. Pemeliharaan preventif sumber ion, pemeriksaan vakum, dan penanganan gangguan umum</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun daftar periksa diagnostik rutin untuk menjaga kestabilan sinyal, resolusi, dan umur pakai instrumen.</p>
  <h4>Poin bahasan</h4>
  <p>Gangguan paling sering pada MS berasal dari kontaminasi sumber ion (endapan garam/matriks pada kapiler/skimmer), kebocoran vakum mikro (sambungan ferrule/O-ring), serta degradasi detektor atau lampu/filamen. Pemantauan tren auto-tune mengungkap masalah sebelum instrumen gagal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indikator kesehatan utama: tekanan vakum dasar analisator, arus emisi/tegangan EM, sensitivitas dan lebar puncak kalibran, serta latar belakang siloksan/ftalat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jadwalkan pembersihan sumber ion secara berkala, ganti oli pompa mekanik sesuai jam kerja, simpan catatan kontrol grafik SST (System Suitability Test) harian, dan selalu bilas sistem dengan pelarut bersih pasca-penggunaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sinyal kalibran standar turun $>50\%$ sementara tekanan vakum dan tegangan EM normal, penyebab tersering adalah pengotoran lubang transfer/skimmer di sumber ion. Jika tekanan vakum naik $5\times$, periksa dulu kebocoran udara (munculnya puncak $\mathrm{N_2}$ di $m/z\,28$ dan $\mathrm{O_2}$ di $m/z\,32$ pada EI). Latihan: sebutkan tindakan pemeriksaan pertama saat puncak $m/z\,414$ (ftalat/siloksan) tiba-tiba mendominasi spektrum latar.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Buku 03 dengan praktik pemeliharaan preventif dasar MS tanpa mengulas pemeliharaan kolom atau injektor GC (Buku 01). Sumber: Skoog et al. (2022), Fundamentals of Analytical Chemistry, Ed. 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menyimpulkan seluruh rangkaian operasional sumber (Bab 4–9), analisator (Bab 10–14), dan detektor (Bab 15).</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan tegangan penguat detektor EM untuk menutupi penurunan sinyal akibat sumber ion kotor sehingga memperpendek umur detektor.</p>
  </details>
</details>

<h2>Referensi Utama</h2>
<ol>
  <li>Gross, J. H. (2017). <em>Mass Spectrometry: A Textbook</em> (Ed. 3). Springer International Publishing. ISBN 978-3-319-54397-0. DOI: 10.1007/978-3-319-54398-7. <a href="https://ms-textbook.com/other-editions-of-mass-spectrometry-a-textbook/3rd-edition-in-english/">Tautan</a></li>
  <li>de Hoffmann, E., &amp; Stroobant, V. (2007). <em>Mass Spectrometry: Principles and Applications</em> (Ed. 3). John Wiley &amp; Sons. ISBN 978-0-470-03310-4. <a href="https://www.wiley.com/en-us/shop/general-chemistry/mass-spectrometry-principles-and-applications-3rd-edition-p-9780470033104">Tautan</a></li>
  <li>Dass, C. (2007). <em>Fundamentals of Contemporary Mass Spectrometry</em>. John Wiley &amp; Sons. ISBN 978-0-471-68229-5. <a href="https://www.wiley.com/en-us/shop/general-chemistry/fundamentals-of-contemporary-mass-spectrometry-p-9780470118481">Tautan</a></li>
  <li>McLafferty, F. W., &amp; Turecek, F. (1993). <em>Interpretation of Mass Spectra</em> (Ed. 4). University Science Books. ISBN 978-0-935702-25-5. <a href="https://www.abebooks.co.uk/book-search/title/interpretation-of-mass-spectra/author/mclafferty-fred-w-turecek/">Tautan</a></li>
  <li>Skoog, D. A., Holler, F. J., &amp; Crouch, S. R. (2018). <em>Principles of Instrumental Analysis</em> (Ed. 7). Cengage Learning. ISBN 978-1-305-57721-3.</li>
  <li>Skoog, D. A., West, D. M., Holler, F. J., &amp; Crouch, S. R. (2022). <em>Fundamentals of Analytical Chemistry</em> (Ed. 10). Cengage Learning. ISBN 978-0-357-45039-0.</li>
</ol>

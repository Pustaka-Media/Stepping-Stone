<h1>Kimia Pembakaran: Entalpi Pembentukan dan Temperatur Adiabatik</h1>

<h2>Daftar Bab Buku 69</h2>

<p><strong>Batas Cakupan:</strong> Termokimia pembakaran: entalpi pembentukan (∆Hf°) dan entalpi reaksi; pembakaran stokiometrik versus aktual (excess air); temperatur nyala adiabatik; analisis Orsat–Ostwald; nilai kalor pembakaran (HHV/LHV); perhitungan perubahan entropi dan generasi entropi dalam pembakaran; penerapan pada boiler dan gas turbin; perbandingan bahan bakar berdasarkan energi spesifik; perhitungan kesetimbangan dan disosiasi ada di Buku 71 (Konversi Energi dan Termofluida); di sini neraca entalpi dan temperatur nyala adiabatik. TIDAK membahas reaksi kimia non-pembakaran dan kinetika penuh (milik Buku 71 (Konversi Energi dan Termofluida)), tidak membahas konstruksi ketel dan burner (milik Buku 36 (Konversi Energi dan Termofluida)), dan tidak membahas emisi polutan (milik Buku 20 (Konversi Energi dan Termofluida)).</p>

<details>
<summary><h2>Bab 1: Peta dan Kedudukan Termokimia Pembakaran</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini memetakan ruang lingkup termokimia pembakaran berbasis Hukum Pertama dan Kedua Termodinamika, konvensi tanda energi, serta batas tegas terhadap kesetimbangan kimia/disosiasi (Buku 71), konstruksi ketel/burner (Buku 36), dan emisi polutan (Buku 20).</p>

  <details>
  <summary><h3>A. Hakikat Pembakaran sebagai Reaksi Eksotermis dan Konversi Energi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami pembakaran sebagai reaksi oksidasi cepat yang mengonversi energi ikatan kimia menjadi energi termal dan kerja.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran ikatan kimia sebagai penyimpan energi internal pada bahan bakar fosil dan hayati.</li>
    <li>Perbedaan reaksi pembakaran lengkap (CO₂ dan H₂O) vs tidak lengkap (CO, H₂, jelaga).</li>
    <li>Rantai konversi dari energi kimia ke panas, tekanan, dan daya poros mesin.</li>
    <li>Penggunaan satuan SI terstandar (kJ/kmol, MJ/kg, kW) dalam seluruh buku.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembakaran adalah reaksi eksotermis antara bahan bakar (fuel) dan oksidator (udara/O₂); laju pelepasan kalor dilambangkan $\dot{Q}$ (kW) dan entalpi reaksi $\Delta H_r$ (kJ/kmol).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$\dot{Q}_{\text{keluar}} = \dot{m}_f \cdot \text{LHV} \cdot \eta_{\text{pembakaran}}$ dengan $\dot{m}_f$ (kg/s) dan LHV (kJ/kg).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pembakar gas alam membakar $\dot{m}_f = 0{,}05\ \mathrm{kg/s}$ metana ($\text{LHV} = 50{,}01\ \mathrm{MJ/kg}$) dengan efisiensi $98\%$. Laju kalor yang dilepaskan adalah $\dot{Q} = 0{,}05 \times 50\,010 \times 0{,}98 = 2450{,}5\ \mathrm{kW}$. Latihan: hitung $\dot{m}_f$ jika target panas ruang bakar $1{,}8\ \mathrm{MW}$ pada efisiensi $96\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanisme radikal bebas maupun laju reaksi elementer (dibahas di Buku 71).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan energi bagi seluruh Bab 2–19; mengacu pada Çengel, Boles, & Kanoğlu (2019, Bab 15).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan energi kimia yang dilepas dengan daya listrik akhir tanpa memperhitungkan efisiensi siklus termal.</p>

  </details>

  <details>
  <summary><h3>B. Konvensi Tanda Kalor, Kerja, dan Entalpi Reaksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan konvensi tanda termodinamika yang konsisten untuk sistem bereaksi tertutup maupun terbuka.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kalor masuk ke sistem bernilai positif ($Q > 0$); kalor dilepas ke lingkungan bernilai negatif ($Q < 0$).</li>
    <li>Kerja keluar dari sistem bernilai positif ($W > 0$) sesuai konvensi teknik mesin.</li>
    <li>Perubahan entalpi reaksi eksotermis selalu negatif ($\Delta H_r < 0$).</li>
    <li>Konsistensi konversi antara nilai kalor positif (HHV/LHV > 0) dan entalpi pembakaran negatif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$Q = Q_{\text{masuk}} - Q_{\text{keluar}}$; $W = W_{\text{keluar}} - W_{\text{masuk}}$; $\Delta H_r = H_{\text{produk}} - H_{\text{reaktan}}$ (kJ/kmol bahan bakar).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$\text{HHV} = -\Delta h_c^\circ\big|_{\text{H}_2\text{O}(l)} > 0$ dan $\text{LHV} = -\Delta h_c^\circ\big|_{\text{H}_2\text{O}(g)} > 0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pembakaran $1\ \mathrm{kmol}$ $\mathrm{CH_4}$ menghasilkan $\Delta H_r^\circ = -890\,330\ \mathrm{kJ/kmol}$ (air cair). Dengan konvensi nilai kalor positif, $\text{HHV} = 890\,330 / 16{,}043 = 55{,}50\ \mathrm{MJ/kg}$. Latihan: nyatakan $\Delta H_r^\circ = -2\,043\,990\ \mathrm{kJ/kmol}$ propana ($M = 44{,}097\ \mathrm{kg/kmol}$) sebagai LHV dalam MJ/kg.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menetapkan konvensi tanda klasik teknik mesin (Moran et al., 2018, Bab 13).</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan tanda pada neraca energi Bab 8, Bab 9, dan iterasi $T_{\mathrm{ad}}$ di Bab 10. Rujukan: Çengel, Boles, & Kanoğlu (2019), Bab 15; Moran dkk. (2018), Bab 13.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai LHV bertanda positif langsung ke ruas kanan persamaan $\Delta H_r = H_P - H_R$ sehingga menghasilkan $T_{\mathrm{ad}}$ lebih rendah dari suhu ruang.</p>

  </details>

  <details>
  <summary><h3>C. Batas Cakupan terhadap Buku 71, Buku 36, dan Buku 20</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan garis demarkasi antara termokimia kesetimbangan semu/neraca entalpi dan tiga buku pendamping.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fokus Buku 69: stoikiometri, $\Delta H_f^\circ$, HHV/LHV, Orsat–Ostwald, $T_{\mathrm{ad}}$ tanpa disosiasi, entropi, dan aplikasi boiler/turbin.</li>
    <li>Cakupan Buku 71: kesetimbangan kimia ($K_p$), disosiasi suhu tinggi, dan kinetika reaksi penuh.</li>
    <li>Cakupan Buku 36: konstruksi fisik ketel uap, pipa api/air, dan desain mekanis burner.</li>
    <li>Cakupan Buku 20: kimia pembentukan polutan NOₓ, SOₓ, partikulat, dan teknologi pengendalian emisi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model pembakaran Buku 69 menggunakan asumsi pembakaran sempurna (atau fraksi CO tertentu dari data Orsat) pada kondisi tunak/volume konstan tanpa iterasi $K_p(T)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kelayakan model: jika $T_{\mathrm{ad}} < 2000\ \mathrm{K}$, galat akibat pengabaian disosiasi $\mathrm{CO_2}$ umumnya $< 20\ \mathrm{K}$; di atas $2200\ \mathrm{K}$ wajib dirujuk ke Buku 71.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pembakaran $\mathrm{CH_4}$ dengan $20\%$ udara berlebih, $T_{\mathrm{ad}} \approx 2056\ \mathrm{K}$ sehingga pendekatan Buku 69 memadai. Sebaliknya, pada $\mathrm{CH_4/O_2}$ murni ($T_{\mathrm{ad}}$ ideal $> 5000\ \mathrm{K}$), disosiasi mendominasi sehingga wajib dialihkan ke Buku 71. Latihan: klasifikasikan kasus turbin gas $T_4 = 1500\ \mathrm{K}$ apakah cukup memakai model tanpa disosiasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Peta cakupan ini tidak menggantikan pembahasan teknis di Buku 71, 36, dan 20.</p>

  <h4>Keterkaitan</h4>
  <p>Berlaku sebagai acuan konsistensi silang di label Batas Cakupan setiap bab. Rujukan: Çengel, Boles, & Kanoğlu (2019), Bab 15; Moran dkk. (2018), Bab 13.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira model tanpa disosiasi selalu akurat pada pengayaan oksigen tinggi di atas $50\%$.</p>

  </details>

  <details>
  <summary><h3>D. Sistem Satuan SI, Basis Molar, dan Basis Massa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu mengonversi seluruh besaran termokimia antara basis molar (kmol) dan basis massa (kg) tanpa kehilangan ketelitian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan massa molar $M_i$ (kg/kmol) dan konstanta gas universal $\bar{R} = 8{,}31446\ \mathrm{kJ/(kmol\cdot K)}$.</li>
    <li>Alasan neraca atom dilakukan pada basis molar sementara laju aliran industri dinyatakan dalam kg/s.</li>
    <li>Konversi energi spesifik molar $\bar{h}$ (kJ/kmol) ke basis massa $h = \bar{h}/M$ (kJ/kg).</li>
    <li>Ketelitian angka penting untuk massa molar karbon, hidrogen, oksigen, dan nitrogen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$n = m/M$ (kmol); $\bar{h} = M \cdot h$ (kJ/kmol); $\bar{R} = 8{,}31446\ \mathrm{kJ/(kmol\cdot K)}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Massa molar campuran: $M_{\text{mix}} = \sum y_i M_i$, dengan $y_i$ fraksi mol komponen ke-$i$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk udara kering ($21\%\ \mathrm{O_2}$, $79\%\ \mathrm{N_2}$), $M_{\text{udara}} = 0{,}21(31{,}998) + 0{,}79(28{,}014) = 28{,}85\ \mathrm{kg/kmol}$ (nilai tabel standar termasuk argon: $28{,}97\ \mathrm{kg/kmol}$). Latihan: hitung massa molar gas sintesis $40\%\ \mathrm{CO}$ dan $60\%\ \mathrm{H_2}$ (basis mol).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas satuan imperial (Btu/lbm) kecuali catatan konversi singkat.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan di seluruh perhitungan stoikiometri Bab 2–3 dan tabel sifat NIST-JANAF (Chase, 1998).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi entalpi reaksi per kmol bahan bakar dengan massa molar udara atau total campuran produk.</p>

  </details>

  <details>
  <summary><h3>E. Standar Referensi Termokimia dan Sumber Data Utama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi tabel sifat dan standar uji internasional yang menjadi acuan perhitungan pembakaran industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran Tabel NIST-JANAF (Chase, 1998) untuk $\Delta H_f^\circ$, $S^\circ$, dan $c_p(T)$ gas ideal.</li>
    <li>Penggunaan buku ajar baku: Turns & Haworth (2021), Moran et al. (2018), Çengel et al. (2019), dan Glassman et al. (2014).</li>
    <li>Standar pengujian kalor: ASTM D240 (cair), ISO 1928 (padat), dan ASME PTC 4-2013 (R2023) untuk ketel uap.</li>
    <li>Pentingnya konsistensi keadaan referensi ($T_{\text{ref}} = 298{,}15\ \mathrm{K}$, $p^\circ = 0{,}1\ \mathrm{MPa}$ atau $1\ \mathrm{atm}$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi superskrip derajat ($^\circ$) menandakan keadaan standar termokimia pada $T_{\text{ref}} = 298{,}15\ \mathrm{K}$ ($25^\circ\mathrm{C}$) dan tekanan $p^\circ = 1\ \mathrm{bar} = 100\ \mathrm{kPa}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perbedaan energi entalpi gas ideal akibat acuan $1\ \mathrm{bar}$ vs $1\ \mathrm{atm}$ adalah nol, sedangkan koreksi entropi molar sebesar $\bar{R}\ln(101{,}325/100) = 0{,}110\ \mathrm{kJ/(kmol\cdot K)}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada entropi standar $\mathrm{O_2}$ ($205{,}033\ \mathrm{kJ/(kmol\cdot K)}$ pada $1\ \mathrm{atm}$), selisih akibat pergeseran ke $1\ \mathrm{bar}$ adalah $+0{,}110\ \mathrm{kJ/(kmol\cdot K)}$ atau $0{,}054\%$. Latihan: periksa apakah galat tekanan referensi tersebut signifikan dibanding ketidakpastian pengukuran suhu $\pm 2\ \mathrm{K}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup basis data kinetika reaksi seperti GRI-Mech (milik Buku 71).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan verifikasi data numerik di Bab 4, 5, 6, 7, 14, dan 16. Rujukan: Çengel, Boles, & Kanoğlu (2019), Bab 15; Moran dkk. (2018), Bab 13.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur nilai $\Delta H_f^\circ$ dari dua tabel yang menggunakan suhu referensi berbeda ($0\ \mathrm{K}$ vs $298{,}15\ \mathrm{K}$).</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Komposisi Udara, Bahan Bakar, dan Stoikiometri Dasar</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun aturan kekekalan atom untuk reaksi pembakaran hidrokarbon, bahan bakar beroksigen, serta campuran gas, termasuk konversi fraksi massa dan fraksi mol sebagai fondasi perhitungan udara teoretis.</p>

  <details>
  <summary><h3>A. Model Udara Kering Standar dan Peran Nitrogen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan komposisi udara standar $21\%\ \mathrm{O_2} / 79\%\ \mathrm{N_2}$ dalam persamaan reaksi kimia.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komposisi udara riil (N₂, O₂, Ar, CO₂) dan penyederhanaan menjadi $1\ \mathrm{kmol}\ \mathrm{O_2} + 3{,}76\ \mathrm{kmol}\ \mathrm{N_2}$.</li>
    <li>Rasio volume/mol nitrogen terhadap oksigen $79/21 = 3{,}762 \approx 3{,}76$.</li>
    <li>Nitrogen sebagai gas inert penyerap panas yang menurunkan $T_{\mathrm{ad}}$.</li>
    <li>Kapan kelembapan udara atmosfer wajib dimasukkan dalam neraca air.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu kmol oksigen dalam udara membawa $3{,}76\ \mathrm{kmol}$ gas inert (dinyatakan sebagai $\mathrm{N_2}$), sehingga $1\ \mathrm{kmol}\ \mathrm{O_2} + 3{,}76\ \mathrm{kmol}\ \mathrm{N_2} = 4{,}76\ \mathrm{kmol}$ udara.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$n_{\text{udara}} = 4{,}76\,n_{\mathrm{O_2}}$; $n_{\mathrm{N_2}} = 3{,}76\,n_{\mathrm{O_2}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk membakar $1\ \mathrm{kmol}$ $\mathrm{CH_4}$ secara stoikiometrik dibutuhkan $2\ \mathrm{kmol}$ $\mathrm{O_2}$, sehingga jumlah udara kering adalah $2 \times 4{,}76 = 9{,}52\ \mathrm{kmol}$ dengan $\mathrm{N_2}$ sebesar $7{,}52\ \mathrm{kmol}$. Latihan: hitung total kmol udara dan $\mathrm{N_2}$ untuk $3\ \mathrm{kmol}$ $\mathrm{C_3H_8}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembentukan NOₓ termal dari nitrogen pada suhu tinggi (Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi komponen wajib pada semua persamaan reaksi Bab 3, 10, 11, dan 12. Rujukan: Turns & Haworth (2021), Bab 2 (Stoichiometry); Moran dkk. (2018), Bab 13.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rasio massa ($0{,}77/0{,}23$) alih-alih rasio mol ($0{,}79/0{,}21 = 3{,}76$) di depan koefisien $\mathrm{N_2}$.</p>

  </details>

  <details>
  <summary><h3>B. Penyetaraan Reaksi Pembakaran Hidrokarbon ($\mathrm{C}_x\mathrm{H}_y$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyetarakan reaksi pembakaran lengkap hidrokarbon berdasarkan kekekalan atom C, H, O, dan N.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip kekekalan jumlah atom tiap unsur di ruas reaktan dan produk.</li>
    <li>Rumus umum koefisien stoikiometrik $a_{\text{th}} = x + y/4$ untuk $\mathrm{C}_x\mathrm{H}_y$.</li>
    <li>Contoh pembakaran gas (metana, etana, propana) dan cair (oktana).</li>
    <li>Pemeriksaan ulang keseimbangan atom kanan vs kiri sebelum menghitung energi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\mathrm{C}_x\mathrm{H}_y + a_{\text{th}}(\mathrm{O_2} + 3{,}76\mathrm{N_2}) \rightarrow x\mathrm{CO_2} + \frac{y}{2}\mathrm{H_2O} + 3{,}76\,a_{\text{th}}\mathrm{N_2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$a_{\text{th}} = x + \frac{y}{4}$ (kmol $\mathrm{O_2}$ per kmol bahan bakar).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk iso-oktana $\mathrm{C_8H_{18}}$: $a_{\text{th}} = 8 + 18/4 = 12{,}5\ \mathrm{kmol}\ \mathrm{O_2}$, menghasilkan $8\ \mathrm{CO_2}$, $9\ \mathrm{H_2O}$, dan $12{,}5 \times 3{,}76 = 47{,}0\ \mathrm{kmol}\ \mathrm{N_2}$. Total udara $= 59{,}5\ \mathrm{kmol}$. Latihan: setarakan reaksi pembakaran lengkap butana ($\mathrm{C_4H_{10}}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk pembakaran sempurna tanpa oksigen berlebih atau disosiasi.</p>

  <h4>Keterkaitan</h4>
  <p>Rujukan standar: Moran et al. (2018, Bab 13.1) dan Turns & Haworth (2021, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi $y$ dengan $2$ saat menentukan koefisien $\mathrm{H_2O}$ sehingga atom hidrogen tidak seimbang.</p>

  </details>

  <details>
  <summary><h3>C. Pembakaran Bahan Bakar Beroksigen (Alkohol dan Ester)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyesuaikan koefisien oksigen stoikiometrik untuk bahan bakar yang sudah mengandung atom oksigen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh bahan bakar teroksigenasi: metanol ($\mathrm{CH_3OH}$), etanol ($\mathrm{C_2H_5OH}$), dan biodiesel.</li>
    <li>Pengurangan kebutuhan udara eksternal karena oksigen internal.</li>
    <li>Pengaruh oksigen internal terhadap penurunan AFR stoikiometrik.</li>
    <li>Perubahan jumlah mol gas produk terhadap mol reaktan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\mathrm{C}_x\mathrm{H}_y\mathrm{O}_z + a_{\text{th}}(\mathrm{O_2} + 3{,}76\mathrm{N_2}) \rightarrow x\mathrm{CO_2} + \frac{y}{2}\mathrm{H_2O} + 3{,}76\,a_{\text{th}}\mathrm{N_2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$a_{\text{th}} = x + \frac{y}{4} - \frac{z}{2}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk etanol $\mathrm{C_2H_5OH}$ ($x=2, y=6, z=1$): $a_{\text{th}} = 2 + 6/4 - 1/2 = 3{,}0\ \mathrm{kmol}\ \mathrm{O_2}$ ($14{,}28\ \mathrm{kmol}$ udara). Latihan: hitung $a_{\text{th}}$ dan $\text{AFR}_s$ untuk metanol $\mathrm{CH_3OH}$ ($M = 32{,}042\ \mathrm{kg/kmol}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kinetika oksidasi aldehida pada alkohol (Buku 71).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan saat membandingkan energi spesifik etanol vs oktana di Bab 18. Rujukan: Turns & Haworth (2021), Bab 2 (Stoichiometry); Moran dkk. (2018), Bab 13.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan $+z/2$ alih-alih mengurangkan $-z/2$ saat menghitung $a_{\text{th}}$.</p>

  </details>

  <details>
  <summary><h3>D. Analisis Ultimat Bahan Bakar Padat dan Cair</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi data analisis ultimat (% massa C, H, O, N, S, abu, air) menjadi basis molar untuk penyetaraan reaksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan analisis proksimat dan analisis ultimat pada batu bara serta biomassa.</li>
    <li>Konversi persentase massa ke jumlah kmol per $100\ \mathrm{kg}$ bahan bakar.</li>
    <li>Peran sulfur (menjadi $\mathrm{SO_2}$) dan nitrogen bahan bakar dalam neraca atom.</li>
    <li>Kandungan air awal (moisture) yang langsung berpindah ke fasa uap produk.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Basis perhitungan standar: $m_f = 100\ \mathrm{kg}$ bahan bakar; $n_i = \frac{m_i}{M_i}$ (kmol).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$a_{\text{th}} = n_{\mathrm{C}} + \frac{n_{\mathrm{H}}}{4} + n_{\mathrm{S}} - \frac{n_{\mathrm{O}}}{2}$ (dengan $n_{\mathrm{H}}$ adalah mol atom H, bukan $\mathrm{H_2}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $100\ \mathrm{kg}$ karbon murni ($\mathrm{C}=100\%$), $n_{\mathrm{C}} = 100/12{,}011 = 8{,}326\ \mathrm{kmol}$, butuh $8{,}326\ \mathrm{kmol}\ \mathrm{O_2}$ atau $39{,}63\ \mathrm{kmol}$ udara ($1148{,}1\ \mathrm{kg}$ udara, $\text{AFR}_s = 11{,}48$). Latihan: hitung $a_{\text{th}}$ untuk $100\ \mathrm{kg}$ bahan bakar dengan $80\%$ C, $12\%$ H, dan $8\%$ O.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengendalian gas $\mathrm{SO_2}$ dari sulfur tidak dibahas di sini (lihat Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari perhitungan kalorimetri ISO 1928 di Bab 7 dan neraca boiler ASME PTC 4 di Bab 16. Rujukan: Turns & Haworth (2021), Bab 2 (Stoichiometry); Moran dkk. (2018), Bab 13.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pembagian $n_{\mathrm{O}}$ dengan $2$ ketika data analisis ultimat diberikan dalam massa atom O (bukan $\mathrm{O_2}$).</p>

  </details>

  <details>
  <summary><h3>E. Campuran Gas Bahan Bakar dan Konversi Fraksi Volum/Mol ke Massa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani campuran bahan bakar gas seperti gas alam, LPG, dan syngas dalam perhitungan stoikiometri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesetaraan fraksi volum dan fraksi mol untuk campuran gas ideal (hukum Amagat).</li>
    <li>Menghitung massa molar rata-rata campuran bahan bakar gas.</li>
    <li>Menentukan koefisien oksigen stoikiometrik campuran dari penjumlahan berbobot.</li>
    <li>Mencari fraksi massa tiap spesies dari fraksi mol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$y_i = n_i / n_{\text{tot}}$; $mf_i = y_i M_i / M_{\text{mix}}$; $M_{\text{mix}} = \sum y_i M_i$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$a_{\text{th,mix}} = \sum y_i\,a_{\text{th},i}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gas alam terdiri dari $90\%\ \mathrm{CH_4}$ dan $10\%\ \mathrm{C_2H_6}$ (basis mol). $M_{\text{mix}} = 0{,}9(16{,}043) + 0{,}1(30{,}070) = 17{,}446\ \mathrm{kg/kmol}$ dan $a_{\text{th,mix}} = 0{,}9(2{,}0) + 0{,}1(3{,}5) = 2{,}15\ \mathrm{kmol}\ \mathrm{O_2/kmol}$. Latihan: hitung fraksi massa $\mathrm{CH_4}$ pada campuran tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Diasumsikan seluruh komponen gas berada pada kondisi gas ideal tekanan rendah–sedang.</p>

  <h4>Keterkaitan</h4>
  <p>Berlaku pada analisis turbin gas dan pembakar gas alam di Bab 16–17. Rujukan: Turns & Haworth (2021), Bab 2 (Stoichiometry); Moran dkk. (2018), Bab 13.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan fraksi massa langsung dengan persamaan molar tanpa mengonversinya lebih dulu ke kmol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Rasio Udara–Bahan Bakar, Udara Berlebih, dan Rasio Ekuivalensi</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan seluruh metrik proporsi campuran reaktan—AFR, FAR, persen udara teoretis, persen udara berlebih, dan rasio ekuivalensi φ—serta pengaruhnya terhadap komposisi produk pembakaran.</p>

  <details>
  <summary><h3>A. Definisi AFR dan FAR pada Basis Massa dan Molar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rasio udara terhadap bahan bakar (AFR) dan kebalikannya (FAR) untuk berbagai jenis bahan bakar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan $\text{AFR}_{\text{massa}}$ (kg udara/kg bahan bakar) dan $\overline{\text{AFR}}_{\text{molar}}$ (kmol udara/kmol bahan bakar).</li>
    <li>Hubungan $\text{AFR} = \overline{\text{AFR}} \cdot (M_{\text{udara}}/M_f)$.</li>
    <li>Rentang $\text{AFR}_s$ khas: hidrokarbon $\sim 15\text{–}17$, alkohol $\sim 6{,}5\text{–}9$, hidrogen $\sim 34{,}2$.</li>
    <li>Mengapa FAR ($f = 1/\text{AFR}$) lazim dipakai dalam analisis turbin gas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\text{AFR} = \frac{m_{\text{udara}}}{m_f}$; $\text{FAR} = f = \frac{m_f}{m_{\text{udara}}} = \frac{1}{\text{AFR}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$\text{AFR}_s = \frac{4{,}76\,a_{\text{th}} \cdot 28{,}97}{M_f}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk metana ($M_f = 16{,}043$, $a_{\text{th}} = 2{,}0$), $\text{AFR}_s = (9{,}52 \times 28{,}97)/16{,}043 = 17{,}19\ \mathrm{kg/kg}$. Untuk hidrogen ($M_f = 2{,}016$, $a_{\text{th}} = 0{,}5$), $\text{AFR}_s = (2{,}38 \times 28{,}97)/2{,}016 = 34{,}20\ \mathrm{kg/kg}$. Latihan: hitung $\text{AFR}_s$ dan $\text{FAR}_s$ untuk propana ($\mathrm{C_3H_8}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pencampuran aerodinamis di dalam ruang bakar (Buku 36).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi parameter kunci di Bab 11 (pengaruh udara berlebih) dan Bab 17 (ruang bakar turbin gas). Rujukan: Turns & Haworth (2021), Bab 2 (Equivalence Ratio); Çengel dkk. (2019), Bab 15.1–15.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan $\text{AFR}_s$ molar dengan $\text{AFR}_s$ massa secara langsung.</p>

  </details>

  <details>
  <summary><h3>B. Persen Udara Teoretis (%TA) dan Persen Udara Berlebih (%EA)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan udara aktual terhadap kebutuhan stoikiometrik dalam persentase udara teoretis maupun berlebih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $\%\text{TA} = (\text{AFR}_{\text{akt}}/\text{AFR}_s)\times 100\%$.</li>
    <li>Definisi $\%\text{EA} = \%	ext{TA} - 100\%$ (disebut juga faktor ekses $\lambda - 1$).</li>
    <li>Rentang %EA operasi industri: boiler gas $10\text{–}20\%$, boiler batu bara $20\text{–}40\%$, turbin gas $150\text{–}300\%$.</li>
    <li>Alasan teknis mengapa pembakaran aktual hampir selalu menggunakan udara berlebih.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor udara berlebih: $\lambda = \frac{\text{AFR}_{\text{akt}}}{\text{AFR}_s} = 1 + \frac{\%\text{EA}}{100}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$\mathrm{C}_x\mathrm{H}_y + \lambda a_{\text{th}}(\mathrm{O_2} + 3{,}76\mathrm{N_2}) \rightarrow x\mathrm{CO_2} + \frac{y}{2}\mathrm{H_2O} + (\lambda - 1)a_{\text{th}}\mathrm{O_2} + 3{,}76\lambda a_{\text{th}}\mathrm{N_2}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $\mathrm{CH_4}$ dengan $20\%$ udara berlebih ($\lambda = 1{,}20$), oksigen masuk $= 2{,}40\ \mathrm{kmol}$, oksigen sisa produk $= 0{,}40\ \mathrm{kmol}$, dan $\mathrm{N_2}$ produk $= 9{,}024\ \mathrm{kmol}$. $\text{AFR}_{\text{akt}} = 1{,}20 \times 17{,}19 = 20{,}63\ \mathrm{kg/kg}$. Latihan: tentukan mol semua produk untuk $50\%$ udara berlebih.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan seluruh karbon teroksidasi penuh menjadi $\mathrm{CO_2}$ pada $\lambda \ge 1$.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung dipakai pada analisis Orsat (Bab 12) dan rugi cerobong boiler (Bab 16). Rujukan: Turns & Haworth (2021), Bab 2 (Equivalence Ratio); Çengel dkk. (2019), Bab 15.1–15.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan koefisien $\mathrm{O_2}$ sisa sama dengan $\lambda a_{\text{th}}$ alih-alih $(\lambda - 1)a_{\text{th}}$.</p>

  </details>

  <details>
  <summary><h3>C. Rasio Ekuivalensi ($\phi$) dan Klasifikasi Campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan rasio ekuivalensi $\phi$ untuk membedakan campuran miskin (*lean*), stoikiometrik, dan kaya (*rich*).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $\phi = \text{FAR}_{\text{akt}}/\text{FAR}_s = \text{AFR}_s/\text{AFR}_{\text{akt}} = 1/\lambda$.</li>
    <li>Campuran miskin ($\phi < 1$): kelebihan $\mathrm{O_2}$ di gas buang.</li>
    <li>Campuran kaya ($\phi > 1$): kekurangan $\mathrm{O_2}$, muncul $\mathrm{CO}$ dan $\mathrm{H_2}$ tak terbakar.</li>
    <li>Kelebihan notasi $\phi$ dalam publikasi riset pembakaran (Turns & Haworth, 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\phi = \frac{(F/A)_{\text{akt}}}{(F/A)_s} = \frac{1}{\lambda}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungan langsung: $\%\text{EA} = \left(\frac{1}{\phi} - 1\right)\times 100\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika ruang bakar turbin gas beroperasi pada $\text{AFR}_{\text{akt}} = 49{,}65\ \mathrm{kg/kg}$ untuk $\mathrm{CH_4}$ ($\text{AFR}_s = 17{,}19$), maka $\phi = 17{,}19/49{,}65 = 0{,}346$ ($\lambda = 2{,}89$, atau $189\%$ udara berlebih). Latihan: hitung $\text{AFR}_{\text{akt}}$ jika diinginkan $\phi = 0{,}80$ pada propana.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas nyala bawah/atas (*flammability limits*) secara kinetis (Buku 71).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3 dengan Bab 11 ($T_{\mathrm{ad}}$ vs $\phi$) dan Bab 17 (turbin gas). Rujukan: Turns & Haworth (2021), Bab 2 (Equivalence Ratio); Çengel dkk. (2019), Bab 15.1–15.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar posisi pembilang dan penyebut antara $\phi$ dan $\lambda$, lalu menyebut $\phi = 0{,}5$ sebagai campuran kaya.</p>

  </details>

  <details>
  <summary><h3>D. Neraca Oksigen dan Komposisi Gas Buang Basah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung fraksi mol gas buang basis basah (termasuk $\mathrm{H_2O}$) untuk pembakaran dengan udara berlebih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan produk basis basah (wet) dan basis kering (dry).</li>
    <li>Pengaruh rasio H/C bahan bakar terhadap kadar uap air di gas buang.</li>
    <li>Menghitung tekanan parsial $\mathrm{H_2O}$ di dalam cerobong.</li>
    <li>Contoh komposisi gas buang metana vs batu bara.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$n_{\text{basah}} = n_{\mathrm{CO_2}} + n_{\mathrm{H_2O}} + n_{\mathrm{O_2}} + n_{\mathrm{N_2}}$; $y_{i,\text{basah}} = n_i / n_{\text{basah}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$p_{\mathrm{H_2O}} = y_{\mathrm{H_2O},\text{basah}} \cdot p_{\text{tot}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $\mathrm{CH_4}$ dengan $20\%$ EA: $n_{\text{basah}} = 1 + 2 + 0{,}4 + 9{,}024 = 12{,}424\ \mathrm{kmol}$. Maka $y_{\mathrm{H_2O}} = 2/12{,}424 = 16{,}10\%$ dan pada $p = 101{,}325\ \mathrm{kPa}$, $p_{\mathrm{H_2O}} = 16{,}31\ \mathrm{kPa}$. Latihan: hitung $y_{\mathrm{CO_2},\text{basah}}$ pada kondisi tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Gas buang diasumsikan ideal sebelum mencapai titik embun.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi input langsung penentuan titik embun gas buang pada Bab 13. Rujukan: Turns & Haworth (2021), Bab 2 (Equivalence Ratio); Çengel dkk. (2019), Bab 15.1–15.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung titik embun uap air memakai fraksi mol $\mathrm{H_2O}$ di atas basis kering (padahal $\mathrm{H_2O}$ sudah dibuang).</p>

  </details>

  <details>
  <summary><h3>E. Pembakaran dengan Udara Lembap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memasukkan kandungan uap air dalam udara atmosfer ($\omega$) ke dalam neraca atom dan perhitungan kapasitas kalor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan rasio kelembapan $\omega$ (kg $\mathrm{H_2O}$/kg udara kering) dengan mol uap air per mol udara kering.</li>
    <li>Air dalam udara bersifat inert secara atom tetapi menyerap panas sensibel.</li>
    <li>Dampak udara lembap tropis terhadap penurunan ringan $T_{\mathrm{ad}}$.</li>
    <li>Menghitung koreksi massa gas buang basah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$n_{\mathrm{H_2O},\text{udara}} = \omega \cdot \frac{M_{\text{udara}}}{M_{\mathrm{H_2O}}} \cdot n_{\text{udara kering}} = 1{,}608\,\omega\,n_{\text{udara kering}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$n_{\mathrm{H_2O},\text{produk}} = \frac{y}{2} + n_{\mathrm{H_2O},\text{udara}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk udara tropis $\omega = 0{,}020\ \mathrm{kg/kg}$ pada pembakaran stoikiometrik $\mathrm{CH_4}$ ($9{,}52\ \mathrm{kmol}$ udara kering): $n_{\mathrm{H_2O},\text{udara}} = 1{,}608(0{,}020)(9{,}52) = 0{,}306\ \mathrm{kmol}$, sehingga $\mathrm{H_2O}$ produk naik dari $2{,}00$ menjadi $2{,}306\ \mathrm{kmol}$. Latihan: hitung kenaikan kapasitas kalor total akibat $0{,}306\ \mathrm{kmol}$ uap air pada $c_p = 43\ \mathrm{kJ/(kmol\cdot K)}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas kelembapan moderat udara pembakaran tanpa injeksi uap boiler.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 10–11 terkait pengaruh dilusi termal. Rujukan: Turns & Haworth (2021), Bab 2 (Equivalence Ratio); Çengel dkk. (2019), Bab 15.1–15.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa uap air yang masuk bersama udara juga harus dihitung di ruas produk saat menyusun neraca entalpi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Entalpi Pembentukan Standar dan Keadaan Referensi Termokimia</h2></summary>

<p><strong>Catatan:</strong> Bab ini menetapkan datum bersama bagi semua spesies kimia—yakni entalpi pembentukan standar ΔHf°—sehingga perubahan entalpi akibat pemutusan dan pembentukan ikatan dapat dijumlahkan secara akurat dalam satu persamaan neraca.</p>

  <details>
  <summary><h3>A. Mengapa Datum Bersama Diperlukan pada Sistem Bereaksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa entalpi absolut tabel gas ideal biasa tidak cukup untuk menganalisis reaksi kimia.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan sistem non-reaksi (datum sembarang) vs sistem bereaksi (datum unsur stabil).</li>
    <li>Ketidakvalidan $\Delta h = c_p \Delta T$ murni saat spesies berubah identitas.</li>
    <li>Peran $\bar{h}_f^\circ$ sebagai penyimpan energi ikatan relatif terhadap unsur acuan.</li>
    <li>Konsistensi datum pada $T_{\text{ref}} = 298{,}15\ \mathrm{K}$, $p^\circ = 1\ \mathrm{atm}$ (atau $1\ \mathrm{bar}$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Entalpi molar total spesies $i$: $\bar{h}_i(T) = \bar{h}_{f,i}^\circ + \Delta \bar{h}_i(T) = \bar{h}_{f,i}^\circ + [\bar{h}_i(T) - \bar{h}_i^\circ]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$\Delta \bar{h}_i(T) = \int_{T_{\text{ref}}}^{T} \bar{c}_{p,i}(T)\,dT$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Entalpi total $\mathrm{CO_2}$ pada $1000\ \mathrm{K}$: $\bar{h}_f^\circ = -393\,520\ \mathrm{kJ/kmol}$ dan $\bar{h}(1000)-\bar{h}(298) \approx 33\,405\ \mathrm{kJ/kmol}$, sehingga $\bar{h}_{\mathrm{CO_2}}(1000\ \mathrm{K}) = -360\,115\ \mathrm{kJ/kmol}$. Latihan: hitung entalpi total $\mathrm{O_2}$ pada $1000\ \mathrm{K}$ jika $\bar{h}_f^\circ = 0$ dan $\Delta\bar{h} \approx 22\,707\ \mathrm{kJ/kmol}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk fasa gas ideal serta cairan/padatan murni tak-mampu-mampat.</p>

  <h4>Keterkaitan</h4>
  <p>Fondasi utama Bab 5 (Hukum Hess), Bab 8–9 (neraca energi), dan Bab 10 ($T_{\mathrm{ad}}$). Rujukan: Chase (1998), NIST-JANAF Thermochemical Tables; Moran dkk. (2018), Tabel A-25.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan selisih $\bar{h}(T)-\bar{h}(298)$ saja tanpa menambahkan $\bar{h}_f^\circ$ saat menghitung reaksi kimia.</p>

  </details>

  <details>
  <summary><h3>B. Konvensi Nol untuk Unsur Stabil pada Keadaan Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi spesies unsur yang memiliki $\Delta H_f^\circ = 0$ serta membedakannya dari bentuk alotropik atau fasa non-standar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Unsur standar pembakaran: $\mathrm{C}(s,\text{grafit})$, $\mathrm{H_2}(g)$, $\mathrm{O_2}(g)$, $\mathrm{N_2}(g)$.</li>
    <li>Pengecualian penting: $\mathrm{C}(s,\text{intan})$ dan $\mathrm{O_3}(g)$ memiliki $\Delta H_f^\circ > 0$.</li>
    <li>Atom radikal bebas (O, H, N) memiliki $\Delta H_f^\circ$ sangat positif karena butuh energi disosiasi.</li>
    <li>Kaitan langsung dengan pembentukan $\mathrm{CO_2}$, $\mathrm{H_2O}(l)$, dan $\mathrm{H_2O}(g)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\bar{h}_{f,\text{unsur stabil}}^\circ (298{,}15\ \mathrm{K}, 1\ \mathrm{atm}) = 0\ \mathrm{kJ/kmol}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Reaksi pembentukan: $\mathrm{C}(s) + \mathrm{O_2}(g) \rightarrow \mathrm{CO_2}(g)$ memiliki $\Delta H_r^\circ = \bar{h}_{f,\mathrm{CO_2}}^\circ = -393\,520\ \mathrm{kJ/kmol}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila $1\ \mathrm{kmol}$ $\mathrm{H_2}(g)$ bereaksi dengan $0{,}5\ \mathrm{kmol}$ $\mathrm{O_2}(g)$, terbentuk $\mathrm{H_2O}(g)$ dengan $\bar{h}_f^\circ = -241\,820\ \mathrm{kJ/kmol}$ atau $\mathrm{H_2O}(l)$ dengan $\bar{h}_f^\circ = -285\,830\ \mathrm{kJ/kmol}$. Selisihnya $44\,010\ \mathrm{kJ/kmol}$ tepat sama dengan $\bar{h}_{fg}$ air pada $25^\circ\mathrm{C}$. Latihan: hitung $h_{fg}$ air dalam kJ/kg.</p>

  <h4>Batas Cakupan</h4>
  <p>Data entalpi atom/radikal hanya disinggung untuk kejelasan konsep.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu langsung pada Chase (1998, NIST-JANAF) dan Moran et al. (2018, Tabel A-25).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $\mathrm{H_2O}$ atau $\mathrm{CO_2}$ memiliki $\bar{h}_f^\circ = 0$.</p>

  </details>

  <details>
  <summary><h3>C. Entalpi Pembentukan Fasa Gas vs Fasa Cair Bahan Bakar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperhitungkan entalpi penguapan ($\bar{h}_{fg}$) saat bahan bakar cair seperti oktana atau etanol dibakar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan $\bar{h}_f^\circ$ fasa cair vs fasa gas pada suhu referensi $298{,}15\ \mathrm{K}$.</li>
    <li>Hubungan $\bar{h}_{f,\text{cair}}^\circ = \bar{h}_{f,\text{gas}}^\circ - \bar{h}_{fg}$.</li>
    <li>Pengaruh fasa bahan bakar terhadap nilai kalor (selisih $\sim 0{,}36\text{–}0{,}9\ \mathrm{MJ/kg}$).</li>
    <li>Pentingnya mencocokkan fasa masuk bahan bakar di ruang bakar riil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\bar{h}_{f,\text{gas}}^\circ - \bar{h}_{f,\text{cair}}^\circ = \bar{h}_{fg}(298{,}15\ \mathrm{K})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Galat pemilihan fasa: $\Delta \text{HHV} = \bar{h}_{fg}/M_f$ (kJ/kg).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk iso-oktana ($\mathrm{C_8H_{18}}$), $\bar{h}_{f,g}^\circ = -208\,450\ \mathrm{kJ/kmol}$ dan $\bar{h}_{f,l}^\circ = -249\,950\ \mathrm{kJ/kmol}$, sehingga $\bar{h}_{fg} = 41\,500\ \mathrm{kJ/kmol}$ ($363{,}3\ \mathrm{kJ/kg}$). Latihan: hitung selisih HHV antara pembakaran etanol cair dan uap etanol jika $\bar{h}_{fg} = 42\,300\ \mathrm{kJ/kmol}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup dinamika penguapan tetes bahan bakar (*droplet evaporation*).</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan kalorimetri bom cair (Bab 7) dan nilai kalor bahan bakar (Bab 6). Rujukan: Chase (1998), NIST-JANAF Thermochemical Tables; Moran dkk. (2018), Tabel A-25.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil $\bar{h}_f^\circ$ gas untuk injeksi bahan bakar cair sehingga melebih-lebihkan energi keluar.</p>

  </details>

  <details>
  <summary><h3>D. Entalpi Sensibel Gas Ideal dan Polinomial NASA/Shomate</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung suku entalpi sensibel $\Delta\bar{h}_i(T)$ menggunakan tabel maupun korelasi polinomial kapasitas kalor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketergantungan kuat $\bar{c}_p(T)$ terhadap suhu untuk molekul triatomik ($\mathrm{CO_2}$, $\mathrm{H_2O}$).</li>
    <li>Bentuk polinomial $\bar{c}_p/\bar{R} = a_1 + a_2 T + a_3 T^2 + a_4 T^3 + a_5 T^4$ (NASA).</li>
    <li>Perbandingan hasil $\bar{c}_p$ konstan suhu ruang vs $\bar{c}_p$ rata-rata suhu tinggi.</li>
    <li>Penggunaan tabel NIST-JANAF untuk menghemat waktu iterasi manual.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta \bar{h}_i(T) = \int_{T_{\text{ref}}}^{T} \bar{c}_{p,i}(T)\,dT$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kapasitas kalor rata-rata: $\bar{c}_{p,\text{avg}} = \frac{\bar{h}(T) - \bar{h}(T_{\text{ref}})}{T - T_{\text{ref}}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $\mathrm{N_2}$ antara $298{,}15\ \mathrm{K}$ dan $2000\ \mathrm{K}$, $\bar{c}_p(298) \approx 29{,}1\ \mathrm{kJ/(kmol\cdot K)}$ sedangkan $\bar{c}_{p,\text{avg}} \approx 33{,}5\ \mathrm{kJ/(kmol\cdot K)}$ (+$15\%$). Jika memakai $29{,}1$, prediksi $\Delta T$ terlalu tinggi $\sim 15\%$. Latihan: hitung selisih $\Delta\bar{h}$ $\mathrm{N_2}$ untuk $\Delta T = 1700\ \mathrm{K}$ dari kedua nilai $\bar{c}_p$ tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus mekanika statistik dari mode vibrasi kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Esensial untuk akurasi iterasi temperatur nyala adiabatik di Bab 10. Rujukan: Chase (1998), NIST-JANAF Thermochemical Tables; Moran dkk. (2018), Tabel A-25.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai $\bar{c}_p$ suhu $300\ \mathrm{K}$ untuk menghitung temperatur nyala di atas $1500\ \mathrm{K}$.</p>

  </details>

  <details>
  <summary><h3>E. Tabel Ringkas $\Delta H_f^\circ$ Spesies Kunci Pembakaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan dan memverifikasi tabel ringkas entalpi pembentukan standar yang dipakai berulang di seluruh buku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Spesies produk utama: $\mathrm{CO_2}(g)$, $\mathrm{H_2O}(g)$, $\mathrm{H_2O}(l)$, $\mathrm{CO}(g)$.</li>
    <li>Spesies bahan bakar utama: $\mathrm{CH_4}$, $\mathrm{C_2H_6}$, $\mathrm{C_3H_8}$, $\mathrm{C_8H_{18}}(l)$, $\mathrm{CH_3OH}(l)$, $\mathrm{C_2H_5OH}(l)$.</li>
    <li>Konsistensi nilai terhadap NIST-JANAF (Chase, 1998) dan Çengel et al. (2019).</li>
    <li>Verifikasi silang cepat memakai reaksi pembakaran karbon menjadi CO dan CO₂.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\bar{h}_f^\circ$ dinyatakan dalam kJ/kmol pada $298{,}15\ \mathrm{K}$: $\mathrm{CO_2} = -393\,520$; $\mathrm{H_2O}(g) = -241\,820$; $\mathrm{H_2O}(l) = -285\,830$; $\mathrm{CO} = -110\,530$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Oksidasi CO menjadi CO₂: $\Delta H_r^\circ = \bar{h}_{f,\mathrm{CO_2}}^\circ - \bar{h}_{f,\mathrm{CO}}^\circ = -282\,990\ \mathrm{kJ/kmol}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan energi terlepas dari oksidasi 1 kmol $\mathrm{C} \to \mathrm{CO}$ ($-110{,}53\ \mathrm{MJ/kmol}$) vs $\mathrm{C} \to \mathrm{CO_2}$ ($-393{,}52\ \mathrm{MJ/kmol}$): pembakaran tidak lengkap ke CO hanya melepaskan $28{,}1\%$ energi karbon! Latihan: hitung persen kehilangan energi bila $10\%$ karbon hanya membentuk CO.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup spesies radikal berumur pendek seperti OH, O, H, dan CH.</p>

  <h4>Keterkaitan</h4>
  <p>Rujukan angka langsung bagi Bab 5, 6, 8, 9, 10, 11, 13, dan 18. Rujukan: Chase (1998), NIST-JANAF Thermochemical Tables; Moran dkk. (2018), Tabel A-25.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara tanda negatif pada pembentukan $\mathrm{CO_2}$ dan salah membaca satuan kJ/mol vs kJ/kmol (selisih faktor 1000).</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Entalpi Reaksi, Hukum Hess, dan Hukum Kirchhoff</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan cara menghitung entalpi reaksi pada suhu standar maupun suhu sembarang, memanipulasi reaksi antara dengan Hukum Hess, serta menurunkan koreksi suhu Kirchhoff.</p>

  <details>
  <summary><h3>A. Definisi Entalpi Reaksi Standar ($\Delta H_r^\circ$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung $\Delta H_r^\circ$ langsung dari entalpi pembentukan produk dan reaktan pada $298{,}15\ \mathrm{K}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan umum $\Delta H_r^\circ = \sum_{\text{prod}} n_i \bar{h}_{f,i}^\circ - \sum_{\text{reak}} n_i \bar{h}_{f,i}^\circ$.</li>
    <li>Basis pelaporan selalu per kmol bahan bakar (bukan per kmol produk).</li>
    <li>Mengapa $\mathrm{N_2}$ dan $\mathrm{O_2}$ berlebih tidak memengaruhi $\Delta H_r^\circ$ pada reaksi isotermal.</li>
    <li>Interpretasi fisik negatif besar sebagai reaksi sangat eksotermis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta H_r^\circ = \sum_P n_p \bar{h}_{f,p}^\circ - \sum_R n_r \bar{h}_{f,r}^\circ$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pembakaran $\mathrm{CH_4}(g) \to \mathrm{CO_2}(g) + 2\mathrm{H_2O}(g)$: $\Delta H_r^\circ = (-393\,520) + 2(-241\,820) - (-74\,850) = -802\,310\ \mathrm{kJ/kmol}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung $\Delta H_r^\circ$ pembakaran gas $\mathrm{C_2H_6}$ ($\bar{h}_f^\circ = -84\,680\ \mathrm{kJ/kmol}$) menjadi uap air: $2(-393\,520) + 3(-241\,820) - (-84\,680) = -1\,427\,820\ \mathrm{kJ/kmol}$. Latihan: hitung untuk air cair ($\bar{h}_{f,l}^\circ = -285\,830$).</p>

  <h4>Batas Cakupan</h4>
  <p>Reaksi dievaluasi pada kondisi isotermal $298{,}15\ \mathrm{K}$ dan tekanan konstan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4 dengan definisi HHV/LHV di Bab 6. Rujukan: Glassman, Yetter, & Glumac (2014), Bab 1.2; Turns & Haworth (2021), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan $\bar{h}_f^\circ$ reaktan dengan koefisien produk atau lupa mengurangi $\bar{h}_f^\circ$ bahan bakar yang bernilai negatif (menjadi tambah).</p>

  </details>

  <details>
  <summary><h3>B. Hukum Hess dan Superposisi Reaksi Antara</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan entalpi reaksi bahan bakar yang sulit diukur langsung dengan menjumlahkan beberapa reaksi berdata diketahui.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Entalpi sebagai fungsi keadaan (*state function*) tidak bergantung pada lintasan reaksi.</li>
    <li>Aturan pembalikan tanda saat reaksi dibalik dan perkalian skalar saat koefisien diubah.</li>
    <li>Aplikasi untuk reaksi oksidasi parsial (CO), gasifikasi, dan reformasi uap.</li>
    <li>Verifikasi silang hasil Hukum Hess terhadap metode $\Delta H_f^\circ$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $\text{Reaksi (3)} = \alpha \cdot \text{Reaksi (1)} + \beta \cdot \text{Reaksi (2)}$, maka $\Delta H_3^\circ = \alpha \Delta H_1^\circ + \beta \Delta H_2^\circ$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh eliminasi $\mathrm{CO}$: $(\mathrm{C}+\frac{1}{2}\mathrm{O_2}\to\mathrm{CO}) + (\mathrm{CO}+\frac{1}{2}\mathrm{O_2}\to\mathrm{CO_2}) = (\mathrm{C}+\mathrm{O_2}\to\mathrm{CO_2})$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $\Delta H_1^\circ = -110\,530$ dan $\Delta H_2^\circ = -282\,990\ \mathrm{kJ/kmol}$, diperoleh $\Delta H_3^\circ = -393\,520\ \mathrm{kJ/kmol}$. Latihan: cari $\Delta H_r^\circ$ reaksi gas air $\mathrm{CO} + \mathrm{H_2O}(g) \to \mathrm{CO_2} + \mathrm{H_2}$ dari $\Delta H_{\mathrm{CO}}$ dan $\Delta H_{\mathrm{H_2}}$ ($-241\,820$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas energi aktivasi atau katalis lintasan reaksi (Buku 71).</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada Glassman et al. (2014, Bab 1.2) dan Turns & Haworth (2021, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membalik tanda $\Delta H^\circ$ ketika membalik arah persamaan reaksi kimia.</p>

  </details>

  <details>
  <summary><h3>C. Hukum Kirchhoff: Ketergantungan $\Delta H_r$ terhadap Suhu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi entalpi reaksi pembakaran pada suhu reaktan dan produk yang berbeda dari $298{,}15\ \mathrm{K}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih kapasitas kalor total $\Delta C_p = \sum n_p \bar{c}_{p,p} - \sum n_r \bar{c}_{p,r}$.</li>
    <li>Integrasi dari $T_{\text{ref}}$ ke suhu target $T$.</li>
    <li>Mengapa perubahan $\Delta H_r(T)$ pada pembakaran gas ideal umumnya relatif kecil ($< 3\text{–}5\%$).</li>
    <li>Pengaruh perubahan fasa air di bawah/atas $100^\circ\mathrm{C}$ terhadap lonjakan $\Delta H_r$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta H_r(T) = \Delta H_r^\circ(T_{\text{ref}}) + \int_{T_{\text{ref}}}^{T} \Delta C_p(T)\,dT$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan $\Delta C_p$ konstan: $\Delta H_r(T) \approx \Delta H_r^\circ + \Delta C_p (T - T_{\text{ref}})$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pembakaran $\mathrm{CO} + \frac{1}{2}\mathrm{O_2} \to \mathrm{CO_2}$ dengan $\bar{c}_p$ rata-rata: $\mathrm{CO_2}=54{,}0$, $\mathrm{CO}=33{,}5$, $\mathrm{O_2}=35{,}0\ \mathrm{kJ/(kmol\cdot K)}$. Maka $\Delta C_p = 54{,}0 - (33{,}5 + 17{,}5) = +3{,}0\ \mathrm{kJ/(kmol\cdot K)}$. Pada $T = 1298{,}15\ \mathrm{K}$ ($\Delta T = 1000\ \mathrm{K}$), $\Delta H_r = -282\,990 + 3000 = -279\,990\ \mathrm{kJ/kmol}$ (pergeseran $1{,}06\%$). Latihan: hitung pada $T = 800\ \mathrm{K}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perubahan fasa selain air dalam kondisi standar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alternatif ekuivalen terhadap metode tabel entalpi total pada Bab 8–10. Rujukan: Glassman, Yetter, & Glumac (2014), Bab 1.2; Turns & Haworth (2021), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan koefisien stoikiometrik saat menghitung $\Delta C_p$ sehingga tanda perubahan $\Delta H_r$ terbalik.</p>

  </details>

  <details>
  <summary><h3>D. Energi Dalam Reaksi ($\Delta U_r$) dan Hubungannya dengan $\Delta H_r$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi entalpi reaksi tekanan konstan menjadi energi dalam reaksi volume konstan dan sebaliknya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan termodinamika $\Delta H_r = \Delta U_r + \Delta(pV)$.</li>
    <li>Untuk gas ideal, $\Delta(pV) = \Delta n_{\text{gas}} \bar{R} T$.</li>
    <li>Pengabaian volume fasa cair dan padat dibanding fasa gas.</li>
    <li>Peran penting pada kalorimetri bom dan pembakaran silinder motor bakar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta H_r = \Delta U_r + \Delta n_{\text{gas}} \bar{R} T$ dengan $\Delta n_{\text{gas}} = (n_P - n_R)_{\text{gas}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$\Delta n_{\text{gas}}$ hanya menghitung spesies berfasa gas pada suhu evaluasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $\mathrm{CH_4}(g) + 2\mathrm{O_2}(g) \to \mathrm{CO_2}(g) + 2\mathrm{H_2O}(l)$ pada $298{,}15\ \mathrm{K}$: $\Delta n_{\text{gas}} = 1 - 3 = -2$. Maka $\Delta H_r - \Delta U_r = -2(8{,}31446)(298{,}15) = -4957{,}9\ \mathrm{kJ/kmol}$ ($0{,}557\%$ dari HHV). Latihan: hitung selisih tersebut jika produk air berfasa gas ($\Delta n_{\text{gas}} = 0$).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada kondisi gas ideal untuk semua spesies gas.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung diterapkan di Bab 7 (kalorimetri bom ASTM D240/ISO 1928) dan Bab 9. Rujukan: Glassman, Yetter, & Glumac (2014), Bab 1.2; Turns & Haworth (2021), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan jumlah mol $\mathrm{H_2O}(l)$ atau karbon padat ke dalam perhitungan $\Delta n_{\text{gas}}$.</p>

  </details>

  <details>
  <summary><h3>E. Reaksi Pembakaran dengan Udara Berlebih dan Spesies Inert</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa keberadaan $\mathrm{N_2}$ dan $\mathrm{O_2}$ berlebih tidak mengubah $\Delta H_r^\circ$ isotermal, tetapi sangat memengaruhi kenaikan suhu adiabatik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembatalan suku entalpi $\mathrm{N_2}$ dan $\mathrm{O_2}$ sisa pada suhu konstan $T_{\text{ref}}$.</li>
    <li>Peran $\mathrm{N_2}$ dan $\mathrm{O_2}$ sisa sebagai beban termal (*thermal ballast*) pada reaksi adiabatik.</li>
    <li>Efek praktis di ruang bakar boiler dan turbin gas.</li>
    <li>Ringkasan perbandingan entalpi reaksi per mol bahan bakar vs per mol campuran gas produk.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $T_P = T_R = T_{\text{ref}}$: $\Delta H_r^\circ(\lambda > 1) = \Delta H_r^\circ(\lambda = 1)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Energi per kmol produk: $q_{\text{mix}} = \frac{-\Delta H_r^\circ}{n_{\text{produk}}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $\mathrm{CH_4}$ stoikiometrik ($n_P = 10{,}52\ \mathrm{kmol}$), $q_{\text{mix}} = 802\,310/10{,}52 = 76{,}27\ \mathrm{MJ/kmol}$ produk. Dengan $100\%$ EA ($n_P = 20{,}04\ \mathrm{kmol}$), $q_{\text{mix}} = 40{,}04\ \mathrm{MJ/kmol}$ (turun $47{,}5\%$). Latihan: hitung $q_{\text{mix}}$ untuk $50\%$ EA.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi pembakaran sempurna tanpa pendinginan radiasi.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan konseptual langsung menuju perhitungan temperatur adiabatik di Bab 10–11. Rujukan: Glassman, Yetter, & Glumac (2014), Bab 1.2; Turns & Haworth (2021), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa menambah udara berlebih akan menaikkan panas pembakaran bahan bakar.</p>

  </details>

  <details>
  <summary><h3>F. Studi Kasus Numerik: Perhitungan Entalpi Reaksi Propana dan Etanol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan seluruh prosedur Bab 5 dalam perbandingan langsung bahan bakar hidrokarbon vs alkohol pada basis molar dan massa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan datum $\bar{h}_f^\circ$ yang tepat sesuai fasa aktual bahan bakar.</li>
    <li>Perhitungan $\Delta H_r^\circ$ untuk propana gas dan etanol cair.</li>
    <li>Konversi ke MJ/kg dan evaluasi selisih energi akibat gugus oksigen pada etanol.</li>
    <li>Pengecekan kewajaran angka terhadap literatur Moran et al. (2018).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\text{LHV} = -\Delta H_r^\circ(\mathrm{H_2O},g) / M_f$; $\text{HHV} = -\Delta H_r^\circ(\mathrm{H_2O},l) / M_f$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio energi etanol terhadap propana: $\text{LHV}_{\mathrm{C_2H_5OH}} / \text{LHV}_{\mathrm{C_3H_8}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Propana gas ($M=44{,}097$): $\text{LHV} = 2\,043{,}99/44{,}097 = 46{,}35\ \mathrm{MJ/kg}$. Etanol cair ($M=46{,}069$): $\Delta H_r^\circ(g) = 2(-393\,520)+3(-241\,820)-(-277\,690) = -1\,234\,810\ \mathrm{kJ/kmol}$, sehingga $\text{LHV} = 26{,}80\ \mathrm{MJ/kg}$ ($57{,}8\%$ dari propana). Latihan: hitung rasio pada basis HHV.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan biaya produksi atau siklus hidup bahan bakar.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan data pembanding bahan bakar untuk Bab 6 dan Bab 18. Rujukan: Glassman, Yetter, & Glumac (2014), Bab 1.2; Turns & Haworth (2021), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan $\Delta H_r^\circ$ dalam basis molar (kJ/kmol) tanpa membaginya dengan massa molar untuk perbandingan tangki bahan bakar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Nilai Kalor Pembakaran Atas dan Bawah (HHV dan LHV)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan secara tegas Higher Heating Value (HHV) dan Lower Heating Value (LHV), termasuk standar pelaporan efisiensi boiler Eropa vs Amerika Utara serta potensi pemulihan panas kondensasi.</p>

  <details>
  <summary><h3>A. Definisi HHV (GCV) dan LHV (NCV)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami perbedaan fisis dan numerik antara nilai kalor atas (HHV) dan nilai kalor bawah (LHV).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>HHV (Gross Calorific Value): seluruh $\mathrm{H_2O}$ produk terkondensasi menjadi cair pada $25^\circ\mathrm{C}$.</li>
    <li>LHV (Net Calorific Value): seluruh $\mathrm{H_2O}$ produk tetap berfasa uap pada $25^\circ\mathrm{C}$.</li>
    <li>Mengapa bahan bakar tanpa hidrogen (C, CO) memiliki $\text{HHV} = \text{LHV}$.</li>
    <li>Relevansi praktis pada ketel kondensasi vs turbin gas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\text{HHV} = \text{LHV} + m_{\mathrm{H_2O}} \cdot h_{fg}(25^\circ\mathrm{C})$ (kJ/kg bahan bakar).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$m_{\mathrm{H_2O}} = 9 \cdot mf_{\mathrm{H}}$ (kg air terbentuk per kg bahan bakar), dengan $h_{fg}(25^\circ\mathrm{C}) = 2442\ \mathrm{kJ/kg}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $\mathrm{CH_4}$, fraksi massa hidrogen $mf_{\mathrm{H}} = 4{,}032/16{,}043 = 0{,}2513$. Maka $m_{\mathrm{H_2O}} = 2{,}246\ \mathrm{kg/kg}$ dan $\text{HHV} - \text{LHV} = 2{,}246 \times 2442 = 5{,}49\ \mathrm{MJ/kg}$ ($55{,}50 - 50{,}01 = 5{,}49\ \mathrm{MJ/kg}$). Latihan: hitung selisih HHV dan LHV untuk hidrogen murni ($mf_{\mathrm{H}} = 1{,}0$).</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai $h_{fg}$ dievaluasi pada $298{,}15\ \mathrm{K}$, bukan $100^\circ\mathrm{C}$.</p>

  <h4>Keterkaitan</h4>
  <p>Standar rujukan: ISO 1928 dan ASTM D240. Rujukan: Çengel dkk. (2019), Bab 15.3 (HHV & LHV); ISO 1928; ASTM D240.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan $h_{fg}(100^\circ\mathrm{C}) = 2257\ \mathrm{kJ/kg}$ alih-alih $2442\ \mathrm{kJ/kg}$ saat mengonversi HHV ke LHV pada $25^\circ\mathrm{C}$.</p>

  </details>

  <details>
  <summary><h3>B. Konversi HHV ke LHV Berdasarkan Kandungan Hidrogen dan Air</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung LHV secara cepat dari hasil uji laboratorium HHV serta kadar hidrogen dan kelembapan bahan bakar padat/cair.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran air hasil pembakaran hidrogen ($9\,mf_{\mathrm{H}}$) ditambah air bawaan bahan bakar ($mf_{\mathrm{H_2O}}$).</li>
    <li>Pengaruh kadar air tinggi pada biomassa kayu terhadap penurunan LHV drastis.</li>
    <li>Basis pelaporan *as-received* (AR), *air-dried* (AD), dan *dry* (D).</li>
    <li>Verifikasi dimensi pada persamaan ISO 1928.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\text{LHV} = \text{HHV} - 2{,}442\,(8{,}936\,mf_{\mathrm{H}} + mf_{\mathrm{H_2O}})$ (MJ/kg).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Faktor $8{,}936 = M_{\mathrm{H_2O}} / (2 M_{\mathrm{H}}) = 18{,}015 / 2{,}016$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Biomassa kayu kering dengan $\text{HHV} = 19{,}0\ \mathrm{MJ/kg}$, $mf_{\mathrm{H}} = 0{,}06$, dan air $mf_{\mathrm{H_2O}} = 0{,}20$ memiliki $\text{LHV} = 19{,}0 - 2{,}442(8{,}936 \times 0{,}06 + 0{,}20) = 17{,}20\ \mathrm{MJ/kg}$. Latihan: hitung LHV jika kadar air naik menjadi $0{,}40$ (basis *as-received*).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada basis tekanan konstan $25^\circ\mathrm{C}$.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan pengujian bom kalorimeter di Bab 7. Rujukan: Çengel dkk. (2019), Bab 15.3 (HHV & LHV); ISO 1928; ASTM D240.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku kelembapan bawaan ($mf_{\mathrm{H_2O}}$) pada batu bara atau biomassa basah.</p>

  </details>

  <details>
  <summary><h3>C. Dampak Pemilihan HHV vs LHV terhadap Efisiensi Termal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah salah tafsir efisiensi boiler dan mesin yang sering melampaui $100\%$ secara semu bila memakai basis LHV.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan $\eta_{\text{HHV}} = \eta_{\text{LHV}} \cdot (\text{LHV}/\text{HHV})$.</li>
    <li>Mengapa boiler kondensasi gas alam bisa menunjukkan $\eta_{\text{LHV}} > 100\%$ tetapi $\eta_{\text{HHV}} < 100\%$.</li>
    <li>Konvensi ASME (Amerika Utara) memakai HHV; standar Eropa (EN) kerap memakai LHV.</li>
    <li>Pentingnya selalu mencantumkan basis HHV atau LHV pada kontrak kinerja.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\eta_{\text{HHV}} = \frac{\dot{Q}_{\text{berguna}}}{\dot{m}_f \cdot \text{HHV}}$; $\eta_{\text{LHV}} = \frac{\dot{Q}_{\text{berguna}}}{\dot{m}_f \cdot \text{LHV}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio untuk $\mathrm{CH_4}$: $\text{LHV}/\text{HHV} = 50{,}01/55{,}50 = 0{,}901$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah ketel kondensasi gas alam mengklaim efisiensi $105\%$ basis LHV. Efisiensi basis HHV sebenarnya adalah $105\% \times 0{,}901 = 94{,}6\%$, sepenuhnya taat Hukum Pertama. Latihan: konversikan efisiensi boiler batu bara $88\%$ (HHV) ke basis LHV bila $\text{LHV}/\text{HHV} = 0{,}96$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rugi listrik peralatan bantu (pompa, kipas).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat mutlak pembacaan neraca energi boiler pada Bab 16. Rujukan: Çengel dkk. (2019), Bab 15.3 (HHV & LHV); ISO 1928; ASTM D240.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan spesifikasi boiler A (basis LHV) langsung dengan boiler B (basis HHV) untuk keputusan pengadaan.</p>

  </details>

  <details>
  <summary><h3>D. Energi Kalor Laten yang Dapat Dipulihkan pada Gas Buang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung batas maksimum panas laten kondensasi yang dapat dipulihkan jika gas buang didinginkan di bawah titik embun.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik embun uap air gas buang $\sim 50\text{–}60^\circ\mathrm{C}$ untuk gas alam.</li>
    <li>Fraksi uap air yang mengembun saat suhu gas buang turun ke $35^\circ\mathrm{C}$.</li>
    <li>Syarat material tahan korosi (baja tahan karat) akibat kondensat asam.</li>
    <li>Perbandingan potensi panas laten pada gas alam vs bahan bakar minyak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\dot{Q}_{\text{laten}} = \dot{m}_{\mathrm{H_2O,kond}} \cdot h_{fg}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $\mathrm{CH_4}$, panas laten penuh mewakili $5{,}49/55{,}50 = 9{,}89\%$ dari HHV.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ketel $10\ \mathrm{MW_{th}}$ berbahan bakar $\mathrm{CH_4}$ ($\dot{m}_f = 0{,}2095\ \mathrm{kg/s}$), total uap air hasil pembakaran $= 0{,}2095 \times 2{,}246 = 0{,}471\ \mathrm{kg/s}$. Jika $60\%$ berhasil dikondensasikan, panas laten pulih $= 0{,}60 \times 0{,}471 \times 2442 = 689{,}4\ \mathrm{kW}$. Latihan: hitung persen tambahan efisiensi terhadap $\dot{Q}_{\text{in}} = 11\,628\ \mathrm{kW}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Aspek korosi kondensat asam dibahas singkat tanpa desain metalurgi (Buku 36).</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan titik embun gas buang di Bab 13 dan boiler di Bab 16. Rujukan: Çengel dkk. (2019), Bab 15.3 (HHV & LHV); ISO 1928; ASTM D240.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan seluruh panas laten HHV-LHV bisa dipulihkan pada suhu cerobong $45^\circ\mathrm{C}$ (sebagian besar uap tetap jenuh).</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan Nilai Kalor Bahan Bakar Umum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan perbandingan terverifikasi HHV, LHV, dan selisih laten antar-bahan bakar utama energi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hidrokarbon gas: metana ($55{,}50 / 50{,}01$), etana ($51{,}87 / 47{,}48$), propana ($50{,}34 / 46{,}35\ \mathrm{MJ/kg}$).</li>
    <li>Hidrokarbon cair: oktana ($47{,}89 / 44{,}42\ \mathrm{MJ/kg}$).</li>
    <li>Alkohol: etanol ($29{,}67 / 26{,}80$), metanol ($22{,}67 / 19{,}93\ \mathrm{MJ/kg}$).</li>
    <li>Hidrogen murni ($141{,}78 / 119{,}95\ \mathrm{MJ/kg}$) dengan selisih laten terbesar $21{,}83\ \mathrm{MJ/kg}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih relatif laten: $\delta = \frac{\text{HHV} - \text{LHV}}{\text{HHV}} \times 100\%$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$\delta$ naik seiring meningkatnya rasio atom H/C bahan bakar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rasio H/C: $\mathrm{C}$ ($0$, $\delta = 0\%$), $\mathrm{C_8H_{18}}$ ($2{,}25$, $\delta = 7{,}25\%$), $\mathrm{CH_4}$ ($4{,}0$, $\delta = 9{,}89\%$), $\mathrm{H_2}$ ($\infty$, $\delta = 15{,}40\%$). Latihan: hitung nilai $\delta$ untuk etana ($51{,}87$ vs $47{,}48\ \mathrm{MJ/kg}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai merujuk pada senyawa murni pada $298{,}15\ \mathrm{K}$, bukan bensin/solar campuran kilang.</p>

  <h4>Keterkaitan</h4>
  <p>Berlaku sebagai tabel acuan utama Bab 18. Rujukan: Çengel dkk. (2019), Bab 15.3 (HHV & LHV); ISO 1928; ASTM D240.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hidrogen mempunyai efisiensi turbin gas yang otomatis jauh lebih tinggi hanya karena LHV gravimetriknya besar (energi volumetriknya justru rendah).</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Kalorimetri Bom dan Pengukuran Energi Pembakaran</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas prinsip kerja kalorimeter bom volume konstan (ASTM D240 dan ISO 1928), kalibrasi dengan asam benzoat, koreksi termokimia laboratorium, serta konversi hasil ukur ke HHV tekanan konstan.</p>

  <details>
  <summary><h3>A. Prinsip Kerja Kalorimeter Bom Volume Konstan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis neraca energi alat kalorimeter bom untuk mengukur energi dalam pembakaran $\Delta U_c$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi bejana baja tahan tekanan tinggi yang diisi oksigen murni $2{,}5\text{–}3{,}5\ \mathrm{MPa}$.</li>
    <li>Kondisi volume konstan sehingga kerja batas $W_b = 0$.</li>
    <li>Keberadaan sedikit air ($\sim 1\ \mathrm{mL}$) agar produk $\mathrm{H_2O}$ dijamin jenuh/terkondensasi.</li>
    <li>Perbedaan kalorimeter adiabatik dan isoperibol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$Q_{\text{kal}} = C_{\text{kal}} \cdot \Delta T_{\text{kor}} = m_f (-\Delta u_c)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$C_{\text{kal}}$ (kJ/K atau J/°C) adalah kapasitas kalor efektif total sistem (air, bom, pengaduk, wadah).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $m_f = 0{,}800\ \mathrm{g}$ sampel cair dibakar dalam kalorimeter berkapasitas $C_{\text{kal}} = 10\,500\ \mathrm{J/K}$ dan menghasilkan $\Delta T_{\text{kor}} = 3{,}64^\circ\mathrm{C}$, maka energi pembakaran volume konstan $= (10\,500 \times 3{,}64)/0{,}800 = 47\,775\ \mathrm{J/g} = 47{,}78\ \mathrm{MJ/kg}$. Latihan: hitung massa sampel minimum agar $\Delta T$ tidak melebihi $4{,}0^\circ\mathrm{C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup prosedur perawatan katup oksigen atau kalibrasi sertifikasi vendor.</p>

  <h4>Keterkaitan</h4>
  <p>Standar acuan: ASTM D240 dan ISO 1928. Rujukan: ASTM D240 (2009); ISO 1928 (2009); Çengel, Boles, & Kanoğlu (2019), Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil langsung kalorimeter bom sebagai LHV padahal seluruh uap air terkondensasi menjadi cair.</p>

  </details>

  <details>
  <summary><h3>B. Kalibrasi Kapasitas Kalor dengan Asam Benzoat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan nilai $C_{\text{kal}}$ secara akurat menggunakan standar primer asam benzoat bersertifikat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa $C_{\text{kal}}$ tidak dapat dihitung murni dari massa air saja.</li>
    <li>Nilai kalor pembakaran standar asam benzoat ($26{,}454\ \mathrm{kJ/g}$ pada kondisi sertifikat).</li>
    <li>Koreksi kawat penyala (*fuse wire*) dan pembentukan asam nitrat.</li>
    <li>Persyaratan keterulangan uji duplikat kalibrasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$C_{\text{kal}} = \frac{m_{\text{ba}} \cdot q_{\text{ba}} + e_1 + e_2}{\Delta T_{\text{kor}}}$ (kJ/K).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$e_1$ adalah koreksi kawat penyala; $e_2$ adalah koreksi asam nitrat (J).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kalibrasi menggunakan $m_{\text{ba}} = 1{,}000\ \mathrm{g}$ asam benzoat ($26\,454\ \mathrm{J/g}$), kawat penyala $e_1 = 42\ \mathrm{J}$, asam nitrat $e_2 = 18\ \mathrm{J}$, menghasilkan $\Delta T_{\text{kor}} = 2{,}525\ \mathrm{K}$. Maka $C_{\text{kal}} = (26\,454 + 60)/2{,}525 = 10\,500{,}6\ \mathrm{J/K}$. Latihan: hitung galat relatif pada $C_{\text{kal}}$ jika koreksi kawat $42\ \mathrm{J}$ diabaikan.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada neraca energi kalibrasi, bukan teknik penimbangan analitik.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat akurasi pengukuran nilai kalor pada Subbab 7A dan 7C. Rujukan: ASTM D240 (2009); ISO 1928 (2009); Çengel, Boles, & Kanoğlu (2019), Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai $C_{\text{kal}}$ lama setelah mengganti massa air atau komponen wadah dalam kalorimeter.</p>

  </details>

  <details>
  <summary><h3>C. Koreksi Kehilangan Panas Lingkungan (Metode Regnault–Pfaundler)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kenaikan suhu terkoreksi ($\Delta T_{\text{kor}}$) dari kurva pra-nyala, utama, dan pasca-nyala.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva suhu tiga periode: *initial period*, *main period*, dan *final period*.</li>
    <li>Kompensasi kebocoran panas konveksi/radiasi dan panas pengadukan.</li>
    <li>Koreksi sederhana Dickinson untuk sistem isoperibol.</li>
    <li>Batas ketelitian termometer $\pm 0{,}001\ \mathrm{K}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta T_{\text{kor}} = (T_{\text{akhir}} - T_{\text{awal}}) - \delta T_{\text{lingkungan}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan Dickinson: $\Delta T_{\text{kor}} = T_c - T_a - r_1(t_b - t_a) - r_2(t_c - t_b)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah uji isoperibol mencatat $T_a = 24{,}100^\circ\mathrm{C}$, $T_c = 27{,}500^\circ\mathrm{C}$, $r_1 = +0{,}002\ ^\circ\mathrm{C/min}$ selama $t_b - t_a = 2\ \mathrm{min}$, dan $r_2 = -0{,}005\ ^\circ\mathrm{C/min}$ selama $t_c - t_b = 6\ \mathrm{min}$. Maka $\Delta T_{\text{kor}} = 3{,}400 - 0{,}004 - (-0{,}030) = 3{,}426^\circ\mathrm{C}$. Latihan: hitung persen selisih dibanding tanpa koreksi ($3{,}400^\circ\mathrm{C}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan diferensial transfer panas jaket air.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan ISO 1928 pasal koreksi suhu pada kalorimetri isoperibol. Rujukan: ASTM D240 (2009); ISO 1928 (2009); Çengel, Boles, & Kanoğlu (2019), Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca $T_{\text{maks}}$ langsung sebagai $\Delta T$ tanpa mengoreksi laju pendinginan pasca-nyala.</p>

  </details>

  <details>
  <summary><h3>D. Konversi Hasil Ukur Bom ($q_V$) ke Nilai Kalor Tekanan Konstan ($q_p$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi data kalorimeter volume konstan menjadi HHV tekanan konstan menggunakan koreksi $\Delta n_{\text{gas}} \bar{R} T$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa pembakaran bom menghasilkan nilai $q_{V,\text{gr}}$ sedangkan boiler beroperasi pada tekanan konstan $q_{p,\text{gr}}$.</li>
    <li>Kaitan matematis $q_{p,\text{gr}} = q_{V,\text{gr}} - \Delta n_{\text{gas}} \bar{R} T / M_f$.</li>
    <li>Pengaruh kecil tetapi signifikan ($\sim 0{,}1	ext{–}0{,}6\%$) bagi audit energi akurat.</li>
    <li>Contoh lengkap iso-oktana (cair) dan metana (gas).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\text{HHV} = q_{p,\text{gr}} = q_{V,\text{gr}} - \frac{\Delta n_{\text{gas}} \bar{R} T}{M_f}$ (kJ/kg).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena $\Delta n_{\text{gas}} < 0$ untuk hidrokarbon dengan produk $\mathrm{H_2O}(l)$, maka $\text{HHV} > q_{V,\text{gr}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Iso-oktana cair ($M = 114{,}232$, $\Delta n_{\text{gas}} = 8 - 12{,}5 = -4{,}5$): hasil bom $q_{V,\text{gr}} = 47{,}793\ \mathrm{MJ/kg}$. Koreksi tekanan konstan $= -(-4{,}5)(8{,}31446)(298{,}15)/114{,}232 = +97{,}7\ \mathrm{kJ/kg}$. Maka $\text{HHV} = 47{,}891\ \mathrm{MJ/kg}$. Latihan: hitung koreksi serupa untuk $\mathrm{C_3H_8}(g)$ ($\Delta n_{\text{gas}} = -3$).</p>

  <h4>Batas Cakupan</h4>
  <p>Reaksi sulfur membentuk $\mathrm{H_2SO_4}$ encer dianggap sudah terkoreksi terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung langsung dengan Bab 5D ($\Delta H_r$ vs $\Delta U_r$) dan Bab 6A. Rujukan: ASTM D240 (2009); ISO 1928 (2009); Çengel, Boles, & Kanoğlu (2019), Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda sehingga mengurangi $q_{V,\text{gr}}$ ketika $\Delta n_{\text{gas}}$ negatif.</p>

  </details>

  <details>
  <summary><h3>E. Keselamatan Pengisian Oksigen Bertekanan dan Pengendalian Galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan batas keselamatan kerja pada bom kalorimeter serta menghitung ketidakpastian pengukuran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Larangan pelumas/minyak hidrokarbon pada ulir katup oksigen (risiko ledakan spontan).</li>
    <li>Batas tekanan pengisian oksigen $3{,}0\ \mathrm{MPa}$ dan uji hidrostatik bejana.</li>
    <li>Batas jumlah sampel maksimum untuk mencegah lonjakan tekanan ledak.</li>
    <li>Propagasi ketidakpastian dari massa sampel, $C_{\text{kal}}$, dan $\Delta T_{\text{kor}}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketidakpastian gabungan relatif: $\frac{u_q}{q} = \sqrt{\left(\frac{u_C}{C}\right)^2 + \left(\frac{u_{\Delta T}}{\Delta T}\right)^2 + \left(\frac{u_m}{m}\right)^2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sesuai ISO 1928, selisih duplikat maksimum untuk bahan bakar padat umumnya $\le 120\ \mathrm{J/g}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $u_C/C = 0{,}10\%$, $u_{\Delta T}/\Delta T = 0{,}12\%$, dan $u_m/m = 0{,}05\%$, maka ketidakpastian relatif $u_q/q = \sqrt{0{,}10^2 + 0{,}12^2 + 0{,}05^2} = 0{,}164\%$. Pada $q = 47{,}8\ \mathrm{MJ/kg}$, $u_q = \pm 0{,}078\ \mathrm{MJ/kg}$. Latihan: hitung ulang bila $u_{\Delta T}/\Delta T$ memburuk menjadi $0{,}50\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukan manual operasional penuh merek alat tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi persyaratan kualitas data eksperimen sebelum dipakai di neraca boiler Bab 16. Rujukan: ASTM D240 (2009); ISO 1928 (2009); Çengel, Boles, & Kanoğlu (2019), Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan sampel melebihi batas kalor $40\ \mathrm{kJ}$ per pembakaran sehingga membahayakan segel bom.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Hukum Pertama Termodinamika untuk Sistem Bereaksi Terbuka</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan neraca energi aliran tunak (*steady-flow*) untuk ruang bakar industri, boiler, dan turbin gas dengan memisahkan secara jernih suku entalpi pembentukan dan suku entalpi sensibel.</p>

  <details>
  <summary><h3>A. Persamaan Neraca Energi Aliran Tunak Sistem Bereaksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan Hukum Pertama sistem terbuka bereaksi dengan asumsi perubahan energi kinetik dan potensial terabaikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi volume atur (*control volume*) yang melingkupi ruang bakar.</li>
    <li>Aliran masuk membawa entalpi reaktan ($H_R$); aliran keluar membawa entalpi produk ($H_P$).</li>
    <li>Pemasukan bentuk $Q - W = H_P - H_R$ pada basis per kmol bahan bakar.</li>
    <li>Integrasi suku $\bar{h}_f^\circ$ dan $\Delta\bar{h}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$Q - W = \sum_P n_p (\bar{h}_f^\circ + \bar{h} - \bar{h}^\circ)_p - \sum_R n_r (\bar{h}_f^\circ + \bar{h} - \bar{h}^\circ)_r$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk ruang bakar murni ($W = 0$): $Q = H_P(T_P) - H_R(T_R)$ (kJ/kmol bahan bakar).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila $1\ \mathrm{kmol}$ $\mathrm{CH_4}$ ($298\ \mathrm{K}$) dibakar dengan udara stoikiometrik ($298\ \mathrm{K}$) dan produk keluar pada $1000\ \mathrm{K}$: $H_R = -74\,850\ \mathrm{kJ}$, $H_P(298) = -877\,160\ \mathrm{kJ}$ (gas $\mathrm{H_2O}$), sensibel produk $\Delta H_P \approx 253\,000\ \mathrm{kJ}$. Maka $Q = (-877\,160 + 253\,000) - (-74\,850) = -549\,310\ \mathrm{kJ/kmol}$ (kalor keluar). Latihan: hitung laju kalor keluar (kW) bila $\dot{n}_f = 0{,}01\ \mathrm{kmol/s}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan suku energi kinetik $\frac{1}{2}V^2$ dan potensial $gz$ (valid untuk kecepatan gas subsonik rendah).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi persamaan induk bagi Bab 10 ($T_{\mathrm{ad}}$), Bab 16 (boiler), dan Bab 17 (turbin gas). Rujukan: Moran dkk. (2018), Bab 13.2 (Steady-Flow Reacting Systems); Çengel dkk. (2019), Bab 15.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $Q = H_R - H_P$ sehingga tanda kalor keluar tertukar menjadi positif.</p>

  </details>

  <details>
  <summary><h3>B. Bentuk Alternatif Menggunakan Entalpi Pembakaran $\Delta H_r^\circ$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyederhanakan perhitungan neraca energi terbuka langsung dari nilai $\Delta H_r^\circ$ (atau LHV/HHV) tanpa mengulang penjumlahan $\bar{h}_f^\circ$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aljabar pemisahan suku pembentukan $\Delta H_r^\circ = \sum n_p \bar{h}_{f,p}^\circ - \sum n_r \bar{h}_{f,r}^\circ$.</li>
    <li>Bentuk praktis insinyur: $Q - W = \Delta H_r^\circ + \sum_P n_p \Delta\bar{h}_p - \sum_R n_r \Delta\bar{h}_r$.</li>
    <li>Kecepatan perhitungan untuk analisis boiler dan turbin gas.</li>
    <li>Verifikasi silang dengan bentuk lengkap di Subbab 8A.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$Q - W = \Delta H_r^\circ + \Delta H_P(T_P) - \Delta H_R(T_R)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika reaktan masuk pada $298{,}15\ \mathrm{K}$, maka $\Delta H_R = 0$ sehingga $Q = \Delta H_r^\circ + \Delta H_P(T_P)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pembakaran $\mathrm{CH_4}$ pada kasus Subbab 8A ($\Delta H_r^\circ = -802\,310\ \mathrm{kJ/kmol}$, $\Delta H_P(1000) = 253\,000\ \mathrm{kJ/kmol}$, $\Delta H_R = 0$): $Q = -802\,310 + 253\,000 = -549\,310\ \mathrm{kJ/kmol}$, persis sama dengan Subbab 8A. Latihan: hitung $Q$ bila reaktan masuk dipanaskan ke $500\ \mathrm{K}$ ($\Delta H_R = +68\,000\ \mathrm{kJ/kmol}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Pastikan $\Delta H_r^\circ$ sesuai dengan fasa air produk (uap vs cair).</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai intensif pada simulasi turbin gas Bab 17. Rujukan: Moran dkk. (2018), Bab 13.2 (Steady-Flow Reacting Systems); Çengel dkk. (2019), Bab 15.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan $\Delta H_r^\circ$ berbasis cair (HHV) ketika gas buang keluar pada $1000\ \mathrm{K}$ (jelas berfasa uap).</p>

  </details>

  <details>
  <summary><h3>C. Neraca Energi dengan Pemanasan Awal Reaktan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi keuntungan energi dan penghematan bahan bakar akibat pemanasan awal udara pembakaran (*air preheater*).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Udara masuk pada $T_a > T_{\text{ref}}$ menambah entalpi sensibel reaktan ($\Delta H_R > 0$).</li>
    <li>Peningkatan kalor berguna atau pengurangan kebutuhan bahan bakar.</li>
    <li>Batasan suhu maksimum pemanasan awal akibat metalurgi dan potensi NOₓ.</li>
    <li>Hubungan langsung dengan peningkatan $T_{\mathrm{ad}}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta H_R = n_{\text{udara}} \bar{c}_{p,\text{udara}} (T_a - T_{\text{ref}})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penghematan bahan bakar relatif: $\frac{\Delta m_f}{m_f} \approx \frac{\Delta H_R}{-Q_{\text{keluar}}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $9{,}52\ \mathrm{kmol}$ udara pembakaran $\mathrm{CH_4}$ dipanaskan dari $298\ \mathrm{K}$ ke $598\ \mathrm{K}$ ($\bar{c}_p = 29{,}5\ \mathrm{kJ/(kmol\cdot K)}$), maka $\Delta H_R = 9{,}52 \times 29{,}5 \times 300 = 84\,252\ \mathrm{kJ/kmol}\ \mathrm{CH_4}$, setara tambahan $10{,}5\%$ dari LHV! Latihan: hitung $\Delta H_R$ pada $20\%$ udara berlebih ($11{,}424\ \mathrm{kmol}$ udara).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain penukar kalor *air preheater* (Buku 36).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis efisiensi boiler pada Bab 16. Rujukan: Moran dkk. (2018), Bab 13.2 (Steady-Flow Reacting Systems); Çengel dkk. (2019), Bab 15.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap energi pemanasan awal udara hanya menaikkan suhu cerobong tanpa menurunkan konsumsi bahan bakar.</p>

  </details>

  <details>
  <summary><h3>D. Neraca Energi untuk Pembakaran Tidak Sempurna (Pembentukan CO)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung penalti kalor yang terjadi ketika sebagian karbon keluar sebagai gas karbon monoksida ($\mathrm{CO}$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh langsung keberadaan $\mathrm{CO}$ terhadap berkurangnya energi terlepas.</li>
    <li>Setiap kmol $\mathrm{CO}$ membawa keluar energi potensial kimia $282{,}99\ \mathrm{MJ/kmol}$.</li>
    <li>Penggunaan persamaan neraca energi untuk mendeteksi pemborosan bahan bakar.</li>
    <li>Relevansi keselamatan ruang tertutup terhadap gas CO beracun.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta Q_{\text{hilang,CO}} = n_{\mathrm{CO}} \cdot 282\,990\ \mathrm{kJ}$ per kmol bahan bakar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penurunan efisiensi pembakaran: $\Delta \eta = \frac{n_{\mathrm{CO}} \cdot 282\,990}{\text{LHV}_{\text{molar}}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pembakaran $1\ \mathrm{kmol}$ $\mathrm{CH_4}$ ($\text{LHV} = 802\,310\ \mathrm{kJ/kmol}$) hanya menghasilkan $0{,}90\ \mathrm{kmol}$ $\mathrm{CO_2}$ dan $0{,}10\ \mathrm{kmol}$ $\mathrm{CO}$, kehilangan kalor kimia adalah $0{,}10 \times 282\,990 = 28\,299\ \mathrm{kJ/kmol}$ ($3{,}53\%$ dari LHV). Latihan: hitung kehilangan kalor jika $0{,}05\ \mathrm{kmol}$ $\mathrm{CO}$ terbentuk per kmol propana.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas toksisitas medis CO secara klinis.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung terhubung dengan analisis gas buang Orsat di Bab 12 dan Bab 13. Rujukan: Moran dkk. (2018), Bab 13.2 (Steady-Flow Reacting Systems); Çengel dkk. (2019), Bab 15.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap pembentukan sedikit $\mathrm{CO}$ ($1\%$ di gas buang) tidak berarti secara energi padahal dapat menurunkan efisiensi lebih dari $3\%$.</p>

  </details>

  <details>
  <summary><h3>E. Aliran Tunak dengan Kerja Poros (Mesin & Ruang Bakar Bertekanan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan persamaan umum $Q - W$ pada sistem yang menggabungkan pembakaran dan ekstraksi kerja mekanis secara serentak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan modelVolume Atur Terpisah (combustor + turbin) vs Terpadu.</li>
    <li>Laju aliran molar bahan bakar $\dot{n}_f = \dot{m}_f / M_f$ untuk daya termal dan mekanis.</li>
    <li>Konversi langsung $\dot{Q} - \dot{W} = \dot{n}_f (H_P - H_R)$.</li>
    <li>Verifikasi neraca energi global pembangkit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\dot{Q}_{\text{keluar}} + \dot{W}_{\text{keluar}} = \dot{n}_f (H_R - H_P)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Efisiensi termal global: $\eta_{\text{th}} = \frac{\dot{W}_{\text{keluar}}}{\dot{m}_f \cdot \text{LHV}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah mesin gas menerima $\dot{m}_f = 0{,}010\ \mathrm{kg/s}$ $\mathrm{CH_4}$ ($\text{LHV} = 50\,010\ \mathrm{kJ/kg}$), melepas kalor total (gas buang + pendingin) $320\ \mathrm{kW}$. Daya poros maksimum menurut Hukum Pertama adalah $\dot{W} = (0{,}010 \times 50\,010) - 320 = 180{,}1\ \mathrm{kW}$ ($\eta = 36{,}0\%$). Latihan: hitung $\dot{m}_f$ untuk output $500\ \mathrm{kW}$ pada efisiensi $38\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis siklus mekanis internal dibahas terpisah di buku termofluida siklus daya.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis termokimia ruang bakar turbin gas Bab 17. Rujukan: Moran dkk. (2018), Bab 13.2 (Steady-Flow Reacting Systems); Çengel dkk. (2019), Bab 15.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor laju aliran molar $\dot{n}_f$ saat mengganti persamaan basis per-kmol menjadi basis daya (kW).</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Sistem Bereaksi Tertutup dan Pembakaran Volume Konstan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan Hukum Pertama pada sistem massa atur (tertutup) seperti silinder motor bakar dan bejana bom, di mana energi dalam ($U$) dan suku $-\bar{R}T$ menggantikan entalpi ($H$).</p>

  <details>
  <summary><h3>A. Persamaan Neraca Energi Sistem Tertutup Bereaksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan $Q - W = U_P - U_R$ dan mengonversi entalpi tabel menjadi energi dalam untuk gas ideal maupun fasa kental.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan sistem terbuka ($H$) vs sistem tertutup ($U$).</li>
    <li>Hubungan $\bar{u}_i = \bar{h}_i - p\bar{v}_i = \bar{h}_i - \bar{R}T$ untuk gas ideal.</li>
    <li>Untuk cairan dan padatan, $\bar{u}_i \approx \bar{h}_i$.</li>
    <li>Kapan kerja batas $W_b = \int p\,dV$ bernilai nol (volume konstan).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$Q - W = \sum_P n_p (\bar{h}_f^\circ + \Delta\bar{h} - \bar{R}T)_p - \sum_R n_r (\bar{h}_f^\circ + \Delta\bar{h} - \bar{R}T)_r$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pembakaran volume konstan adiabatik ($Q = 0, W = 0$): $U_P(T_P) = U_R(T_R)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada reaksi $\mathrm{CH_4}(g) + 2\mathrm{O_2}(g) \to \mathrm{CO_2}(g) + 2\mathrm{H_2O}(g)$ pada $298\ \mathrm{K}$, $\Delta n_{\text{gas}} = 0$ sehingga $U_P - U_R = H_P - H_R = -802\,310\ \mathrm{kJ/kmol}$. Sebaliknya jika $\mathrm{H_2O}$ cair, $\Delta n_{\text{gas}} = -2$ sehingga $U_P - U_R = -885\,372\ \mathrm{kJ/kmol}$. Latihan: hitung $Q$ untuk volume konstan gas $\mathrm{C_3H_8}$ pada $298\ \mathrm{K}$ produk uap air.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perambatan muka nyala api turbulen dalam silinder.</p>

  <h4>Keterkaitan</h4>
  <p>Berlaku pada analisis bejana bom Bab 7 dan perbandingan $T_{\mathrm{ad},V}$ vs $T_{\mathrm{ad},p}$ di Bab 10. Rujukan: Moran dkk. (2018), Bab 13.2 (Closed Reacting Systems); Turns & Haworth (2021), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus suku $-\bar{R}T$ dari produk gas padahal jumlah mol gas berubah saat pembakaran.</p>

  </details>

  <details>
  <summary><h3>B. Temperatur Nyala Adiabatik Volume Konstan ($T_{\mathrm{ad},V}$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa temperatur nyala adiabatik pada volume konstan selalu lebih tinggi daripada pada tekanan konstan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketiadaan kerja ekspansi $p\,dV$ menyimpan seluruh energi reaksi sebagai energi dalam.</li>
    <li>Perbedaan $c_v = c_p - R$ lebih kecil dibanding $c_p$.</li>
    <li>Kenaikan suhu tipikal $T_{\mathrm{ad},V} - T_{\mathrm{ad},p} \approx 300\text{–}400\ \mathrm{K}$ (tanpa disosiasi).</li>
    <li>Relevansi pada ledakan bejana tertutup dan puncak siklus Otto.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$H_P(T_{\mathrm{ad},V}) - H_R(T_R) = \bar{R}(n_{P,\text{gas}} T_{\mathrm{ad},V} - n_{R,\text{gas}} T_R)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kapasitas kalor rata-rata volume konstan: $\bar{c}_{v,\text{avg}} = \bar{c}_{p,\text{avg}} - \bar{R}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $\mathrm{CH_4}$ dengan udara stoikiometrik ($n_P = n_R = 10{,}52\ \mathrm{kmol}$): $C_{p,\text{tot}} = 391{,}92\ \mathrm{kJ/(kmol\cdot K)}$, maka $C_{v,\text{tot}} = 391{,}92 - 10{,}52(8{,}3145) = 304{,}45\ \mathrm{kJ/(kmol\cdot K)}$. Estimasi $T_{\mathrm{ad},V} = 298{,}15 + 802\,310/304{,}45 = 2933\ \mathrm{K}$ (bandingkan $T_{\mathrm{ad},p} = 2345\ \mathrm{K}$). Latihan: hitung $T_{\mathrm{ad},V}$ untuk $20\%$ EA.</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai riil akan lebih rendah akibat disosiasi suhu tinggi (Buku 71).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis temperatur nyala tekanan konstan pada Bab 10. Rujukan: Moran dkk. (2018), Bab 13.2 (Closed Reacting Systems); Turns & Haworth (2021), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai $c_p$ saat mengevaluasi kenaikan suhu di ruang tertutup.</p>

  </details>

  <details>
  <summary><h3>C. Kenaikan Tekanan Puncak pada Pembakaran Volume Konstan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung tekanan akhir maksimum bejana tertutup akibat kenaikan suhu dan perubahan jumlah mol gas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aplikasi hukum gas ideal $p_2/p_1 = (n_2/n_1)(T_2/T_1)$.</li>
    <li>Rasio tekanan ledakan tipikal hidrokarbon–udara $\sim 7\text{–}9$ kali tekanan awal.</li>
    <li>Pentingnya faktor keselamatan desain dinding bejana tekan.</li>
    <li>Pengaruh rasio kompresi awal terhadap tekanan puncak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$p_2 = p_1 \cdot \frac{n_{P,\text{gas}}}{n_{R,\text{gas}}} \cdot \frac{T_2}{T_1}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk campuran stoikiometrik metana–udara, $n_P/n_R = 1{,}00$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika campuran $\mathrm{CH_4}$–udara pada $p_1 = 0{,}10\ \mathrm{MPa}$ dan $T_1 = 300\ \mathrm{K}$ terbakar adiabatik hingga $T_2 = 2500\ \mathrm{K}$ (nilai realistis dengan koreksi), maka $p_2 = 0{,}10 \times 1{,}00 \times (2500/300) = 0{,}833\ \mathrm{MPa}$ ($8{,}33$ bar). Latihan: hitung $p_2$ untuk propana ($n_P/n_R = 25{,}8/24{,}8 = 1{,}040$) pada rasio $T_2/T_1 = 8{,}2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti standar desain bejana tekan ASME BPVC Section VIII.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait keselamatan pengujian bom kalorimeter Bab 7E. Rujukan: Moran dkk. (2018), Bab 13.2 (Closed Reacting Systems); Turns & Haworth (2021), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan suhu dalam derajat Celsius ($^\circ\mathrm{C}$) alih-alih Kelvin (K) pada rasio $T_2/T_1$.</p>

  </details>

  <details>
  <summary><h3>D. Perubahan Energi Dalam vs Entalpi pada Pembakaran Hidrokarbon Berat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan $\Delta n_{\text{gas}}$ pada hidrokarbon rantai panjang untuk menilai perbedaan kerja ekspansi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Meningkatnya $\Delta n_{\text{gas}}$ seiring naiknya jumlah atom C dan H.</li>
    <li>Signifikansi relatif $\Delta n_{\text{gas}} \bar{R} T / \Delta H_r^\circ$ yang tetap kecil ($< 1\%$).</li>
    <li>Implikasi pada simulasi termodinamika volume tetap.</li>
    <li>Ringkasan perbandingan metana, propana, dan oktana.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{\Delta H_r - \Delta U_r}{|\Delta H_r|} = \frac{|\Delta n_{\text{gas}}| \bar{R} T}{|\Delta H_r|}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $\mathrm{C_8H_{18}}(l) \to 8\mathrm{CO_2}+9\mathrm{H_2O}(g)$: $\Delta n_{\text{gas}} = 17 - 12{,}5 = +4{,}5$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada iso-oktana ($\mathrm{H_2O}$ gas, $298\ \mathrm{K}$): $\Delta n_{\text{gas}} \bar{R} T = 4{,}5(8{,}3145)(298{,}15) = +11\,155\ \mathrm{kJ/kmol}$, yaitu hanya $0{,}22\%$ dari LHV molar ($5\,074\,590\ \mathrm{kJ/kmol}$). Latihan: hitung persennya untuk $\mathrm{C_3H_8}(g) \to \mathrm{H_2O}(g)$ ($\Delta n_{\text{gas}} = +1$).</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi fasa gas ideal.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan konsistensi Bab 5D dan Bab 7D. Rujukan: Moran dkk. (2018), Bab 13.2 (Closed Reacting Systems); Turns & Haworth (2021), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira perbedaan $U$ dan $H$ menjadi sangat besar pada $298\ \mathrm{K}$ untuk molekul berat.</p>

  </details>

  <details>
  <summary><h3>E. Contoh Sistem Tertutup dengan Kerja Ekspansi Piston</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kalor yang berpindah ketika pembakaran terjadi bersamaan dengan ekspansi tekanan konstan di balik piston.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada sistem tertutup tekanan konstan: $W_b = p\Delta V = \Delta n_{\text{gas}} \bar{R} T$, sehingga $Q = \Delta H$.</li>
    <li>Pada ekspansi politropik atau bertahap, $W$ dihitung eksplisit.</li>
    <li>Penerapan Hukum Pertama untuk mengevaluasi kehilangan panas dinding silinder.</li>
    <li>Perbandingan proses volume konstan vs tekanan konstan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$Q = (U_P - U_R) + W_b$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $p = \text{konstan}$: $Q = (U_P - U_R) + p(V_P - V_R) = H_P - H_R$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pembakaran $1\ \mathrm{kmol}$ $\mathrm{CO} + 0{,}5\mathrm{O_2} \to \mathrm{CO_2}$ berlangsung pada $p = 100\ \mathrm{kPa}$ konstan dan $T = 298{,}15\ \mathrm{K}$ ($\Delta n_{\text{gas}} = -0{,}5$). Kerja batas yang dilakukan pada sistem adalah $W_b = -0{,}5(8{,}3145)(298{,}15) = -1239{,}5\ \mathrm{kJ/kmol}$, dan kalor keluar tepat sama dengan $\Delta H_r^\circ = -282\,990\ \mathrm{kJ/kmol}$. Latihan: hitung $\Delta U_r$ reaksi tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan dinamika kebocoran celah ring piston.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sistem tertutup dengan persamaan tekanan konstan Bab 8. Rujukan: Moran dkk. (2018), Bab 13.2 (Closed Reacting Systems); Turns & Haworth (2021), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan kerja ekspansi $W_b$ sekali lagi pada $\Delta H_r$ sehingga terjadi perhitungan ganda.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Temperatur Nyala Adiabatik dan Metode Iterasi Entalpi</h2></summary>

<p><strong>Catatan:</strong> Bab inti ini mengembangkan prosedur sistematis perhitungan temperatur nyala adiabatik tekanan konstan ($T_{\mathrm{ad}}$) dengan tabel entalpi dan metode kapasitas kalor rata-rata, serta memberi peringatan batas akurasi model tanpa disosiasi.</p>

  <details>
  <summary><h3>A. Definisi Fisik Temperatur Nyala Adiabatik ($T_{\mathrm{ad}}$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsep batas suhu atas teoritis dari suatu reaksi pembakaran yang berlangsung tanpa kehilangan panas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi batas ideal: $Q = 0$, $W = 0$, tekanan konstan.</li>
    <li>Seluruh entalpi reaksi diubah menjadi energi termal produk gas.</li>
    <li>Mengapa suhu nyala aktual selalu lebih rendah dari $T_{\mathrm{ad}}$.</li>
    <li>Perbedaan $T_{\mathrm{ad}}$ tekanan konstan vs volume konstan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$H_P(T_{\mathrm{ad}}) = H_R(T_R)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ekuivalen dengan $-\Delta H_r^\circ + \Delta H_R(T_R) = \sum_P n_p [\bar{h}_p(T_{\mathrm{ad}}) - \bar{h}_p(T_{\text{ref}})]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pembakaran $\mathrm{CH_4}$ stoikiometrik dengan udara ($T_R = 298{,}15\ \mathrm{K}$), energi tersedia adalah $802\,310\ \mathrm{kJ/kmol}$. Dengan kapasitas kalor total rata-rata $391{,}92\ \mathrm{kJ/(kmol\cdot K)}$, diperoleh $T_{\mathrm{ad}} \approx 298{,}15 + 802\,310/391{,}92 = 2345\ \mathrm{K}$ ($2072^\circ\mathrm{C}$). Latihan: hitung $T_{\mathrm{ad}}$ jika $10\%$ kalor hilang lewat radiasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Model tanpa disosiasi; nilai $T_{\mathrm{ad}}$ riil metana–udara stoikiometrik dengan disosiasi adalah sekitar $2226\ \mathrm{K}$ (Buku 71).</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu pada Turns & Haworth (2021, Bab 2) dan Çengel et al. (2019, Bab 15).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa $T_{\mathrm{ad}}$ selalu tercapai di dinding furnace atau boiler.</p>

  </details>

  <details>
  <summary><h3>B. Prosedur Iterasi Tabel Entalpi dan Interpolasi Linier</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan algoritma tebak-uji (*trial and error*) menggunakan nilai $\bar{h}(T)$ untuk menemukan $T_{\mathrm{ad}}$ secara presisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Hitung sisi kiri ($H_R$ atau $-\Delta H_r^\circ + \Delta H_R$).</li>
    <li>Langkah 2: Tebak suhu $T_1$ (mis. $2000\ \mathrm{K}$) dan evaluasi total $\Delta H_P(T_1)$.</li>
    <li>Langkah 3: Tebak $T_2$ yang mengapit target (bracket) dan interpolasi linier.</li>
    <li>Kriteria konvergensi galat suhu $< 2\ \mathrm{K}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$T_{\mathrm{ad}} = T_1 + \frac{H_{\text{target}} - H_P(T_1)}{H_P(T_2) - H_P(T_1)} (T_2 - T_1)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Validasi: $H_P(T_1) < H_{\text{target}} < H_P(T_2)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misal target $H_{\text{target}} = 802\,310\ \mathrm{kJ/kmol}$. Pada $T_1 = 2300\ \mathrm{K}$, misal $H_P = 784\,600\ \mathrm{kJ}$; pada $T_2 = 2400\ \mathrm{K}$, $H_P = 823\,800\ \mathrm{kJ}$. Interpolasi: $T_{\mathrm{ad}} = 2300 + (802\,310 - 784\,600)/(823\,800 - 784\,600) \times 100 = 2345{,}2\ \mathrm{K}$. Latihan: lakukan interpolasi bila $H_{\text{target}} = 795\,000\ \mathrm{kJ}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Interpolasi linier akurat selama rentang $T_2 - T_1 \le 100\ \mathrm{K}$.</p>

  <h4>Keterkaitan</h4>
  <p>Metode standar Moran et al. (2018, Bab 13.4).</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan ekstrapolasi jauh di luar rentang suhu tebakan sehingga memperbesar galat akibat kelengkungan $c_p(T)$.</p>

  </details>

  <details>
  <summary><h3>C. Metode Kapasitas Kalor Rata-Rata ($\bar{c}_{p,\text{avg}}$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung estimasi awal $T_{\mathrm{ad}}$ secara cepat tanpa tabel iteratif penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan metode $\bar{c}_{p,\text{avg}}$ cukup baik (perhitungan cepat lapangan / tebakan awal iterasi).</li>
    <li>Nilai representatif suhu tinggi ($300\text{–}2000\ \mathrm{K}$): $\mathrm{CO_2}=54{,}0$, $\mathrm{H_2O}=43{,}0$, $\mathrm{N_2}=33{,}5$, $\mathrm{O_2}=35{,}0\ \mathrm{kJ/(kmol\cdot K)}$.</li>
    <li>Bahaya pemakaian $\bar{c}_p$ suhu $298\ \mathrm{K}$ (kesalahan bisa $> 400\ \mathrm{K}$).</li>
    <li>Penggunaan hasil estimasi sebagai $T_1$ iterasi tabel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$T_{\mathrm{ad}} \approx T_{\text{ref}} + \frac{-\Delta H_r^\circ + \Delta H_R}{\sum_P n_p \bar{c}_{p,\text{avg},p}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$C_{\text{tot}} = \sum_P n_p \bar{c}_{p,\text{avg},p}$ (kJ/(kmol·K)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk propana stoikiometrik–udara ($\text{LHV} = 2\,043\,990\ \mathrm{kJ/kmol}$, produk $3\mathrm{CO_2}+4\mathrm{H_2O}+18{,}8\mathrm{N_2}$): $C_{\text{tot}} = 3(54)+4(43)+18{,}8(33{,}5) = 963{,}80\ \mathrm{kJ/(kmol\cdot K)}$, memberi $T_{\mathrm{ad}} = 298{,}15 + 2\,043\,990/963{,}80 = 2418{,}9\ \mathrm{K}$. Latihan: hitung $T_{\mathrm{ad}}$ untuk CO stoikiometrik–udara ($282\,990\ \mathrm{kJ/kmol}$, $1\mathrm{CO_2}+1{,}88\mathrm{N_2}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Akurasi metode $\bar{c}_{p,\text{avg}}$ berada pada kisaran $\pm 50\text{–}100\ \mathrm{K}$.</p>

  <h4>Keterkaitan</h4>
  <p>Mempercepat konvergensi iterasi di Subbab 10B. Rujukan: Turns & Haworth (2021), Bab 2 (Adiabatic Flame Temperature); Moran dkk. (2018), Bab 13.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai $\bar{c}_p$ rata-rata tinggi yang sama ($54\ \mathrm{kJ/(kmol\cdot K)}$) untuk kasus suhu rendah seperti cerobong $180^\circ\mathrm{C}$.</p>

  </details>

  <details>
  <summary><h3>D. Temperatur Nyala Adiabatik Hidrogen dan Karbon Monoksida</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan karakteristik $T_{\mathrm{ad}}$ bahan bakar non-hidrokarbon ($\mathrm{H_2}$ dan $\mathrm{CO}$) terhadap $\mathrm{CH_4}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan $T_{\mathrm{ad}}$ CO sangat tinggi: produk hanya $\mathrm{CO_2}$ dan sedikit $\mathrm{N_2}$ ($1{,}88\ \mathrm{kmol}$).</li>
    <li>Alasan $T_{\mathrm{ad}}$ $\mathrm{H_2}$ melampaui hidrokarbon: tidak ada $\mathrm{CO_2}$ penyerap panas berkapasitas besar.</li>
    <li>Implikasi pada desain ruang bakar turbin gas berbahan bakar hidrogen.</li>
    <li>Verifikasi angka menggunakan Python.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio energi terhadap kapasitas kalor: $q_{\text{norm}} = \frac{\text{LHV}_{\text{molar}}}{C_{\text{tot}}}$ (K).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Semakin tinggi $q_{\text{norm}}$, semakin tinggi $T_{\mathrm{ad}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan nilai $T_{\mathrm{ad}}$ tanpa disosiasi pada udara stoikiometrik: $\mathrm{CH_4}$ ($2345\ \mathrm{K}$), $\mathrm{C_3H_8}$ ($2419\ \mathrm{K}$), $\mathrm{H_2}$ ($2580\ \mathrm{K}$, $C_{\text{tot}}=105{,}98$), dan $\mathrm{CO}$ ($2717\ \mathrm{K}$, $C_{\text{tot}}=116{,}98$). Latihan: hitung persen selisih $T_{\mathrm{ad}}$ $\mathrm{H_2}$ dibanding $\mathrm{CH_4}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai riil CO dan $\mathrm{H_2}$ sangat dipengaruhi disosiasi di atas $2300\ \mathrm{K}$ (Buku 71).</p>

  <h4>Keterkaitan</h4>
  <p>Berlaku pada evaluasi bahan bakar alternatif di Bab 18. Rujukan: Turns & Haworth (2021), Bab 2 (Adiabatic Flame Temperature); Moran dkk. (2018), Bab 13.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $\mathrm{CO}$ memiliki suhu nyala rendah hanya karena nilai kalor per kg-nya ($10{,}10\ \mathrm{MJ/kg}$) jauh di bawah metana.</p>

  </details>

  <details>
  <summary><h3>E. Metode Newton–Raphson untuk Otomasi Perhitungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan iterasi numerik Newton–Raphson menggunakan polinomial NASA $c_p(T)$ agar dapat diotomasi di Python.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi fungsi residu $f(T) = H_P(T) - H_R(T_R) = 0$.</li>
    <li>Turunan eksak $f'(T) = C_{p,P}(T) = \sum n_p \bar{c}_{p,p}(T)$.</li>
    <li>Pembaruan iterasi $T_{k+1} = T_k - f(T_k)/f'(T_k)$.</li>
    <li>Konvergensi kuadratik (3–4 iterasi sudah mencapai galat $< 0{,}01\ \mathrm{K}$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$T_{k+1} = T_k - \frac{H_P(T_k) - H_R(T_R)}{\sum_P n_p \bar{c}_{p,p}(T_k)}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tebakan awal aman: $T_0 = 2000\ \mathrm{K}$ untuk udara stoikiometrik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misal pada iterasi pertama untuk $\mathrm{CH_4}$ stoikiometrik dengan $T_0 = 2000\ \mathrm{K}$, residu $f(2000) = -135\,300\ \mathrm{kJ}$ dan $C_{p,P}(2000) = 391{,}92\ \mathrm{kJ/K}$. Pembaruan: $T_1 = 2000 - (-135\,300/391{,}92) = 2345{,}2\ \mathrm{K}$. Latihan: hitung $T_1$ bila tebakan awal $T_0 = 1800\ \mathrm{K}$ dengan residu $-213\,700\ \mathrm{kJ}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup matriks Jacobian multikomponen kesetimbangan kimia (Buku 71).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi metode standar penyelesaian komputer untuk Bab 10–11. Rujukan: Turns & Haworth (2021), Bab 2 (Adiabatic Flame Temperature); Moran dkk. (2018), Bab 13.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memakai tanda minus dalam rumus $T_k - f(T_k)/f'(T_k)$ sehingga iterasi justru menjauh dari akar.</p>

  </details>

  <details>
  <summary><h3>F. Batas Validitas Model Tanpa Disosiasi dan Peringatan Suhu Tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan secara kuantitatif di mana pengabaian disosiasi mulai gagal secara drastis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku disosiasi endotermik: $\mathrm{CO_2} \rightleftharpoons \mathrm{CO} + \frac{1}{2}\mathrm{O_2}$ dan $\mathrm{H_2O} \rightleftharpoons \mathrm{H_2} + \frac{1}{2}\mathrm{O_2}$.</li>
    <li>Ambang batas praktis: aman di bawah $2000\ \mathrm{K}$, galat sedang $2000\text{–}2300\ \mathrm{K}$, gagal total $> 3000\ \mathrm{K}$.</li>
    <li>Contoh mencolok: pembakaran oksi-bahan bakar ($\mathrm{CH_4/O_2}$ murni).</li>
    <li>Rujukan wajib ke Buku 71 untuk sistem suhu ekstrem.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat disosiasi: $\Delta T_{\text{dis}} = T_{\mathrm{ad,tanpa\ dis}} - T_{\mathrm{ad,kesetimbangan}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada $\mathrm{CH_4/O_2}$ murni, ketiadaan $\mathrm{N_2}$ membuat $C_{\text{tot}}$ turun dari $391{,}92$ menjadi hanya $140{,}00\ \mathrm{kJ/(kmol\cdot K)}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Model tanpa disosiasi pada $\mathrm{CH_4/O_2}$ murni memberi $T_{\mathrm{ad}} = 298{,}15 + 802\,310/140{,}00 = 6029\ \mathrm{K}$, sedangkan nilai riil dengan disosiasi hanya $\sim 3050\ \mathrm{K}$ (galat hampir $100\%$!). Latihan: jelaskan mengapa turbin gas ($T_4 = 1500\ \mathrm{K}$) tetap aman dimodelkan tanpa disosiasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan konstanta kesetimbangan $K_p$ berada di Buku 71.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga integritas fisika antara Bab 10, Bab 11 (pengayaan oksigen), dan Buku 71. Rujukan: Turns & Haworth (2021), Bab 2 (Adiabatic Flame Temperature); Moran dkk. (2018), Bab 13.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil numerik $T_{\mathrm{ad}} = 6029\ \mathrm{K}$ untuk pembakaran oksi-metana sebagai suhu desain ruang bakar nyata.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Pengaruh Udara Berlebih, Pemanasan Awal, dan Pengayaan Oksigen terhadap Tad</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji sensitivitas temperatur nyala adiabatik terhadap tiga parameter operasi utama industri—persen udara berlebih (%EA), suhu pemanasan awal udara ($T_a$), dan pengayaan oksigen—untuk pengendalian suhu ruang bakar.</p>

  <details>
  <summary><h3>A. Penurunan $T_{\mathrm{ad}}$ akibat Udara Berlebih (Dilusi Termal)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung secara kuantitatif penurunan temperatur nyala adiabatik saat udara berlebih dinaikkan dari $0\%$ hingga $100\%$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme penyerapan kalor oleh kelebihan $\mathrm{O_2}$ dan $\mathrm{N_2}$.</li>
    <li>Sifat non-linier penurunan $T_{\mathrm{ad}}$ terhadap $\%\text{EA}$ (penurunan paling tajam pada $0\text{–}50\%$).</li>
    <li>Tujuan operasi: menjaga suhu dinding refractory dan bilah turbin.</li>
    <li>Trade-off antara penurunan $T_{\mathrm{ad}}$ dan kenaikan rugi cerobong.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$C_{\text{tot}}(\lambda) = C_{\text{tot}}(1) + (\lambda - 1)a_{\text{th}}(\bar{c}_{p,\mathrm{O_2}} + 3{,}76\bar{c}_{p,\mathrm{N_2}})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $\mathrm{CH_4}$, tambahan kapasitas kalor per $100\%$ EA adalah $2(35{,}0 + 3{,}76\times 33{,}5) = 321{,}92\ \mathrm{kJ/(kmol\cdot K)}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $\mathrm{CH_4}$ ($T_R = 298{,}15\ \mathrm{K}$): $0\%$ EA $\to 2345\ \mathrm{K}$; $20\%$ EA $\to 2056\ \mathrm{K}$ ($-289\ \mathrm{K}$); $50\%$ EA $\to 1749\ \mathrm{K}$ ($-596\ \mathrm{K}$); $100\%$ EA $\to 1422\ \mathrm{K}$ ($-923\ \mathrm{K}$). Latihan: hitung $T_{\mathrm{ad}}$ pada $150\%$ EA ($\lambda = 2{,}5$).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan efek pendinginan radiasi dan disosiasi.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar pengendalian suhu masuk turbin gas pada Bab 17. Rujukan: Glassman, Yetter, & Glumac (2014), Bab 1.4; Turns & Haworth (2021), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan penurunan $T_{\mathrm{ad}}$ berbanding lurus secara linier dengan persentase udara berlebih.</p>

  </details>

  <details>
  <summary><h3>B. Sensitivitas $T_{\mathrm{ad}}$ terhadap Pemanasan Awal Udara ($T_a$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kenaikan temperatur nyala adiabatik yang dihasilkan setiap kenaikan $100\ \mathrm{K}$ suhu udara masuk.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan energi masuk tambahan $\Delta H_R$ terhadap kenaikan suhu produk.</li>
    <li>Aturan praktis insinyur: kenaikan $T_{\mathrm{ad}}$ selalu lebih kecil dari kenaikan $T_a$ karena $C_{p,\text{produk}} > C_{p,\text{udara}}$.</li>
    <li>Keuntungan efisiensi pada tungku peleburan kaca dan baja.</li>
    <li>Batas termal pembakar akibat risiko *flashback* dan NOₓ termal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{\partial T_{\mathrm{ad}}}{\partial T_a} \approx \frac{C_{p,\text{udara}}}{C_{p,\text{produk}}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $\mathrm{CH_4}$ stoikiometrik, $C_{p,\text{udara}} = 9{,}52(29{,}5) = 280{,}8\ \mathrm{kJ/K}$ dan $C_{p,\text{produk}} = 391{,}9\ \mathrm{kJ/K}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rasio sensitivitas $\approx 280{,}8/391{,}9 = 0{,}717$. Artinya pemanasan awal udara sebesar $+300\ \mathrm{K}$ (dari $298\ \mathrm{K}$ ke $598\ \mathrm{K}$) menaikkan $T_{\mathrm{ad}}$ sekitar $0{,}717 \times 300 = +215\ \mathrm{K}$. Latihan: hitung kenaikan $T_{\mathrm{ad}}$ untuk pemanasan awal udara $+200\ \mathrm{K}$ pada $20\%$ EA ($C_{p,\text{produk}} = 456{,}3\ \mathrm{kJ/K}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembentukan NOₓ akibat naiknya $T_{\mathrm{ad}}$ dibahas di Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis penghematan bahan bakar Bab 8C dan Bab 16. Rujukan: Glassman, Yetter, & Glumac (2014), Bab 1.4; Turns & Haworth (2021), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menaikkan suhu udara $100\ \mathrm{K}$ otomatis menaikkan $T_{\mathrm{ad}}$ tepat $100\ \mathrm{K}$.</p>

  </details>

  <details>
  <summary><h3>C. Pengayaan Oksigen dan Pengurangan Nitrogen Inert</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis kenaikan suhu nyala dan efisiensi termal tungku saat fraksi $\mathrm{O_2}$ oksidator dinaikkan di atas $21\%$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep oksidator diperkaya: $y_{\mathrm{O_2}} = 0{,}21 \to 0{,}30 \to 0{,}50 \to 1{,}00$.</li>
    <li>Rasio mol nitrogen per oksigen turun: $(1 - y_{\mathrm{O_2}})/y_{\mathrm{O_2}}$.</li>
    <li>Pengurangan drastis volume gas buang dan rugi cerobong.</li>
    <li>Batas pemakaian model tanpa disosiasi di atas $y_{\mathrm{O_2}} > 0{,}35$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\mathrm{CH_4} + 2\left(\mathrm{O_2} + \frac{1 - y_{\mathrm{O_2}}}{y_{\mathrm{O_2}}}\mathrm{N_2}\right) \rightarrow \mathrm{CO_2} + 2\mathrm{H_2O} + 2\frac{1 - y_{\mathrm{O_2}}}{y_{\mathrm{O_2}}}\mathrm{N_2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio N₂/O₂: $3{,}76$ (udara $21\%$), $2{,}33$ ($30\%\ \mathrm{O_2}$), $1{,}00$ ($50\%\ \mathrm{O_2}$), $0$ ($100\%\ \mathrm{O_2}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $30\%\ \mathrm{O_2}$ ($n_{\mathrm{N_2}} = 4{,}67\ \mathrm{kmol}$), $C_{\text{tot}} = 54 + 86 + 4{,}67(33{,}5) = 296{,}4\ \mathrm{kJ/(kmol\cdot K)}$, memberi $T_{\mathrm{ad}} \approx 3005\ \mathrm{K}$ tanpa disosiasi (bandingkan $2345\ \mathrm{K}$ udara). Latihan: hitung pengurangan volume gas buang pada $30\%\ \mathrm{O_2}$ dibanding udara biasa.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan $T_{\mathrm{ad}}$ riil pada oksigen tinggi wajib menyertakan disosiasi (Buku 71).</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan peringatan batas model di Bab 10F. Rujukan: Glassman, Yetter, & Glumac (2014), Bab 1.4; Turns & Haworth (2021), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan biaya energi pemisahan udara (ASU) saat mempromosikan efisiensi pengayaan oksigen.</p>

  </details>

  <details>
  <summary><h3>D. Resirkulasi Gas Buang (FGR) sebagai Pengendali Suhu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pengaruh resirkulasi sebagian gas buang dingin kembali ke zona reaksi terhadap penurunan $T_{\mathrm{ad}}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip penambahan gas inert ($\mathrm{CO_2}, \mathrm{H_2O}, \mathrm{N_2}$) tanpa menambah oksigen sisa.</li>
    <li>Manfaat ganda: menekan puncak suhu dan menurunkan emisi NOₓ termal (merujuk Buku 20).</li>
    <li>Kapasitas kalor tinggi $\mathrm{CO_2}$ dan $\mathrm{H_2O}$ membuatnya lebih efektif dibanding $\mathrm{N_2}$.</li>
    <li>Batas stabilitas nyala api akibat FGR berlebih.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$C_{\text{tot,FGR}} = (1 + r_{\text{FGR}}) C_{\text{tot,0}}$, dengan $r_{\text{FGR}}$ fraksi resirkulasi massa/mol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika gas buang resirkulasi masuk pada $T_{\text{FGR}} > T_{\text{ref}}$, tambahkan entalpi sensibel $\Delta H_{\text{FGR}}$ di ruas reaktan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Resirkulasi $r_{\text{FGR}} = 0{,}20$ gas buang dingin ($298\ \mathrm{K}$) pada $\mathrm{CH_4}$ stoikiometrik menaikkan $C_{\text{tot}}$ menjadi $1{,}20 \times 391{,}92 = 470{,}30\ \mathrm{kJ/(kmol\cdot K)}$, menurunkan $T_{\mathrm{ad}}$ dari $2345\ \mathrm{K}$ menjadi $2004\ \mathrm{K}$ ($-341\ \mathrm{K}$). Latihan: hitung $T_{\mathrm{ad}}$ untuk $r_{\text{FGR}} = 0{,}15$.</p>

  <h4>Batas Cakupan</h4>
  <p>Efek kinetika penekanan NOₓ dibahas tuntas di Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Alternatif pengendali suhu dibanding udara berlebih di Subbab 11A. Rujukan: Glassman, Yetter, & Glumac (2014), Bab 1.4; Turns & Haworth (2021), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan penambahan $20\%$ FGR dengan penambahan $20\%$ udara berlebih (FGR tidak membawa oksigen reaktif).</p>

  </details>

  <details>
  <summary><h3>E. Efek Campuran Kaya ($\phi > 1$) terhadap Penurunan $T_{\mathrm{ad}}$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa kurva $T_{\mathrm{ad}}(\phi)$ memuncak di dekat $\phi \approx 1{,}0$ lalu turun baik di sisi miskin maupun kaya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada $\phi > 1$, tidak semua bahan bakar dapat teroksidasi menjadi $\mathrm{CO_2}$ dan $\mathrm{H_2O}$.</li>
    <li>Energi yang terlepas berkurang akibat terbentuknya $\mathrm{CO}$ dan $\mathrm{H_2}$ tak terbakar.</li>
    <li>Kelebihan bahan bakar menyerap kalor sensibel tambahan.</li>
    <li>Puncak riil sering bergeser sedikit ke $\phi \approx 1{,}05$ akibat penurunan disosiasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan sederhana sisi kaya: gunakan fraksi oksigen tersedia untuk menentukan jumlah $\mathrm{CO}$ dan $\mathrm{CO_2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penalti kalor per kmol $\mathrm{CO}$ tersisa $= 282\,990\ \mathrm{kJ}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila $1\ \mathrm{kmol}$ $\mathrm{CH_4}$ hanya diberi $1{,}8\ \mathrm{kmol}\ \mathrm{O_2}$ ($\phi = 2{,}0/1{,}8 = 1{,}11$), terbentuk kira-kira $0{,}6\ \mathrm{CO_2} + 0{,}4\ \mathrm{CO} + 2\ \mathrm{H_2O} + 6{,}77\ \mathrm{N_2}$. Energi dilepas turun sebesar $0{,}4 \times 282\,990 = 113\,196\ \mathrm{kJ}$ (menjadi $689\,114\ \mathrm{kJ}$, turun $14{,}1\%$). Latihan: bandingkan penurunan energi tersebut dengan $C_{\text{tot}}$ produk.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan komposisi kaya akurat membutuhkan kesetimbangan *water-gas shift* (Buku 71).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi gambaran penuh kurva $T_{\mathrm{ad}}$ vs $\phi$ bersama Subbab 11A. Rujukan: Glassman, Yetter, & Glumac (2014), Bab 1.4; Turns & Haworth (2021), Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menambah bahan bakar melewati titik stoikiometrik akan terus menaikkan temperatur nyala.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Analisis Gas Buang Kering Orsat dan Diagram Ostwald</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan data pengukuran alat analisa gas buang kering (Orsat/elektrokimia) menjadi persentase udara berlebih aktual, rasio udara–bahan bakar riil, serta pembacaan visual diagram segitiga Ostwald.</p>

  <details>
  <summary><h3>A. Prinsip Analisis Gas Buang Basis Kering (Orsat)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung komposisi persen volum gas buang kering ($\mathrm{CO_2}, \mathrm{CO}, \mathrm{O_2}, \mathrm{N_2}$) dari persamaan reaksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa alat Orsat menghilangkan uap air (kondensasi ke suhu ruang) sebelum pembacaan.</li>
    <li>Urutan penyerapan reagen: KOH ($\mathrm{CO_2}$), pirogalol ($\mathrm{O_2}$), $\mathrm{CuCl}$ ($\mathrm{CO}$), sisanya $\mathrm{N_2}$.</li>
    <li>Mengapa $y_{\mathrm{CO_2},\text{kering}}$ selalu lebih tinggi dari $y_{\mathrm{CO_2},\text{basah}}$.</li>
    <li>Keterkaitan dengan sensor oksigen zirkonia industri modern.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$n_{\text{kering}} = n_{\mathrm{CO_2}} + n_{\mathrm{CO}} + n_{\mathrm{O_2}} + n_{\mathrm{N_2}}$; $y_{i,\text{kering}} = \frac{n_i}{n_{\text{kering}}} \times 100\%$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$y_{\mathrm{N_2},\text{kering}} = 100\% - (y_{\mathrm{CO_2}} + y_{\mathrm{CO}} + y_{\mathrm{O_2}})$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $\mathrm{CH_4}$ dengan $20\%$ EA: $n_{\text{kering}} = 1{,}0 + 0{,}4 + 9{,}024 = 10{,}424\ \mathrm{kmol}$. Maka $y_{\mathrm{CO_2},k} = 9{,}59\%$, $y_{\mathrm{O_2},k} = 3{,}84\%$, dan $y_{\mathrm{N_2},k} = 86{,}57\%$. Latihan: hitung komposisi gas buang kering untuk $\mathrm{C_3H_8}$ pada $20\%$ EA.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kalibrasi perangkat elektronik gas analyzer.</p>

  <h4>Keterkaitan</h4>
  <p>Input langsung bagi perhitungan neraca mundur di Subbab 12B dan 12C. Rujukan: Çengel dkk. (2019), Bab 15.2 (Exhaust Gas Analysis); Moran dkk. (2018), Bab 13.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka $y_{\mathrm{CO_2},\text{kering}}$ ke dalam persamaan yang menuntut fraksi mol basis basah.</p>

  </details>

  <details>
  <summary><h3>B. Menentukan Udara Berlebih dan AFR dari Data Orsat (Pembakaran Lengkap)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan perhitungan mundur (*back-calculation*) untuk menemukan jumlah udara aktual hanya dari persentase $\mathrm{O_2}$ dan $\mathrm{N_2}$ kering.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan basis $100\ \mathrm{kmol}$ gas buang kering.</li>
    <li>Neraca atom $\mathrm{N}$, $\mathrm{C}$, $\mathrm{O}$, dan $\mathrm{H}$ secara berurutan.</li>
    <li>Rumus praktis estimasi $\%\text{EA}$ langsung dari $\mathrm{O_2}$ dan $\mathrm{N_2}$ kering.</li>
    <li>Verifikasi konsistensi rasio H/C bahan bakar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\%\text{EA} \approx \frac{y_{\mathrm{O_2}}}{0{,}264\,y_{\mathrm{N_2}} - y_{\mathrm{O_2}}} \times 100\%$ (bila $\mathrm{CO} = 0$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Faktor $0{,}264 = 21/79$ (rasio mol $\mathrm{O_2}/\mathrm{N_2}$ dalam udara).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menggunakan hasil Orsat $\mathrm{CH_4}$ sebelumnya ($y_{\mathrm{O_2}} = 3{,}84\%$, $y_{\mathrm{N_2}} = 86{,}57\%$): $\%\text{EA} = 3{,}84 / (0{,}264 \times 86{,}57 - 3{,}84) \times 100\% = 3{,}84 / 19{,}01 \times 100\% = 20{,}2\%$ (tepat sesuai $20\%$!). Latihan: hitung $\%\text{EA}$ jika gas buang menunjukkan $y_{\mathrm{O_2}} = 5{,}0\%$ dan $y_{\mathrm{N_2}} = 82{,}0\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus praktis $\%\text{EA}$ hanya berlaku untuk bahan bakar bebas nitrogen dengan $\mathrm{CO} = 0$.</p>

  <h4>Keterkaitan</h4>
  <p>Wajib dikuasai untuk audit kinerja boiler ASME PTC 4 pada Bab 16. Rujukan: Çengel dkk. (2019), Bab 15.2 (Exhaust Gas Analysis); Moran dkk. (2018), Bab 13.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan fraksi $\mathrm{O_2}$ di cerobong sebagai pengganti $\%\text{EA}$ secara mentah (padahal $3{,}84\%\ \mathrm{O_2} \approx 20\%\ \text{EA}$!).</p>

  </details>

  <details>
  <summary><h3>C. Analisis Mundur Orsat untuk Pembakaran Tidak Sempurna (Ada CO)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung $\mathrm{AFR}$ aktual dan persentase udara berlebih ketika data Orsat melaporkan adanya $\mathrm{CO}$ bersama $\mathrm{O_2}$ sisa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Basis $100\ \mathrm{kmol}$ gas buang kering.</li>
    <li>Koreksi oksigen berlebih dengan mengurangi oksigen yang seharusnya mengoksidasi $\mathrm{CO}$.</li>
    <li>Menentukan jumlah mol karbon bahan bakar dari $y_{\mathrm{CO_2}} + y_{\mathrm{CO}}$.</li>
    <li>Verifikasi ulang seluruh atom C, H, O, N.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\%\text{EA} = \frac{y_{\mathrm{O_2}} - 0{,}5\,y_{\mathrm{CO}}}{0{,}264\,y_{\mathrm{N_2}} - (y_{\mathrm{O_2}} - 0{,}5\,y_{\mathrm{CO}})} \times 100\%$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Oksigen bersih tersedia untuk kelebihan udara: $y_{\mathrm{O_2,net}} = y_{\mathrm{O_2}} - 0{,}5\,y_{\mathrm{CO}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gas buang kering menunjukkan $y_{\mathrm{CO_2}} = 10{,}0\%$, $y_{\mathrm{CO}} = 1{,}2\%$, $y_{\mathrm{O_2}} = 3{,}6\%$, $y_{\mathrm{N_2}} = 85{,}2\%$. Maka $y_{\mathrm{O_2,net}} = 3{,}6 - 0{,}6 = 3{,}0\%$ dan $\%\text{EA} = 3{,}0 / (0{,}264 \times 85{,}2 - 3{,}0) = 15{,}4\%$. Latihan: hitung persen karbon bahan bakar yang terbuang sebagai CO.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan tidak ada $\mathrm{H_2}$ atau jelaga dalam jumlah signifikan.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan perhitungan penalti kalor CO di Bab 8D dan Bab 13. Rujukan: Çengel dkk. (2019), Bab 15.2 (Exhaust Gas Analysis); Moran dkk. (2018), Bab 13.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan $0{,}5\,y_{\mathrm{CO}}$ dari $y_{\mathrm{O_2}}$ sehingga menaksir udara berlebih terlalu tinggi.</p>

  </details>

  <details>
  <summary><h3>D. Konstruksi dan Pembacaan Diagram Segitiga Ostwald</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun diagram Ostwald untuk bahan bakar tertentu dan membaca titik operasi pembakaran secara grafis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu horizontal: $y_{\mathrm{CO_2},\text{kering}}$; sumbu vertikal: $y_{\mathrm{O_2},\text{kering}}$.</li>
    <li>Tiga batas segitiga: $y_{\mathrm{CO_2,max}}$ (stoikiometrik), $21\%\ \mathrm{O_2}$ (udara murni), dan garis pembakaran sempurna ($\mathrm{CO} = 0$).</li>
    <li>Garis iso-CO dan garis iso-EA di dalam segitiga.</li>
    <li>Fungsi diagnostik cepat di ruang kontrol boiler.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan garis pembakaran sempurna ($\mathrm{CO} = 0$): $y_{\mathrm{O_2}} = 21\left(1 - \frac{y_{\mathrm{CO_2}}}{y_{\mathrm{CO_2,max}}}\right)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $\mathrm{CH_4}$ stoikiometrik kering ($1\ \mathrm{CO_2} + 7{,}52\ \mathrm{N_2}$): $y_{\mathrm{CO_2,max}} = 1/8{,}52 = 11{,}74\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Periksa titik $\mathrm{CH_4}$ dengan $20\%$ EA ($y_{\mathrm{CO_2}} = 9{,}59\%$): rumus garis Ostwald memprediksi $y_{\mathrm{O_2}} = 21(1 - 9{,}59/11{,}74) = 3{,}85\%$, cocok dengan hasil $3{,}84\%$ dari Subbab 12A! Latihan: hitung $y_{\mathrm{CO_2,max}}$ untuk propana ($\mathrm{C_3H_8}$) dan karbon murni ($\mathrm{C}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Diagram Ostwald bersifat spesifik untuk satu komposisi bahan bakar (rasio H/C tetap).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat bantu visual praktis bagi auditor boiler Bab 16. Rujukan: Çengel dkk. (2019), Bab 15.2 (Exhaust Gas Analysis); Moran dkk. (2018), Bab 13.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca data gas buang batu bara pada diagram Ostwald milik gas alam.</p>

  </details>

  <details>
  <summary><h3>E. Penentuan Rasio H/C Bahan Bakar Tidak Dikenal dari Orsat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan neraca oksigen tersembunyi untuk memperkirakan rasio atom hidrogen terhadap karbon ($y/x$) bahan bakar dari data gas buang kering.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip: oksigen yang hilang dari perbandingan $\mathrm{N_2}$ ke $\mathrm{CO_2/O_2}$ pasti berubah menjadi $\mathrm{H_2O}$ yang mengembun.</li>
    <li>Langkah perhitungan $n_{\mathrm{H_2O}}$ tak terukur.</li>
    <li>Identifikasi cepat apakah bahan bakar adalah metana, minyak bakar, atau batu bara.</li>
    <li>Sensitivitas terhadap kesalahan pembacaan $y_{\mathrm{O_2}}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$n_{\mathrm{O_2,hilang}} = 0{,}264\,y_{\mathrm{N_2}} - (y_{\mathrm{CO_2}} + y_{\mathrm{O_2}} + 0{,}5\,y_{\mathrm{CO}})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah atom hidrogen $= 4\,n_{\mathrm{O_2,hilang}}$; rasio $H/C = \frac{4\,n_{\mathrm{O_2,hilang}}}{y_{\mathrm{CO_2}} + y_{\mathrm{CO}}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari data $\mathrm{CH_4}$ $20\%$ EA ($y_{\mathrm{CO_2}}=9{,}59$, $y_{\mathrm{O_2}}=3{,}84$, $y_{\mathrm{N_2}}=86{,}57$): $n_{\mathrm{O_2,hilang}} = 0{,}264(86{,}57) - (9{,}59 + 3{,}84) = 9{,}42$ (sekitar $9{,}59$ jika memakai $0{,}266$), memberi $H/C = 4(9{,}42)/9{,}59 = 3{,}93 \approx 4{,}0$ (ciri khas $\mathrm{CH_4}$!). Latihan: identifikasi bahan bakar dengan $H/C \approx 2{,}25$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya valid untuk bahan bakar hidrokarbon bebas oksigen internal.</p>

  <h4>Keterkaitan</h4>
  <p>Verifikasi konsistensi data pengukuran laboratorium dan audit energi. Rujukan: Çengel dkk. (2019), Bab 15.2 (Exhaust Gas Analysis); Moran dkk. (2018), Bab 13.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai angka $0{,}264$ terlalu bulat sehingga muncul galat beberapa persen pada rasio $H/C$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Titik Embun Uap Air Gas Buang dan Pembakaran Tidak Sempurna</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghitung suhu titik embun air di dalam cerobong gas buang guna mencegah korosi dingin, sekaligus mengkuantifikasi kerugian energi kimia akibat pembakaran tidak sempurna.</p>

  <details>
  <summary><h3>A. Tekanan Parsial Uap Air dan Suhu Titik Embun ($T_{\text{dp}}$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan suhu minimum di mana uap air hasil pembakaran mulai mengembun di dinding cerobong.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan fraksi mol basah $\mathrm{H_2O}$ dengan tekanan parsial $p_v = y_{\mathrm{H_2O}} p_{\text{tot}}$.</li>
    <li>Pembacaan $T_{\text{dp}} = T_{\text{sat}}(p_v)$ dari tabel uap air jenuh.</li>
    <li>Perbandingan $T_{\text{dp}}$ gas alam ($\sim 55^\circ\mathrm{C}$), minyak bakar ($\sim 45^\circ\mathrm{C}$), dan batu bara ($\sim 40^\circ\mathrm{C}$).</li>
    <li>Pengaruh udara berlebih terhadap penurunan $T_{\text{dp}}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$p_v = \frac{n_{\mathrm{H_2O}}}{n_{\text{basah}}} \cdot p_{\text{tot}}$; $T_{\text{dp}} = T_{\text{sat}}(p_v)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan pendekatan Antoine untuk air (suhu °C, $p_v$ kPa): $T_{\text{dp}} \approx \frac{1730{,}63}{7{,}19621 - \log_{10}(p_v)} - 233{,}426$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $\mathrm{CH_4}$ dengan $20\%$ EA ($p_{\text{tot}} = 101{,}325\ \mathrm{kPa}$), $y_{\mathrm{H_2O}} = 2/12{,}424 = 0{,}1610$, maka $p_v = 16{,}31\ \mathrm{kPa}$. Dari tabel uap air jenuh, $T_{\text{sat}}(16{,}31\ \mathrm{kPa}) \approx 55{,}3^\circ\mathrm{C}$. Latihan: hitung $p_v$ dan tren $T_{\text{dp}}$ jika udara berlebih dinaikkan ke $100\%$ EA ($n_{\text{basah}} = 20{,}04$).</p>

  <h4>Batas Cakupan</h4>
  <p>Titik embun asam sulfat ($\mathrm{H_2SO_4}$) yang jauh lebih tinggi dibahas terpisah pada sistem bahan bakar bersulfur.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk menentukan batas suhu gas buang boiler konvensional vs kondensasi (Bab 16). Rujukan: Çengel dkk. (2019), Bab 15.2 & 14.3 (Dew Point); ASME PTC 4-2013 (R2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan $100^\circ\mathrm{C}$ sebagai titik embun air di cerobong padahal tekanan parsial uap hanya $\sim 16\ \mathrm{kPa}$.</p>

  </details>

  <details>
  <summary><h3>B. Batas Dingin Cerobong dan Kondensasi Korosif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan margin suhu gas buang aman terhadap titik embun air untuk boiler non-kondensasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa boiler biasa menjaga suhu keluar cerobong minimal $120\text{–}150^\circ\mathrm{C}$.</li>
    <li>Risiko korosi air kondensat pada baja karbon dan penyumbatan abu basah.</li>
    <li>Perbedaan pendekatan desain boiler kondensasi (sengaja di bawah $T_{\text{dp}}$).</li>
    <li>Dampak terhadap pemilihan bahan cerobong dan *economizer*.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Margin aman: $\Delta T_{\text{margin}} = T_{\text{dinding,ekonomiser}} - T_{\text{dp}} \ge 20\text{–}30\ ^\circ\mathrm{C}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Suhu dinding pipa logam selalu lebih dekat ke suhu air umpan daripada suhu gas buang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika boiler beroperasi dengan $T_{\text{dp}} = 55{,}3^\circ\mathrm{C}$ dan suhu air masuk ekonomiser $45^\circ\mathrm{C}$, kondensasi lokal terjadi di permukaan luar pipa meski gas buang utama bersuhu $160^\circ\mathrm{C}$. Menaikkan air umpan ke $85^\circ\mathrm{C}$ memberi margin $+29{,}7^\circ\mathrm{C}$. Latihan: evaluasi risiko kondensasi jika udara masuk dingin $-5^\circ\mathrm{C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan koefisien korosi kimia baja (Buku 36).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis efisiensi panas laten di Bab 6D. Rujukan: Çengel dkk. (2019), Bab 15.2 & 14.3 (Dew Point); ASME PTC 4-2013 (R2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa suhu rata-rata gas di tengah cerobong sambil melupakan suhu dinding pipa ekonomiser.</p>

  </details>

  <details>
  <summary><h3>C. Kuantifikasi Kehilangan Energi akibat CO, $\mathrm{H_2}$, dan Jelaga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung total energi kimia terbuang saat terjadi pembakaran tidak sempurna pada ruang bakar industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai kalor zat tak terbakar: $\mathrm{CO}$ ($282{,}99\ \mathrm{MJ/kmol}$), $\mathrm{H_2}$ ($241{,}82\ \mathrm{MJ/kmol}$), jelaga/karbon ($393{,}52\ \mathrm{MJ/kmol}$).</li>
    <li>Konversi ppm CO terukur di gas buang menjadi persen kehilangan efisiensi.</li>
    <li>Dampak signifikan karbon tak terbakar di abu bawah (*unburned carbon in ash*) pada boiler batu bara.</li>
    <li>Perbandingan rugi CO vs rugi panas sensibel udara berlebih.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$L_{\text{CO}} = \frac{n_{\mathrm{CO}} \cdot 282\,990}{\text{LHV}_{\text{molar}}} \times 100\%$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk jelaga: $L_{\text{C}} = \frac{m_{\text{C,abu}} \cdot 32{,}76}{\text{LHV}_{\text{massa}}} \times 100\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada boiler gas alam ($\mathrm{CH_4}$, $n_{\text{kering}} = 10{,}424$), pembacaan $500\ \mathrm{ppm}$ CO ($0{,}0005 \times 10{,}424 = 0{,}00521\ \mathrm{kmol}$ CO/kmol $\mathrm{CH_4}$) menyebabkan rugi $L_{\text{CO}} = (0{,}00521 \times 282\,990)/802\,310 = 0{,}184\%$. Jika CO melonjak ke $1\%$ ($10\,000\ \mathrm{ppm}$), rugi melonjak ke $3{,}68\%$! Latihan: hitung rugi karbon tak terbakar bila $0{,}02\ \mathrm{kg}$ karbon tersisa per kg batu bara ($\text{LHV} = 25\ \mathrm{MJ/kg}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Aspek dampak kesehatan polutan CO dan PM2.5 dibahas di Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan titik optimum udara berlebih pada boiler di Bab 16. Rujukan: Çengel dkk. (2019), Bab 15.2 & 14.3 (Dew Point); ASME PTC 4-2013 (R2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Menurunkan udara berlebih terlalu agresif untuk menekan rugi cerobong hingga memicu lonjakan CO yang lebih merugikan.</p>

  </details>

  <details>
  <summary><h3>D. Titik Optimum Udara Berlebih (Keseimbangan Rugi CO vs Sensibel)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan kompromi terbaik antara rugi panas sensibel cerobong dan rugi kimia pembakaran tidak sempurna.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva rugi total berbentuk huruf U terhadap $\%\text{EA}$.</li>
    <li>Di sisi kiri optimum: rugi CO melonjak tajam.</li>
    <li>Di sisi kanan optimum: rugi panas sensibel gas buang naik linier.</li>
    <li>Praktik operasional terbaik: *O₂ trim control* di dekat lutut kurva.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$L_{\text{tot}}(\lambda) = L_{\text{sensibel}}(\lambda) + L_{\text{CO}}(\lambda)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Optimum dicapai saat $dL_{\text{tot}}/d\lambda = 0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada boiler $\mathrm{CH_4}$ ($T_{\text{stack}} = 180^\circ\mathrm{C}$): pada $5\%$ EA misal $L_{\text{CO}} = 3{,}0\%$ dan $L_{\text{sens}} = 6{,}6\%$ (total $9{,}6\%$); pada $15\%$ EA $L_{\text{CO}} = 0{,}1\%$ dan $L_{\text{sens}} = 7{,}1\%$ (total $7{,}2\%$); pada $50\%$ EA $L_{\text{CO}} = 0\%$ dan $L_{\text{sens}} = 9{,}05\%$ (total $9{,}05\%$). Titik optimum berada dekat $15\%$ EA. Latihan: hitung penghematan energi tahunan bila rugi turun $1{,}85\%$ pada beban $10\ \mathrm{MW}$ ($8000\ \mathrm{jam/tahun}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Kurva $L_{\text{CO}}(\lambda)$ riil bergantung pada kualitas pencampuran burner (Buku 36).</p>

  <h4>Keterkaitan</h4>
  <p>Menyatu dengan optimasi operasi ketel uap pada Bab 16. Rujukan: Çengel dkk. (2019), Bab 15.2 & 14.3 (Dew Point); ASME PTC 4-2013 (R2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan boiler selalu pada udara berlebih tinggi ($50\text{–}80\%$) semata agar nyala tampak biru terang.</p>

  </details>

  <details>
  <summary><h3>E. Pengembunan Sebagian dan Fraksi Massa Kondensat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung berapa banyak uap air yang mengembun ketika gas buang didinginkan melampaui titik embunnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada suhu $T_2 < T_{\text{dp}}$, tekanan parsial uap air turun sama dengan $p_{\text{sat}}(T_2)$.</li>
    <li>Fraksi mol uap air tersisa dalam gas buang: $n_{\mathrm{H_2O},2} = n_{\text{kering}} \frac{p_{\text{sat}}(T_2)}{p_{\text{tot}} - p_{\text{sat}}(T_2)}$.</li>
    <li>Jumlah air terkondensasi $= n_{\mathrm{H_2O},1} - n_{\mathrm{H_2O},2}$.</li>
    <li>Energi laten yang terlepas saat kondensasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$n_{\text{kond}} = n_{\mathrm{H_2O},1} - n_{\text{kering}} \frac{p_{\text{sat}}(T_2)}{p_{\text{tot}} - p_{\text{sat}}(T_2)}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kondensasi hanya terjadi jika $p_{\text{sat}}(T_2) < p_v$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gas buang $\mathrm{CH_4}$ $20\%$ EA ($n_{\text{kering}} = 10{,}424$, $n_{\mathrm{H_2O},1} = 2{,}00$) didinginkan ke $35^\circ\mathrm{C}$ ($p_{\text{sat}} = 5{,}629\ \mathrm{kPa}$ pada $101{,}325\ \mathrm{kPa}$). Uap tersisa $= 10{,}424 \times 5{,}629/(101{,}325 - 5{,}629) = 0{,}613\ \mathrm{kmol}$. Maka air terkondensasi $= 2{,}00 - 0{,}613 = 1{,}387\ \mathrm{kmol}$ ($69{,}4\%$). Latihan: hitung kalor laten yang dilepas per kmol $\mathrm{CH_4}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan kesetimbangan uap–cair tercapai seketika tanpa *fogging*.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan perhitungan numerik boiler kondensasi dari Bab 6D. Rujukan: Çengel dkk. (2019), Bab 15.2 & 14.3 (Dew Point); ASME PTC 4-2013 (R2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh $2{,}00\ \mathrm{kmol}$ uap air terkondensasi tepat saat gas mencapai $55^\circ\mathrm{C}$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Entropi Absolut, Perubahan Entropi, dan Hukum Ketiga Termodinamika</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan datum entropi absolut berbasis Hukum Ketiga Termodinamika sehingga perubahan entropi akibat reaksi kimia dapat dievaluasi secara benar sebelum menghitung irreversibilitas pembakaran.</p>

  <details>
  <summary><h3>A. Hukum Ketiga Termodinamika dan Datum Entropi Absolut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa sistem bereaksi memerlukan entropi absolut $S = 0$ pada $T = 0\ \mathrm{K}$ untuk kristal murni.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan Nernst–Planck: entropi kristal murni sempurna pada $0\ \mathrm{K}$ adalah nol.</li>
    <li>Alasan mengapa selisih entropi biasa tidak valid saat spesies berubah.</li>
    <li>Tabel entropi absolut standar $\bar{s}^\circ(298{,}15\ \mathrm{K}, 1\ \mathrm{atm})$ pada NIST-JANAF.</li>
    <li>Perbandingan nilai $\bar{s}^\circ$ fasa padat (rendah) vs gas (tinggi).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\lim_{T \to 0} s_{\text{kristal murni}} = 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai $\bar{s}^\circ$ khas ($\mathrm{kJ/(kmol\cdot K)}$): $\mathrm{C}(s) = 5{,}740$; $\mathrm{H_2O}(l) = 69{,}950$; $\mathrm{H_2O}(g) = 188{,}720$; $\mathrm{CO_2}(g) = 213{,}685$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan entropi absolut $\mathrm{H_2O}(g)$ vs $\mathrm{H_2O}(l)$ pada $298{,}15\ \mathrm{K}$: selisihnya $188{,}720 - 69{,}950 = 118{,}770\ \mathrm{kJ/(kmol\cdot K)}$, mencerminkan besarnya ketidakteraturan fasa uap dibanding cairan. Latihan: bandingkan dengan rasio $\bar{h}_{fg}/T_{\text{ref}} = 44\,010/298{,}15 = 147{,}6\ \mathrm{kJ/(kmol\cdot K)}$ dan jelaskan pengaruh koreksi tekanan jenuh.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas anomali entropi residual kaca pada suhu kriogenik.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar langsung untuk perhitungan $\Delta S_r$ dan $\dot{S}_{\text{gen}}$ di Bab 15. Rujukan: Moran dkk. (2018), Bab 13.5 (Third Law & Absolute Entropy); Chase (1998), NIST-JANAF.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap entropi absolut unsur murni bernilai nol seperti $\bar{h}_f^\circ = 0$ (salah: hanya pada $0\ \mathrm{K}$).</p>

  </details>

  <details>
  <summary><h3>B. Entropi Gas Ideal dalam Campuran (Koreksi Tekanan Parsial)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung entropi molar tiap spesies gas di dalam campuran reaktan maupun produk pada suhu $T$ dan tekanan parsial $p_i$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku koreksi suhu $\bar{s}^\circ(T)$ dan suku koreksi tekanan parsial $-\bar{R}\ln(p_i/p_{\text{ref}})$.</li>
    <li>Hubungan $p_i = y_i p_{\text{tot}}$.</li>
    <li>Mengapa pencampuran gas menaikkan entropi komponen ($p_i < p_{\text{tot}} \implies -\bar{R}\ln(y_i) > 0$).</li>
    <li>Pengecualian untuk cairan dan padatan (dianggap tak bergantung tekanan).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\bar{s}_i(T, p_i) = \bar{s}_i^\circ(T) - \bar{R}\ln\left(\frac{y_i p_{\text{tot}}}{p_{\text{ref}}}\right)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$p_{\text{ref}} = 1\ \mathrm{atm}$ (atau $1\ \mathrm{bar}$ sesuai tabel sumber).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada campuran $\mathrm{CH_4}$ + udara stoikiometrik ($n_{\text{tot}} = 10{,}52\ \mathrm{kmol}$, $p_{\text{tot}} = 1\ \mathrm{atm}$), fraksi mol $\mathrm{CH_4}$ adalah $y = 1/10{,}52 = 0{,}09506$. Koreksi entropi pencampuran: $-8{,}3145\ln(0{,}09506) = +19{,}57\ \mathrm{kJ/(kmol\cdot K)}$. Maka $\bar{s}_{\mathrm{CH_4}} = 186{,}16 + 19{,}57 = 205{,}73\ \mathrm{kJ/(kmol\cdot K)}$. Latihan: hitung koreksi serupa untuk $\mathrm{N_2}$ ($y = 7{,}52/10{,}52$).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada campuran gas ideal.</p>

  <h4>Keterkaitan</h4>
  <p>Diperlukan tepat sebelum evaluasi $S_R$ dan $S_P$ di Subbab 14D dan Bab 15. Rujukan: Moran dkk. (2018), Bab 13.5 (Third Law & Absolute Entropy); Chase (1998), NIST-JANAF.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa suku $-\bar{R}\ln(y_i)$ saat mengevaluasi entropi reaktan dan produk.</p>

  </details>

  <details>
  <summary><h3>C. Ketergantungan Entropi Absolut terhadap Suhu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung perubahan entropi spesies gas dari suhu referensi $298{,}15\ \mathrm{K}$ ke suhu nyala tinggi $T$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Integrasi $\Delta\bar{s}(T) = \int_{T_{\text{ref}}}^T (\bar{c}_p/T)\,dT$.</li>
    <li>Pendekatan cepat dengan $\bar{c}_{p,\text{avg}}$: $\bar{c}_{p,\text{avg}}\ln(T/T_{\text{ref}})$.</li>
    <li>Pemakaian tabel $\bar{s}^\circ(T)$ NIST-JANAF untuk akurasi tinggi.</li>
    <li>Signifikansi suku ini dalam total entropi produk nyala api.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\bar{s}_i^\circ(T) = \bar{s}_i^\circ(T_{\text{ref}}) + \int_{T_{\text{ref}}}^T \frac{\bar{c}_{p,i}(T)}{T}\,dT$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan rata-rata: $\Delta\bar{s}_{\text{heat}} \approx C_{\text{tot}}\ln(T_P/T_{\text{ref}})$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk produk pembakaran $\mathrm{CH_4}$ stoikiometrik ($C_{\text{tot}} = 391{,}92\ \mathrm{kJ/(kmol\cdot K)}$) yang dipanaskan dari $298{,}15\ \mathrm{K}$ ke $2328\ \mathrm{K}$: $\Delta S_{\text{heat}} = 391{,}92 \ln(2328/298{,}15) = 805{,}46\ \mathrm{kJ/(kmol\cdot K)}$. Latihan: hitung $\Delta S_{\text{heat}}$ bila suhu produk hanya $1500\ \mathrm{K}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup lonjakan entropi akibat perubahan fasa air.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada perhitungan $\dot{S}_{\text{gen}}$ Bab 15A. Rujukan: Moran dkk. (2018), Bab 13.5 (Third Law & Absolute Entropy); Chase (1998), NIST-JANAF.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai selisih suhu linier $(T - T_{\text{ref}})$ di dalam rumus entropi alih-alih logaritma $\ln(T/T_{\text{ref}})$.</p>

  </details>

  <details>
  <summary><h3>D. Perubahan Entropi Reaksi Standar ($\Delta S_r^\circ$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung $\Delta S_r^\circ = S_P^\circ - S_R^\circ$ untuk menilai kontribusi entropi murni dari penataan ulang ikatan kimia.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan tanda $\Delta S_r^\circ$ positif (jumlah mol gas naik) vs negatif (jumlah mol gas turun).</li>
    <li>Contoh pembakaran $\mathrm{CH_4}$ (uap air vs cair).</li>
    <li>Pengaruh kecil perubahan entropi reaksi dibanding besarnya entropi perpindahan kalor ke lingkungan.</li>
    <li>Verifikasi nilai terhadap Moran et al. (2018).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta S_r^\circ = \sum_P n_p \bar{s}_p^\circ - \sum_R n_r \bar{s}_r^\circ$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dievaluasi pada $298{,}15\ \mathrm{K}$ dan $1\ \mathrm{atm}$ untuk setiap spesies terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada reaksi $\mathrm{CH_4}(g) + 2\mathrm{O_2}(g) \to \mathrm{CO_2}(g) + 2\mathrm{H_2O}(g)$: $S_R^\circ = 186{,}16 + 2(205{,}033) = 596{,}23\ \mathrm{kJ/(kmol\cdot K)}$, $S_P^\circ = 213{,}685 + 2(188{,}720) = 591{,}13\ \mathrm{kJ/(kmol\cdot K)}$. Maka $\Delta S_r^\circ = -5{,}10\ \mathrm{kJ/(kmol\cdot K)}$. Latihan: hitung $\Delta S_r^\circ$ bila produk air berfasa cair ($69{,}950$).</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi komponen murni terpisah belum memasukkan suku pencampuran $-\bar{R}\ln y_i$.</p>

  <h4>Keterkaitan</h4>
  <p>Komponen pembentuk energi bebas Gibbs pada Subbab 14E. Rujukan: Moran dkk. (2018), Bab 13.5 (Third Law & Absolute Entropy); Chase (1998), NIST-JANAF.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira reaksi pembakaran selalu memiliki $\Delta S_r^\circ$ positif besar (faktanya bisa negatif kecil).</p>

  </details>

  <details>
  <summary><h3>E. Fungsi Gibbs Pembentukan ($\Delta G_f^\circ$) dan Kerja Reversibel Maksimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan entalpi reaksi dan entropi reaksi melalui energi bebas Gibbs untuk menentukan kerja maksimum teoretis pembakaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $\Delta G_r^\circ = \Delta H_r^\circ - T_0 \Delta S_r^\circ$.</li>
    <li>Kerja maksimum ideal ($W_{\text{rev}} = -\Delta G_r^\circ$) dicapai hanya oleh proses reversibel isotermal (mis. sel bahan bakar ideal).</li>
    <li>Mengapa untuk pembakaran $\mathrm{CH_4}$ ($\Delta G_r^\circ \approx -800{,}8\ \mathrm{MJ/kmol}$), kerja maksimum hampir sama dengan LHV.</li>
    <li>Hubungan ke batas efisiensi Carnot untuk mesin kalor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta G_r^\circ = \Delta H_r^\circ - T_0 \Delta S_r^\circ$; $W_{\text{rev,maks}} = -\Delta G_r^\circ$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio efisiensi ideal: $\eta_{\text{ideal}} = \frac{\Delta G_r^\circ}{\Delta H_r^\circ}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $\mathrm{CH_4}(g) \to \mathrm{H_2O}(g)$ pada $298{,}15\ \mathrm{K}$: $\Delta G_r^\circ = -802\,310 - 298{,}15(-5{,}10) = -800\,790\ \mathrm{kJ/kmol}$ ($99{,}8\%$ dari LHV!). Bandingkan dengan efisiensi Carnot mesin kalor antara $2000\ \mathrm{K}$ dan $298\ \mathrm{K}$ yang hanya $85{,}1\%$. Latihan: hitung $\Delta G_r^\circ$ untuk $\mathrm{CH_4}$ produk cair ($\Delta S_r^\circ = -242{,}64\ \mathrm{kJ/(kmol\cdot K)}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan rinci sel bahan bakar berada di luar cakupan (lihat Buku 71 / elektrokimia).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur eksergi kimia bahan bakar pada Bab 15. Rujukan: Moran dkk. (2018), Bab 13.5 (Third Law & Absolute Entropy); Chase (1998), NIST-JANAF.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan $W_{\text{rev}}$ sel bahan bakar dengan batas Carnot ruang bakar.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan Entropi Pembakaran Terbuka vs Tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan bahwa entropi sebagai fungsi keadaan memiliki rumus evaluasi yang sama baik untuk sistem terbuka maupun tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan hanya pada penentuan suhu/tekanan akhir ($T_P, p_P$).</li>
    <li>Pada volume konstan tertutup, tekanan akhir naik menjadi $p_2$ sehingga suku $-\bar{R}\ln(p_2/p_0)$ muncul negatif.</li>
    <li>Efek tekanan tinggi menekan kenaikan entropi gas.</li>
    <li>Ringkasan tanda $S_{\text{gen}} \ge 0$ sebagai uji ketaatan Hukum Kedua.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$S_{\text{gen}} = S_P(T_P, p_P) - S_R(T_R, p_R) - \sum \frac{Q_k}{T_k} \ge 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Suku koreksi tekanan total: $-n_{P,\text{gas}}\bar{R}\ln(p_2/p_1)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika tekanan naik $8\times$ pada pembakaran volume konstan $\mathrm{CH_4}$ ($n_P = 10{,}52\ \mathrm{kmol}$), suku tekanan mengurangi entropi produk sebesar $-10{,}52(8{,}3145)\ln(8) = -181{,}8\ \mathrm{kJ/(kmol\cdot K)}$ dibanding proses tekanan konstan pada suhu yang sama. Latihan: hitung pengurangan entropi bila tekanan naik $5\times$.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan seluruh spesies gas mengikuti hukum gas ideal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung akhir ke analisis destruksi eksergi di Bab 15. Rujukan: Moran dkk. (2018), Bab 13.5 (Third Law & Absolute Entropy); Chase (1998), NIST-JANAF.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan tekanan awal $p_1$ saat menghitung entropi produk akhir di bejana tertutup yang sudah bertekanan tinggi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Generasi Entropi dan Destruksi Eksergi dalam Pembakaran</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan secara kuantitatif mengapa pembakaran spontan adiabatik adalah sumber irreversibilitas terbesar dalam pembangkit listrik termal—menghancurkan sekitar $25\text{–}35\%$ potensi kerja bahan bakar.</p>

  <details>
  <summary><h3>A. Generasi Entropi pada Pembakaran Adiabatik Spontan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung $S_{\text{gen}}$ untuk pembakaran adiabatik ($Q = 0$) metana dengan udara stoikiometrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi adiabatik menghilangkan suku perpindahan kalor $\sum Q/T$.</li>
    <li>Evaluasi $S_R$ pada $298{,}15\ \mathrm{K}$ termasuk koreksi pencampuran.</li>
    <li>Evaluasi $S_P$ pada $T_{\mathrm{ad}}$ termasuk pemanasan sensibel.</li>
    <li>Besaran tipikal $S_{\text{gen}} \approx 700\text{–}850\ \mathrm{kJ/(kmol\cdot K)}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$S_{\text{gen}} = S_P(T_{\mathrm{ad}}) - S_R(T_R)$ (kJ/(kmol·K)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat kelayakan fisik Hukum Kedua: $S_{\text{gen}} > 0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $\mathrm{CH_4}$ stoikiometrik adiabatik ($T_{\mathrm{ad}} = 2328\ \mathrm{K}$): $S_R = 2104{,}48\ \mathrm{kJ/(kmol\cdot K)}$, $S_P(298) = 2099{,}38\ \mathrm{kJ/(kmol\cdot K)}$, $\Delta S_{\text{heat}} = 805{,}46\ \mathrm{kJ/(kmol\cdot K)}$. Diperoleh $S_{\text{gen}} = 2099{,}38 + 805{,}46 - 2104{,}48 = 800{,}36\ \mathrm{kJ/(kmol\cdot K)}$. Latihan: periksa apakah $S_{\text{gen}}$ meningkat jika udara berlebih dinaikkan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan gesekan aliran udara di dalam burner.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung langsung dengan teori Teorema Gouy–Stodola pada Subbab 15B. Rujukan: Moran dkk. (2018), Bab 13.5–13.6 (Exergy Analysis); Çengel dkk. (2019), Bab 15.6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mendapatkan $S_{\text{gen}} < 0$ karena lupa menambahkan $\Delta S_{\text{heat}}$ produk.</p>

  </details>

  <details>
  <summary><h3>B. Teorema Gouy–Stodola dan Destruksi Eksergi ($I$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi generasi entropi menjadi potensi kerja yang hilang selamanya (*exergy destruction*).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $I = T_0 S_{\text{gen}}$ dengan $T_0$ suhu lingkungan mati (*dead state*, $298{,}15\ \mathrm{K}$).</li>
    <li>Interpretasi mengapa $29{,}7\%$ eksergi $\mathrm{CH_4}$ hilang hanya karena pembakaran tak reversibel.</li>
    <li>Implikasi besar pada usaha peningkatan efisiensi siklus gabungan (CCGT).</li>
    <li>Perbandingan destruksi eksergi boiler vs turbin gas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$I = X_{\text{destroyed}} = T_0 \cdot S_{\text{gen}}$ (kJ/kmol bahan bakar).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Fraksi destruksi eksergi: $\psi_{\text{rugi}} = \frac{I}{\text{LHV}_{\text{molar}}} \times 100\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus $\mathrm{CH_4}$ stoikiometrik Subbab 15A ($S_{\text{gen}} = 800{,}36\ \mathrm{kJ/(kmol\cdot K)}$, $T_0 = 298{,}15\ \mathrm{K}$): destruksi eksergi $I = 298{,}15 \times 800{,}36 = 238\,627\ \mathrm{kJ/kmol} = 238{,}63\ \mathrm{MJ/kmol}$, atau $29{,}7\%$ dari LHV! Latihan: hitung laju destruksi eksergi (MW) untuk pembangkit yang membakar $0{,}10\ \mathrm{kmol/s}$ $\mathrm{CH_4}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada suhu lingkungan standar $T_0 = 298{,}15\ \mathrm{K}$.</p>

  <h4>Keterkaitan</h4>
  <p>Rujukan standar: Moran et al. (2018, Bab 13.5–13.6).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan $S_{\text{gen}}$ dengan suhu nyala $T_{\mathrm{ad}}$ alih-alih suhu lingkungan $T_0$ saat menghitung destruksi eksergi.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh Perpindahan Kalor Non-Adiabatik terhadap $S_{\text{gen}}$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung $S_{\text{gen}}$ total ketika ruang bakar melepas kalor $Q$ ke dinding air boiler pada suhu $T_b$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku entropi keluar ke lingkungan/air boiler: $+Q_{\text{keluar}}/T_b$.</li>
    <li>Semakin rendah suhu air boiler ($T_b$) relatif terhadap suhu nyala api, semakin besar generasi entropi.</li>
    <li>Mengapa boiler air panas domestik menghancurkan lebih banyak eksergi daripada turbin gas bersuhu $1500\ \mathrm{K}$.</li>
    <li>Kesesuaian dengan strategi menaikkan tekanan dan suhu uap pembangkit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$S_{\text{gen}} = (S_P - S_R) + \frac{Q_{\text{keluar}}}{T_b}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $T_b = T_0$, destruksi eksergi mencapai nilai maksimumnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $Q_{\text{keluar}} = 802\,310\ \mathrm{kJ/kmol}$ (pembakaran isotermal $298\ \mathrm{K}$ yang memanaskan air pada $T_b = 350\ \mathrm{K}$): $S_{\text{gen}} \approx (-5{,}10) + 802\,310/350 = 2287\ \mathrm{kJ/(kmol\cdot K)}$, atau destruksi eksergi $I = 681{,}9\ \mathrm{MJ/kmol}$ ($85\%$ dari LHV!). Latihan: hitung $S_{\text{gen}}$ jika kalor dipindahkan ke uap suhu $T_b = 800\ \mathrm{K}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan rugi penurunan tekanan sisi air.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara termodinamika mengapa ketel uap superkritis jauh lebih baik secara eksergi. Rujukan: Moran dkk. (2018), Bab 13.5–13.6 (Exergy Analysis); Çengel dkk. (2019), Bab 15.6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira efisiensi Hukum Pertama boiler $90\%$ berarti boiler hampir tidak membuang potensi kerja.</p>

  </details>

  <details>
  <summary><h3>D. Dampak Udara Berlebih dan Pemanasan Awal terhadap Irreversibilitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai bagaimana pengurangan udara berlebih dan penambahan *air preheater* menekan destruksi eksergi ruang bakar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Udara berlebih tinggi menurunkan $T_{\mathrm{ad}}$ sehingga memperbesar destruksi eksergi.</li>
    <li>Pemanasan awal udara menaikkan $T_{\mathrm{ad}}$ dan menekan $\Delta S$ gradien suhu.</li>
    <li>Perbandingan strategi desain pembangkit berkinerja tinggi.</li>
    <li>Keterbatasan material logam sebagai penghalang utama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi Hukum Kedua: $\eta_{II} = 1 - \frac{T_0 S_{\text{gen}}}{X_{\text{fuel}}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kenaikan suhu rata-rata pembakaran selalu memperbaiki $\eta_{II}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Membandingkan pembakaran $\mathrm{CH_4}$ stoikiometrik ($T_{\mathrm{ad}} = 2345\ \mathrm{K}$, $I \approx 29{,}7\%$ LHV) terhadap $100\%$ EA ($T_{\mathrm{ad}} = 1422\ \mathrm{K}$), di mana destruksi eksergi melonjak melampaui $38\%$ LHV karena lebih banyak panas turun ke suhu lebih rendah. Latihan: hitung $\eta_{II}$ jika $I = 300\ \mathrm{MJ/kmol}$ dari $X_{\text{fuel}} = 831\ \mathrm{MJ/kmol}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas biaya modal *air preheater* maupun kendali NOₓ (Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi optimasi boiler pada Bab 16 dan turbin gas pada Bab 17. Rujukan: Moran dkk. (2018), Bab 13.5–13.6 (Exergy Analysis); Çengel dkk. (2019), Bab 15.6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan udara berlebih secara sembarangan tanpa menyadari lonjakan kehilangan eksergi.</p>

  </details>

  <details>
  <summary><h3>E. Eksergi Kimia Bahan Bakar sebagai Standar Pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan konsep eksergi kimia standar ($ar{e}^\circ_{\text{ch}}$) sebagai nilai acuan utama analisis siklus daya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan kecil tetapi penting antara $\bar{e}^\circ_{\text{ch}}$ dan HHV/LHV.</li>
    <li>Nilai khas untuk $\mathrm{CH_4}$ ($831{,}2\ \mathrm{MJ/kmol}$), $\mathrm{H_2}$ ($236{,}1\ \mathrm{MJ/kmol}$), dan $\mathrm{C}(s)$ ($410{,}3\ \mathrm{MJ/kmol}$).</li>
    <li>Rasio $\phi_{\text{ex}} = \bar{e}^\circ_{\text{ch}}/\text{LHV}$ berkisar $1{,}00\text{–}1{,}06$ untuk hidrokarbon.</li>
    <li>Alasan mengapa rasio tersebut praktis dipakai di audit pabrik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\bar{e}_{\text{ch,CH}_4}^\circ \approx 831\,200\ \mathrm{kJ/kmol} \approx 1{,}036 \times \text{LHV}_{\text{molar}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Efisiensi eksergi sistem: $\eta_{II} = \frac{X_{\text{produk}}}{\dot{n}_f \bar{e}_{\text{ch}}^\circ}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada laju $\dot{m}_f = 0{,}2095\ \mathrm{kg/s}$ $\mathrm{CH_4}$ ($\dot{n}_f = 0{,}01306\ \mathrm{kmol/s}$), input eksergi kimia adalah $0{,}01306 \times 831\,200 = 10\,855\ \mathrm{kW}$ (bandingkan input energi LHV $10\,477\ \mathrm{kW}$). Latihan: hitung input eksergi untuk $0{,}50\ \mathrm{kmol/s}$ $\mathrm{H_2}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan tabel konsentrasi lingkungan referensi Szargut secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Rujukan standar Moran et al. (2018, Tabel A-26).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira efisiensi Hukum Kedua pembangkit dapat melebihi $100\%$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Neraca Energi dan Rugi Cerobong pada Ketel Uap (Boiler)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan seluruh prinsip termokimia Bab 2–13 ke dalam perhitungan kinerja ketel uap industri sesuai pendekatan metode langsung dan tidak langsung ASME PTC 4-2013 (R2023).</p>

  <details>
  <summary><h3>A. Metode Langsung (Input–Output) Efisiensi Ketel Uap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung efisiensi boiler dari rasio kalor uap yang dihasilkan terhadap input energi bahan bakar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan $\eta_I = \dot{m}_s(h_s - h_{fw}) / (\dot{m}_f \cdot \text{HHV})$.</li>
    <li>Sensitivitas tinggi terhadap galat pengukuran aliran bahan bakar dan uap.</li>
    <li>Syarat pencantuman basis HHV atau LHV.</li>
    <li>Contoh ketel industri $10\ \mathrm{MW_{th}}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\eta_{\text{langsung}} = \frac{\dot{Q}_{\text{berguna}}}{\dot{m}_f \cdot \text{HHV}} = \frac{\dot{m}_s (h_s - h_{fw})}{\dot{m}_f \cdot \text{HHV}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kebutuhan bahan bakar: $\dot{m}_f = \frac{\dot{Q}_{\text{berguna}}}{\eta \cdot \text{HHV}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah ketel uap $10\ \mathrm{MW_{th}}$ berbahan bakar $\mathrm{CH_4}$ ($\text{HHV} = 55{,}50\ \mathrm{MJ/kg}$) bekerja pada efisiensi $86\%$ HHV. Input energi $\dot{Q}_{\text{in}} = 10\,000/0{,}86 = 11\,627{,}9\ \mathrm{kW}$, sehingga laju bahan bakar $\dot{m}_f = 11\,627{,}9 / 55\,500 = 0{,}2095\ \mathrm{kg/s}$ ($754{,}24\ \mathrm{kg/h}$). Latihan: hitung $\dot{m}_f$ jika efisiensi turun menjadi $82\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain mekanis pipa air atau drum uap (Buku 36).</p>

  <h4>Keterkaitan</h4>
  <p>Standar acuan: ASME PTC 4-2013 (R2023), Fired Steam Generators; Çengel, Boles, & Kanoğlu (2019), Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan efisiensi metode langsung sebagai satu-satunya tolok ukur tanpa merinci sumber kehilangan energi.</p>

  </details>

  <details>
  <summary><h3>B. Metode Tidak Langsung (Rugi Kalor) ASME PTC 4</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan efisiensi boiler dengan menghitung setiap komponen kerugian kalor secara terpisah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan metode tidak langsung: jauh lebih akurat secara statistik dan langsung menunjuk penyebab rugi.</li>
    <li>Daftar rugi utama: gas buang kering ($L_1$), uap air hasil pembakaran ($L_2$), kelembapan bahan bakar ($L_3$), CO ($L_4$), radiasi/konveksi ($L_5$), abu ($L_6$).</li>
    <li>Efisiensi $= 100\% - \sum L_i$.</li>
    <li>Keterkaitan langsung dengan data Orsat di Bab 12.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\eta_{\text{tidak langsung}} = 100\% - (L_{\text{kering}} + L_{\text{H}_2\text{O}} + L_{\text{CO}} + L_{\text{rad}} + L_{\text{lain}})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rugi panas sensibel total: $Q_{\text{stack}} = \sum_P n_p [\bar{h}_p(T_{\text{stack}}) - \bar{h}_p(T_{\text{ref}})]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila pengujian ketel mencatat $L_{\text{kering}} = 6{,}8\%$, $L_{\text{H}_2\text{O}} = 9{,}9\%$ (basis HHV bila tak terkondensasi), $L_{\text{CO}} = 0{,}2\%$, dan $L_{\text{rad}} = 1{,}1\%$, maka efisiensi basis HHV $= 100 - (6{,}8 + 9{,}9 + 0{,}2 + 1{,}1) = 82{,}0\%$. Latihan: hitung efisiensi bila $L_{\text{kering}}$ ditekan menjadi $5{,}0\%$ dengan *economizer*.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur ketidakpastian penuh ASME PTC 4-2013 berada di dokumen standar aslinya.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 6 (HHV/LHV), Bab 12 (Orsat), dan Bab 13 (CO & titik embun). Rujukan: ASME PTC 4-2013 (R2023), Fired Steam Generators; Çengel dkk. (2019), Bab 15.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan rugi laten $L_{\text{H}_2\text{O}}$ pada perhitungan efisiensi basis LHV (sehingga terhitung ganda).</p>

  </details>

  <details>
  <summary><h3>C. Dampak Udara Berlebih terhadap Rugi Cerobong ($T_{\text{stack}} = 180^\circ\mathrm{C}$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peningkatan kehilangan panas cerobong akibat udara berlebih dari $20\%$ hingga $100\%$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh langsung kenaikan massa gas buang kering terhadap $Q_{\text{stack}}$.</li>
    <li>Kapasitas kalor rata-rata suhu rendah ($298\text{–}453\ \mathrm{K}$): $\mathrm{CO_2}=40{,}0$, $\mathrm{H_2O}=34{,}0$, $\mathrm{O_2}=30{,}0$, $\mathrm{N_2}=29{,}3\ \mathrm{kJ/(kmol\cdot K)}$.</li>
    <li>Setiap kenaikan $20\%$ udara berlebih menurunkan efisiensi $\sim 1\%$ pada $T_{\text{stack}} = 180^\circ\mathrm{C}$.</li>
    <li>Manfaat finansial tuning burner berkala.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$Q_{\text{stack}} = \left(\sum_P n_p \bar{c}_{p,p}\right) (T_{\text{stack}} - T_{\text{ref}})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Persen rugi terhadap LHV: $L_{\text{stack}} = \frac{Q_{\text{stack}}}{\text{LHV}_{\text{molar}}} \times 100\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $\mathrm{CH_4}$ ($T_{\text{stack}} = 180^\circ\mathrm{C}$, $\Delta T = 155\ \mathrm{K}$): pada $20\%$ EA, $Q_{\text{stack}} = 59{,}58\ \mathrm{MJ/kmol}$ ($7{,}43\%$ LHV); pada $50\%$ EA, $72{,}62\ \mathrm{MJ/kmol}$ ($9{,}05\%$); pada $100\%$ EA, $94{,}34\ \mathrm{MJ/kmol}$ ($11{,}76\%$). Latihan: hitung penghematan gas alam ($\mathrm{kg/h}$) bila udara berlebih diturunkan dari $100\%$ ke $20\%$ pada ketel $10\ \mathrm{MW_{th}}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rugi kebocoran udara pada *air preheater* putar.</p>

  <h4>Keterkaitan</h4>
  <p>Terverifikasi langsung oleh skrip Python dan konsisten dengan Bab 13D. Rujukan: ASME PTC 4-2013 (R2023), Fired Steam Generators; Çengel dkk. (2019), Bab 15.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai $\bar{c}_p$ nyala api tinggi ($54\ \mathrm{kJ/(kmol\cdot K)}$) untuk gas cerobong $180^\circ\mathrm{C}$.</p>

  </details>

  <details>
  <summary><h3>D. Aturan Praktis Penurunan Suhu Cerobong dengan Economizer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung tambahan efisiensi boiler ketika suhu gas buang diturunkan dengan memanaskan air umpan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koreksi langsung penurunan $T_{\text{stack}}$ terhadap $Q_{\text{stack}}$.</li>
    <li>Aturan praktis: setiap penurunan $\sim 20\ ^\circ\mathrm{C}$ suhu cerobong menaikkan efisiensi $\sim 1\%$ (untuk boiler konvensional).</li>
    <li>Batas bawah $T_{\text{stack}}$ oleh titik embun Bab 13A.</li>
    <li>Perhitungan kalor yang diserap air umpan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta \dot{Q}_{\text{pulih}} = \dot{n}_f C_{p,\text{flue}} (T_{\text{stack,1}} - T_{\text{stack,2}})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batas desain aman: $T_{\text{stack,2}} > T_{\text{dp}} + 25^\circ\mathrm{C}$ (non-kondensasi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus $\mathrm{CH_4}$ $20\%$ EA ($C_{p,\text{flue}} = 384{,}4\ \mathrm{kJ/(kmol\cdot K)}$), menurunkan $T_{\text{stack}}$ dari $200^\circ\mathrm{C}$ ke $160^\circ\mathrm{C}$ ($\Delta T = 40\ \mathrm{K}$) menghemat $15{,}38\ \mathrm{MJ/kmol}$ atau $1{,}92\%$ dari LHV ($\sim 0{,}96\%$ per $20^\circ\mathrm{C}$!). Latihan: hitung penghematan jika diturunkan dari $180^\circ\mathrm{C}$ ke $120^\circ\mathrm{C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan luas permukaan sirip ekonomiser (Buku 36).</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan pemulihan panas laten Bab 6D bila melampaui titik embun. Rujukan: ASME PTC 4-2013 (R2023), Fired Steam Generators; Çengel dkk. (2019), Bab 15.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menurunkan $T_{\text{stack}}$ terlalu rendah di bawah titik embun pada ketel baja karbon non-tahan-korosi.</p>

  </details>

  <details>
  <summary><h3>E. Studi Kasus Audit Lengkap Ketel Uap Industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengintegrasikan analisis Orsat, laju bahan bakar, titik embun, dan efisiensi dalam satu lembar audit ringkas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Input lapangan: bahan bakar $\mathrm{CH_4}$, $T_{\text{stack}} = 180^\circ\mathrm{C}$, Orsat $3{,}84\%\ \mathrm{O_2}$ kering, CO $= 0$.</li>
    <li>Langkah 1: Konfirmasi $20\%$ EA dari Orsat.</li>
    <li>Langkah 2: Hitung $L_{\text{stack}}$ ($7{,}43\%$ LHV) dan titik embun ($55{,}3^\circ\mathrm{C}$).</li>
    <li>Langkah 3: Rekomendasi penurunan udara berlebih dan pemantauan margin kondensasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\eta_{\text{LHV}} = 100\% - L_{\text{stack}} - L_{\text{rad}}$; $\eta_{\text{HHV}} = \eta_{\text{LHV}} \times \frac{\text{LHV}}{\text{HHV}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konsistensi neraca massa dan energi pada batas sistem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $L_{\text{stack}} = 7{,}43\%$ LHV dan $L_{\text{rad}} = 1{,}50\%$, diperoleh $\eta_{\text{LHV}} = 91{,}07\%$ dan $\eta_{\text{HHV}} = 91{,}07\% \times 0{,}901 = 82{,}05\%$. Pada beban $10\ \mathrm{MW_{th}}$, laju $\mathrm{CH_4} = 10\,000/(0{,}8205 \times 55\,500) = 0{,}2196\ \mathrm{kg/s}$. Latihan: susun rekomendasi jika terukur $0{,}5\%$ CO tambahan.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh sintetis yang mengilustrasikan penerapan ASME PTC 4 tanpa data vendor spesifik.</p>

  <h4>Keterkaitan</h4>
  <p>Sintesis seluruh konsep Bab 3, 6, 8, 12, 13, dan 16. Rujukan: ASME PTC 4-2013 (R2023), Fired Steam Generators; Çengel dkk. (2019), Bab 15.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan rekomendasi efisiensi tanpa memeriksa titik embun gas buang dan kadar CO.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Ruang Bakar Turbin Gas dan Udara Pengencer</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan neraca entalpi pembakaran pada ruang bakar turbin gas adiabatik bertekanan tinggi, di mana sebagian besar udara berfungsi sebagai pengencer (*dilution air*) untuk menjaga suhu masuk turbin ($T_4$) di bawah batas metalurgi bilah.</p>

  <details>
  <summary><h3>A. Karakteristik Ruang Bakar Turbin Gas Adiabatik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mengapa ruang bakar turbin gas beroperasi sangat miskin bahan bakar ($\text{AFR} \approx 45\text{–}65$, $\%\text{EA} \approx 150\text{–}300\%$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aliran udara kompresor masuk pada $T_3 \approx 550\text{–}750\ \mathrm{K}$.</li>
    <li>Target suhu masuk turbin ($T_4$) dibatasi material bilah ($1300\text{–}1700\ \mathrm{K}$).</li>
    <li>Pembagian udara: zona primer (dekat stoikiometrik untuk nyala stabil) dan zona pengencer (*dilution*).</li>
    <li>Kehilangan panas dinding ruang bakar umumnya sangat kecil ($\eta_{\text{comb}} \approx 98\text{–}99{,}5\%$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\dot{m}_a h_3 + \dot{m}_f \eta_{\text{comb}} \text{LHV} = (\dot{m}_a + \dot{m}_f) h_4$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Definisikan rasio bahan bakar–udara $f = \dot{m}_f / \dot{m}_a$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kondisi khas $T_3 = 650\ \mathrm{K}$, $T_4 = 1500\ \mathrm{K}$, $\bar{c}_{p,g} = 1{,}15\ \mathrm{kJ/(kg\cdot K)}$, $\eta_{\text{comb}} = 0{,}99$, dan $\mathrm{CH_4}$ ($\text{LHV} = 50\,010\ \mathrm{kJ/kg}$): kenaikan entalpi gas adalah $1{,}15 \times 850 = 977{,}5\ \mathrm{kJ/kg}$. Latihan: sebutkan dua alasan mengapa $T_4$ tidak boleh mencapai $T_{\mathrm{ad}}$ stoikiometrik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pendinginan film internal bilah turbin atau aerodinamika swirler.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan neraca energi terbuka Bab 8 dalam bentuk basis massa. Rujukan: Turns & Haworth (2021), Bab 2 & 18; Moran dkk. (2018), Bab 9 & 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh udara $200\%$ EA masuk sekaligus ke zona api primer (nyala pasti padam).</p>

  </details>

  <details>
  <summary><h3>B. Perhitungan Rasio Bahan Bakar–Udara ($f$) dan Udara Berlebih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan dan menyelesaikan persamaan $f$ untuk mencapai suhu keluar ruang bakar ($T_4$) yang ditentukan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan aljabar $f$ dari neraca energi.</li>
    <li>Konversi $f$ menjadi $\text{AFR} = 1/f$ dan persen udara berlebih.</li>
    <li>Korelasi antara kenaikan $T_4$ dan kenaikan $f$.</li>
    <li>Verifikasi angka menggunakan skrip Python.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$f = \frac{\dot{m}_f}{\dot{m}_a} = \frac{h_4 - h_3}{\eta_{\text{comb}} \cdot \text{LHV} - (h_4 - h_3)} \approx \frac{c_{p,\text{avg}}(T_4 - T_3)}{\eta_{\text{comb}} \cdot \text{LHV} - c_{p,\text{avg}}(T_4 - T_3)}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$\%\text{EA} = \left(\frac{1/f}{\text{AFR}_s} - 1\right) \times 100\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan angka Subbab 17A ($\Delta h = 977{,}5\ \mathrm{kJ/kg}$, $\eta_{\text{comb}}\text{LHV} = 49\,509{,}9\ \mathrm{kJ/kg}$): $f = 977{,}5 / (49\,509{,}9 - 977{,}5) = 0{,}02014\ \mathrm{kg/kg}$. Maka $\text{AFR} = 49{,}65\ \mathrm{kg/kg}$ dan untuk $\mathrm{CH_4}$ ($\text{AFR}_s = 17{,}19$), diperoleh $\%\text{EA} = 188{,}8\%$. Latihan: hitung $f$ jika target $T_4$ dinaikkan ke $1600\ \mathrm{K}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi $c_{p,\text{avg}}$ konstan; analisis presisi memakai tabel entalpi molar Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung Bab 3C ($\phi = 0{,}346$) dengan aplikasi pembangkit nyata. Rujukan: Turns & Haworth (2021), Bab 2 & 18; Moran dkk. (2018), Bab 9 & 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan suku $-(h_4 - h_3)$ di penyebut rumus $f$ sehingga terjadi galat $\sim 2\%$.</p>

  </details>

  <details>
  <summary><h3>C. Pemisahan Fraksi Udara Zona Primer vs Zona Pengencer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pembagian aliran massa udara kompresor ke zona pembakaran stabil dan zona pengenceran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Zona primer menjaga $\phi_p \approx 0{,}8\text{–}1{,}0$ (atau $\sim 0{,}6$ pada *dry low-NOx*).</li>
    <li>Sisanya ($\dot{m}_{\text{dil}}$) diinjeksikan di hilir untuk menurunkan suhu ke $T_4$.</li>
    <li>Menghitung suhu zona primer ($T_p$) dan pencampuran adiabatik di hilir.</li>
    <li>Pentingnya menjaga keseragaman profil suhu (*pattern factor*).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\dot{m}_a = \dot{m}_p + \dot{m}_{\text{dil}}$; $\dot{m}_p = \phi_p^{-1} \cdot \text{AFR}_s \cdot \dot{m}_f$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Neraca pencampuran hilir: $(\dot{m}_p + \dot{m}_f) h_p + \dot{m}_{\text{dil}} h_3 = (\dot{m}_a + \dot{m}_f) h_4$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika udara total $\dot{m}_a = 50\ \mathrm{kg/s}$, $\dot{m}_f = 1{,}007\ \mathrm{kg/s}$ ($\text{AFR} = 49{,}65$), dan zona primer dirancang pada $\phi_p = 1{,}0$ ($\text{AFR}_s = 17{,}19$): $\dot{m}_p = 17{,}31\ \mathrm{kg/s}$ ($34{,}6\%$ udara), sedangkan udara pengencer/pendingin $\dot{m}_{\text{dil}} = 32{,}69\ \mathrm{kg/s}$ ($65{,}4\%$). Latihan: hitung pembagian bila zona primer dioperasikan lebih miskin pada $\phi_p = 0{,}65$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengendalian emisi NOₓ zona primer dibahas di Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara fisik bagaimana nyala stabil dapat hidup dalam ruang bakar ber-$189\%$ EA. Rujukan: Turns & Haworth (2021), Bab 2 & 18; Moran dkk. (2018), Bab 9 & 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung suhu zona primer menggunakan total udara pengencer.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh Penurunan Tekanan dan Komposisi Produk pada Gas Turbin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi koreksi kapasitas kalor produk ($\mathrm{CO_2}, \mathrm{H_2O}$) serta dampak kecil rugi tekanan ruang bakar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai $c_p$ gas produk selalu sedikit lebih tinggi daripada udara kering pada suhu $T_4$ yang sama.</li>
    <li>Penurunan tekanan ruang bakar tipikal $\Delta p / p_3 \approx 3\text{–}5\%$.</li>
    <li>Dampak penurunan tekanan terhadap entropi dan kerja bersih turbin.</li>
    <li>Perbandingan $\gamma = c_p/c_v$ udara ($1{,}40$) vs gas produk panas ($1{,}30\text{–}1{,}33$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta s_{\text{rugi p}} = -R \ln\left(1 - \frac{\Delta p}{p_3}\right) > 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kehilangan tekanan relatif: $\pi_c = p_4/p_3 \approx 0{,}95\text{–}0{,}97$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada penurunan tekanan $4\%$ ($p_4/p_3 = 0{,}96$) dengan $R_g = 0{,}287\ \mathrm{kJ/(kg\cdot K)}$, tambahan generasi entropi murni akibat rugi aliran adalah $\Delta s = -0{,}287 \ln(0{,}96) = +0{,}0117\ \mathrm{kJ/(kg\cdot K)}$. Latihan: hitung kehilangan eksergi per kg udara pada $T_0 = 298{,}15\ \mathrm{K}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis siklus Brayton penuh berada di buku termofluida siklus daya.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi evaluasi irreversibilitas Bab 15 dalam konteks turbin gas. Rujukan: Turns & Haworth (2021), Bab 2 & 18; Moran dkk. (2018), Bab 9 & 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai $c_p = 1{,}005\ \mathrm{kJ/(kg\cdot K)}$ (udara dingin) untuk menghitung energi keluar gas turbin di $1500\ \mathrm{K}$.</p>

  </details>

  <details>
  <summary><h3>E. Transisi Bahan Bakar Turbin Gas: Metana ke Hidrogen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kebutuhan laju massa, laju volume, dan perubahan $T_{\mathrm{ad}}$ ketika turbin gas beralih dari gas alam ke hidrogen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan laju massa bahan bakar hampir $2{,}4\times$ karena LHV $\mathrm{H_2}$ tinggi ($119{,}95$ vs $50{,}01\ \mathrm{MJ/kg}$).</li>
    <li>Kenaikan laju volume hampir $3\times$ karena densitas gas $\mathrm{H_2}$ sangat kecil.</li>
    <li>Kenaikan $T_{\mathrm{ad}}$ stoikiometrik $\mathrm{H_2}$ (+$235\ \mathrm{K}$ dibanding $\mathrm{CH_4}$).</li>
    <li>Kenaikan kadar uap air di gas buang yang sedikit menaikkan $c_p$ ekspansi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio laju massa: $\frac{\dot{m}_{\mathrm{H_2}}}{\dot{m}_{\mathrm{CH_4}}} = \frac{\text{LHV}_{\mathrm{CH_4}}}{\text{LHV}_{\mathrm{H_2}}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio laju volume molar: $\frac{\dot{n}_{\mathrm{H_2}}}{\dot{n}_{\mathrm{CH_4}}} = \frac{\overline{\text{LHV}}_{\mathrm{CH_4}}}{\overline{\text{LHV}}_{\mathrm{H_2}}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk daya termal ruang bakar sama: $\dot{m}_{\mathrm{H_2}}/\dot{m}_{\mathrm{CH_4}} = 50{,}01/119{,}95 = 0{,}417$ ($-58{,}3\%$ massa). Namun secara molar/volume: $802{,}31/241{,}82 = 3{,}318$ ($+232\%$ volume pada $p, T$ sama!). Latihan: hitung rasio laju volume untuk campuran $50\%$ mol $\mathrm{H_2}$ / $50\%$ mol $\mathrm{CH_4}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup risiko *flashback* kinetika kecepatan nyala laminar hidrogen (Buku 71).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke perbandingan bahan bakar menyeluruh di Bab 18. Rujukan: Turns & Haworth (2021), Bab 2 & 18; Moran dkk. (2018), Bab 9 & 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pipa dan nosel bahan bakar gas alam bisa langsung dipakai untuk $100\%$ hidrogen tanpa penyesuaian diameter.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Perbandingan Bahan Bakar Berdasarkan Energi Spesifik dan Intensitas Karbon</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan berbagai bahan bakar padat, cair, dan gas secara objektif berdasarkan energi spesifik gravimetrik, energi volumetrik, rasio H/C, serta faktor emisi karbon per gigajoule panas.</p>

  <details>
  <summary><h3>A. Energi Spesifik Gravimetrik (MJ/kg) vs Volumetrik (MJ/L)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi perbedaan peringkat bahan bakar saat dibandingkan per kg massa (penerbangan/roket) vs per liter volume tangki (kendaraan/kapal).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hidrokarbon cair (oktana, solar) unggul pada energi volumetrik.</li>
    <li>Hidrogen sangat unggul secara gravimetrik tetapi sangat lemah secara volumetrik bahkan saat dicairkan.</li>
    <li>Perbandingan metana terkompresi (CNG) vs gas cair (LNG).</li>
    <li>Implikasi langsung pada desain ruang simpan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\text{ED}_{\text{vol}} = \text{LHV} \cdot \rho_f$ (MJ/m³ atau MJ/L).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi: $1\ \mathrm{MJ/m^3} = 0{,}001\ \mathrm{MJ/L}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan iso-oktana cair ($\text{LHV}=44{,}42\ \mathrm{MJ/kg}$, $\rho=692\ \mathrm{kg/m^3}$) vs hidrogen cair ($119{,}95\ \mathrm{MJ/kg}$, $\rho=71\ \mathrm{kg/m^3}$): energi volumetrik oktana $= 30{,}74\ \mathrm{MJ/L}$, sedangkan hidrogen cair hanya $8{,}52\ \mathrm{MJ/L}$ (butuh tangki $3{,}6\times$ lebih besar!). Latihan: hitung energi volumetrik etanol cair ($26{,}80\ \mathrm{MJ/kg}$, $\rho=789\ \mathrm{kg/m^3}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup massa sistem tangki kriogenik atau bejana tekan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung langsung dengan data nilai kalor di Bab 6E. Rujukan: Turns & Haworth (2021), Bab 17 (Fuels) & Lampiran B; Chase (1998), NIST-JANAF.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan hanya angka MJ/kg untuk menyimpulkan bahwa hidrogen membutuhkan tangki kendaraan lebih kecil dari bensin.</p>

  </details>

  <details>
  <summary><h3>B. Intensitas Emisi $\mathrm{CO_2}$ per Gigajoule Energi (kg $\mathrm{CO_2}$/GJ)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung emisi karbon stoikiometrik murni dari rumus kimia bahan bakar dan LHV-nya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan langsung antara rasio H/C dan rendahnya emisi $\mathrm{CO_2}$ per satuan energi.</li>
    <li>Rumus eksak berbasis jumlah atom karbon $x$ dan $\text{LHV}_{\text{molar}}$.</li>
    <li>Mengapa gas alam ($\sim 54{,}9\ \mathrm{kg/GJ}$) mengalahkan batu bara ($\sim 111{,}8\ \mathrm{kg/GJ}$ karbon murni).</li>
    <li>Pengakuan nol emisi langsung pada pembakaran hidrogen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\text{EF}_{\mathrm{CO_2}} = \frac{x \cdot M_{\mathrm{CO_2}}}{\overline{\text{LHV}}} \times 1000$ (kg $\mathrm{CO_2}$ / GJ LHV).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan $M_{\mathrm{CO_2}} = 44{,}009\ \mathrm{kg/kmol}$ dan $\overline{\text{LHV}}$ dalam MJ/kmol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil verifikasi Python: $\mathrm{H_2} = 0{,}00$, $\mathrm{CH_4} = 54{,}85$, $\mathrm{C_2H_6} = 61{,}65$, $\mathrm{C_3H_8} = 64{,}59$, $\mathrm{C_8H_{18}}(l) = 69{,}38$, $\mathrm{CH_3OH}(l) = 68{,}93$, $\mathrm{C_2H_5OH}(l) = 71{,}28$, $\mathrm{C}(s) = 111{,}83$, $\mathrm{CO} = 155{,}51\ \mathrm{kg\ CO_2/GJ_{LHV}}$. Latihan: hitung emisi $\mathrm{CO_2}$ tahunan ketel $10\ \mathrm{MW_{th}}$ berbahan bakar $\mathrm{CH_4}$ dibanding karbon selama $8000\ \mathrm{jam/tahun}$ (efisiensi sama $85\%$ LHV).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menghitung emisi pembakaran langsung (*tank-to-wake*), bukan emisi hulu/LCA.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi data pembanding bahan bakar untuk analisis dekarbonisasi. Rujukan: Turns & Haworth (2021), Bab 17 (Fuels) & Lampiran B; Chase (1998), NIST-JANAF.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai alkohol (etanol) otomatis beremisi pembakaran langsung lebih rendah per GJ daripada bensin tanpa menghitung gugus oksigennya.</p>

  </details>

  <details>
  <summary><h3>C. Dampak Gugus Oksigen pada Alkohol (Metanol dan Etanol)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa bahan bakar beroksigen memiliki energi spesifik massa lebih rendah tetapi tetap layak secara teknis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Atom oksigen dalam molekul sudah terikat sebagian pada karbon/hidrogen sehingga mengurangi potensi energi.</li>
    <li>Penurunan LHV gravimetrik etanol ($26{,}80\ \mathrm{MJ/kg}$) dibanding oktana ($44{,}42\ \mathrm{MJ/kg}$).</li>
    <li>Kebutuhan AFR stoikiometrik yang jauh lebih rendah ($8{,}98$ vs $15{,}09$).</li>
    <li>Perbandingan energi dilepas per kg campuran stoikiometrik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Energi per kg campuran: $q_{\text{mix,m}} = \frac{\text{LHV}}{1 + \text{AFR}_s}$ (MJ/kg campuran).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Parameter ini penting bagi motor pembakaran dalam karena volume silinder menghisap campuran udara + bahan bakar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Oktana: $44{,}42 / (1 + 15{,}09) = 2{,}761\ \mathrm{MJ/kg}$ campuran. Etanol: $26{,}80 / (1 + 8{,}98) = 2{,}685\ \mathrm{MJ/kg}$ campuran (hanya berselisih $2{,}8\%$!). Latihan: hitung $q_{\text{mix,m}}$ untuk metana ($50{,}01$, $\text{AFR}_s = 17{,}19$) dan hidrogen ($119{,}95$, $\text{AFR}_s = 34{,}20$).</p>

  <h4>Batas Cakupan</h4>
  <p>Aspek ketukan mesin (nilai oktan) dibahas di literatur motor bakar.</p>

  <h4>Keterkaitan</h4>
  <p>Meluruskan salah kaprah perbandingan bahan bakar di Subbab 5F dan 18A. Rujukan: Turns & Haworth (2021), Bab 17 (Fuels) & Lampiran B; Chase (1998), NIST-JANAF.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira daya maksimum mesin bensin yang memakai etanol anjlok $40\%$ sebanding turunnya LHV per kg.</p>

  </details>

  <details>
  <summary><h3>D. Energi Campuran Stoikiometrik Bahan Bakar Gas dan Alternatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kepadatan energi campuran gas bahan bakar–udara untuk mesin stasioner dan turbin gas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan energi per kmol campuran stoikiometrik.</li>
    <li>Nilai untuk $\mathrm{CH_4}$, $\mathrm{C_3H_8}$, $\mathrm{CO}$, dan $\mathrm{H_2}$.</li>
    <li>Mengapa syngas rendah-kalor tetap mampu menghasilkan daya mesin yang kompetitif.</li>
    <li>Pengaruh langsung terhadap kebutuhan udara kompresor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\bar{q}_{\text{mix}} = \frac{\overline{\text{LHV}}}{1 + 4{,}76\,a_{\text{th}}}$ (MJ/kmol campuran).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $\mathrm{CH_4}$: $1 + 4{,}76(2) = 10{,}52\ \mathrm{kmol}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan: $\mathrm{CH_4} = 802{,}31/10{,}52 = 76{,}27\ \mathrm{MJ/kmol}$; $\mathrm{C_3H_8} = 2043{,}99/24{,}80 = 82{,}42\ \mathrm{MJ/kmol}$; $\mathrm{H_2} = 241{,}82/3{,}38 = 71{,}54\ \mathrm{MJ/kmol}$; $\mathrm{CO} = 282{,}99/3{,}38 = 83{,}72\ \mathrm{MJ/kmol}$. Latihan: hitung $\bar{q}_{\text{mix}}$ untuk gas etana ($\overline{\text{LHV}} = 1427{,}82$, $a_{\text{th}} = 3{,}5$).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada basis tekanan dan suhu masuk yang seragam.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 10D mengenai mengapa $\mathrm{CO}$ memiliki $T_{\mathrm{ad}}$ sangat tinggi. Rujukan: Turns & Haworth (2021), Bab 17 (Fuels) & Lampiran B; Chase (1998), NIST-JANAF.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai $\mathrm{CO}$ sebagai bahan bakar yang sangat lemah tanpa memperhitungkan kebutuhan udaranya yang sangat kecil.</p>

  </details>

  <details>
  <summary><h3>E. Matriks Pemilihan Bahan Bakar untuk Aplikasi Industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun kriteria keputusan kuantitatif saat memilih bahan bakar antara gas alam, LPG, solar, alkohol, dan hidrogen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dimensi evaluasi: LHV, energi volumetrik, $T_{\mathrm{ad}}$, titik embun, dan $\text{EF}_{\mathrm{CO_2}}$.</li>
    <li>Pembobotan sesuai kendala desain (ruang simpan, suhu proses, target dekarbonisasi).</li>
    <li>Trade-off biaya infrastruktur vs penghematan emisi.</li>
    <li>Verifikasi kelengkapan satuan sebelum membandingkan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya energi per GJ: $C_{\text{GJ}} = \frac{C_{\text{kg}}}{\text{LHV}} \times 1000$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika harga gas alam dinyatakan per MMBtu, konversikan dengan $1\ \mathrm{MMBtu} = 1{,}055\ \mathrm{GJ}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh biaya energi: jika gas alam ($	ext{LHV} = 50{,}01\ \mathrm{MJ/kg}$) dihargai Rp$12\,000/\mathrm{kg}$, biaya panas $= \text{Rp}239\,952/\mathrm{GJ}$. Jika etanol ($26{,}80\ \mathrm{MJ/kg}$) dihargai Rp$15\,000/\mathrm{kg}$, biaya panas $= \text{Rp}559\,701/\mathrm{GJ}$ ($2{,}33\times$ lebih mahal per energi). Latihan: hitung harga impas propana ($46{,}35\ \mathrm{MJ/kg}$) terhadap gas alam tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup insentif pajak karbon atau subsidi energi.</p>

  <h4>Keterkaitan</h4>
  <p>Rangkuman aplikatif dari seluruh data Bab 6, 10, 13, dan 18. Rujukan: Turns & Haworth (2021), Bab 17 (Fuels) & Lampiran B; Chase (1998), NIST-JANAF.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan harga bahan bakar per kg atau per liter secara langsung tanpa membaginya dengan LHV.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Sintesis Desain Termokimia dan Batas Model Tanpa Disosiasi</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum alur kerja insinyur pembakaran dari data bahan bakar hingga audit Hukum Pertama/Kedua, daftar periksa verifikasi numerik, serta jembatan menuju analisis disosiasi dan kinetika di Buku 71.</p>

  <details>
  <summary><h3>A. Alur Kerja End-to-End Analisis Termokimia Ruang Bakar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan seluruh tahapan perhitungan Bab 2–18 dalam satu diagram kerja berurutan yang bebas kesalahan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Identifikasi fasa & rumus bahan bakar, setarakan stoikiometri.</li>
    <li>Langkah 2: Tetapkan %EA / $\phi$ dan hitung komposisi produk basah/kering.</li>
    <li>Langkah 3: Evaluasi $\Delta H_r^\circ$ (LHV/HHV) dan neraca entalpi $Q$ atau $T_{\mathrm{ad}}$.</li>
    <li>Langkah 4: Uji titik embun, generasi entropi, dan validitas batas disosiasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rantai verifikasi: Kekekalan massa atom $\rightarrow$ Hukum Pertama ($H_P - H_R$) $\rightarrow$ Hukum Kedua ($S_{\text{gen}} \ge 0$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat lulus audit termokimia: galat atom $= 0$, galat neraca energi $< 0{,}5\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada audit ruang bakar $\mathrm{CH_4}$ $20\%$ EA: cek atom C ($1=1$), H ($4=4$), O ($4{,}8 = 2+2+0{,}8$), N ($18{,}048 = 18{,}048$); cek LHV ($50{,}01\ \mathrm{MJ/kg}$); cek $T_{\mathrm{ad}}$ ($2056\ \mathrm{K}$, dekat ambang batas disosiasi). Latihan: lakukan pengecekan atom serupa untuk pembakaran $\mathrm{C_2H_5OH}$ pada $15\%$ EA.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan CFD 3D pembakaran turbulen.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan seluruh buku mulai Bab 1 hingga Bab 18. Rujukan: Turns & Haworth (2021), Bab 2; Moran dkk. (2018), Bab 13; Glassman dkk. (2014), Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menebak rumus $T_{\mathrm{ad}}$ sebelum memastikan penyetaraan atom reaktan–produk sudah benar.</p>

  </details>

  <details>
  <summary><h3>B. Daftar Periksa Sumber Kesalahan Numerik Paling Kritis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa ulang lima kesalahan yang paling sering merusak hasil perhitungan termokimia industri maupun akademik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>(1) Mencampur basis molar (kmol) dan basis massa (kg).</li>
    <li>(2) Mencampur HHV (air cair) dan LHV (uap air).</li>
    <li>(3) Memakai $\bar{c}_p$ suhu ruang untuk $T_{\mathrm{ad}}$.</li>
    <li>(4) Menggunakan basis kering Orsat untuk menghitung titik embun.</li>
    <li>(5) Melupakan koreksi tekanan parsial $-\bar{R}\ln y_i$ pada entropi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji kewajaran (*sanity check*): $1400\ \mathrm{K} < T_{\mathrm{ad,udara}} < 2800\ \mathrm{K}$; $0 < \eta_{\text{HHV}} < 100\%$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selisih galat khas akibat kesalahan (2): $\sim 10\%$ untuk gas alam; akibat kesalahan (3): $\sim 300\text{–}500\ \mathrm{K}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika perhitungan seseorang menghasilkan $T_{\mathrm{ad}} = 2850\ \mathrm{K}$ untuk $\mathrm{CH_4}$–udara stoikiometrik, segera periksa apakah ia memakai $\bar{c}_p$ suhu ruang ($298\ \mathrm{K}$), yang memberi $C_{\text{tot}} \approx 315$ sehingga $T_{\mathrm{ad}} = 298 + 802\,310/315 = 2845\ \mathrm{K}$! Latihan: diagnosis penyebab bila $\eta_{\text{HHV}}$ terhitung $104\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada kesalahan termokimia analitik.</p>

  <h4>Keterkaitan</h4>
  <p>Rangkuman peringatan *Kesalahan umum* dari Bab 1–18. Rujukan: Turns & Haworth (2021), Bab 2; Moran dkk. (2018), Bab 13; Glassman dkk. (2014), Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima hasil keluaran skrip atau kalkulator tanpa menjalankan uji kewajaran fisik sederhana.</p>

  </details>

  <details>
  <summary><h3>C. Panduan Singkat Verifikasi Numerik dengan Python</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan pola komputasi Python sederhana untuk mengotomatisasi penyetaraan, neraca entalpi, dan verifikasi entropi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan kamus data konstanta ($\bar{h}_f^\circ$, $\bar{s}^\circ$, $M_i$, $\bar{c}_p$).</li>
    <li>Pengecekan otomatis kekekalan atom memakai `assert`.</li>
    <li>Pemakaian loop iterasi bisection atau Newton–Raphson untuk mencari $T_{\mathrm{ad}}$.</li>
    <li>Perbandingan silang dengan Cantera atau tabel NIST-JANAF.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Residu neraca energi: $r(T) = H_P(T) - H_R(T_R)$; konvergen saat $|r(T)| < 10^{-3}\ \mathrm{kJ}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batas iterasi aman: maksimal `50` langkah dengan *bracket* suhu $[300, 4000]\ \mathrm{K}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk kasus $\mathrm{CH_4}$ $20\%$ EA dengan $C_{\text{tot}} = 456{,}30\ \mathrm{kJ/(kmol\cdot K)}$, fungsi Python `300 + 802310/456.30` langsung mengonfirmasi $T_{\mathrm{ad}} = 2058\ \mathrm{K}$, dan verifikasi `assert abs((1*12.011+4*1.008) - 16.043) < 0.01` menjaga integritas massa molar. Latihan: tuliskan syarat `assert` Python untuk keseimbangan atom oksigen reaksi $\mathrm{C_3H_8}$ pada $20\%$ EA.</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan penuh pustaka Cantera untuk kesetimbangan kimia disajikan di Buku 71.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori buku ini dengan praktik rekayasa perangkat lunak modern (Turns & Haworth, 2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis konstanta angka langsung di dalam banyak rumus tanpa kamus terpusat sehingga rawan tidak konsisten.</p>

  </details>

  <details>
  <summary><h3>D. Batas Akhir Model Buku 69 dan Kapan Beralih ke Buku 71</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun kriteria tegas kapan insinyur wajib meninggalkan asumsi pembakaran sempurna tanpa disosiasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambang suhu: $T_{\mathrm{ad}} > 2200\ \mathrm{K}$ (terutama pembakaran $\mathrm{O_2}$ diperkaya atau $\mathrm{H_2/CO}$ stoikiometrik).</li>
    <li>Ambang campuran kaya: $\phi > 1{,}05$ di mana spesies CO/H₂ ditentukan kesetimbangan *water-gas shift*.</li>
    <li>Kebutuhan prediksi polutan jejak (NOₓ termal ppm) $\rightarrow$ Buku 20.</li>
    <li>Kebutuhan mekanisme laju reaksi dan kecepatan nyala $\rightarrow$ Buku 71.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indikator transisi: jika fraksi mol disosiasi $\mathrm{CO}$ diperkirakan $> 0{,}5\%$, wajib jalankan minimisasi energi bebas Gibbs (Buku 71).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Energi terikat akibat $1\%$ disosiasi $\mathrm{CO_2} \to \mathrm{CO}$ menyerap kalor $2{,}83\ \mathrm{MJ/kmol}\ \mathrm{CO_2}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pada $T = 2300\ \mathrm{K}$, $10\%$ dari $1\ \mathrm{kmol}$ $\mathrm{CO_2}$ terdisosiasi menjadi $\mathrm{CO}$, energi yang terserap adalah $0{,}10 \times 282\,990 = 28\,299\ \mathrm{kJ}$, cukup untuk menurunkan $T_{\mathrm{ad}}$ sekitar $28\,299/391{,}9 \approx 72\ \mathrm{K}$! Latihan: hitung penurunan $T_{\mathrm{ad}}$ jika disosiasi mencapai $15\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memberikan kriteria pemicu transisi, bukan rumus $K_p$ penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga kejelasan arsitektur seri buku Konversi Energi dan Termofluida (Buku 69 $\to$ Buku 71). Rujukan: Turns & Haworth (2021), Bab 2; Moran dkk. (2018), Bab 13; Glassman dkk. (2014), Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan persamaan Buku 69 untuk mendesain nozel roket hidrogen–oksigen murni.</p>

  </details>

  <details>
  <summary><h3>E. Daftar Pustaka Primer Terverifikasi dan Standar Acuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengumpulkan seluruh sumber primer terverifikasi (ISBN/edisi/standar) yang menjadi tulang punggung data dan persamaan buku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Turns, S. R., & Haworth, D. C. (2021), *An Introduction to Combustion* (ed. ke-4), McGraw-Hill, ISBN `978-1-260-47769-6` / `978-1-260-57552-1`.</li>
    <li>Moran, M. J., Shapiro, H. N., Boettner, D. D., & Bailey, M. B. (2018), *Fundamentals of Engineering Thermodynamics* (ed. ke-9), Wiley, ISBN `978-1-119-39138-8`.</li>
    <li>Çengel, Y. A., Boles, M. A., & Kanoğlu, M. (2019), *Thermodynamics: An Engineering Approach* (ed. ke-9, SI), McGraw-Hill, ISBN `978-981-315-787-3`.</li>
    <li>Glassman, I., Yetter, R. A., & Glumac, N. G. (2014), *Combustion* (ed. ke-5), Academic Press, ISBN `978-0-12-407913-7`.</li>
    <li>Chase, M. W. (1998), *NIST-JANAF Thermochemical Tables* (ed. ke-4), JPCRD Monograph No. 9, NIST.</li>
    <li>Standar uji: ASTM D240 (cair), ISO 1928 (padat), dan ASME PTC 4-2013 (R2023) (*Fired Steam Generators*).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi data: seluruh nilai $\bar{h}_f^\circ$ dan $\bar{s}^\circ$ pada $298{,}15\ \mathrm{K}$ konsisten lintas Moran (2018), Çengel (2019), dan NIST-JANAF (1998).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selisih pembulatan kecil ($\pm 10\ \mathrm{kJ/kmol}$) tidak mengubah LHV/HHV di atas $0{,}01\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan $\bar{h}_{f,\mathrm{CO_2}}^\circ$: $-393\,520\ \mathrm{kJ/kmol}$ (Çengel/Moran) vs $-393\,510\ \mathrm{kJ/kmol}$ (pembulatan lain); selisih $10/393\,520 = 0{,}0025\%$, jauh di bawah ketidakpastian kalorimeter bom ($\pm 0{,}16\%$). Latihan: cocokkan $\text{LHV}$ $\mathrm{CH_4}$ yang dihitung buku ini ($50{,}01\ \mathrm{MJ/kg}$) terhadap nilai tabel referensi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencantumkan sumber sekunder populer tanpa tinjauan sejawat.</p>

  <h4>Keterkaitan</h4>
  <p>Acuan utama verifikasi teknis saat penulisan naskah penuh Buku 69. Rujukan: Turns & Haworth (2021), Bab 2; Moran dkk. (2018), Bab 13; Glassman dkk. (2014), Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengutip tabel sifat dari sumber tak bertanggal tanpa memeriksa suhu referensi dan satuan mol vs kmol.</p>

  </details>

</details>

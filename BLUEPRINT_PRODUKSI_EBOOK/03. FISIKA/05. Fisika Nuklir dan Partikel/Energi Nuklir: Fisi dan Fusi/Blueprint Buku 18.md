<h1>Reaktor Fisi: Moderator, Pendingin, dan Kontrol</h1>

<p><strong>Bidang:</strong> 03. FISIKA &nbsp;|&nbsp; <strong>Cabang:</strong> 05. Fisika Nuklir dan Partikel &nbsp;|&nbsp; <strong>Rumpun:</strong> Energi Nuklir: Fisi dan Fusi &nbsp;|&nbsp; <strong>Identitas:</strong> Blueprint Buku 18.md</p>

<p><strong>Batas Cakupan:</strong> Reaktor air ringan PWR/BWR; moderator air/grafit/berat air; control rods (B4C, Cd); reaktor CANDU dan RBMK; keselamatan nuklir teras (3C, defense-in-depth, ECCS, umpan balik reaktivitas). TIDAK membahas fusi (dibahas di Buku 20 (Fisika Nuklir dan Partikel)), mekanisme fisi mikroskopik dan Breit-Wigner (Buku 17), siklus bahan bakar penambangan-pengayaan-limbah (Buku 19), maupun dosimetri ICRP dan proteksi radiasi pekerja (Buku 23).</p>

<h2>Daftar Bab Buku 18</h2>

<details>
<summary><h2>Bab 1: Peta Reaktor Fisi Termal dan Siklus Hidup Neutron</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan fisika fisi mikroskopik yang sudah dikaji di Buku 17 ke dalam neraca populasi neutron makroskopik di dalam teras reaktor melalui rumus enam faktor, reaktivitas, dan klasifikasi komponen utama reaktor daya.</p>
  <details>
  <summary><h3>A. Dari reaksi fisi tunggal ke reaksi berantai terkendali</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan syarat fisis agar pelepasan energi fisi menjadi reaksi berantai tunak yang menghasilkan daya listrik secara stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kondisi subkritis, kritis, dan superkritis menggunakan faktor multiplikasi efektif $k_{\text{eff}}$ dan menghitung pertumbuhan populasi neutron antar generasi.</p>
  <h4>Poin bahasan</h4><p>Konsep generasi neutron; perbandingan bom nuklir (superkritis tak terkendali) dengan reaktor daya (kritis tunak $k_{\text{eff}} = 1$); definisi reaktivitas $\rho = (k_{\text{eff}} - 1)/k_{\text{eff}}$; peran waktu hidup neutron rata-rata terhadap keselamatan kendali (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor multiplikasi efektif $k_{\text{eff}}$ (tak berdimensi); reaktivitas $\rho$ (sering dinyatakan dalam pcm, $1\text{ pcm} = 10^{-5}$, atau dolar $\$ = \rho/\beta$); waktu generasi $\Lambda$ (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Populasi generasi ke-$n$: $N_n = N_0 k_{\text{eff}}^n$. Reaktivitas: $\rho = (k_{\text{eff}} - 1)/k_{\text{eff}}$. Langkah: (1) tentukan $k_{\text{eff}}$; (2) klasifikasikan status reaktor ($&lt;1, =1, &gt;1$); (3) hitung $\rho$ dalam satuan pcm (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $k_{\text{eff}} = 1{,}0025$, maka reaktor superkritis dengan $\rho = 0{,}0025/1{,}0025 \approx 249{,}4$ pcm. Setelah $n = 100$ generasi, rasio populasi $N_{100}/N_0 = (1{,}0025)^{100} \approx 1{,}284$. Latihan: Hitung reaktivitas (pcm) untuk $k_{\text{eff}} = 0{,}9950$ dan rasio $N_{50}/N_0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang penurunan penampang lintang fisi atau model tetes cairan Bohr-Wheeler yang telah dituntaskan di Buku 17.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung dari Buku 17 menuju neraca enam faktor pada Subbab 1.B.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan $k_{\text{eff}} - 1$ dengan $\rho$ tanpa membagi $k_{\text{eff}}$ saat penyimpangan kritis cukup besar.</p>
  </details>
  <details>
  <summary><h3>B. Rumus empat faktor dan enam faktor pada teras reaktor termal</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan siklus hidup satu generasi neutron di dalam reaktor termal menggunakan enam parameter fisis yang saling terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $k_\infty$ dan $k_{\text{eff}}$ dari keenam faktor siklus neutron serta menjelaskan komponen teras mana yang mengontrol setiap faktor.</p>
  <h4>Poin bahasan</h4><p>Enam faktor: $\eta$ (reproduksi), $\varepsilon$ (fisi cepat), $p$ (peluang lolos resonansi), $f$ (pemanfaatan termal), $P_{\text{FNL}}$ (lolos bocor cepat), dan $P_{\text{TNL}}$ (lolos bocor termal); hubungan $k_\infty = \eta \varepsilon p f$ dan $k_{\text{eff}} = k_\infty P_{\text{FNL}} P_{\text{TNL}}$ (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor tak berdimensi $\eta, \varepsilon, p, f, P_{\text{FNL}}, P_{\text{TNL}}$; nilai tipikal reaktor air ringan PWR pada kondisi operasi tunak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis: (1) kalikan $\eta\varepsilon p f$ untuk memperoleh $k_\infty$ media tak hingga; (2) kalikan peluang tak bocor $P_{\text{NL}} = P_{\text{FNL}} P_{\text{TNL}}$; (3) identifikasi faktor yang turun saat suhu naik atau batang kendali dimasukkan (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Reaktor memiliki $\eta = 1{,}65$, $\varepsilon = 1{,}03$, $p = 0{,}87$, $f = 0{,}71$, dan $P_{\text{NL}} = 0{,}96$. Maka $k_\infty = 1{,}65(1{,}03)(0{,}87)(0{,}71) \approx 1{,}0498$ dan $k_{\text{eff}} = 1{,}0498(0{,}96) \approx 1{,}0078$. Latihan: Tentukan nilai $f$ agar reaktor tepat kritis ($k_{\text{eff}} = 1{,}000$) jika lima faktor lainnya tetap.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus difusi neutron untuk $P_{\text{NL}}$ secara penuh; cukup hubungan kualitatif terhadap ukuran teras dan reflektor.</p>
  <h4>Keterkaitan</h4><p>Menyatukan parameter desain inti yang akan dirinci pada Bab 2 (moderator), Bab 6 (pemanfaatan termal dan racun), dan Bab 7 (batang kendali).</p>
  <h4>Kesalahan umum</h4><p>Menganggap $P_{\text{FNL}}$ adalah peluang bocor keluar, padahal simbol tersebut adalah peluang TIDAK bocor (non-leakage probability).</p>
  </details>
  <details>
  <summary><h3>C. Peran fungsional lima komponen utama reaktor daya</h3></summary>
  <p><strong>Catatan:</strong> Memetakan fungsi fisis bahan bakar, moderator, pendingin, batang kendali, dan struktur pengungkung (containment) dalam satu diagram blok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan keterkaitan fungsional lima subsistem utama reaktor beserta dampak langsung apabila salah satunya gagal.</p>
  <h4>Poin bahasan</h4><p>Bahan bakar fisil/fertil ($\text{UO}_2$, pengayaan rendah); moderator (air ringan, air berat, grafit); pendingin (pemindah panas ke turbin); batang kendali (absorber neutron $\text{B}_4\text{C}$, $\text{Cd}$, Ag-In-Cd); bejana tekan dan bangunan pengungkung (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis: fisil ($^{235}\text{U}, ^{239}\text{Pu}$), fertil ($^{238}\text{U}, ^{232}\text{Th}$), absorber neutron, bejana tekan reaktor (RPV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan: untuk setiap subsistem, catat (1) fungsi neutronik; (2) fungsi termal-hidraulik; (3) batasan suhu/tekanan; (4) mekanisme gagal aman (fail-safe) (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh perbandingan: Pada PWR dan BWR, air ringan ($\text{H}_2\text{O}$) berfungsi ganda sebagai moderator sekaligus pendingin, sehingga hilangnya air (LOCA) secara otomatis memutus moderasi dan menghentikan reaksi berantai. Pada RBMK, moderator grafit terpisah dari pendingin air. Latihan: Susun tabel fungsi ganda untuk PWR, CANDU, dan RBMK.</p>
  <h4>Batas Cakupan</h4><p>Aspek fabrikasi, penambangan, dan pengayaan bahan bakar berada di Buku 19, bukan di buku ini.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan neraca neutron Subbab 1.B ke perangkat keras nyata reaktor yang dibahas terpisah pada Bab 8–12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap reaktor yang kehilangan seluruh pendingin air pasti tetap mengalami reaksi fisi cepat tak terkendali pada semua jenis desain.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar daya termal, daya listrik, dan efisiensi siklus uap</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan laju fisi per detik di dalam teras dengan keluaran daya termal (MWt) dan daya listrik bersih (MWe).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung laju fisi per detik yang diperlukan untuk menghasilkan daya termal 3000 MWt dan konsumsi massa $^{235}\text{U}$ per hari.</p>
  <h4>Poin bahasan</h4><p>Energi terdeposisi per fisi sekitar $200$ MeV ($3{,}20 \times 10^{-11}$ J); efisiensi termal bersih PWR/BWR ($\sim 33\%$); faktor kapasitas tahunan; perbedaan daya termal (MWt) dan daya listrik (MWe) (Krane, 1988).</p>
  <h4>Definisi &amp; notasi</h4><p>Daya termal $P_{\text{th}}$ (W); energi per fisi $E_f \approx 200$ MeV $= 3{,}204 \times 10^{-11}$ J; laju fisi $R_f$ (fisi/s); efisiensi $\eta_{\text{th}} = P_e/P_{\text{th}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus laju fisi: $R_f = P_{\text{th}} / E_f$. Laju konsumsi massa fisil: $\dot{m} = R_f (M/N_A)(1 + \alpha)$, dengan $\alpha = \sigma_c/\sigma_f \approx 0{,}169$ untuk $^{235}\text{U}$ termal (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Reaktor $P_{\text{th}} = 3000$ MWt ($\eta_{\text{th}} = 33\% \to P_e = 990$ MWe) membutuhkan laju fisi $R_f = \frac{3{,}0 \times 10^9}{3{,}204 \times 10^{-11}} \approx 9{,}36 \times 10^{19}$ fisi/s. Konsumsi $^{235}\text{U}$ (hanya fisi) per hari: $\approx 3{,}16$ kg/hari (atau $\approx 3{,}7$ kg/hari termasuk tangkapan radiatif). Latihan: Hitung daya listrik bersih sebuah CANDU 2150 MWt dengan efisiensi $31\%$.</p>
  <h4>Batas Cakupan</h4><p>Analisis detail siklus Rankine turbin uap tidak dibahas mendalam di sini karena termasuk bidang Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Memberi skala kuantitatif nyata bagi pembahasan pendingin (Bab 5) dan perbandingan reaktor komersial (Bab 8–12).</p>
  <h4>Kesalahan umum</h4><p>Menghitung konsumsi bahan bakar harian dengan melupakan fraksi tangkapan neutron radiatif $(n, \gamma)$ yang tidak menghasilkan fisi.</p>
  </details>
  <details>
  <summary><h3>E. Peta buku dan batas cakupan terhadap Buku 17, 19, 20, dan 23</h3></summary>
  <p><strong>Catatan:</strong> Memetakan posisi Buku 18 di rumpun Energi Nuklir agar tidak terjadi duplikasi dengan buku mekanisme fisi, siklus bahan bakar, fusi, dan proteksi radiasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan topik mana yang diselesaikan di Buku 18 dan mana yang dirujuk ke buku tetangga.</p>
  <h4>Poin bahasan</h4><p>Rincian struktur 18 bab Buku 18: dasar siklus neutron dan moderasi (Bab 1–4), pendingin dan umpan balik reaktivitas (Bab 5–7), perbandingan desain PWR/BWR/CANDU/RBMK/SMR (Bab 8–14), keselamatan teras dan transien (Bab 15–18). Batas terhadap fusi (Buku 20), siklus bahan bakar (Buku 19), serta dosimetri ICRP/ALARA (Buku 23) (Shultis &amp; Faw, 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Label rujukan silang: Buku 17 (fisi mikro), Buku 19 (siklus bahan bakar), Buku 20–22 (fusi), Buku 23 (proteksi radiasi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan penempatan topik: (1) fisika teras, moderator, pendingin, batang kendali, dan keselamatan inheren masuk Buku 18; (2) penambangan/pengayaan/limbah masuk Buku 19; (3) perisai radiasi dan batas dosis pekerja masuk Buku 23.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perhitungan koefisien reaktivitas void air di teras PWR termasuk Buku 18; desain sentrifugal gas pengayaan $\text{UF}_6$ termasuk Buku 19; perhitungan ketebalan perisai beton untuk pekerja ruang kendali termasuk Buku 23. Latihan: Petakan topik (a) $\text{B}_4\text{C}$ sebagai racun kendali, (b) reaksi D-T $17{,}6$ MeV, dan (c) batas dosis $20$ mSv/tahun ke buku yang tepat.</p>
  <h4>Batas Cakupan</h4><p>Subbab pengarah peta buku; tidak memuat penurunan rumus reaktor baru.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan mengantar masuk ke kajian fisika moderator pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Membahas fisika plasma fusi atau regulasi batas dosis ALARA secara panjang lebar di dalam buku desain reaktor fisi.</p>
  </details>
  <details>
  <summary><h3>F. Penampang lintang makroskopik dan lintasan bebas rata-rata neutron</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan penampang lintang mikroskopik $\sigma$ (barn) dari Buku 17 menjadi laju reaksi makroskopik $\Sigma$ di dalam material teras nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rapat atom $N$, penampang lintang makroskopik $\Sigma$, dan lintasan bebas rata-rata $\lambda$ suatu campuran material moderator atau bahan bakar.</p>
  <h4>Poin bahasan</h4><p>Konversi $N = \rho N_A / M$; definisi $\Sigma = N\sigma$ ($\text{cm}^{-1}$); lintasan bebas rata-rata $\lambda = 1/\Sigma$; penjumlahan aditif untuk campuran homogen $\Sigma_{\text{tot}} = \sum_i N_i \sigma_i$ (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Penampang lintang mikroskopik $\sigma$ (1 barn $= 10^{-24}\text{ cm}^2$); makroskopik $\Sigma$ ($\text{cm}^{-1}$); rapat atom $N$ ($\text{atom/cm}^3$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) hitung rapat molekul $N_{\text{mol}} = \rho N_A / M$; (2) kalikan dengan jumlah atom tiap unsur per molekul; (3) evaluasi $\Sigma = \sum_i N_i \sigma_i$; (4) hitung $\lambda = 1/\Sigma$ (Krane, 1988).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Air ringan ($\rho = 1{,}0\text{ g/cm}^3$, $M = 18{,}015\text{ g/mol}$) memiliki $N_{\text{H}_2\text{O}} = 3{,}34 \times 10^{22}\text{ cm}^{-3}$, sehingga $N_\text{H} = 6{,}69 \times 10^{22}$ dan $N_\text{O} = 3{,}34 \times 10^{22}\text{ cm}^{-3}$. Dengan $\sigma_{a,\text{H}} = 0{,}332$ b dan $\sigma_{a,\text{O}} \approx 0$, didapat $\Sigma_{a,\text{H}_2\text{O}} \approx 0{,}0222\text{ cm}^{-1}$ ($\lambda_a \approx 45$ cm). Latihan: Hitung $\Sigma_a$ untuk air berat $\text{D}_2\text{O}$ jika $\rho = 1{,}10\text{ g/cm}^3$ dan $\sigma_{a,\text{D}} = 0{,}00051$ b.</p>
  <h4>Batas Cakupan</h4><p>Hanya dipakai sebagai perkakas hitung makroskopik untuk analisis moderator (Bab 2–3) dan batang kendali (Bab 7).</p>
  <h4>Keterkaitan</h4><p>Mengakhiri Bab 1 dengan alat kuantitatif paling sering dipakai pada perhitungan teras reaktor.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan faktor stoikiometri $2$ untuk atom hidrogen di dalam satu molekul $\text{H}_2\text{O}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Fisika Moderasi Neutron dan Termalasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme perlambatan neutron cepat ($\sim 2$ MeV) hasil fisi menuju neutron termal ($\sim 0{,}025$ eV) melalui tumbukan elastik dengan inti ringan moderator.</p>
  <details>
  <summary><h3>A. Kinematika tumbukan elastik neutron dengan inti diam</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan fraksi energi maksimum yang dapat dipindahkan oleh neutron dalam satu tumbukan elastik terhadap inti bermassa $A$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung parameter batas $\alpha = [(A-1)/(A+1)]^2$ dan energi minimum neutron pasca-tumbukan pada hidrogen, deuterium, dan karbon.</p>
  <h4>Poin bahasan</h4><p>Hukum kekekalan energi dan momentum pada tumbukan elastik non-relativistik; mengapa inti ringan menyerap energi jauh lebih besar daripada inti berat ($^{238}\text{U}$); kasus khusus hidrogen ($A=1$) di mana neutron dapat kehilangan $100\%$ energinya dalam satu tumbukan muka (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Nomor massa inti target $A$; parameter kinematik $\alpha = \left(\frac{A-1}{A+1}\right)^2$; energi sebelum $E_0$ dan sesudah $E$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rentang energi pasca-tumbukan: $\alpha E_0 \le E \le E_0$. Langkah: (1) hitung $\alpha$; (2) tentukan energi minimum $E_{\min} = \alpha E_0$; (3) evaluasi fraksi kehilangan energi maksimum $1 - \alpha = 4A/(A+1)^2$ (Krane, 1988).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk karbon $^{12}\text{C}$ ($A=12$), $\alpha = (11/13)^2 \approx 0{,}7160$, sehingga neutron hanya dapat kehilangan paling banyak $28{,}4\%$ energinya per tumbukan. Untuk deuterium $^{2}\text{H}$ ($A=2$), $\alpha = (1/3)^2 = 1/9 \approx 0{,}1111$ (maksimum hilang $88{,}9\%$). Latihan: Hitung fraksi kehilangan energi maksimum untuk berilium $^{9}\text{Be}$ dan $^{238}\text{U}$.</p>
  <h4>Batas Cakupan</h4><p>Tumbukan tak elastik $(n, n')$ pada energi tinggi hanya disebut sekilas sebagai mekanisme tambahan pada inti berat.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penurunan penurunan logaritmik energi rata-rata pada Subbab 2.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira tumbukan terhadap atom berat seperti timbal efektif memperlambat neutron, padahal neutron justru memantul hampir tanpa kehilangan energi.</p>
  </details>
  <details>
  <summary><h3>B. Letargi, penurunan energi logaritmik rata-rata $\xi$, dan jumlah tumbukan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rata-rata jumlah tumbukan yang dibutuhkan neutron untuk melambat dari energi fisi $2$ MeV ke energi termal $0{,}025$ eV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai $\xi$ dan rata-rata jumlah tumbukan $N_{\text{tumb}}$ untuk $\text{H}$, $\text{D}$, dan $^{12}\text{C}$.</p>
  <h4>Poin bahasan</h4><p>Definisi penurunan logaritmik rata-rata energi per tumbukan $\xi = \overline{\ln(E_0/E)} = 1 + \frac{\alpha}{1-\alpha}\ln\alpha$; pendekatan $\xi \approx \frac{2}{A + 2/3}$ untuk $A &gt; 2$; keunggulan hidrogen ($\xi = 1$) dibandingkan karbon ($\xi = 0{,}158$) (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter letargi $\xi$ (tak berdimensi); jumlah tumbukan rata-rata $N_{\text{tumb}} = \ln(E_0/E_{\text{th}})/\xi$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) hitung $\xi$ eksak atau hampiran; (2) evaluasi $\ln(2\times 10^6 / 0{,}025) = \ln(8\times 10^7) \approx 18{,}20$; (3) bagi $18{,}20$ dengan $\xi$ (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk hidrogen ($\xi = 1$), rata-rata hanya butuh $18$ tumbukan untuk termalisasi. Untuk deuterium ($\xi \approx 0{,}725$), butuh $\approx 25$ tumbukan. Untuk karbon ($\xi \approx 0{,}158$), butuh $\approx 115$ tumbukan. Latihan: Hitung nilai $\xi$ eksak untuk oksigen ($A=16$) dan tentukan jumlah tumbukan rata-ratanya.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan berasumsi hamburan isotropik di kerangka pusat massa (valid untuk neutron energi fisi hingga termal pada inti ringan).</p>
  <h4>Keterkaitan</h4><p>Menggunakan nilai $\alpha$ Subbab 2.A dan menyiapkan tolok ukur daya perlambatan di Subbab 2.C.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rata-rata energi sesudah tumbukan linear alih-alih rata-rata logaritmik saat menentukan jumlah tumbukan.</p>
  </details>
  <details>
  <summary><h3>C. Daya perlambatan (SDP) dan rasio moderasi (MR)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kualitas praktis moderator berdasarkan kombinasi kemampuan memperlambat dan rendahnya serapan neutron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung slowing-down power ($\xi\Sigma_s$) dan moderating ratio ($\xi\Sigma_s/\Sigma_a$) serta menjelaskan mengapa $\text{D}_2\text{O}$ mengungguli $\text{H}_2\text{O}$ secara neutronik.</p>
  <h4>Poin bahasan</h4><p>Definisi SDP $= \xi\Sigma_s$ (mengukur seberapa pendek jarak moderasi) dan MR $= \xi\Sigma_s / \Sigma_a$ (mengukur seberapa besar efisiensi moderasi tanpa menyerap neutron); perbandingan tabel $\text{H}_2\text{O}$, $\text{D}_2\text{O}$, $\text{Be}$, dan grafit (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>SDP ($\text{cm}^{-1}$); MR (tak berdimensi); penampang lintang hamburan epitermal $\Sigma_s$ dan serapan termal $\Sigma_a$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbandingan: (1) evaluasi $\xi$ rata-rata molekul majemuk $\bar{\xi} = \frac{\sum \xi_i \Sigma_{s,i}}{\sum \Sigma_{s,i}}$; (2) kalikan dengan $\Sigma_s$ total untuk mendapat SDP; (3) bagi dengan $\Sigma_a$ total untuk mendapat MR (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh tipikal: Air ringan $\text{H}_2\text{O}$ memiliki SDP tinggi ($\approx 1{,}35\text{ cm}^{-1}$, teras kompak) tetapi MR sedang ($\approx 71$) akibat serapan hidrogen. Air berat $\text{D}_2\text{O}$ memiliki SDP lebih rendah ($\approx 0{,}176\text{ cm}^{-1}$, teras lebih besar) tetapi MR luar biasa ($\approx 5670$), memungkinkan penggunaan uranium alam! Grafit memiliki SDP $\approx 0{,}060\text{ cm}^{-1}$ dan MR $\approx 192$. Latihan: Jelaskan mengapa bahan bakar uranium alam gagal kritis bila dimoderasi oleh $\text{H}_2\text{O}$ murni.</p>
  <h4>Batas Cakupan</h4><p>Aspek harga produksi air berat dan kemurnian grafit dibahas singkat di Bab 3.</p>
  <h4>Keterkaitan</h4><p>Menjadi kriteria kuantitatif untuk seluruh perbandingan moderator di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menilai mutu moderator hanya dari nilai $\xi$ tanpa mempertimbangkan serapan parasit $\Sigma_a$.</p>
  </details>
  <details>
  <summary><h3>D. Peluang lolos resonansi $p$ dan geometri heterogen</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana penyusunan bahan bakar menjadi batang-batang terpisah (heterogen) di dalam moderator secara drastis menaikkan peluang lolos resonansi $^{238}\text{U}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fenomena perisai diri (self-shielding) dan mengapa teras heterogen jauh lebih unggul daripada campuran homogen.</p>
  <h4>Poin bahasan</h4><p>Puncak resonansi serapan $^{238}\text{U}$ di kisaran eV hingga keV; kerugian fatal campuran homogen karena neutron terus bertemu $^{238}\text{U}$ selama melambat; efek perisai diri geometris pada pelet bahan bakar sehingga neutron termalisasi di luar bahan bakar dan melewati pita resonansi dengan aman (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Integral resonansi efektif $I_{\text{eff}}$ (barn); peluang lolos resonansi $p = \exp\left(-\frac{N_F I_{\text{eff}}}{\xi\Sigma_s}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis: bandingkan laju serapan resonansi pada kasus homogen vs heterogen; peningkatan diameter pelet menurunkan rasio luas-terhadap-volume sehingga menurunkan $I_{\text{eff}}$ dan menaikkan $p$ (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk rasio $N_F I_{\text{eff}}/(\xi\Sigma_s) = 0{,}14$, peluang lolos resonansi $p = e^{-0{,}14} \approx 0{,}869$. Bila desain heterogen memangkas $I_{\text{eff}}$ efektif sehingga rasionya turun ke $0{,}10$, maka $p = e^{-0{,}10} \approx 0{,}905$: kenaikan reaktivitas sangat besar ($\sim +4000$ pcm!). Latihan: Hitung selisih $p$ apabila $N_F I_{\text{eff}}/(\xi\Sigma_s)$ naik dari $0{,}14$ menjadi $0{,}16$.</p>
  <h4>Batas Cakupan</h4><p>Penurunan terperinci integral resonansi Breit-Wigner dan pelebaran Doppler dibahas di Buku 17 dan diulas umpan baliknya di Bab 6.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan proses moderasi Bab 2 dengan faktor $p$ dalam rumus enam faktor Subbab 1.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mencampur serbuk uranium dan air secara homogen adalah cara terbaik agar neutron cepat langsung bertemu hidrogen.</p>
  </details>
  <details>
  <summary><h3>E. Spektrum neutron termal Maxwell-Boltzmann dan koreksi energi</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan distribusi energi neutron yang sudah mencapai kesetimbangan termal dengan suhu moderator $T_m$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung energi paling mungkin dan kelajuan rata-rata neutron termal pada suhu kamar dan suhu operasi PWR.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan termal dengan gerakan termal inti moderator; fungsi distribusi Maxwell-Boltzmann; hubungan energi paling mungkin $E_p = k_B T_m$ dan kecepatan $v_p = \sqrt{2k_B T_m/m_n}$; pergeseran spektrum ke energi lebih tinggi (spectral hardening) saat suhu moderator naik atau ada absorber kuat $1/v$ (Shultis &amp; Faw, 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu moderator $T_m$ (K); konstanta Boltzmann $k_B = 8{,}617 \times 10^{-5}$ eV/K; massa neutron $m_n = 1{,}675 \times 10^{-27}$ kg.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: $E_p = k_B T_m$ (eV) dan $v_p = \sqrt{2k_B T_m / m_n}$ (m/s). Energi rata-rata $\bar{E} = \frac{3}{2} k_B T_m$ (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada suhu standar $T_m = 293$ K ($20^\circ$C), $E_p = 0{,}0253$ eV dan $v_p = 2200$ m/s. Pada suhu moderator PWR $T_m = 583$ K ($310^\circ$C), $E_p = 0{,}0502$ eV (dua kali lipat lebih tinggi) dan $v_p \approx 3100$ m/s. Latihan: Hitung kecepatan paling mungkin neutron termal pada suhu pendingin BWR $285^\circ$C.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada model gas ideal Maxwell; efek ikatan molekul $\text{H}_2\text{O}$ pada hamburan termal $S(\alpha, \beta)$ berada di fisika reaktor komputasional lanjut.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dengan memaparkan kondisi neutron termal yang menentukan laju fisi di Bab 3 dan umpan balik suhu di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai kecepatan $2200$ m/s untuk semua suhu operasi reaktor daya tanpa memperhitungkan kenaikan suhu moderator.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Perbandingan Material Moderator: Air Ringan, Air Berat, dan Grafit</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan secara teknis keunggulan, kelemahan, dan konsekuensi rekayasa dari tiga moderator utama industri nuklir: air ringan ($\text{H}_2\text{O}$), air berat ($\text{D}_2\text{O}$), dan grafit nuklir ($\text{C}$).</p>
  <details>
  <summary><h3>A. Air ringan ($\text{H}_2\text{O}$): keunggulan kompak dan batas pengayaan</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi mengapa air ringan menjadi moderator paling dominan di dunia meskipun menyerap neutron termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan trade-off antara ukuran teras kompak, biaya rendah, dan kewajiban pengayaan uranium $3\%–5\%$ pada moderator $\text{H}_2\text{O}$.</p>
  <h4>Poin bahasan</h4><p>SDP sangat tinggi membuat jarak migrasi neutron pendek ($\sim 5{,}7$ cm) sehingga bejana tekan kompak; serapan $^{1}\text{H}(n,\gamma)^{2}\text{H}$ memaksa penggunaan uranium diperkaya rendah (LEU $3\%–5\%$); peran ganda sebagai pendingin; kebutuhan tekanan tinggi ($15{,}5$ MPa pada PWR) agar tidak mendidih pada $300^\circ$C (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang perlambatan $\sqrt{\tau_{\text{th}}} \approx 5{,}2$ cm; panjang difusi $L \approx 2{,}8$ cm; pengayaan LEU $3\%–5\%$ $^{235}\text{U}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi trade-off: bandingkan volume teras minimum (sebanding dengan panjang migrasi $M^2 = \tau + L^2$) terhadap biaya pengayaan bahan bakar (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Panjang migrasi kuadrat air ringan $M^2 = 27 + 8 = 35\text{ cm}^2$ ($M \approx 5{,}9$ cm), jauh lebih kecil dibanding air berat ($M \approx 170$ cm). Akibatnya, densitas daya teras PWR mencapai $\sim 100\text{ MWt/m}^3$. Latihan: Bandingkan konsekuensi dimensi bejana tekan jika panjang migrasi naik $10$ kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Proses pengayaan sentrifugal untuk menyediakan LEU $3\%–5\%$ dibahas lengkap di Buku 19.</p>
  <h4>Keterkaitan</h4><p>Menerapkan parameter SDP dan MR dari Bab 2 pada moderator komersial pertama.</p>
  <h4>Kesalahan umum</h4><p>Mengira air ringan dipilih karena sifat neutroniknya paling baik; kenyataannya ia dipilih karena ketersediaan murah, teras kompak, dan keselamatan inheren saat mendidih.</p>
  </details>
  <details>
  <summary><h3>B. Air berat ($\text{D}_2\text{O}$): ekonomi neutron unggul dan uranium alam</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana penggantian hidrogen oleh deuterium memangkas serapan parasit neutron hingga ratusan kali lipat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peningkatan faktor pemanfaatan termal dan menjelaskan konsekuensi teras bertekanan rendah (calandria) pada moderator $\text{D}_2\text{O}$.</p>
  <h4>Poin bahasan</h4><p>Penampang lintang serapan deuterium $\approx 0{,}00051$ b (sekitar $1/650$ dari hidrogen); kemampuan membakar uranium alam ($0{,}72\%$ $^{235}\text{U}$) tanpa fasilitas pengayaan; biaya modal tinggi produksi $\text{D}_2\text{O}$ ($\ge 99{,}75\%$ kemurnian); isu pembentukan tritium ($^{3}\text{H}$) akibat tangkapan neutron pada deuterium (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Kemurnian $\text{D}_2\text{O} \ge 99{,}75\%$ mol; panjang difusi $L \approx 170$ cm; reaksi $^{2}\text{H}(n,\gamma)^{3}\text{H}$ ($T_{1/2} = 12{,}3$ tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan ekonomi neutron: jika kontaminasi $\text{H}_2\text{O}$ naik sedikit saja di dalam $\text{D}_2\text{O}$, evaluasi lonjakan $\Sigma_{a,\text{mod}}$ akibat perbandingan $\sigma_{a,\text{H}}/\sigma_{a,\text{D}} \approx 650$ (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kontaminasi hanya $1\%$ mol $\text{H}_2\text{O}$ di dalam $\text{D}_2\text{O}$ menaikkan penampang lintang serapan moderator sebesar faktor $1 + 0{,}01(650) \approx 7{,}5$ kali lipat! Inilah alasan kemurnian air berat dijaga amat ketat. Latihan: Hitung faktor kenaikan $\Sigma_{a,\text{mod}}$ bila terjadi kebocoran $0{,}2\%$ air ringan ke tangki moderator $\text{D}_2\text{O}$.</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan paparan tritium secara dosimetri pekerja berada di ranah Buku 23.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan fondasi langsung bagi pembahasan arsitektur reaktor CANDU di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kebocoran kecil air biasa ke sistem moderator air berat tidak signifikan karena sama-sama berbentuk air.</p>
  </details>
  <details>
  <summary><h3>C. Grafit nuklir: sifat mekanik suhu tinggi dan energi Wigner</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji keunggulan grafit untuk operasi suhu tinggi serta bahaya kerusakan radiasi yang wajib dikelola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan syarat kemurnian grafit nuklir dan mekanisme penumpukan energi Wigner pada suhu rendah.</p>
  <h4>Poin bahasan</h4><p>Serapan neutron rendah ($\sigma_a \approx 3{,}5$ mb bila murni bebas boron); stabilitas struktural hingga $&gt;1000^\circ$C (tidak meleleh di tekanan atmosfer); pemakaian sebagai moderator padat pada reaktor berpendingin gas (AGR/HTGR) dan RBMK; efek Wigner (pergeseran atom karbon dari kisi kristal akibat neutron cepat) yang melepaskan panas mendadak saat dianil (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Massa jenis grafit nuklir $\rho \approx 1{,}6–1{,}8\text{ g/cm}^3$; batas pengotor boron $\le 1$ ppm; suhu anil Wigner $\sim 200^\circ$C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis pengotor: hitung kontribusi $\Sigma_a$ dari $1$ ppm boron ($\sigma_{a,\text{B}} \approx 767$ b) terhadap $\Sigma_a$ grafit murni ($\sigma_{a,\text{C}} \approx 0{,}0035$ b) (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rasionya sebesar $10^{-6} \times (767 / 0{,}0035) \approx 0{,}22$, artinya <strong>1 ppm boron saja menaikkan serapan neutron grafit sebesar 22%</strong>. Oleh karena itu grafit komersial biasa tak boleh langsung dipakai tanpa pemurnian tingkat nuklir. Latihan: Hitung persentase kenaikan $\Sigma_a$ grafit jika mengandung $2{,}5$ ppm boron.</p>
  <h4>Batas Cakupan</h4><p>Diskusi historis terbakarnya grafit Windscale atau Chernobyl tidak dirinci mendalam (fokus pada mekanisme fisis bahannya).</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan pemahaman desain RBMK (Bab 11) dan reaktor suhu tinggi HTGR (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menganggap grafit yang sama dengan grafit pensil atau elektroda industri sudah cukup murni untuk moderator reaktor nuklir.</p>
  </details>
  <details>
  <summary><h3>D. Pengayaan neutronik: perbandingan massa, volume, dan biaya</h3></summary>
  <p><strong>Catatan:</strong> Menyusun perbandingan kuantitatif lintas moderator untuk memperlihatkan keterkaitan antara fisika neutron dengan ukuran fisik pembangkit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan ketiga moderator berdasarkan densitas daya, pengayaan bahan bakar, ukuran teras, dan kebutuhan reflektor.</p>
  <h4>Poin bahasan</h4><p>Matriks perbandingan $\text{H}_2\text{O}$ vs $\text{D}_2\text{O}$ vs grafit (dan berilium sebagai moderator khusus kompak/riset); peran reflektor neutron untuk menghemat kebocoran $P_{\text{NL}}$ dan meratakan distribusi daya teras (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter pembanding: SDP, MR, densitas daya ($\text{MWt/m}^3$), pengayaan bahan bakar, tekanan moderator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode pemilihan moderator: (1) tetapkan apakah pengayaan uranium tersedia; (2) tentukan batas ukuran teras; (3) periksa suhu keluaran yang dituju; (4) evaluasi koefisien umpan balik void dan suhu (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh perbandingan densitas daya: PWR ($\text{H}_2\text{O}$) $\approx 100\text{ MWt/m}^3$, CANDU ($\text{D}_2\text{O}$) $\approx 12\text{ MWt/m}^3$, dan reaktor grafit berpendingin gas $\approx 2–6\text{ MWt/m}^3$. Perbedaan lebih dari satu orde besaran ini langsung menentukan ukuran bejana dan biaya baja/beton. Latihan: Pilih moderator paling sesuai untuk reaktor propulsi kapal selam (ruang amat sempit) dan jelaskan alasannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis ekonomi LCOE penuh (hanya konsekuensi rekayasa fisis ukuran teras dan pengayaan).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Subbab 3.A–3.C sebagai rujukan desain untuk seluruh Bab 8–12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peran reflektor di sekeliling teras ketika menghitung kebutuhan total bahan bakar kritis.</p>
  </details>
  <details>
  <summary><h3>E. Degradasi radiolitik dan korosi pada sistem moderator cair</h3></summary>
  <p><strong>Catatan:</strong> Meninjau aspek kimia radiasi mendasar yang timbul ketika air ringan maupun air berat menerima fluks gamma dan neutron tinggi di teras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan pembentukan gas hidrogen/oksigen (radiolisis) dan metode rekombinasi atau pengendalian kimia air teras.</p>
  <h4>Poin bahasan</h4><p>Radiolisis air oleh radiasi pengion membentuk $\text{H}_2$, $\text{O}_2$, dan $\text{H}_2\text{O}_2$; risiko akumulasi gas mudah terbakar di ruang uap atau tangki moderator; penambahan gas hidrogen terlarut pada PWR untuk menekan radiolisis dan korosi; pemurnian resin penukar ion (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Spesies kimia radiolitik: $\text{H}_2, \text{O}_2, \text{H}_2\text{O}_2$; konduktivitas air primer ($&lt;1\,\mu\text{S/cm}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kendali kimia primer: (1) pantau kadar oksigen terlarut; (2) jaga pH terkendali (misalnya LiOH pada PWR untuk menyeimbangkan asam borat); (3) alirkan aliran pintas ke sistem pemurnian (CVCS) dan rekombinator (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada reaktor air mendidih (BWR), gas $\text{H}_2$ dan $\text{O}_2$ terbawa uap menuju kondensor, sehingga diperlukan sistem off-gas rekombinator katalitik untuk mengubah kembali campuran $\text{H}_2 + \frac{1}{2}\text{O}_2 \to \text{H}_2\text{O}$ di bawah batas ledak $4\%$ volume $\text{H}_2$. Latihan: Jelaskan mengapa pada PWR penambahan $\text{H}_2$ terlarut jauh lebih efektif menekan $\text{O}_2$ daripada pada BWR.</p>
  <h4>Batas Cakupan</h4><p>Detail mekanisme radikal kimia air (radikal $\cdot\text{OH}$, $e^-_{\text{aq}}$) berada di bidang Kimia Radiasi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dengan aspek keandalan operasional moderator sebelum beralih ke transport neutron di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira gas hidrogen di reaktor nuklir hanya berasal dari reaksi zirkonium-uap saat kecelakaan, padahal radiolisis selalu menghasilkan $\text{H}_2$ bahkan saat operasi normal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Difusi Neutron, Kekritisan, dan Geometri Teras</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan teori difusi satu grup secara operasional untuk menghitung distribusi fluks neutron spasial, buckling geometris, serta syarat kekritisan ukuran teras minimum.</p>
  <details>
  <summary><h3>A. Hukum Fick untuk difusi neutron dan persamaan difusi tunak</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan gradien fluks neutron dengan arus kebocoran neutron melalui hukum Fick dan neraca konservasi partikel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis persamaan difusi tunak dalam media tak mengganda dan menghitung panjang difusi $L = \sqrt{D/\Sigma_a}$.</p>
  <h4>Poin bahasan</h4><p>Definisi fluks neutron $\phi(\mathbf{r})$ ($\text{cm}^{-2}\text{s}^{-1}$) dan vektor arus $\mathbf{J}(\mathbf{r})$; hukum Fick $\mathbf{J} = -D\nabla\phi$; koefisien difusi $D = 1/(3\Sigma_{\text{tr}})$; persamaan difusi tunak $-D\nabla^2\phi + \Sigma_a\phi = S$ (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien difusi $D$ (cm); penampang lintang transpor $\Sigma_{\text{tr}} = \Sigma_s(1 - \bar{\mu}_0)$; panjang difusi $L = \sqrt{D/\Sigma_a}$ (cm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) evaluasi $\bar{\mu}_0 = 2/(3A)$ untuk hamburan elastik; (2) hitung $D = [3\Sigma_s(1 - \bar{\mu}_0)]^{-1}$; (3) hitung $L = \sqrt{D/\Sigma_a}$ (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk grafit ($\Sigma_s = 0{,}385\text{ cm}^{-1}$, $A=12$, $\Sigma_a = 0{,}00027\text{ cm}^{-1}$), didapat $\bar{\mu}_0 = 2/36 = 0{,}0556$, sehingga $D \approx 0{,}917$ cm dan $L = \sqrt{0{,}917/0{,}00027} \approx 58{,}3$ cm. Latihan: Hitung $L$ bagi moderator dengan $D = 0{,}16$ cm dan $\Sigma_a = 0{,}022\text{ cm}^{-1}$ (mendekati air ringan).</p>
  <h4>Batas Cakupan</h4><p>Penurunan transport Boltzmann penuh dan metode $S_N$/Monte Carlo berada di luar cakupan buku pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Memberi alat matematis untuk menjelaskan faktor tak bocor $P_{\text{NL}}$ pada Subbab 1.B.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan hukum Fick tepat di batas vakum atau di dekat penyerap kuat seperti batang kendali di mana gradien fluks terlalu curam.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan difusi reaktor kritis dan buckling material vs geometris</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan syarat kekritisan dengan ukuran dan bentuk fisik teras melalui kesetaraan buckling material $B_m^2$ dan buckling geometris $B_g^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan syarat kekritisan $B_g^2 = B_m^2$ dan mengaitkannya dengan peluang tidak bocor $P_{\text{NL}} = (1 + L^2 B_g^2)^{-1}$.</p>
  <h4>Poin bahasan</h4><p>Persamaan Helmholtz $\nabla^2\phi + B_m^2\phi = 0$ untuk reaktor satu grup homogen tanpa reflektor (bare reactor); definisi $B_m^2 = (k_\infty - 1)/L^2$; makna fisik buckling sebagai kelengkungan spasial fluks neutron; semakin besar ukuran teras, semakin kecil $B_g^2$ dan kebocoran (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Buckling material $B_m^2$ ($\text{cm}^{-2}$); buckling geometris $B_g^2$ ($\text{cm}^{-2}$); jarak ekstrapolasi $\tilde{a} = a + 2{,}13 D$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur uji kekritisan satu grup: (1) hitung $B_m^2 = (k_\infty - 1)/L^2$; (2) hitung $B_g^2$ sesuai geometri teras; (3) jika $B_g^2 &lt; B_m^2$ maka superkritis, jika sama maka kritis, jika $B_g^2 &gt; B_m^2$ maka subkritis (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah reaktor memiliki $k_\infty = 1{,}05$ dan $L^2 = 35\text{ cm}^2$. Maka $B_m^2 = 0{,}05/35 \approx 1{,}429 \times 10^{-3}\text{ cm}^{-2}$. Jika ukuran teras memberi $B_g^2 = 1{,}2 \times 10^{-3}\text{ cm}^{-2}$, maka $k_{\text{eff}} = \frac{1{,}05}{1 + 35(1{,}2\times 10^{-3})} \approx 1{,}0077$ (superkritis). Latihan: Tentukan nilai $B_g^2$ agar reaktor tepat kritis.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk model satu grup homogen tanpa reflektor sebagai intuisi desain awal.</p>
  <h4>Keterkaitan</h4><p>Menerapkan persamaan difusi Subbab 4.A langsung untuk perhitungan dimensi teras pada Subbab 4.C.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa kondisi $B_g^2 &gt; B_m^2$ berarti teras terlalu KECIL (terlalu bocor), sehingga reaktor menjadi subkritis.</p>
  </details>
  <details>
  <summary><h3>C. Distribusi fluks pada geometri bola, silinder, dan kubus</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi volume dan profil fluks spasial antara tiga geometri standar teras reaktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dimensi kritis minimum teras silinder serta rasio fluks puncak terhadap rata-rata.</p>
  <h4>Poin bahasan</h4><p>Solusi fluks: bola $\frac{\sin(\pi r/R)}{r}$; silinder $J_0(2{,}405 r/R)\cos(\pi z/H)$; kubus $\cos(\pi x/a)\cos(\pi y/a)\cos(\pi z/a)$; faktor puncak daya (peak-to-average power ratio): silinder $3{,}64$, bola $3{,}29$, kubus $3{,}88$ (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Akar fungsi Bessel $x_0 = 2{,}4048$; buckling silinder $B_g^2 = (2{,}4048/R)^2 + (\pi/H)^2$; rasio optimal silinder $H/D = 0{,}924$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung teras silinder optimal ($H = 1{,}847 R$): (1) dari $B_g^2 = B_m^2$, selesaikan $R$; (2) hitung $H = 1{,}847 R$; (3) evaluasi volume $V = \pi R^2 H$ (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $B_m^2 = 1{,}5 \times 10^{-3}\text{ cm}^{-2}$ pada teras silinder berasio optimal ($H/D = 0{,}924$), diperoleh $B_g^2 = \frac{2{,}4048^2 + (\pi/1{,}847)^2}{R^2} = \frac{8{,}676}{R^2}$, sehingga $R = \sqrt{8{,}676/0{,}0015} \approx 76{,}1$ cm dan $H \approx 140{,}5$ cm. Latihan: Hitung radius kritis bola untuk nilai $B_m^2$ yang sama ($B_g = \pi/R$) dan bandingkan volumenya terhadap silinder.</p>
  <h4>Batas Cakupan</h4><p>Untuk reaktor nyata dengan beban panas seragam, profil fluks diratakan dengan pengaturan pengayaan zona dan batang kendali.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemahaman batas panas puncak-ke-rata-rata di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $R$ dan $H$ tanpa jarak ekstrapolasi pada reaktor kecil, atau mencampur faktor puncak kubus dengan silinder.</p>
  </details>
  <details>
  <summary><h3>D. Penghematan reflektor (reflector savings)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana selubung air atau grafit di sekeliling teras memantulkan kembali neutron bocor dan meratakan distribusi daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pengurangan dimensi kritis dan penurunan rasio puncak daya akibat penambahan reflektor.</p>
  <h4>Poin bahasan</h4><p>Mekanisme pemantulan neutron oleh material ber-$\Sigma_s$ tinggi dan $\Sigma_a$ rendah; definisi penghematan reflektor $\delta = R_{\text{bare}} - R_{\text{ref}}$; manfaat ganda: mengurangi massa kritis bahan bakar dan menurunkan rasio fluks puncak-ke-rata-rata (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan reflektor $\delta$ (cm); taksiran praktis $\delta \approx \frac{D_c}{D_r} L_r$ untuk reflektor tebal ($T_r \gg L_r$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis: (1) hitung $R_{\text{bare}}$ tanpa reflektor; (2) tentukan $\delta$ dari jenis reflektor; (3) estimasi jari-jari teras berreflektor $R_{\text{ref}} = R_{\text{bare}} - \delta$ (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Teras berreflektor air ringan dengan $D_c \approx 0{,}4$ cm, $D_r = 0{,}16$ cm, dan $L_r = 2{,}8$ cm memberi $\delta \approx (0{,}4/0{,}16)(2{,}8) = 7{,}0$ cm. Jika jari-jari tanpa reflektor $50$ cm, dengan reflektor cukup $43$ cm: volume teras turun sekitar $36\%$. Latihan: Hitung persentase penghematan volume silinder (tinggi tetap) bila jari-jari turun dari $150$ cm ke $140$ cm akibat reflektor.</p>
  <h4>Batas Cakupan</h4><p>Model dua daerah (core-reflector interface) penuh dengan pencocokan syarat batas fluks/arus dipelajari dalam mata kuliah fisika reaktor lanjutan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi dimensi teras Subbab 4.C untuk desain praktis PWR/BWR.</p>
  <h4>Kesalahan umum</h4><p>Mengira reflektor menaikkan fluks maksimum di pusat teras; sebenarnya reflektor menaikkan fluks relatif di TEPI teras sehingga profil daya lebih rata.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh suhu pada kebocoran dan batas validitas model satu grup</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keterbatasan model satu grup difusi dan mengapa dua grup (cepat dan termal) dipakai dalam perangkat lunak desain nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan panjang migrasi dua grup $M^2 = \tau + L^2$ dan mengidentifikasi kondisi saat model difusi harus diganti metode transport.</p>
  <h4>Poin bahasan</h4><p>Perbandingan satu grup vs dua grup (cepat dan termal); definisi umur Fermi $\tau$ (kuadrat panjang perlambatan rata-rata); faktor tak bocor termal $P_{\text{TNL}} = (1 + L^2 B_g^2)^{-1}$ dan cepat $P_{\text{FNL}} = e^{-B_g^2\tau}$ atau $(1+\tau B_g^2)^{-1}$ (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Umur neutron Fermi $\tau$ ($\text{cm}^2$); luas migrasi $M^2 = \tau + L^2$ ($\text{cm}^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi dua grup yang dimodifikasi: $k_{\text{eff}} = \frac{k_\infty}{(1 + L^2 B_g^2)(1 + \tau B_g^2)}$ (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Reaktor air ringan memiliki $\tau = 27\text{ cm}^2$, $L^2 = 8\text{ cm}^2$, dan $B_g^2 = 0{,}001\text{ cm}^{-2}$. Maka $P_{\text{FNL}} = 1/1{,}027 \approx 0{,}9737$ dan $P_{\text{TNL}} = 1/1{,}008 \approx 0{,}9921$, sehingga $P_{\text{NL}} \approx 0{,}9660$. Perhatikan bahwa kebocoran neutron <strong>cepat</strong> ($2{,}63\%$) jauh lebih besar daripada neutron termal ($0{,}79\%$). Latihan: Hitung ulang $P_{\text{FNL}}$ dan $P_{\text{TNL}}$ jika $B_g^2$ naik dua kali lipat akibat teras diperkecil.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan numerik difusi multi-grup 3D (misalnya dengan metode elemen hingga) berada di luar cakupan Buku 18.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 sebelum berpindah ke aspek perpindahan panas dan pendingin pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kebocoran utama pada reaktor air ringan adalah kebocoran neutron termal, padahal kebocoran neutron cepat jauh lebih dominan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pendingin Reaktor dan Termohidraulika Dasar Teras</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bagaimana panas fisi berdensitas tinggi diekstrak secara aman dari kelongsong bahan bakar oleh berbagai fluida pendingin (air, gas, logam cair) tanpa melampaui batas leleh material.</p>
  <details>
  <summary><h3>A. Kriteria pemilihan fluida pendingin reaktor</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan air ringan, air berat, helium, $\text{CO}_2$, dan natrium cair berdasarkan kapasitas panas, serapan neutron, tekanan kerja, dan kompatibilitas korosi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih fluida pendingin yang tepat berdasarkan suhu target operasi dan menjelaskan trade-off keselamatan masing-masing fluida.</p>
  <h4>Poin bahasan</h4><p>Parameter termal ($c_p$, $k$, $\mu$, $\rho$, titik didih); parameter neutronik ($\Sigma_a$ rendah, aktivasi rendah seperti $^{16}\text{N}$ atau $^{24}\text{Na}$); kompatibilitas dengan zirkonium atau baja tahan karat (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Kalor jenis $c_p$ (J kg$^{-1}$ K$^{-1}$); laju aliran massa $\dot{m}$ (kg/s); daya termal $Q = \dot{m} c_p \Delta T$ (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan laju aliran: (1) tetapkan daya termal teras $P_{\text{th}}$; (2) tetapkan kenaikan suhu pendingin $\Delta T = T_{\text{out}} - T_{\text{in}}$; (3) hitung $\dot{m} = P_{\text{th}} / (c_p \Delta T)$ (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah PWR $3000$ MWt dengan $\Delta T = 35$ K ($290^\circ\text{C} \to 325^\circ\text{C}$) dan $c_p \approx 5600$ J kg$^{-1}$ K$^{-1}$ (air bertekanan $15{,}5$ MPa) memerlukan laju aliran massa $\dot{m} = \frac{3{,}0\times 10^9}{5600 \times 35} \approx 15{,}3\times 10^3$ kg/s ($\sim 15{,}3$ ton/detik!). Latihan: Hitung laju aliran massa gas helium ($c_p = 5193$ J kg$^{-1}$ K$^{-1}$) untuk HTGR $600$ MWt dengan $\Delta T = 350$ K.</p>
  <h4>Batas Cakupan</h4><p>Detail perancangan pompa pendingin primer dan penukar kalor mekanis berada di bidang Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Menerapkan angka daya termal dari Subbab 1.D langsung ke parameter hidrolik teras.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $c_p = 4186$ J kg$^{-1}$ K$^{-1}$ (air suhu kamar) untuk air bertekanan tinggi pada $310^\circ$C di mana $c_p$ sudah melonjak ke sekitar $5500–6000$ J kg$^{-1}$ K$^{-1}$.</p>
  </details>
  <details>
  <summary><h3>B. Profil suhu radial di dalam batang bahan bakar $\text{UO}_2$</h3></summary>
  <p><strong>Catatan:</strong> Menghitung distribusi suhu dari pusat pelet $\text{UO}_2$, melewati celah helium, kelongsong zirkaloi, hingga pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung suhu pusat pelet bahan bakar ($T_{\text{cl}}$) dari daya linear $q'$ dan memeriksa margin terhadap titik leleh $\text{UO}_2$ ($2865^\circ$C).</p>
  <h4>Poin bahasan</h4><p>Konduktivitas termal rendah keramik $\text{UO}_2$ ($\sim 2{,}5–3{,}5$ W m$^{-1}$ K$^{-1}$); celah gas helium (gap conductance); kelongsong paduan Zircaloy (tahan korosi dan $\sigma_a$ kecil); batas desain suhu pusat pelet terhadap titik leleh (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Daya linear $q'$ (W/m atau kW/m); konduktivitas termal $k_{\text{UO}_2}$ (W m$^{-1}$ K$^{-1}$); suhu permukaan pelet $T_s$ dan pusat $T_{\text{cl}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk silinder berpenghasil panas seragam: $T_{\text{cl}} - T_s = \frac{q'}{4\pi k_{\text{UO}_2}}$. Langkah: (1) hitung $q' = P_{\text{th}} / L_{\text{tot}}$; (2) evaluasi $\Delta T_{\text{pelet}}$; (3) tambahkan jatuh suhu celah, kelongsong, dan lapisan film pendingin (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Batang bahan bakar PWR beroperasi pada $q' = 20$ kW/m ($20.000$ W/m) dengan $k_{\text{UO}_2} \approx 3{,}0$ W m$^{-1}$ K$^{-1}$ dan $T_s = 600^\circ$C. Kenaikan suhu di dalam pelet adalah $\Delta T = \frac{20000}{4\pi(3{,}0)} \approx 531$ K, sehingga $T_{\text{cl}} \approx 1131^\circ$C (margin amat aman terhadap $2865^\circ$C). Pada puncak panas $q' = 45$ kW/m, $\Delta T \approx 1194$ K ($T_{\text{cl}} \approx 1794^\circ$C). Latihan: Tentukan daya linear maksimum agar $T_{\text{cl}}$ tidak melampaui $2200^\circ$C bila $T_s = 650^\circ$C.</p>
  <h4>Batas Cakupan</h4><p>Ketergantungan non-linear $k_{\text{UO}_2}(T)$ dan pembengkakan/retak pelet akibat radiasi dibahas ringkas di Buku 19.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan suhu bahan bakar $T_f$ yang memicu umpan balik pelebaran Doppler di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa $\Delta T$ pelet tidak bergantung pada jari-jari pelet jika dinyatakan dalam daya linear $q'$ (hanya bergantung pada $q'/(4\pi k)$).</p>
  </details>
  <details>
  <summary><h3>C. Perpindahan panas konveksi dan batas fluks panas kritis (CHF/DNB)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fenomena pendidihan nukleat, penyimpangan dari pendidihan nukleat (DNB), dan bahaya <em>burnout</em> kelongsong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung fluks panas permukaan $q''$ dan menjelaskan mengapa rasio DNBR harus dijaga jauh di atas $1{,}0$.</p>
  <h4>Poin bahasan</h4><p>Regim perpindahan panas: konveksi satu fasa, pendidihan nukleat (amat efisien), DNB (departure from nucleate boiling pada PWR), dryout (pada BWR), dan pendidihan film (isolator uap yang memicu pelelehan kelongsong); definisi DNBR $= q''_{\text{CHF}} / q''_{\text{aktual}}$ (Shultis &amp; Faw, 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Fluks panas permukaan $q'' = q'/(\pi D)$ (W m$^{-2}$); rasio DNBR (target desain tipikal $\ge 1{,}3$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji batas termal: (1) hitung $q'' = q'/(\pi D)$; (2) bandingkan dengan korelasi fluks kritis $q''_{\text{CHF}}$; (3) pastikan DNBR melebihi batas keselamatan minimum (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pelet berdiameter kelongsong $D = 9{,}5$ mm dengan $q' = 20$ kW/m memiliki fluks panas $q'' = \frac{20000}{\pi(0{,}0095)} \approx 670\text{ kW/m}^2$. Jika $q''_{\text{CHF}} = 1800\text{ kW/m}^2$, maka DNBR $= 1800/670 \approx 2{,}69$ (sangat aman). Latihan: Hitung DNBR bila daya lokal melonjak menjadi $q' = 42$ kW/m dan nilai apakah masih di atas $1{,}3$.</p>
  <h4>Batas Cakupan</h4><p>Korelasi empiris kompleks (W-3, EPRI, Groeneveld) hanya disebutkan prinsip fisiknya tanpa penurunan CFD.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas operasional daya dengan keselamatan teras pada Bab 8–9 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira pendidihan lebih hebat selalu memperbaik pendinginan; setelah melewati CHF, lapisan uap tipis justru mengisolasi kelongsong dan menaikkan suhu secara drastis.</p>
  </details>
  <details>
  <summary><h3>D. Panas peluruhan (decay heat) pasca-pemadaman reaktor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa reaktor fisi tetap menghasilkan panas besar setelah reaksi berantai dihentikan penuh oleh batang kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan daya panas peluruhan menggunakan rumus Way-Wigner pada beberapa titik waktu pasca-scram.</p>
  <h4>Poin bahasan</h4><p>Asal panas peluruhan dari peluruhan $\beta^-$ dan $\gamma$ produk fisi radioaktif; sekitar $6\%–7\%$ daya penuh sesaat setelah scram, turun ke $\sim 1{,}5\%$ setelah 1 jam dan $\sim 0{,}5\%$ setelah 1 hari; implikasi kritis mengapa pendinginan darurat wajib terus beroperasi (Krane, 1988).</p>
  <h4>Definisi &amp; notasi</h4><p>Daya awal operasi $P_0$ (MWt); waktu operasi $t_0$ (s); waktu pasca-scram $t$ (s); rumus Way-Wigner $P_d(t) \approx 0{,}066 P_0 [t^{-0{,}2} - (t + t_0)^{-0{,}2}]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) pastikan $t$ dan $t_0$ memakai satuan detik yang sama ($t \ge 10$ s); (2) evaluasi selisih pangkat $-0{,}2$; (3) kalikan dengan $0{,}066 P_0$ (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Reaktor $P_0 = 3000$ MWt beroperasi $t_0 = 1$ tahun ($3{,}15\times 10^7$ s). Pada $t = 3600$ s ($1$ jam) pasca-scram: $P_d = 0{,}066(3000)[3600^{-0{,}2} - (3{,}15\times 10^7)^{-0{,}2}] \approx 198(0{,}1944 - 0{,}0316) \approx 32{,}2$ MWt (setara sekitar $1{,}07\%$ daya penuh: masih cukup melelehkan teras bila tanpa pendinginan!). Latihan: Hitung panas peluruhan pada $t = 86400$ s ($1$ hari) dan $t = 604800$ s ($7$ hari).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan isotop individu 100+ produk fisi (ranah perangkat lunak ORIGEN/Buku 19).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar analisis keselamatan kecelakaan kehilangan pendingin (LOCA) di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira begitu batang kendali jatuh penuh ($k_{\text{eff}} \ll 1$), reaktor langsung dingin dan tidak memerlukan daya pompa pendingin lagi.</p>
  </details>
  <details>
  <summary><h3>E. Aktivasi pendingin dan sirkuit primer vs sekunder</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan arsitektur pemindahan panas siklus tak langsung (PWR/CANDU) dengan siklus langsung (BWR) akibat radioaktivitas pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan keunggulan dan risiko radiologis siklus langsung terhadap siklus tak langsung.</p>
  <h4>Poin bahasan</h4><p>Reaksi aktivasi $^{16}\text{O}(n,p)^{16}\text{N}$ ($T_{1/2} = 7{,}13$ s, pemancar gamma energi tinggi $6{,}13$ MeV); akibatnya gedung turbin BWR harus diberi perisai dan diakses terbatas saat operasi; keuntungan pemisahan uap bersih di sisi sekunder PWR via steam generator (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu paruh $^{16}\text{N}$: $T_{1/2} = 7{,}13$ s; energi gamma $6{,}13$ MeV; pengaktifan korosi $^{60}\text{Co}$ ($T_{1/2} = 5{,}27$ tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi dosis akses: gunakan peluruhan $A(t) = A_0 e^{-\lambda t}$ untuk menentukan waktu tunggu akses perawatan turbin setelah scram pada BWR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Karena $^{16}\text{N}$ berwaktu paruh $7{,}13$ s, setelah reaktor dimatikan selama $2$ menit ($120$ s $\approx 16{,}8$ waktu paruh), aktivitas $^{16}\text{N}$ turun menjadi $2^{-16{,}8} \approx 8{,}6 \times 10^{-6}$ kali nilai awal: hampir lenyap seluruhnya. Latihan: Bandingkan jumlah steam generator yang diperlukan pada PWR terhadap BWR dan dampaknya pada biaya serta keselamatan.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran dosis pekerja radiasi dan aturan ALARA berada di Buku 23.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dengan transisi langsung menuju pembahasan dinamika reaktor (Bab 6) dan perbandingan PWR vs BWR (Bab 8–9).</p>
  <h4>Kesalahan umum</h4><p>Mengira turbin BWR tetap sangat radioaktif oleh $^{16}\text{N}$ berhari-hari setelah reaktor dimatikan; kontaminasi jangka panjang justru berasal dari produk korosi teraktivasi seperti $^{60}\text{Co}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Kinetika Reaktor, Racun Produk Fisi, dan Umpan Balik Reaktivitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas mengapa reaktor fisi dapat dikendalikan secara mekanis berkat neutron kasip (delayed neutrons), dinamika racun xenon-135 dan samarium-149, serta mekanisme umpan balik suhu intrinsik.</p>
  <details>
  <summary><h3>A. Peran vital neutron kasip dan periode reaktor</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara kuantitatif mengapa pengoperasian reaktor daya mustahil dilakukan jika hanya mengandalkan neutron segera (prompt neutrons).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung periode reaktor $T$ untuk penyisipan reaktivitas kecil menggunakan pendekatan satu grup neutron kasip.</p>
  <h4>Poin bahasan</h4><p>Fraksi neutron kasip $\beta$ ($\approx 0{,}0065$ untuk $^{235}\text{U}$, $\approx 0{,}0021$ untuk $^{239}\text{Pu}$); umur rata-rata neutron segera $l_p \sim 10^{-4}$ s vs kasip $\bar{t}_d \sim 12{,}5$ s; bahaya kondisi prompt critical ($\rho \ge \beta$ atau $1\,\$$) (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Fraksi neutron kasip $\beta$; waktu hidup rata-rata efektif $\bar{\tau} \approx l_p + \beta/\lambda_{\text{eff}} \approx 0{,}08$ s; konstanta peluruhan efektif $\lambda_{\text{eff}} \approx 0{,}08\text{ s}^{-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk reaktivitas kecil $|\rho| \ll \beta$: periode reaktor $T \approx \frac{\beta - \rho}{\lambda_{\text{eff}} \rho}$. Langkah: (1) periksa $\rho &lt; \beta$; (2) hitung $T$; (3) evaluasi kenaikan daya $P(t) = P_0 e^{t/T}$ (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Reaktor $^{235}\text{U}$ ($\beta = 0{,}0065$, $\lambda_{\text{eff}} = 0{,}08\text{ s}^{-1}$) diberi $\rho = +0{,}0005$ ($50$ pcm). Periodenya $T \approx \frac{0{,}0060}{0{,}08(0{,}0005)} = 150$ detik: daya berlipat $e$ kali hanya setiap $2{,}5$ menit (amat mudah dikendalikan!). Tanpa neutron kasip, $T = l_p/\rho = 10^{-4}/0{,}0005 = 0{,}2$ s (mustahil dikendalikan). Latihan: Hitung periode reaktor bila $\rho$ naik ke $+0{,}0020$ ($200$ pcm).</p>
  <h4>Batas Cakupan</h4><p>Persamaan kinetika titik enam grup prekursor (persamaan inhour) cukup disebut tanpa penurunan analitik penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi karakteristik neutron segera/kasip yang telah diperkenalkan di Buku 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira reaktor dengan $\rho = +0{,}001$ ($100$ pcm) langsung meledak; selama $\rho &lt; \beta$, laju kenaikan daya tetap diperlambat oleh neutron kasip.</p>
  </details>
  <details>
  <summary><h3>B. Koefisien reaktivitas suhu bahan bakar (efek Doppler)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan umpan balik negatif paling cepat dan paling andal pada teras reaktor daya ketika daya melonjak mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perubahan reaktivitas dari kenaikan suhu bahan bakar menggunakan koefisien suhu Doppler $\alpha_f$.</p>
  <h4>Poin bahasan</h4><p>Pelebaran Doppler puncak resonansi serapan $^{238}\text{U}$ akibat getaran termal inti; konsekuensi: menaikkan serapan parasit di pita resonansi sehingga menurunkan $p$ dan $k_{\text{eff}}$ dalam hitungan milidetik; koefisien $\alpha_f = \frac{d\rho}{dT_f} &lt; 0$ (tipikal $-2$ hingga $-4$ pcm/K pada PWR) (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien Doppler $\alpha_f$ (pcm/K); perubahan suhu bahan bakar $\Delta T_f$ (K); reaktivitas $\Delta\rho_f = \alpha_f \Delta T_f$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) pastikan tanda $\alpha_f$ negatif; (2) kalikan $\alpha_f$ dengan $\Delta T_f$; (3) tafsirkan sebagai rem otomatis terhadap lonjakan daya (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat daya melonjak, suhu rata-rata pelet PWR naik dari $650^\circ$C ke $850^\circ$C ($\Delta T_f = +200$ K). Jika $\alpha_f = -3{,}0$ pcm/K, umpan balik negatif yang langsung bekerja adalah $\Delta\rho_f = -3{,}0(200) = -600$ pcm (hampir $-1\,\$$!). Latihan: Berapa kenaikan suhu bahan bakar yang diperlukan agar efek Doppler menahan penyisipan reaktivitas positif $+450$ pcm jika $\alpha_f = -2{,}5$ pcm/K?</p>
  <h4>Batas Cakupan</h4><p>Profil pelebaran resonansi Breit-Wigner secara mikroskopik sudah diturunkan di Buku 17.</p>
  <h4>Keterkaitan</h4><p>Menjadi mekanisme keselamatan pasif utama pada seluruh desain reaktor berbahan bakar LEU di Bab 8–10.</p>
  <h4>Kesalahan umum</h4><p>Mengira efek Doppler hanya bekerja setelah air pendingin memanas; efek ini justru langsung muncul di dalam pelet $\text{UO}_2$ sebelum panas sempat berpindah ke air.</p>
  </details>
  <details>
  <summary><h3>C. Koefisien suhu moderator dan koefisien rongga uap (void coefficient)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dampak pendidihan atau pemuaian air terhadap reaktivitas pada desain PWR/BWR (negatif) versus RBMK (bisa positif).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa reaktor bermoderator-air yang <em>under-moderated</em> memiliki koefisien void negatif.</p>
  <h4>Poin bahasan</h4><p>Ketika air memanas atau mendidih, rapat massanya turun: di satu sisi serapan air berkurang ($f$ naik, efek positif), di sisi lain kemampuan moderasi merosot ($p$ turun, efek negatif). Desain PWR/BWR sengaja dibuat <em>under-moderated</em> agar efek turunnya $p$ selalu menang ($\alpha_v &lt; 0$). Bahaya RBMK: grafit tetap memoderasi sementara air hanya menyerap, sehingga kehilangan air justru menaikkan reaktivitas ($\alpha_v &gt; 0$) (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien suhu moderator $\alpha_m$ (pcm/K); koefisien void $\alpha_v$ (pcm/\% void).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi stabilitas: cek rasio moderator-terhadap-bahan-bakar ($N_M/N_F$). Jika di bawah titik puncak $k_\infty$, reaktor bersifat <em>under-moderated</em> sehingga stabil secara inheren (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah PWR memiliki $\alpha_m = -30$ pcm/K. Jika suhu moderator naik $10$ K (dari $300^\circ$C ke $310^\circ$C), reaktivitas turun sebesar $-300$ pcm sehingga daya otomatis menyusut kembali. Sebaliknya, pada BWR, peningkatan fraksi void $10\%$ dengan $\alpha_v = -150$ pcm/\% void memberi umpan balik negatif $-1500$ pcm. Latihan: Jelaskan bagaimana operator BWR memanfaatkan perubahan laju pompa resirkulasi untuk mengontrol daya tanpa menggerakkan batang kendali.</p>
  <h4>Batas Cakupan</h4><p>Analisis ketidakstabilan termohidraulik terkopel (density wave oscillation) berada di ranah lanjut.</p>
  <h4>Keterkaitan</h4><p>menjadi pembeda utama pembeda keselamatan PWR/BWR (Bab 8–9) dengan RBMK (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Menganggap semakin banyak air di antara batang bahan bakar selalu semakin aman; desain <em>over-moderated</em> justru membuat koefisien suhu moderator menjadi positif dan tak stabil.</p>
  </details>
  <details>
  <summary><h3>D. Peracunan Xenon-135 dan fenomena *xenon pit*</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis dampak isotop $^{135}\text{Xe}$ yang memiliki penampang lintang serapan neutron raksasa ($\sim 2{,}6 \times 10^6$ barn) saat operasi tunak maupun setelah reaktor dimatikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung mengapa $^{135}\text{Xe}$ memuncak sekitar $8–11$ jam pasca-scram dan menghalangi penghidupan ulang reaktor.</p>
  <h4>Poin bahasan</h4><p>Rantai peluruhan $^{135}\text{I}$ ($T_{1/2} = 6{,}6$ jam) $\to$ $^{135}\text{Xe}$ ($T_{1/2} = 9{,}2$ jam) $\to$ $^{135}\text{Cs}$; saat operasi penuh $^{135}\text{Xe}$ musnah oleh pembakaran neutron (burnout); pasca-scram fluks nol sehingga $^{135}\text{I}$ terus memproduksi $^{135}\text{Xe}$ hingga memuncak (iodine/xenon pit) sebelum meluruh selama $\sim 48–72$ jam (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Penampang lintang $\sigma_{a,\text{Xe}} \approx 2{,}6 \times 10^6$ barn; reaktivitas negatif tunak tipikal $\approx -2500$ hingga $-3000$ pcm; puncak pasca-scram bisa mencapai $-5000$ pcm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur operasional: (1) pantau kadar xenon saat menurunkan daya; (2) bila terjadi scram, nyalakan ulang dalam jendela singkat atau tunggu melewati puncak <em>xenon pit</em> (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada reaktor berfluks termal $\phi = 3 \times 10^{13}\text{ cm}^{-2}\text{s}^{-1}$, laju pemusnahan neutron $\sigma_a\phi = (2{,}6\times 10^{-18})(3\times 10^{13}) = 7{,}8 \times 10^{-5}\text{ s}^{-1}$, jauh lebih cepat dari konstanta peluruhan alami $\lambda_{\text{Xe}} = 2{,}1 \times 10^{-5}\text{ s}^{-1}$. Saat fluks jatuh ke $0$, pemusnahan ini berhenti mendadak sehingga xenon menumpuk tajam. Latihan: Tentukan rasio laju burnout terhadap laju peluruhan alami bila fluks naik ke $10^{14}\text{ cm}^{-2}\text{s}^{-1}$.</p>
  <h4>Batas Cakupan</h4><p>Osilasi xenon spasial aksial pada teras besar hanya dibahas secara ringkas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas reaktivitas berlebih bahan bakar dengan operasi kontrol Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira masalah xenon terjadi hanya saat reaktor baru dinyalakan; lonjakan paling parah justru terjadi berjam-jam SETELAH reaktor dimatikan.</p>
  </details>
  <details>
  <summary><h3>E. Peracunan Samarium-149 dan efek jangka panjang</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan perilaku racun stabil $^{149}\text{Sm}$ ($\sigma_a \approx 41.000$ barn) terhadap $^{135}\text{Xe}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa konsentrasi $^{149}\text{Sm}$ tidak pernah meluruh pasca-scram melainkan justru naik menuju nilai jenuh baru.</p>
  <h4>Poin bahasan</h4><p>Rantai $^{149}\text{Pm}$ ($T_{1/2} = 53$ jam) $\to$ $^{149}\text{Sm}$ (stabil); pada operasi tunak $^{149}\text{Sm}$ memberi reaktivitas negatif $\sim -700$ pcm; karena stabil, $^{149}\text{Sm}$ tidak hilang meskipun reaktor dimatikan berminggu-minggu dan baru terbakar kembali saat reaktor dinyalakan ulang (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Penampang lintang $\sigma_{a,\text{Sm}} \approx 4{,}1 \times 10^4$ barn; reaktivitas negatif tunak tipikal $\approx -700$ pcm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan langsung: catat sifat radioaktif ($^{135}\text{Xe}$ meluruh vs $^{149}\text{Sm}$ stabil), magnitudo reaktivitas ($-2800$ vs $-700$ pcm), dan durasi pemulihan pasca-scram.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat operasi tunak, reaktivitas total yang terkonsumsi racun produk fisi utama mencapai $(-2800) + (-700) = -3500$ pcm. Cadangan reaktivitas awal (excess reactivity) teras harus cukup menutup defisit ini sekaligus kompensasi keausan bahan bakar (burnup). Latihan: Bandingkan waktu paruh prekursor $^{135}\text{I}$ dan $^{149}\text{Pm}$ serta dampaknya terhadap waktu puncak penumpukan pasca-scram.</p>
  <h4>Batas Cakupan</h4><p>Burnable poison desain khusus (gadolinium/erbium) dibahas lebih lanjut pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan mempersiapkan pembahasan sistem kendali reaktivitas di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penumpukan $^{149}\text{Sm}$ dapat ditunggu sampai 'hilang sendiri' seperti $^{135}\text{Xe}$, padahal $^{149}\text{Sm}$ bersifat stabil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Sistem Pengendalian Reaktivitas: Batang Kendali dan Racun Kimia</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji perangkat keras dan kimia yang dipakai operator untuk mengatur daya, mengimbangi keausan bahan bakar, serta memadamkan reaktor secara darurat dalam hitungan detik.</p>
  <details>
  <summary><h3>A. Material penyerap neutron untuk batang kendali ($\text{B}_4\text{C}$, $\text{Cd}$, Ag-In-Cd)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan penampang lintang serapan, ketahanan panas, dan karakteristik penguraian dari absorber neutron utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih material batang kendali yang cocok untuk PWR, BWR, dan reaktor cepat beserta alasannya.</p>
  <h4>Poin bahasan</h4><p>Boron karbida $\text{B}_4\text{C}$ (reaksi $^{10}\text{B}(n,\alpha)^{7}\text{Li}$, menghasilkan gas helium, sangat tinggi $\sigma_a \approx 3840$ barn untuk $^{10}\text{B}$); paduan Ag-In-Cd ($80\%-15\%-5\%$, ulet, tahan bengkak gas, standar PWR); kadmium (penyerap termal kuat namun titik leleh rendah $321^\circ$C); hafnium (tahan korosi amat tinggi, standar reaktor kapal selam) (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Penampang lintang termal: $^{10}\text{B}$ ($3840$ b, kelimpahan alam $19{,}9\%$), $\text{Cd}$ ($2520$ b), $\text{Hf}$ ($104$ b), $\text{In}$ ($194$ b).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perbandingan material: evaluasi (1) $\sigma_a$ termal dan epitermal; (2) titik leleh; (3) produk reaksi (apakah menghasilkan gas helium yang membuat bengkak); (4) ketahanan korosi terhadap air panas (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Boron alami mengandung $19{,}9\%$ $^{10}\text{B}$, sehingga rata-rata $\sigma_{a,\text{B}} \approx 0{,}199(3840) \approx 764$ b. Jika diperkaya hingga $90\%$ $^{10}\text{B}$, penampang lintang efektifnya melonjak ke $\approx 3456$ b (4,5 kali lebih efektif). Latihan: Hitung jumlah penurunan $\sigma_a$ apabila $^{10}\text{B}$ dalam sebuah batang $\text{B}_4\text{C}$ habis terpakai setengahnya.</p>
  <h4>Batas Cakupan</h4><p>Detail metalurgi sintering pelet $\text{B}_4\text{C}$ berada di ranah Teknik Material.</p>
  <h4>Keterkaitan</h4><p>Menyediakan basis material untuk analisis nilai batang kendali di Subbab 7.B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kadmium murni di dalam teras PWR $320^\circ$C tanpa memperhitungkan bahwa titik leleh kadmium hanyalah $321^\circ$C.</p>
  </details>
  <details>
  <summary><h3>B. Kurva nilai batang kendali (differential dan integral rod worth)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa efek reaktivitas tiap sentimeter gerakan batang kendali sangat bergantung pada posisinya di dalam teras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca kurva berbentuk huruf S (integral worth) dan menjelaskan mengapa efektivitas maksimum berada di tengah tinggi teras.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan nilai diferensial $d\rho/dz \propto \phi^2(z) \propto \cos^2(\pi z/H)$ menurut teori perturbasi orde pertama; akibatnya batang kendali paling efektif saat melintasi tengah teras dan kurang efektif di ujung atas/bawah; kurva integral berbentuk sigmoid (huruf S) (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai diferensial $d\rho/dz$ (pcm/cm); nilai integral total $W$ (pcm atau dolar $\$$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: integralkan $d\rho/dz = W\frac{2}{H}\sin^2(\pi z/H)$ dari $0$ hingga $z$ untuk memperoleh $W(z) = W\left[\frac{z}{H} - \frac{1}{2\pi}\sin\left(\frac{2\pi z}{H}\right)\right]$ (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Batang kendali memiliki worth total $W = 2000$ pcm dan tinggi teras $H = 400$ cm. Saat dimasukkan seperempat jalan ($z = 100$ cm), $W(100) = 2000[0{,}25 - \frac{1}{2\pi}\sin(\pi/2)] = 2000(0{,}25 - 0{,}1592) \approx 182$ pcm (hanya $9{,}1\%$!). Saat dimasukkan setengah jalan ($z = 200$ cm), $W(200) = 1000$ pcm ($50\%$). Latihan: Hitung tambahan reaktivitas negatif antara $z = 150$ cm dan $z = 250$ cm.</p>
  <h4>Batas Cakupan</h4><p>Efek bayangan (rod shadowing) antar beberapa batang kendali yang berdekatan dibahas secara kualitatif saja.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan penerapan langsung profil fluks kosinus dari Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahwa memasukkan batang kendali $25\%$ selalu menyumbang $25\%$ dari total nilai reaktivitasnya.</p>
  </details>
  <details>
  <summary><h3>C. Pengendalian kimia shim (asam borat) pada PWR</h3></summary>
  <p><strong>Catatan:</strong> Menerangkan alasan PWR melarutkan asam borat ($\text{H}_3\text{BO}_3$) di dalam pendingin primer untuk mengendalikan reaktivitas jangka panjang tanpa mendistorsi profil fluks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perubahan reaktivitas akibat perubahan konsentrasi boron terlarut (ppm) menggunakan <em>boron worth</em>.</p>
  <h4>Poin bahasan</h4><p>Keunggulan kontrol kimia: penyerapan seragam di seluruh volume teras (profil daya tetap rata); mengimbangi burnup bahan bakar dan transien xenon selama siklus 18–24 bulan; keterbatasan: respon lambat (menit–jam) dan membatasi kadar maksimum agar koefisien suhu moderator tidak menjadi positif (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsentrasi boron $C_B$ (ppm massa); nilai boron worth tipikal $-8$ hingga $-12$ pcm/ppm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: $\Delta\rho_B = \alpha_B \Delta C_B$. Pada awal siklus (BOC), $C_B$ tinggi ($\sim 1200–1500$ ppm); di akhir siklus (EOC), $C_B$ diturunkan mendekati $0$ ppm (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah PWR memiliki $\alpha_B = -10$ pcm/ppm. Untuk mengompensasi kenaikan xenon $-1500$ pcm sesaat setelah penurunan daya, operator mengencerkan konsentrasi boron sebanyak $\Delta C_B = \frac{-1500}{-10} = 150$ ppm (turun dari $900$ ppm menjadi $750$ ppm). Latihan: Berapa perubahan reaktivitas apabila sistem CVCS tidak sengaja menyuntikkan air murni sehingga $C_B$ turun $80$ ppm?</p>
  <h4>Batas Cakupan</h4><p>Prosedur pengendalian kimia ion litium ($\text{LiOH}$) untuk pH berada pada lingkup kimia air pembangkit.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pengelolaan keausan bahan bakar dengan arsitektur PWR di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira asam borat dapat menggantikan batang kendali untuk pemadaman darurat (scram); penginjeksian boron terlalu lambat untuk transien cepat.</p>
  </details>
  <details>
  <summary><h3>D. Racun bakar habis (burnable poisons: Gd, Er, ZrB2)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana produsen bahan bakar menanam penyerap neutron yang sengaja habis terbakar seiring waktu guna menekan reaktivitas berlebih awal siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan fungsi burnable poison dari batang kendali dan menjelaskan peran gadolinia ($\text{Gd}_2\text{O}_3$) dalam menekan puncak daya awal.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan menekan kelebihan reaktivitas pada bahan bakar baru (BOC) agar konsentrasi boron terlarut tetap aman (menjaga $\alpha_m &lt; 0$); gadolinium ($^{155}\text{Gd}$, $^{157}\text{Gd}$ dengan $\sigma_a = 254.000$ b!) habis terbakar dalam $\sim 10$ GWd/MTU; erbium ($^{167}\text{Er}$); pelapis IFBA ($\text{ZrB}_2$) pada permukaan pelet (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Penampang lintang $^{157}\text{Gd}$ ($2{,}54 \times 10^5$ b); burnup bahan bakar (GWd/MTU).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi konseptual: bandingkan kurva $k_\infty$ terhadap burnup dengan dan tanpa burnable poison: tanpa racun bakar, $k_\infty$ melandai tajam dari puncak tinggi; dengan racun bakar, kurva jauh lebih datar sepanjang siklus (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan menambahkan beberapa persen berat $\text{Gd}_2\text{O}_3$ ke sejumlah batang strategis, reaktivitas berlebih awal siklus dapat dipangkas dari $+15.000$ pcm menjadi $+8.000$ pcm, menurunkan kebutuhan boron awal dari $1600$ ppm ke di bawah $1000$ ppm. Latihan: Mengapa racun bakar yang dipilih harus memiliki penampang lintang sangat besar dibandingkan $^{235}\text{U}$?</p>
  <h4>Batas Cakupan</h4><p>Optimasi pola muat ulang (core loading pattern) dibahas lebih dalam pada rekayasa bahan bakar Buku 19.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tiga lapis kontrol reaktivitas (batang kendali cepat, shim kimia sedang, burnable poison jangka panjang).</p>
  <h4>Kesalahan umum</h4><p>Menyangka bahwa setelah $^{157}\text{Gd}$ menyerap neutron, produknya tetap menjadi racun sekuat semula; nyatanya $^{158}\text{Gd}$ memiliki serapan amat kecil ($\approx 2{,}2$ b).</p>
  </details>
  <details>
  <summary><h3>E. Mekanisme pemadaman darurat (scram) dan margin shutdown</h3></summary>
  <p><strong>Catatan:</strong> Menerangkan syarat desain fail-safe yang wajib menjamin teras tetap subkritis meskipun satu batang kendali terkuat macet di luar teras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung margin shutdown (SDM) dari data reaktivitas berlebih dan nilai total seluruh batang kendali dikurangi satu batang terkuat.</p>
  <h4>Poin bahasan</h4><p>Definisi scram (penyisipan cepat seluruh batang kendali dalam $1–3$ detik oleh gravitasi di PWR atau hidrolik dari bawah di BWR); kriteria N-1 (<em>stuck rod criterion</em>); definisi Shutdown Margin (SDM) minimal sekitar $1000–2000$ pcm di bawah kritis (Shultis &amp; Faw, 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu jatuh scram ($1–3$ s); Shutdown Margin (SDM, pcm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus SDM: $\text{SDM} = (W_{\text{total}} - W_{\text{maks}}) - \rho_{\text{berlebih}} - \Delta\rho_{\text{dingin}}$ (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Total nilai seluruh batang kendali $W_{\text{total}} = 9500$ pcm, batang terkuat $W_{\text{maks}} = 1200$ pcm, reaktivitas berlebih teras $\rho_{\text{berlebih}} = 5000$ pcm, dan efek pendinginan suhu $\Delta\rho_{\text{dingin}} = 1500$ pcm. Maka $\text{SDM} = (9500 - 1200) - 5000 - 1500 = 1800$ pcm (aman). Latihan: Tentukan apakah kriteria SDM minimum $1000$ pcm masih terpenuhi jika $W_{\text{maks}}$ naik menjadi $2200$ pcm.</p>
  <h4>Batas Cakupan</h4><p>Sirkuit elektronik instrumen sensor neutron (proteksi RPS) dirinci di ranah Teknik Kelistrikan/Instrumentasi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 sekaligus merampungkan seluruh teori dasar teras sebelum studi spesifik tiap desain reaktor (Bab 8–12).</p>
  <h4>Kesalahan umum</h4><p>Menghitung margin shutdown dengan mengasumsikan seluruh 100% batang kendali selalu berhasil masuk tanpa menyisihkan satu batang terkuat yang macet.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Reaktor Air Bertekanan (PWR): Arsitektur dan Operasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah desain reaktor daya paling banyak beroperasi di seluruh dunia, mencakup sirkuit primer-sekunder, pressurizer, perangkat kendali dari atas, serta desain evolusi Generasi III+ seperti AP1000 dan EPR.</p>
  <details>
  <summary><h3>A. Tata letak dua loop dan komponen utama PWR</h3></summary>
  <p><strong>Catatan:</strong> Memetakan aliran fluida dari bejana tekan reaktor, hot leg, steam generator, pompa pendingin primer, hingga cold leg.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi setiap komponen utama pada sirkuit primer PWR beserta tekanan dan suhu nominal operasinya.</p>
  <h4>Poin bahasan</h4><p>Tekanan primer $15{,}5$ MPa mencegah pendidihan massal meskipun suhu mencapai $325^\circ$C (titik jenuh air pada $15{,}5$ MPa adalah $345^\circ$C); peran 2–4 loop steam generator menghasilkan uap kering $6–7$ MPa ke turbin tanpa membawa radioaktivitas; fungsi pressurizer (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan primer $15{,}5$ MPa; suhu masuk/keluar teras $290^\circ\text{C} / 325^\circ\text{C}$; tekanan uap sekunder $\sim 6{,}9$ MPa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis termal PWR: (1) pastikan margin subcooling ($T_{\text{sat}} - T_{\text{out}}$); (2) verifikasi neraca daya $P_{\text{th}} = N_{\text{loop}} \dot{m}_{\text{loop}} c_p \Delta T$ (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada PWR 4-loop berdaya $3400$ MWt, tiap loop membawa $850$ MWt. Dengan $\Delta T = 35$ K dan $c_p = 5600$ J kg$^{-1}$ K$^{-1}$, laju aliran per loop adalah $\dot{m}_{\text{loop}} = \frac{8{,}5\times 10^8}{5600(35)} \approx 4337$ kg/s. Margin subcooling di keluaran teras $345 - 325 = 20$ K. Latihan: Hitung jumlah loop minimum bila batas aliran maksimum per pompa dibatasi $6000$ kg/s untuk PWR $3000$ MWt.</p>
  <h4>Batas Cakupan</h4><p>Rincian desain mekanik tabung U-tube steam generator berada di ranah Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan prinsip pendinginan Bab 5 pada arsitektur komersial paling populer.</p>
  <h4>Kesalahan umum</h4><p>Mengira air di dalam teras PWR mendidih menghasilkan uap untuk turbin; air primer PWR sengaja dijaga tetap cair sepanjang operasi normal.</p>
  </details>
  <details>
  <summary><h3>B. Fungsi pressurizer dalam menjaga tekanan primer tetap stabil</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana tangki berisikan air dan uap jenuh mampu menyerap ekspansi atau kontraksi volume air primer selama perubahan beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan kerja pemanas listrik (heater) dan penyemprot air dingin (spray) saat tekanan primer turun atau naik.</p>
  <h4>Poin bahasan</h4><p>Pressurizer memuat $\sim 60\%$ air cair dan $\sim 40\%$ uap jenuh pada $345^\circ$C dan $15{,}5$ MPa; lonjakan daya menyebabkan air masuk (insurge) yang memampatkan uap dan memicu spray untuk mengembunkan uap; penurunan daya memicu outsurge dan menyalakan heater listrik; katup pelepas tekan PORV (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan nominal $15{,}5$ MPa; suhu jenuh $T_{\text{sat}}(15{,}5\text{ MPa}) \approx 345^\circ$C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah respons kendali tekanan: (1) jika $P &gt; 15{,}65$ MPa aktifkan spray dari cold leg; (2) jika $P &lt; 15{,}35$ MPa nyalakan bank heater; (3) jika $P &gt; 16{,}2$ MPa buka katup pelepas (PORV) (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika turbin tiba-tiba memutus beban (turbine trip), panas tidak terserap di steam generator sehingga suhu primer naik $5$ K. Karena air memuai sekitar $0{,}25\%/$K, volume primer $300\text{ m}^3$ bertambah sekitar $3{,}75\text{ m}^3$, mendorong air ke dalam pressurizer hingga semprotan air dingin aktif menurunkan tekanan. Latihan: Jelaskan perbedaan dampak pada tekanan primer apabila sebuah katup PORV macet terbuka (seperti pada insiden TMI-2).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan dinamika dua fasa tak kesetimbangan pressurizer tidak diturunkan secara diferensial penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi komponen siklus primer Subbab 8.A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tekanan PWR diatur oleh pompa pendingin primer; pompa hanya menggerakkan aliran, sementara tekanan dikendalikan penuh oleh pressurizer.</p>
  </details>
  <details>
  <summary><h3>C. Rakitan bahan bakar PWR dan penggerak batang kendali dari atas</h3></summary>
  <p><strong>Catatan:</strong> Memetakan geometri kisi $17 \times 17$ rakitan bahan bakar PWR serta mekanisme jatuh gravitasi batang kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah batang bahan bakar aktif dalam satu rakitan $17 \times 17$ dan menjelaskan keuntungan penggerak CRDM di atas tutup bejana.</p>
  <h4>Poin bahasan</h4><p>Kisi persegi $17 \times 17 = 289$ posisi: $264$ batang bahan bakar $\text{UO}_2$, $24$ tabung pemandu batang kendali (guide thimble), dan $1$ tabung instrumen tengah; penggerak Control Rod Drive Mechanism (CRDM) di atas tutup RPV memanfaatkan elektromagnet yang melepas batang jatuh bebas oleh gravitasi saat listrik padam (fail-safe) (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang aktif teras $\sim 3{,}66$ m ($12$ kaki); diameter pelet $\sim 8{,}2$ mm; jumlah rakitan teras besar $157–193$ rakitan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung daya rata-rata batang: bagi $P_{\text{th}}$ dengan $(N_{\text{rakitan}} \times 264 \times L_{\text{aktif}})$ untuk memperoleh daya linear rata-rata $\bar{q}'$ (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: PWR $3400$ MWt dengan $193$ rakitan ($193 \times 264 = 50.952$ batang) sepanjang $3{,}66$ m memiliki panjang total aktif $186.484$ m. Daya linear rata-ratanya $\bar{q}' = 3{,}4\times 10^9 / 186.484 \approx 18{,}2$ kW/m. Latihan: Hitung daya linear rata-rata untuk teras kompak $157$ rakitan berdaya $2800$ MWt dengan panjang aktif $3{,}66$ m.</p>
  <h4>Batas Cakupan</h4><p>Toleransi manufaktur pengelasan end-plug bahan bakar dibahas di ranah Buku 19.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan parameter geometri Subbab 8.A dengan daya linear pelet di Subbab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan jumlah rakitan dengan $289$ (bukan $264$) saat menghitung daya linear bahan bakar aktif, sehingga melupakan $25$ posisi kosong/tabung pemandu.</p>
  </details>
  <details>
  <summary><h3>D. Profil daya teras dan strategi pengisian ulang bahan bakar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana PWR meratakan fluks daya secara radial dan aksial selama siklus operasi 18 bulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan manfaat pola muat <em>low-leakage</em> dan penukaran lokasi bahan bakar (<em>fuel shuffling</em>).</p>
  <h4>Poin bahasan</h4><p>Satu pertiga teras diganti tiap $12–18$ bulan; strategi <em>low-leakage</em> meletakkan rakitan lama (burnup tinggi) di tepi teras untuk memangkas kebocoran neutron dan mengurangi iradiasi dinding baja RPV; rakitan baru dengan burnable poison ditempatkan berselang-seling di dalam (Shultis &amp; Faw, 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang siklus $12–18$ bulan; fraksi penggantian $1/3$; burnup buangan tipikal $45–55$ GWd/MTU.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah estimasi massa uranium teras: hitung $\text{MTU} = P_{\text{th}} \times t_{\text{siklus}} \times CF / (B_u \times f_{\text{ganti}})$, dengan $CF$ faktor kapasitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Reaktor $3000$ MWt beroperasi dengan $CF = 0{,}92$ selama $540$ hari ($18$ bulan) menghasilkan energi $\approx 1490$ GWd. Jika $1/3$ teras diganti dan target burnup rata-rata $45$ GWd/MTU, massa uranium baru yang dimuat sekitar $1490 / 45 \approx 33{,}1$ ton uranium (total muatan teras $\sim 99$ ton U). Latihan: Hitung massa muatan ulang jika burnup ditingkatkan menjadi $55$ GWd/MTU.</p>
  <h4>Batas Cakupan</h4><p>Penyimpanan kering dan pengolahan ulang bahan bakar bekas dibahas penuh di Buku 19.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain teras PWR dengan pengelolaan racun bakar Subbab 7.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh bahan bakar diganti bersamaan dari $0\%$ hingga $100\%$ setiap tahun; penggantian bertahap sepertiga-teras justru memaksimalkan efisiensi neutron.</p>
  </details>
  <details>
  <summary><h3>E. Evolusi keselamatan PWR Generasi III+ (AP1000 dan EPR)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan inovasi keselamatan pasif pada AP1000 dengan pendekatan redundansi aktif tinggi pada EPR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan mekanisme pendinginan pasif gravitasi AP1000 dari sistem redundan empat-jalur aktif EPR.</p>
  <h4>Poin bahasan</h4><p>AP1000 (Westinghouse): memanfaatkan gravitasi, konveksi alami, dan penguapan tangki air di atas pengungkung untuk menjaga pendinginan $\ge 72$ jam tanpa daya listrik AC; EPR (Framatome): $4$ jalur sistem keselamatan aktif independen dan <em>core catcher</em> penampung lelehan teras (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Target frekuensi kerusakan teras (CDF) Gen III+: $&lt; 10^{-6}$ per reaktor-tahun (10–100 kali lebih aman daripada Gen II).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbandingan: uji kedua desain terhadap skenario <em>station blackout</em> (hilangnya seluruh daya listrik AC) dan ketersediaan operator selama $72$ jam pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tangki penyimpanan air pengisian ulang dalam pengungkung (IRWST) pada AP1000 berisi sekitar $2000\text{ m}^3$ air berboron di elevasi tinggi sehingga tetap mengalir masuk membanjiri teras oleh gravitasi begitu tekanan primer diturunkan. Latihan: Sebutkan satu keuntungan dan satu tantangan rekayasa dari penggunaan <em>core catcher</em> pada EPR dibandingkan retensi dalam bejana (IVR) pada AP1000.</p>
  <h4>Batas Cakupan</h4><p>Rincian analisis kecelakaan parah terpadu dikaji khusus pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 sebelum beralih ke desain pembanding satu-siklus BWR di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap keselamatan pasif berarti tidak ada pompa atau katup sama sekali; desain pasif tetap memakai katup fail-safe satu kali pemicu untuk menginisiasi aliran gravitasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Reaktor Air Mendidih (BWR): Fisika Dua Fasa dan Kontrol</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas karakteristik khas BWR yang membolehkan air mendidih langsung di dalam bejana reaktor untuk menggerakkan turbin secara langsung beserta cara pengendaliannya dari bawah teras.</p>
  <details>
  <summary><h3>A. Siklus langsung satu loop dan kondisi tekanan BWR</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan penyederhanaan mekanis BWR (tanpa steam generator dan pressurizer) beserta konsekuensi radiologis turbin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan tekanan operasi ($7{,}2$ MPa), suhu jenuh ($288^\circ$C), dan komponen dalam bejana BWR terhadap PWR.</p>
  <h4>Poin bahasan</h4><p>Air mendidih langsung di teras pada $7{,}2$ MPa menghasilkan uap jenuh ($\sim 13\%–14\%$ kualitas uap di puncak teras); pemisah uap (<em>steam separator</em>) dan pengering (<em>steam dryer</em>) di atas teras; efisiensi siklus termal sedikit lebih baik ($\sim 33\%–34\%$); ketiadaan pressurizer dan steam generator menurunkan biaya modal loop primer (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan operasi $7{,}2$ MPa; suhu jenuh $288^\circ$C; kualitas uap keluaran teras $x \approx 0{,}14$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung aliran uap: dari daya termal $P_{\text{th}}$ dan entalpi penguapan $h_{fg}(7{,}2\text{ MPa}) \approx 1480$ kJ/kg (plus subcooling masuk), estimasi laju massa uap kering $\dot{m}_v = P_{\text{th}} / (h_g - h_{\text{in}})$ (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: BWR berdaya $3000$ MWt dengan $h_g - h_{\text{in}} \approx 1560$ kJ/kg menghasilkan uap ke turbin sekitar $\dot{m}_v = 3{,}0\times 10^9 / 1{,}56\times 10^6 \approx 1923$ kg/s. Dengan kualitas $14\%$, laju aliran cairan-uap total melintasi teras mencapai $\sim 13.700$ kg/s. Latihan: Jelaskan mengapa ukuran bejana tekan BWR lebih besar (tinggi $\sim 22$ m) daripada PWR berdaya sama.</p>
  <h4>Batas Cakupan</h4><p>Aspek perisai turbin akibat $^{16}\text{N}$ mengikuti ulasan Subbab 5.E.</p>
  <h4>Keterkaitan</h4><p>Membandingkan langsung terhadap arsitektur dua-loop PWR di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh air yang melewati teras BWR berubah 100% menjadi uap di satu lintasan; hampir 86% tetap cair dan disirkulasikan ulang.</p>
  </details>
  <details>
  <summary><h3>B. Fraksi void aksial dan perataan fluks oleh batang kendali bawah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa BWR wajib memasukkan batang kendali berbentuk salib (cruciform) dari bawah bejana alih-alih dari atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dua alasan fisis mengapa BWR memasukkan batang kendali dari bawah teras.</p>
  <h4>Poin bahasan</h4><p>Alasan 1: bagian atas bejana sudah dipenuhi pemisah dan pengering uap; Alasan 2: fraksi void tinggi di separuh atas teras menekan moderasi sehingga profil daya cenderung bergeser ke bawah: memasukkan batang kendali dari bawah langsung mengimbangi dan meratakan profil fluks aksial; mekanisme penggerak hidrolik mengatasi gravitasi saat scram (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk batang kendali: bilah silang (cruciform) berisi tabung $\text{B}_4\text{C}$; fraksi void puncak $\alpha \approx 0{,}65–0{,}75$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analisis profil aksial: bandingkan distribusi daya tanpa batang kendali (puncak di bawah) dengan saat batang dimasukkan sebagian dari bawah (profil lebih simetris).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika fraksi void di puncak teras mencapai $70\%$, kerapatan air efektif hanya $30\%$ dari cair jenuh, sehingga kemampuan moderasi di puncak jauh lebih lemah daripada di dasar teras ($0\%$ void). Latihan: Sebutkan satu risiko desain dari penempatan penetrasi mekanisme penggerak batang kendali di dasar bejana tekan.</p>
  <h4>Batas Cakupan</h4><p>Rincian desain jet pump resirkulasi BWR dibahas di Subbab 9.C.</p>
  <h4>Keterkaitan</h4><p>Menggunakan konsep koefisien void Subbab 6.C untuk menjelaskan arsitektur nyata BWR.</p>
  <h4>Kesalahan umum</h4><p>Menganggap memasukkan batang kendali dari bawah mengurangi keamanan scram karena melawan gravitasi; BWR memakai akumulator nitrogen bertekanan tinggi khusus untuk scram cepat.</p>
  </details>
  <details>
  <summary><h3>C. Pengendalian daya dengan laju aliran resirkulasi</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan fitur operasional unik BWR yang memungkinkan penyesuaian daya cepat hanya dengan mengubah kecepatan pompa resirkulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan rantai sebab-akibat peningkatan laju aliran air terhadap fraksi void, moderasi, dan keluaran daya BWR.</p>
  <h4>Poin bahasan</h4><p>Peningkatan kecepatan pompa resirkulasi $\to$ gelembung uap tersapu lebih cepat ke atas $\to$ fraksi void rata-rata turun $\to$ rapat massa moderator naik $\to$ reaktivitas naik sementara $\to$ daya meningkat hingga void kembali seimbang; kemampuan <em>load following</em> halus tanpa mengubah posisi batang kendali maupun asam borat (Shultis &amp; Faw, 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang kendali aliran: umumnya mampu mengatur daya $65\%–100\%$ secara otomatis tanpa menyentuh batang kendali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur penalaran umpan balik: $\dot{m} \uparrow \implies \alpha \downarrow \implies \rho_m \uparrow \implies k_{\text{eff}} &gt; 1 \implies P \uparrow \implies \alpha \uparrow$ hingga kondisi kritis baru tercapai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Operator meningkatkan laju aliran inti dari $80\%$ ke $100\%$ untuk menaikkan daya listrik dari $850$ MWe ke $1000$ MWe saat beban puncak sore hari. Karena tidak ada asam borat di BWR, responsnya jauh lebih cepat dan tidak memproduksi limbah cair encer. Latihan: Jelaskan apa yang terjadi bila pompa resirkulasi tiba-tiba padam (recirculation pump trip) pada daya penuh.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup diagram kurva operasi peta daya-aliran (power-to-flow map) secara rinci untuk pelatihan operator.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan koefisien void negatif Bab 6 dengan strategi kendali nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan laju aliran pendingin di BWR selalu menurunkan daya karena lebih dingin; justru menyapu gelembung uap sehingga moderasi meningkat dan daya NAIK.</p>
  </details>
  <details>
  <summary><h3>D. Pengungkung tekan-rendah (pressure suppression) Mark I–III</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep kolam peredam tekanan uap (suppression pool / torus) yang menjadi ciri khas keselamatan BWR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kapasitas serapan panas kolam suppression pool jika terjadi pelepasan uap akibat kebocoran pipa primer.</p>
  <h4>Poin bahasan</h4><p>Bejana pengungkung BWR umumnya lebih kecil dari PWR karena dilengkapi kolam air dingin raksasa (<em>wetwell</em>) untuk mengembunkan uap yang terlepas saat LOCA sehingga lonjakan tekanan tetap rendah; evolusi desain Mark I (torus), Mark II, Mark III; catatan pelajaran sistem pendingin pasif dan ventilasi pengungkung pasca-Fukushima (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Volume air suppression pool tipikal $V_{\text{pool}} \approx 3500–4000\text{ m}^3$; kalor jenis air $4186$ J kg$^{-1}$ K$^{-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah estimasi kenaikan suhu kolam: $Q_{\text{serap}} = m_{\text{uap}} h_{fg} = m_{\text{pool}} c_p \Delta T_{\text{pool}}$ (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kolam berisi $3800\text{ m}^3$ air ($3{,}8\times 10^6$ kg) pada $30^\circ$C menyerap uap $100$ ton ($10^5$ kg) dengan entalpi pengembunan $2200$ kJ/kg ($Q = 2{,}2\times 10^{11}$ J). Kenaikan suhu kolam $\Delta T = \frac{2{,}2\times 10^{11}}{(3{,}8\times 10^6)(4186)} \approx 13{,}8$ K (menjadi $43{,}8^\circ$C). Latihan: Hitung massa uap maksimum yang dapat diembunkan jika batas kenaikan suhu kolam adalah $50$ K.</p>
  <h4>Batas Cakupan</h4><p>Skenario kecelakaan Fukushima Daiichi tidak dirinci secara naratif panjang di sini (hanya pelajaran desain teknis yang diringkas di Bab 15).</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan keselamatan struktural terhadap pengungkung kering besar PWR di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira suppression pool berfungsi memadamkan reaksi fisi secara neutronik; fungsi utamanya adalah meredam tekanan uap secara termodinamik.</p>
  </details>
  <details>
  <summary><h3>E. Evolusi BWR lanjut: ABWR dan ESBWR</h3></summary>
  <p><strong>Catatan:</strong> Meninjau penyempurnaan BWR modern melalui pompa internal bejana (RIP) dan sirkulasi alami pasif tanpa pompa resirkulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan penghapusan pipa resirkulasi eksternal pada ABWR dan penerapan konveksi alami murni pada ESBWR.</p>
  <h4>Poin bahasan</h4><p>ABWR (Advanced BWR): mengganti pipa resirkulasi luar dengan $10$ pompa internal langsung di dalam bejana (mengurangi risiko LOCA pipa besar); ESBWR (Economic Simplified BWR): menghapus seluruh pompa resirkulasi, mengandalkan konveksi alami sepenuhnya dengan cerobong tinggi (chimney) dan sistem pendinginan pasif 72 jam (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Tinggi bejana ESBWR $\sim 27{,}6$ m untuk menciptakan beda tekanan hidrostatik sirkulasi alami.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi keselamatan: identifikasi penghilangan titik kegagalan pipa eksternal diameter besar sebagai cara memangkas probabilitas LOCA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan mengandalkan tinggi kolom cerobong uap sekitar $6{,}5$ m di atas teras, beda densitas campuran uap-air terhadap cairan turunannya cukup menggerakkan aliran konveksi alami penuh pada daya $\sim 4500$ MWt di ESBWR. Latihan: Sebutkan satu keuntungan pemeliharaan dan satu tantangan struktur akibat penggunaan bejana tekan setinggi hampir $28$ m.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau prinsip fisis rekayasa tanpa membahas jadwal lisensi komersial negara tertentu.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 sebelum mengulas reaktor air berat bertekanan CANDU di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira BWR modern tetap memakai banyak pipa resirkulasi eksternal berukuran besar di bawah teras seperti desain generasi awal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Reaktor Air Berat Bertekanan (CANDU)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas arsitektur khas reaktor air berat bertekanan asal Kanada yang menggunakan tabung tekan horizontal, moderator bertekanan rendah terpisah, uranium alam, dan pengisian bahan bakar daring tanpa mematikan reaktor.</p>
  <details>
  <summary><h3>A. Arsitektur tangki calandria dan pemisahan moderator dari pendingin</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan teknis memisahkan moderator air berat dingin bertekanan rendah dari pendingin air berat panas bertekanan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan tekanan dan suhu antara sistem moderator calandria dengan saluran pendingin tabung tekan pada CANDU.</p>
  <h4>Poin bahasan</h4><p>Tangki silinder horizontal <em>calandria</em> berisi $\text{D}_2\text{O}$ dingin ($\sim 70^\circ$C, tekanan atmosfer); ratusan tabung tekan (<em>pressure tubes</em>) bertekanan $\sim 10$ MPa menembus calandria berisi pendingin $\text{D}_2\text{O}$ ($267^\circ\text{C} \to 310^\circ$C) dan bundel bahan bakar; ketiadaan bejana tekan baja raksasa tunggal (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan moderator $\sim 0{,}1$ MPa; tekanan saluran pendingin $\sim 10$ MPa; jumlah saluran tipikal CANDU-6: $380$ saluran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbandingan arsitektur: identifikasi beban mekanik (tabung kecil berdiameter $\sim 10$ cm jauh lebih mudah dibuat dibanding bejana RPV berdinding baja tebal $&gt;20$ cm) (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tabung tekan zirkonium-niobium ($\text{Zr}-2{,}5\%\text{Nb}$) berdiameter dalam $10{,}3$ cm dan tebal dinding $4{,}2$ mm mampu menahan tekanan $10$ MPa sesuai rumus tegangan hoop $\sigma = Pr/t \approx \frac{10(51{,}5)}{4{,}2} \approx 123$ MPa. Latihan: Hitung tebal dinding minimum jika tegangan izin material dibatasi $150$ MPa pada tekanan yang sama.</p>
  <h4>Batas Cakupan</h4><p>Aspek manufaktur pengelasan tabung zirkonium-niobium berada di ranah Teknik Mesin/Material.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan sifat neutronik unggul air berat dari Subbab 3.B ke dalam desain pembangkit nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengira moderator $\text{D}_2\text{O}$ di dalam calandria CANDU berada pada tekanan $10$ MPa yang sama dengan pendingin.</p>
  </details>
  <details>
  <summary><h3>B. Pengisian bahan bakar daring (online refueling) dan bundel 37 elemen</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana CANDU mampu mengganti bahan bakar setiap hari pada daya penuh $100\%$ tanpa mematikan reaktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rata-rata jumlah bundel uranium alam yang diganti per hari dan menjelaskan mengapa CANDU mampu beroperasi dengan reaktivitas berlebih sangat kecil.</p>
  <h4>Poin bahasan</h4><p>Bundel pendek ($50$ cm) terdiri atas $37$ elemen $\text{UO}_2$ alam ($0{,}72\%$ $^{235}\text{U}$); dua mesin pengisi (<em>fueling machine</em>) mengapit ujung saluran berlawanan pada tekanan kerja penuh; keuntungan besar: faktor kapasitas amat tinggi dan cadangan reaktivitas berlebih sangat kecil (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Massa uranium per bundel $\sim 19$ kg U; burnup buangan uranium alam tipikal $\sim 7{,}5$ GWd/MTU.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung penggantian harian: bagi daya termal $P_{\text{th}}$ (GWt) dengan burnup buangan ($7{,}5$ GWd/MTU) untuk memperoleh massa uranium harian, lalu bagi dengan massa uranium per bundel (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: CANDU-6 berdaya $2{,}06$ GWt ($700$ MWe) dengan burnup $7{,}5$ GWd/MTU membutuhkan $\dot{m} = 2{,}06 / 7{,}5 \approx 0{,}275$ ton U/hari ($275$ kg/hari). Karena tiap bundel memuat $\sim 19$ kg U, maka sekitar $14–15$ bundel diganti setiap hari pada operasi penuh. Latihan: Hitung jumlah bundel harian untuk unit CANDU berdaya $2{,}65$ GWt dengan burnup $8{,}0$ GWd/MTU.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup logistik penyimpanan kolam bahan bakar bekas jangka panjang (Buku 19).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan konsekuensi operasional langsung dari pemakaian uranium alam tanpa fasilitas pengayaan.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan burnup CANDU ($7{,}5$ GWd/MTU) dengan PWR ($45$ GWd/MTU) secara mentah tanpa memperhitungkan bahwa CANDU tidak membiayai pengayaan $^{235}\text{U}$.</p>
  </details>
  <details>
  <summary><h3>C. Kendali reaktivitas CANDU dan sistem pemadaman ganda independen</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mengapa seluruh batang kendali dan injeksi racun CANDU dapat bekerja di dalam calandria bertekanan atmosfer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan dua sistem shutdown independen pada CANDU (SDS1 dan SDS2) beserta keunggulannya.</p>
  <h4>Poin bahasan</h4><p>Pemisahan moderator dingin bertekanan rendah memudahkan penyisipan perangkat kendali tanpa segel tekanan tinggi; SDS1: batang penyerap kadmium yang jatuh oleh gravitasi ke calandria; SDS2: injeksi cepat larutan gadolinium nitrat bertekanan helium langsung ke moderator; kendali daya halus dengan kompartemen air ringan cair (<em>liquid zone controllers</em>) (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Dua sistem pemadaman cepat independen: SDS1 (Cd drop) dan SDS2 (injeksi $\text{Gd(NO}_3)_3$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi keselamatan: pastikan masing-masing sistem SDS1 maupun SDS2 secara mandiri mampu memadamkan teras ke kondisi subkritis penuh dalam waktu $&lt; 2$ detik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Keberadaan SDS2 (injeksi gadolinium cair) memberi diversitas mekanisme total: apabila seluruh mekanisme mekanis SDS1 gagal akibat gempa hebat, injeksi fluida pasif bertekanan helium tetap dapat menghentikan reaksi berantai. Latihan: Jelaskan mengapa desain <em>liquid zone controller</em> memakai air ringan ($\text{H}_2\text{O}$) sebagai absorber di dalam moderator air berat ($\text{D}_2\text{O}$).</p>
  <h4>Batas Cakupan</h4><p>Rincian jaringan pipa solenoid SDS2 tidak dirinci secara mekanis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi prinsip pertahanan berlapis dan sistem scram dari Subbab 7.E.</p>
  <h4>Kesalahan umum</h4><p>Mengira reaktor CANDU tidak memiliki sistem kendali cepat karena memakai moderator air berat bervolume besar.</p>
  </details>
  <details>
  <summary><h3>D. Koefisien void positif terbatas pada CANDU dan pengelolaannya</h3></summary>
  <p><strong>Catatan:</strong> Membahas secara objektif mengapa hilangnya pendingin di dalam saluran tekan CANDU memberi sedikit efek reaktivitas positif dan bagaimana desain mengatasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan fisis koefisien void positif CANDU serta faktor peredam yang membuatnya jauh lebih mudah ditangani dibandingkan RBMK.</p>
  <h4>Poin bahasan</h4><p>Karena moderator utama berada di calandria (terpisah dari pendingin di dalam saluran), pendidihan pendingin tidak menghentikan moderasi tetapi sedikit mengurangi serapan parasit di dalam saluran sehingga $\alpha_v &gt; 0$ (tipikal $+10$ hingga $+15$ pcm/\% void); mitigasi: pemisahan dua loop hidrolik terpisah (<em>figure-of-eight</em>), waktu hidup neutron lebih panjang ($\sim 1$ ms berkat $\text{D}_2\text{O}$), dan dua sistem shutdown cepat SDS1/SDS2 (Shultis &amp; Faw, 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu hidup neutron segera $\text{D}_2\text{O}$: $l_p \sim 10^{-3}$ s ($10$ kali lebih lambat daripada PWR).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah bandingkan keselamatan transien: evaluasi konstanta waktu lonjakan daya saat terjadi void lokal dengan mempertimbangkan $l_p$ panjang dan respons cepat SDS1/SDS2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika separuh saluran pendingin kehilangan air secara cepat, dua loop terpisah pada CANDU membatasi separuh teras yang terpengaruh, sementara sistem SDS1/SDS2 menyuntikkan ribuan pcm reaktivitas negatif dalam waktu kurang dari $2$ detik: jauh lebih cepat dibandingkan konstanta waktu pemanasan parah. Latihan: Sebutkan dua perbedaan kritis antara koefisien void CANDU dan koefisien void RBMK (Bab 11).</p>
  <h4>Batas Cakupan</h4><p>Detail pemodelan kode termohidraulik LOCA besar dibahas pada analisis lanjutan keselamatan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan langsung yang tajam dengan arsitektur RBMK pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan semua reaktor berkoefisien void positif sebagai identik tingkat risikonya tanpa meninjau keberadaan pengungkung, waktu hidup neutron, dan kecepatan SDS1/SDS2.</p>
  </details>
  <details>
  <summary><h3>E. Fleksibilitas bahan bakar dan pengelolaan tritium pada CANDU</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji keunggulan neutronik CANDU dalam membakar bahan bakar alternatif (DU, thorium, bahan bakar bekas PWR) serta tantangan tritium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan konsep siklus DUPIC (daur ulang langsung bahan bakar bekas PWR ke CANDU) dan alasan terbentuknya tritium di $\text{D}_2\text{O}$.</p>
  <h4>Poin bahasan</h4><p>Ekonomi neutron $\text{D}_2\text{O}$ memungkinkan pemanfaatan bahan bakar bekas PWR yang masih menyimpan $\sim 1{,}5\%$ isotop fisil ($^{235}\text{U} + ^{239}\text{Pu}$) tanpa reprocessing kimia penuh (siklus DUPIC); pembentukan tritium $^{2}\text{H}(n,\gamma)^{3}\text{H}$ membutuhkan fasilitas penyingkiran tritium (<em>Tritium Removal Facility</em>) (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Kandungan fisil bahan bakar bekas PWR $\sim 1{,}4\%–1{,}6\%$; waktu paruh $^{3}\text{H}$: $12{,}32$ tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung penghematan: bandingkan konsumsi uranium alam baru pada siklus terbuka PWR vs pemanfaatan lanjutan sisa fisil PWR di CANDU.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu ton bahan bakar bekas PWR yang diturunkan burnupnya di reaktor air ringan masih memiliki energi potensial cukup untuk menghasilkan tambahan $\sim 15$ GWd/MTU bila difabrikasi ulang menjadi bundel CANDU. Latihan: Jelaskan mengapa produksi tritium di CANDU jauh lebih tinggi dibandingkan di PWR biasa.</p>
  <h4>Batas Cakupan</h4><p>Proses kimia ekstraksi tritium secara rinci berada di ranah Teknik Kimia/Proteksi Radiasi (Buku 23).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dengan jembatan ke siklus bahan bakar alternatif (Buku 19).</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh tritium di alam atau di reaktor berasal dari fisi terner; di CANDU sumber terbesarnya adalah aktivasi neutron pada deuterium.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Reaktor Kanal Berpendingin Air dan Moderator Grafit (RBMK)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji secara objektif fisika teras reaktor RBMK (<em>Reaktor Bolshoy Moshchnosti Kanalny</em>), menjelaskan penyebab teknis ketidakstabilannya pada daya rendah, serta reformasi desain yang diterapkan pasca-1986.</p>
  <details>
  <summary><h3>A. Tata letak blok grafit besar dan saluran tekan vertikal</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan rekayasa awal pemilihan teras grafit besar dengan lebih dari 1600 saluran bahan bakar vertikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan dimensi teras RBMK-1000 terhadap PWR dan menjelaskan fungsi dual-mode pengisian bahan bakar daringnya.</p>
  <h4>Poin bahasan</h4><p>Teras silinder raksasa (diameter $\sim 11{,}8$ m, tinggi aktif $\sim 7$ m) tersusun dari balok grafit yang dilalui $1661$ saluran tekan vertikal pendingin air ringan mendidih; mampu beroperasi dengan pengayaan amat rendah ($\sim 1{,}8\%–2{,}4\%$ $^{235}\text{U}$); pengisian bahan bakar daring seperti CANDU (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Daya termal RBMK-1000: $3200$ MWt ($1000$ MWe); suhu grafit operasi $\sim 500–700^\circ$C; tekanan uap $\sim 6{,}9$ MPa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis geometris: hitung volume teras silinder RBMK dan bandingkan densitas daya rata-ratanya terhadap PWR $3200$ MWt.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Volume teras RBMK-1000 adalah $V = \pi (5{,}9)^2 (7) \approx 765\text{ m}^3$, menghasilkan densitas daya hanya $3200 / 765 \approx 4{,}2\text{ MWt/m}^3$ (sekitar $1/24$ dari densitas daya PWR). Ukuran raksasa ini membuat pengungkung penuh bertekanan (full containment) secara tradisional tidak dibangun pada unit awal. Latihan: Jelaskan konsekuensi neutronik dari ukuran teras yang jauh lebih besar daripada panjang migrasi neutron.</p>
  <h4>Batas Cakupan</h4><p>Fokus murni pada fisika reaktor; aspek historis dan dampak lingkungan lintas batas dibahas pada bidang Ilmu Lingkungan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan kritis terhadap desain PWR (Bab 8) dan CANDU (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Menganggap densitas daya rendah pada RBMK otomatis menjamin reaktor tersebut lebih aman dari lonjakan daya cepat; justru ukuran besar membuat bagian teras saling terlepas (decoupled) secara neutronik.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme koefisien void positif besar pada RBMK</h3></summary>
  <p><strong>Catatan:</strong> Menerangkan secara jernih mengapa penguapan air pendingin di dalam saluran RBMK langsung memicu lonjakan reaktivitas positif tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung efek hilangnya air terhadap neraca enam faktor ($f$ naik drastis sementara $p$ tetap tinggi karena grafit).</p>
  <h4>Poin bahasan</h4><p>Pada RBMK, $90\%$ moderasi berasal dari grafit padat; air ringan di dalam saluran terutama berperan sebagai pendingin dan <em>penyerap</em> neutron parasit. Saat air berubah menjadi uap (void), serapan parasit lenyap ($f$ melonjak tajam) sementara moderasi grafit tetap utuh ($p$ nyaris tak turun) $\implies$ koefisien void positif sangat besar (awal desain mencapai $+4{,}7\,\$$ saat seluruh air hilang!) (Shultis &amp; Faw, 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien void awal desain RBMK: $\alpha_v \approx +20$ hingga $+30$ pcm/\% void (diperbaiki pasca-1986 menjadi $&lt; 1\,\$$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah bandingkan: periksa kontribusi perubahan faktor $f$ vs $p$ saat kerapatan air turun $50\%$ pada RBMK dibandingkan pada PWR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika sebuah saluran RBMK mengalami pendidihan cepat dari $0\%$ ke $50\%$ void saat koefisien void bernilai $+25$ pcm/\% void, reaktivitas lokal melonjak $+1250$ pcm (hampir $+2\,\$$ untuk bahan bakar terbakar rendah!). Kondisi ini mendorong teras menuju lonjakan prompt-critical bila tak tertahan. Latihan: Jelaskan mengapa kenaikan pengayaan uranium pada RBMK pasca-1986 berhasil menurunkan koefisien void positif.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan termohidraulik dua fasa transien detik-per-detik secara CFD.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan contoh paling dramatis dari pentingnya koefisien umpan balik negatif Subbab 6.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira kehilangan air di dalam saluran RBMK akan memadamkan reaksi fisi seperti di PWR/BWR.</p>
  </details>
  <details>
  <summary><h3>C. Cacat desain ujung grafit (displacer) pada batang kendali awal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fenomena <em>positive scram effect</em> ketika ujung batang kendali berbahan grafit justru menambah reaktivitas saat pertama kali dimasukkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar sketsa urutan penggantian kolom air oleh ujung grafit saat batang kendali ditarik penuh lalu ditekan masuk.</p>
  <h4>Poin bahasan</h4><p>Pada desain awal RBMK, bagian bawah batang kendali memiliki perpanjangan grafit (<em>displacer</em>) sepanjang $4{,}5$ m untuk mencegah air mengisi lubang saluran saat batang ditarik penuh; akibatnya, saat batang ditarik penuh, bagian terbawah $1{,}25$ m tetap terisi air; detik pertama tombol scram ditekan, grafit turun mengusir air penyerap itu dan justru menyisipkan reaktivitas <strong>positif</strong> sesaat di dasar teras (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan jatuh batang kendali awal RBMK: $\sim 18–20$ detik (sangat lambat dibanding PWR $1–2$ detik!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur sebab-akibat <em>positive scram</em>: batang ditarik penuh $\to$ kolom air $1{,}25$ m di dasar $\to$ scram ditekan $\to$ grafit mengusir air $\to$ lonjakan daya lokal di bawah teras.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bandingkan waktu penyisipan penuh batang kendali awal RBMK ($\sim 18$ s) dengan PWR ($\sim 2$ s). Pada transien daya yang berlipat setiap $&lt;1$ detik, keterlambatan $18$ detik membuat sistem proteksi terlambat meredam lonjakan. Latihan: Jelaskan dua perubahan mekanis pada batang kendali RBMK pasca-1986 yang menghilangkan efek <em>positive scram</em>.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau aspek desain mekanis batang kendali dan dinamika neutroniknya.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan kecepatan scram Subbab 7.E dengan cacat desain nyata.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penambahan grafit di ujung batang kendali selalu menghemat neutron tanpa risiko keselamatan pada kondisi transient tertentu.</p>
  </details>
  <details>
  <summary><h3>D. Ketidakstabilan daya rendah dan cadangan reaktivitas operasional (ORM)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa operasi RBMK pada daya di bawah $20\%$ menjadi sangat rentan terhadap osilasi xenon dan lonjakan daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi <em>Operating Reactivity Margin</em> (ORM) dan bahaya menarik terlalu banyak batang kendali untuk melawan racun xenon.</p>
  <h4>Poin bahasan</h4><p>Pada daya rendah, koefisien void positif menjadi paling besar sementara koefisien Doppler melemah; penumpukan $^{135}\text{Xe}$ mendorong operator menarik hampir seluruh batang kendali keluar teras (melanggar batas minimum ORM $\ge 30$ batang efektif); begitu batang ditarik melewati ambang, tidak tersisa lagi reaktivitas negatif cepat untuk menahan transien (Shultis &amp; Faw, 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas minimum ORM RBMK-1000: minimal $30$ batang kendali efektif (diubah menjadi lebih ketat pasca-1986).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist stabilitas operasi: (1) pastikan daya di atas batas stabilitas minimum; (2) periksa ORM selalu di atas batas teknis; (3) pastikan margin pendidihan saluran masuk aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika nilai satu batang efektif rata-rata $50$ pcm, menurunkan jumlah batang di dalam teras dari $30$ menjadi $6$ memangkas cadangan reaktivitas negatif yang langsung tersedia dari $1500$ pcm menjadi hanya $300$ pcm: tidak cukup mengimbangi lonjakan void kecil sekalipun. Latihan: Mengapa daya rendah pada RBMK jauh lebih tidak stabil dibandingkan daya penuh $100\%$?</p>
  <h4>Batas Cakupan</h4><p>Protokol manajemen ruang kendali tidak dibahas sebagai studi psikologi organisasi (di luar Bidang 03 Fisika).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan keracunan xenon Subbab 6.D dengan kesalahan operasional kontrol Subbab 7.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira reaktor nuklir selalu paling aman saat dijalankan pada daya serendah mungkin ($5\%–10\%$).</p>
  </details>
  <details>
  <summary><h3>E. Modifikasi teknis RBMK pasca-1986</h3></summary>
  <p><strong>Catatan:</strong> Merangkum perbaikan rekayasa utama yang membuat unit RBMK yang masih beroperasi dapat dijalankan dengan margin keselamatan jauh lebih baik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merinci empat perbaikan fisik utama RBMK pasca-1986 beserta dampak masing-masing pada koefisien void dan waktu scram.</p>
  <h4>Poin bahasan</h4><p>Empat perbaikan utama: (1) penambahan absorber tetap ($80$ batang) dan penaikan pengayaan bahan bakar dari $2{,}0\%$ ke $2{,}4\%$–$2{,}8\%$ (menekan $\alpha_v$ turun drastis); (2) pemangkasan waktu scram dari $18$ s menjadi $12$ s plus sistem <em>fast scram</em> $2{,}5$ s; (3) eliminasi kolom air di bawah ujung grafit (memperpanjang batang absorber); (4) pembatasan ketat ORM dan larangan operasi stabil di bawah $700$ MWt (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengayaan baru: $2{,}4\%–2{,}8\%$ $^{235}\text{U}$; waktu <em>fast scram</em>: $2{,}5$ s; batas minimum ORM dinaikkan ke $43–45$ batang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi modifikasi: petakan setiap kelemahan (Subbab 11.B–11.D) ke modifikasi yang secara langsung menutup akar fisiknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan menaikkan pengayaan bahan bakar ke $2{,}8\%$ dan menambah $80$ absorber tetap, fraksi neutron yang terserap oleh air pendingin relatif terhadap bahan bakar turun tajam, sehingga kehilangan air tidak lagi memicu lonjakan reaktivitas besar. Latihan: Pilih modifikasi mana yang paling efektif mengatasi <em>positive scram</em> dan jelaskan alasannya.</p>
  <h4>Batas Cakupan</h4><p>Status penutupan/jadwal decommissioning unit RBMK modern diringkas pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 sebelum beralih ke desain pendingin gas dan logam cair di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyangka perbaikan RBMK pasca-1986 hanya berupa prosedur administratif; faktanya perbaikan meliputi modifikasi fisik teras, pengayaan, dan sistem scram.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Reaktor Berpendingin Gas dan Logam Cair (HTGR dan SFR)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas wawasan melampaui reaktor berpendingin air dengan memperkenalkan reaktor suhu tinggi berpendingin helium (HTGR) dan reaktor cepat berpendingin natrium cair (SFR).</p>
  <details>
  <summary><h3>A. Reaktor suhu tinggi berpendingin gas (HTGR) dan bahan bakar TRISO</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana partikel bahan bakar mikro TRISO berlapis keramik tahan suhu hingga $&gt;1600^\circ$C tanpa meleleh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan fungsi keempat lapisan penyalut partikel TRISO dan keunggulan helium sebagai pendingin inert.</p>
  <h4>Poin bahasan</h4><p>Partikel TRISO (diameter $\sim 1$ mm): kernel bahan bakar $\text{UCO/UO}_2$, buffer karbon berpori, lapisan PyC dalam, lapisan penghalang SiC keras, dan PyC luar; pendingin helium (inert kimiawi, $\sigma_a \approx 0$, tidak berubah fasa); suhu keluaran $750^\circ–950^\circ$C cocok untuk kogenerasi hidrogen dan panas industri (Shultis &amp; Faw, 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu operasi helium keluaran $750–950^\circ$C; batas ketahanan produk fisi TRISO $\sim 1600^\circ$C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis termal: bandingkan efisiensi termal siklus Brayton helium ($\sim 45\%–48\%$) dengan siklus Rankine PWR ($\sim 33\%$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan suhu keluaran $850^\circ$C ($1123$ K) dan suhu buang $35^\circ$C ($308$ K), batas efisiensi Carnot HTGR mencapai $1 - 308/1123 \approx 72{,}6\%$, jauh melampaui PWR ($1 - 308/598 \approx 48{,}5\%$). Latihan: Sebutkan dua keunggulan helium dibanding $\text{CO}_2$ sebagai pendingin reaktor grafit suhu tinggi.</p>
  <h4>Batas Cakupan</h4><p>Rincian fabrikasi pengendapan uap kimia (CVD) lapisan SiC dibahas di Teknik Material.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemakaian grafit suhu tinggi dari Subbab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira kehilangan pendingin helium pada HTGR memicu pelelehan bahan bakar instan; densitas daya rendah ($3–6\text{ MWt/m}^3$) dan kapasitas panas grafit raksasa menjaga suhu tetap di bawah batas kegagalan TRISO.</p>
  </details>
  <details>
  <summary><h3>B. Reaktor tipe *pebble bed* vs *prismatic block*</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua konfigurasi geometri teras HTGR dalam hal pengisian bahan bakar dan manajemen aliran pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan keunggulan pengisian kontinu <em>pebble bed</em> dari keseragaman distribusi aliran <em>prismatic block</em>.</p>
  <h4>Poin bahasan</h4><p><em>Pebble Bed</em> (PMR/HTR-PM): ratusan ribu bola grafit berdiameter $6$ cm berisi ribuan TRISO yang bersirkulasi kontinu dari atas ke bawah; <em>Prismatic Block</em>: balok grafit heksagonal stasioner dengan kanal bahan bakar dan kanal gas terpisah (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Diameter bola pebble: $6$ cm; kapasitas satu pebble: $\sim 10.000–15.000$ partikel TRISO.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbandingan: uji kemudahan pengisian daring (<em>pebble bed</em> unggul), kendali prediksi hot-spot (<em>prismatic</em> unggul), dan potensi gesekan debu grafit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah reaktor <em>pebble bed</em> $250$ MWt memuat sekitar $420.000$ bola grafit di dalam bejana vertikal tinggi. Setiap hari beberapa ribu bola dikeluarkan dari bawah, diperiksa burnupnya, lalu dimasukkan kembali atau diganti bola baru tanpa memadamkan reaktor. Latihan: Sebutkan satu tantangan mekanis khusus dari sirkulasi bola grafit pada suhu tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain turbin gas helium secara mekanis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi studi kasus HTGR Subbab 12.A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bola pebble bed seluruhnya terbuat dari uranium padat; lebih dari 95% volumenya adalah grafit pelindung dan moderator.</p>
  </details>
  <details>
  <summary><h3>C. Fisika reaktor cepat: tanpa moderator dan pembiakan $^{239}\text{Pu}$</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa meniadakan moderator memungkinkan pemanfaatan lebih dari $99\%$ energi uranium alam melalui reaksi pembiakan (breeding).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rasio pembiakan (conversion/breeding ratio) dan menjelaskan mengapa $\eta$ untuk $^{239}\text{Pu}$ melampaui $2{,}5$ pada energi neutron cepat.</p>
  <h4>Poin bahasan</h4><p>Pada energi cepat ($\sim 0{,}1–1$ MeV), faktor reproduksi $\eta$ untuk $^{239}\text{Pu}$ naik drastis ke $\sim 2{,}4–2{,}7$ (jauh di atas $2{,}0$ yang dibutuhkan agar satu neutron meneruskan reaksi dan $&gt;1$ neutron mengubah $^{238}\text{U}$ menjadi $^{239}\text{Pu}$ baru); tanpa moderator; membutuhkan pengayaan fisil tinggi ($15\%–20\%$) karena $\sigma_f$ cepat jauh lebih kecil dari termal (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor reproduksi cepat $^{239}\text{Pu}$: $\eta \approx 2{,}5$; rasio pembiakan $BR = \frac{\text{laju produksi fisil}}{\text{laju konsumsi fisil}} &gt; 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah cek pembiakan: syarat minimum pembiakan adalah $\eta &gt; 2 + L_{\text{bocor}} + A_{\text{parasit}}$ (sekitar $\eta &gt; 2{,}2$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Reaktor cepat menghasilkan $1{,}2$ atom $^{239}\text{Pu}$ baru di selimut fertil $^{238}\text{U}$ untuk setiap $1{,}0$ atom fisil yang dikonsumsi di teras inti, sehingga $BR = 1{,}2$. Dengan daur ulang tertutup, pemanfaatan sumber daya uranium alam melompat dari $&lt;1\%$ menjadi $&gt;60\%$. Latihan: Mengapa $^{235}\text{U}$ kurang ideal dibandingkan $^{239}\text{Pu}$ untuk reaktor pembiak cepat?</p>
  <h4>Batas Cakupan</h4><p>Pemrosesan ulang kimia pirometalurgi bahan bakar cepat dibahas di Buku 19.</p>
  <h4>Keterkaitan</h4><p>Mengontraskan spektrum cepat terhadap seluruh reaktor termal Bab 8–11.</p>
  <h4>Kesalahan umum</h4><p>Mengira reaktor cepat berjalan jauh lebih 'berbahaya dan cepat meledak'; waktu hidup neutron segera memang pendek, namun laju kendali operasi normal tetap dikendalikan oleh neutron kasip.</p>
  </details>
  <details>
  <summary><h3>D. Natrium cair (SFR) sebagai pendingin: kelebihan termal dan risiko kimia</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji sifat luar biasa natrium cair dalam memindahkan panas berdensitas tinggi pada tekanan atmosfer serta kewaspadaan reaksi air-natrium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa SFR beroperasi pada tekanan mendekati atmosfer dan mengapa ia wajib memiliki tiga sirkuit (loop primer-sekunder-uap).</p>
  <h4>Poin bahasan</h4><p>Sifat natrium: titik didih amat tinggi ($883^\circ$C pada $1$ atm!), konduktivitas termal $\sim 100$ kali air, kapasitas moderasi sangat rendah ($A=23$); risiko kimia: bereaksi eksotermik hebat dengan air dan terbakar di udara; solusi: loop natrium antara (<em>intermediate sodium loop</em>) yang memisahkan natrium primer radioaktif ($^{24}\text{Na}$, $T_{1/2}=15$ jam) dari uap air turbin (Shultis &amp; Faw, 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Titik leleh Na: $98^\circ$C; titik didih Na: $883^\circ$C; waktu paruh $^{24}\text{Na}$: $15$ jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah bandingkan keselamatan tekanan: karena beroperasi pada $\sim 550^\circ$C dan tekanan atmosfer ($0{,}1$ MPa), margin ke titik didih mencapai $&gt;330$ K tanpa risiko semburan uap flash-boiling seperti LOCA PWR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dibandingkan PWR yang membutuhkan bejana tekan tebal bertekanan $15{,}5$ MPa untuk mencegah air mendidih pada $325^\circ$C, SFR tipe kolam (<em>pool-type</em>) menampung seluruh teras dan penukar panas primer di dalam tangki natrium cair bertekanan atmosfer pada suhu $550^\circ$C. Latihan: Mengapa sistem pemanas jejak listrik (<em>trace heating</em>) diperlukan di pipa natrium SFR saat reaktor padam lama?</p>
  <h4>Batas Cakupan</h4><p>Desain pompa elektromagnetik natrium dibahas pada bidang Teknik Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi spektrum fluida pendingin Bab 5 dengan logam cair.</p>
  <h4>Kesalahan umum</h4><p>Mengira kebocoran pipa natrium primer langsung menyebabkan peledakan nuklir; bahaya utamanya adalah kebakaran kimia natrium dan kehilangan fungsi perpindahan panas.</p>
  </details>
  <details>
  <summary><h3>E. Reaktor garam cair (MSR) dan pendingin timbal (LFR) sebagai pembanding</h3></summary>
  <p><strong>Catatan:</strong> Memberikan pengenalan ringkas dua konsep pendingin non-air canggih lain dalam keluarga Generasi IV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi perbedaan mendasar antara bahan bakar padat tradisional dengan bahan bakar cair terlarut pada MSR.</p>
  <h4>Poin bahasan</h4><p>MSR (Molten Salt Reactor): bahan bakar uranium/thorium dilarutkan dalam garam fluorida cair ($\text{LiF-BeF}_2$, <em>FLiBe</em>) pada tekanan atmosfer dan $650^\circ$C, dilengkapi tangki pembuangan pasif (<em>freeze plug</em>); LFR (Lead-cooled Fast Reactor): memakai timbal cair atau eutektik timbal-bismut yang inert terhadap air dan udara namun berat dan korosif (Shultis &amp; Faw, 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu kerja MSR $\sim 650–700^\circ$C; titik didih timbal $\sim 1749^\circ$C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbandingan: catat tekanan kerja, kompatibilitas terhadap air/udara, serta tantangan korosi material pipa pada suhu tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Fitur <em>freeze plug</em> di dasar tangki garam MSR adalah sumbat garam beku yang dijaga dingin oleh kipas listrik; jika listrik padam total, sumbat mencair secara pasif dan seluruh bahan bakar cair mengalir oleh gravitasi ke tangki pembuangan bawah tanah yang dirancang subkritis secara geometris. Latihan: Sebutkan satu keunggulan utama timbal cair dibanding natrium cair dari sisi keselamatan kimia.</p>
  <h4>Batas Cakupan</h4><p>Kinetika presisi bahan bakar cair yang bersirkulasi (prekursor neutron kasip ikut mengalir keluar teras) berada di ranah lanjut.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan menjadi jembatan alami menuju bahasan SMR di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua desain Generasi IV memakai bahan bakar pelet padat $\text{UO}_2$ berlapis zirkaloi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Small Modular Reactors (SMR) dan Konsep Desain Modern</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pergeseran paradigma dari reaktor gigawatt raksasa menuju reaktor modular kecil ($\le 300$ MWe) yang dipabrikasi massal dan menekankan keselamatan pasif berbasis fisika dasar.</p>
  <details>
  <summary><h3>A. Definisi SMR, skala daya, dan rasio luas-terhadap-volume</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan fisis dan logistik dari penurunan daya reaktor ke rentang $10–300$ MWe.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara geometris mengapa teras berdaya lebih kecil mempermudah pembuangan panas peluruhan secara pasif.</p>
  <h4>Poin bahasan</h4><p>Definisi IAEA: SMR berdaya $\le 300$ MWe per modul, dapat dirakit di pabrik dan dikirim via truk/kereta/tongkang; keunggulan rasio luas permukaan terhadap volume ($A/V \propto 1/R$) mempercepat pelepasan panas peluruhan tanpa pompa aktif (Shultis &amp; Faw, 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Daya tipikal SMR: $50–300$ MWe per modul; rasio $A/V = 3/R$ (bola).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung skalabilitas: jika jari-jari bejana turun separuh ($R_2 = 0{,}5 R_1$), rasio $A/V$ melonjak $2$ kali lipat sehingga laju pembuangan panas pasif per satuan volume naik dua kali lipat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah modul SMR $60$ MWe ($\sim 200$ MWt) memiliki panas peluruhan $1$ jam pasca-scram hanya $\sim 2{,}1$ MWt: dapat dengan mudah didinginkan oleh perendaman bejana di kolam air dingin raksasa menggunakan konduksi dan konveksi alami murni. Latihan: Bandingkan panas peluruhan $1$ jam pasca-scram modul SMR $200$ MWt terhadap satu unit PWR $3000$ MWt.</p>
  <h4>Batas Cakupan</h4><p>Analisis kelayakan finansial skala ekonomi pabrikasi massal dibahas sekilas tanpa permodelan ekonomi makro.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan prinsip panas peluruhan Subbab 5.D dengan skala desain modern.</p>
  <h4>Kesalahan umum</h4><p>Mengira SMR hanyalah PWR raksasa yang diperkecil tanpa perubahan arsitektur keselamatan.</p>
  </details>
  <details>
  <summary><h3>B. Reaktor air ringan integral (iPWR): menghilangkan pipa primer besar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan inovasi penyatuan steam generator, pressurizer, dan teras ke dalam satu bejana tekan tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa desain integral secara drastis menghilangkan risiko kecelakaan <em>large-break LOCA</em>.</p>
  <h4>Poin bahasan</h4><p>Pada iPWR (contoh: NuScale, BWRX-300 versi mendidih), tidak ada pipa hot leg/cold leg berdiameter besar yang keluar dari bejana tekan; seluruh pendinginan primer berlangsung secara sirkulasi alami internal di dalam bejana baja tunggal (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran diameter bejana iPWR tipikal $\sim 3–4{,}5$ m; tinggi $\sim 18–23$ m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit kecelakaan: periksa semua penetrasi pipa berdiameter besar di bawah elevasi puncak teras: semakin sedikit dan semakin kecil, semakin rendah laju kebocoran LOCA maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada PWR konvensional, terputusnya pipa cold leg berdiameter $75$ cm memicu pengurasan air teras dalam hitungan belasan detik. Pada iPWR, pipa terbesar yang menembus bejana hanya berukuran beberapa sentimeter (jalur kimia/pengukur) dan terletak di atas elevasi teras. Latihan: Sebutkan satu tantangan pemeliharaan dari menaruh steam generator di dalam bejana tekan utama.</p>
  <h4>Batas Cakupan</h4><p>Detail spesifikasi vendor komersial hanya dipakai sebagai ilustrasi arsitektur generik.</p>
  <h4>Keterkaitan</h4><p>Merupakan evolusi langsung arsitektur PWR Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penghilangan pipa eksternal berarti tidak ada lagi sistem darurat; katup pelepas dan penukar panas darurat pasif tetap dipasang di luar bejana.</p>
  </details>
  <details>
  <summary><h3>C. Kendali teras SMR tanpa asam borat (*boron-free core*)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan sebagian desain SMR berupaya menghilangkan asam borat terlarut dari pendingin primer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan manfaat keselamatan dan kesederhanaan operasi dari desain PWR tanpa boron terlarut.</p>
  <h4>Poin bahasan</h4><p>Dengan menghilangkan asam borat: koefisien suhu moderator $\alpha_m$ dijamin selalu sangat negatif sejak hari pertama siklus (BOC), risiko kecelakaan pengenceran boron (<em>boron dilution transient</em>) hilang total, korosi dan volume limbah cair berkurang; reaktivitas berlebih ditahan oleh burnable poison padat yang lebih tinggi serta batang kendali (Shultis &amp; Faw, 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengayaan SMR kerap sedikit lebih tinggi ($\sim 4{,}5\%–4{,}95\%$ LEU atau HALEU $5\%–20\%$) untuk memperpanjang siklus tanpa bongkar muat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi trade-off: bandingkan penyederhanaan sistem kimia CVCS terhadap tantangan perataan profil daya memakai batang kendali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tanpa asam borat, seorang operator SMR dapat memantau koefisien $\alpha_m$ yang tetap negatif kuat di kisaran $-40$ pcm/K sejak awal hingga akhir siklus, memperbesar margin stabilitas terhadap lonjakan daya. Latihan: Mengapa beberapa desain SMR canggih mengincar bahan bakar HALEU ($5\%–20\%$ $^{235}\text{U}$)?</p>
  <h4>Batas Cakupan</h4><p>Aspek keamanan non-proliferasi HALEU dibahas dalam ranah kebijakan nuklir dan Buku 19.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung pembahasan shim kimia Subbab 7.C dengan tren desain modern.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh SMR menggunakan HALEU; banyak SMR berbasis LWR tetap beroperasi menggunakan LEU komersial di bawah $5\%$.</p>
  </details>
  <details>
  <summary><h3>D. Mikroreaktor dan pendinginan pipa panas (*heat pipe*)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan kelas reaktor terkecil ($\sim 1–10$ MWe) untuk lokasi terpencil, pertambangan, atau misi antariksa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan prinsip perpindahan panas pasif berbasis perubahan fasa logam cair di dalam pipa panas tertutup.</p>
  <h4>Poin bahasan</h4><p>Pipa panas (<em>heat pipe</em>) adalah tabung tertutup berisi natrium atau kalium cair yang menguap di ujung teras panas, mengalir ke penukar panas dingin, mengembun, lalu kembali lewat gaya kapiler sumbu (<em>wick</em>) tanpa pompa bergerak; pengoperasian otonom bertahun-tahun tanpa pengisian ulang (Shultis &amp; Faw, 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Daya mikroreaktor: $1–20$ MWe; ukuran dapat masuk kontainer kargo standar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah bandingkan: periksa ketiadaan bagian bergerak mekanis di sistem ekstraksi panas utama terhadap batas densitas fluks panas pipa kapiler.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu modul mikroreaktor $5$ MWt menggunakan ratusan pipa panas logam cair secara paralel sehingga kegagalan $1–2$ pipa panas tidak memaksa pemadaman darurat reaktor. Latihan: Sebutkan dua keunggulan utama mikroreaktor bagi kepulauan terpencil dibandingkan pembangkit diesel.</p>
  <h4>Batas Cakupan</h4><p>Analisis hidrodinamika batas kapiler dan sonik di dalam pipa panas termasuk bidang Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Melengkapi spektrum skala daya reaktor fisi dari gigawatt hingga megawatt tunggal.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mikroreaktor cocok menggantikan jaringan listrik kota metropolitan besar secara langsung; nilai utamanya ada pada lokasi terpencil dan panas industri lokal.</p>
  </details>
  <details>
  <summary><h3>E. Penerapan non-listrik: kogenerasi panas industri dan desalinasi</h3></summary>
  <p><strong>Catatan:</strong> Memetakan bagaimana suhu keluaran berbagai desain reaktor fisi dapat dipakai langsung untuk hidrogen, desalinasi, dan pemanasan distrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencocokkan rentang suhu keluaran PWR, HTGR, dan SFR dengan kebutuhan panas proses industri.</p>
  <h4>Poin bahasan</h4><p>PWR/BWR ($300^\circ$C): cocok untuk desalinasi air laut (RO/MED) dan pemanas distrik; SFR/MSR ($550–650^\circ$C): cocok untuk sintesis bahan kimia dan penyimpanan termal; HTGR ($850–950^\circ$C): cocok untuk produksi hidrogen termokimia (siklus belerang-iodin) dan reduksi baja (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang suhu proses: $100–300^\circ$C (desalinasi), $500–650^\circ$C (petrokimia), $800–950^\circ$C (hidrogen termokimia).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencocokan: pilih jenis reaktor dengan suhu keluaran $\ge 30–50$ K di atas suhu proses industri yang dituju.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan memanfaatkan panas buang atau uap ekstraksi dari pembangkit nuklir $1000$ MWe, unit desalinasi hibrida dapat memproduksi lebih dari $100.000\text{ m}^3$ air tawar per hari dengan penghematan efisiensi besar dibanding memakai listrik murni. Latihan: Tentukan jenis reaktor paling sesuai untuk memasok panas uap $800^\circ$C pada pabrik hidrogen skala besar.</p>
  <h4>Batas Cakupan</h4><p>Aspek keekonomian pasar energi hidrogen berada di luar cakupan fisika reaktor.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan membuka pembahasan inti keselamatan teras di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira reaktor nuklir hanya mampu menghasilkan listrik lewat turbin uap; dua pertiga energi termal awalnya justru berupa panas murni yang bernilai tinggi untuk industri.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Keselamatan Teras Reaktor, Pertahanan Berlapis, dan ECCS</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan filosofi keselamatan rekayasa reaktor fisi: tiga fungsi keselamatan fundamental, penghalang fisik berlapis, serta cara kerja sistem pendinginan teras darurat (ECCS).</p>
  <details>
  <summary><h3>A. Tiga fungsi keselamatan fundamental (3C) dan *defense-in-depth*</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan tiga fungsi wajib yang tak boleh gagal pada seluruh reaktor fisi di setiap skenario operasional maupun kecelakaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan sistem mekanis dan fisik di PWR/BWR ke dalam tiga fungsi: <em>Control, Cool, Contain</em>.</p>
  <h4>Poin bahasan</h4><p>Tiga fungsi fundamental IAEA: (1) <strong>Mengendalikan reaktivitas</strong> (memadamkan reaksi berantai); (2) <strong>Mendinginkan bahan bakar</strong> (membuang panas peluruhan tanpa henti); (3) <strong>Mengungkung zat radioaktif</strong> (mencegah pelepasan ke lingkungan). Filosofi <em>defense-in-depth</em> lima tingkat dari pencegahan hingga mitigasi (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Lima lapis pertahanan: pencegahan deviasi, kendali transien, mitigasi kecelakaan desain, pencegahan kecelakaan parah, manajemen darurat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit keselamatan: untuk setiap skenario kegagalan, verifikasi bahwa minimal satu sistem independen tetap menjalankan masing-masing dari tiga fungsi 3C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada skenario hilangnya daya listrik total (<em>station blackout</em>), batang kendali jatuh menjalankan fungsi <em>Control</em>, tangki gravitasi/generator diesel menjalankan fungsi <em>Cool</em>, dan bangunan pengungkung menjalankan fungsi <em>Contain</em>. Latihan: Identifikasi fungsi 3C mana yang gagal terlebih dahulu pada kecelakaan Three Mile Island Unit 2.</p>
  <h4>Batas Cakupan</h4><p>Prosedur evakuasi publik tingkat kota dan batas dosis ICRP berada di Buku 23.</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka payung untuk analisis transien spesifik di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap keberhasilan fungsi <em>Control</em> (scram sukses) sudah otomatis menjamin teras aman tanpa perlu mempertahankan fungsi <em>Cool</em>.</p>
  </details>
  <details>
  <summary><h3>B. Empat penghalang fisik berurutan (multiple barriers)</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi penghalang material yang secara fisik menahan produk fisi agar tidak lepas ke biosfer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengurutkan keempat penghalang fisik pada PWR beserta mekanisme kegagalannya pada suhu ekstrem.</p>
  <h4>Poin bahasan</h4><p>Penghalang 1: matriks keramik pelet $\text{UO}_2$ (menahan sebagian besar produk fisi padat); Penghalang 2: kelongsong paduan Zircaloy (menahan gas fisi mulia seperti Kr dan Xe); Penghalang 3: batas tekan primer (bejana RPV dan pipa); Penghalang 4: bangunan pengungkung beton prategang (<em>containment</em>) (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Tebal dinding baja RPV $\sim 20–25$ cm; tebal dinding beton pengungkung $\sim 1{,}0–1{,}5$ m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pelacakan kebocoran: periksa integritas dari dalam ke luar untuk menentukan apakah rilis bersifat insiden minor (hanya kebocoran kelongsong) atau kecelakaan parah (gagal semua penghalang).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Meskipun $1\%$ batang bahan bakar mengalami retak mikro kelongsong (<em>pinhole leak</em>), penghalang 3 (pipa primer tertutup) dan penghalang 4 (pengungkung) tetap menahan seluruh zat radioaktif di dalam instalasi tanpa pelepasan ke udara luar. Latihan: Mengapa RBMK generasi awal dianggap memiliki kelemahan struktural pada penghalang ke-4?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup uji tekan mekanik beton prategang (ranah Teknik Sipil).</p>
  <h4>Keterkaitan</h4><p>Melengkapi filosofi <em>defense-in-depth</em> Subbab 14.A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu kebocoran kecil pada kelongsong bahan bakar otomatis sama dengan kebocoran radiasi ke lingkungan umum.</p>
  </details>
  <details>
  <summary><h3>C. Sistem Pendinginan Teras Darurat (ECCS) pada skenario LOCA</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan urutan aktivasi bertahap pompa dan akumulator air berboron untuk membanjiri kembali teras saat pipa primer pecah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengurutkan tiga tahap ECCS (injeksi tekanan tinggi, akumulator nitrogen, injeksi tekanan rendah) pada PWR.</p>
  <h4>Poin bahasan</h4><p>Tahap 1: <em>High-Pressure Injection (HPI)</em> untuk kebocoran kecil saat tekanan primer masih tinggi; Tahap 2: <em>Accumulators/Core Flood Tanks</em> berisi air berboron terdorong gas nitrogen pasif saat tekanan turun ke $\sim 4$ MPa; Tahap 3: <em>Low-Pressure Injection (LPI)</em> / RHR untuk pembanjiran besar dan pendinginan jangka panjang dari sump pengungkung (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan pemicu akumulator PWR tipikal $\sim 4{,}1–4{,}5$ MPa; konsentrasi boron air ECCS $\sim 2000–2500$ ppm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis respons: sesuaikan tekanan primer dengan jenis sistem ECCS yang aktif; bila pompa HPI mampu mengimbangi laju bocor, teras tetap terendam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat terjadi pecahnya pipa besar (<em>large-break LOCA</em>), tekanan primer jatuh drastis dari $15{,}5$ MPa ke bawah $4{,}2$ MPa dalam beberapa detik, membuka katup searah akumulator sehingga ribuan liter air berboron menyembur masuk secara pasif tanpa menunggu listrik generator darurat. Latihan: Mengapa air ECCS selalu diberi konsentrasi boron yang sangat tinggi?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan hidrolik kecepatan pembanjiran ulang (<em>reflood</em>) dua fasa berada di ranah lanjut kode RELAP5/TRACE.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kebutuhan pembuangan panas peluruhan Subbab 5.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh sistem ECCS hanya bekerja setelah listrik darurat diesel menyala; akumulator nitrogen bekerja secara pasif tanpa daya listrik.</p>
  </details>
  <details>
  <summary><h3>D. Reaksi zirkonium-uap pada suhu tinggi dan manajemen gas hidrogen</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme kimia eksotermik berbahaya ketika kelongsong zirkaloi terbuka tanpa air di atas suhu $1000^\circ$C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis persamaan reaksi oksidasi zirkonium-uap dan menghitung massa $\text{H}_2$ yang terbentuk per kg zirkonium teroksidasi.</p>
  <h4>Poin bahasan</h4><p>Persamaan $\text{Zr} + 2\text{H}_2\text{O} \to \text{ZrO}_2 + 2\text{H}_2 + Q$; reaksi mulai signifikan di atas $\sim 900–1000^\circ$C dan bersifat eksotermik hebat ($\sim 6{,}5$ MJ/kg Zr) sehingga mempercepat pemanasan teras sekaligus memproduksi gas $\text{H}_2$ yang berisiko meledak; mitigasi: <em>Passive Autocatalytic Recombiner</em> (PAR) dan <em>igniter</em> (Shultis &amp; Faw, 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Massa molar Zr: $91{,}22$ g/mol; $\text{H}_2$: $2{,}016$ g/mol; panas reaksi $\approx 6{,}5$ MJ/kg Zr; batas nyala $\text{H}_2$ di udara $\sim 4\%$ volume.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah stoikiometri: tiap $1$ mol Zr ($91{,}22$ g) menghasilkan $2$ mol $\text{H}_2$ ($4{,}032$ g), setara sekitar $0{,}0442$ kg $\text{H}_2$ per kg Zr teroksidasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $1000$ kg zirkaloi teroksidasi sempurna oleh uap panas, terbentuk sekitar $44{,}2$ kg gas $\text{H}_2$ ($\approx 492\text{ m}^3$ pada STP) sekaligus dilepaskan panas kimia tambahan sebesar $6{,}5\times 10^9$ J ($6{,}5$ GJ!). Latihan: Hitung volume gas $\text{H}_2$ (STP) yang dihasilkan apabila $5000$ kg zirkaloi teroksidasi setengahnya ($50\%$).</p>
  <h4>Batas Cakupan</h4><p>Mekanisme kimia lapisan oksida $\text{ZrO}_2$ yang menghambat difusi oksigen (hukum parabolik) tidak dirinci lebih jauh.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan akar fenomena ledakan gedung reaktor Fukushima (Bab 15) secara objektif dan ilmiah.</p>
  <h4>Kesalahan umum</h4><p>Mengira ledakan gedung reaktor pada kecelakaan pendinginan air adalah ledakan nuklir fisi; ledakan tersebut adalah pembakaran/ledakan gas hidrogen kimia biasa.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar *Probabilistic Safety Assessment* (PSA) dan metrik CDF/LRF</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan cara industri nuklir mengukur risiko kuantitatif menggunakan pohon kejadian dan pohon kesalahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang kegagalan dua pompa redundan independen dari peluang gagal masing-masing pompa.</p>
  <h4>Poin bahasan</h4><p>Metrik utama: <em>Core Damage Frequency</em> (CDF, peluang pelelehan teras per reaktor-tahun) dan <em>Large Release Frequency</em> (LRF); penggunaan <em>fault tree</em> (gerbang AND/OR) dan <em>event tree</em> untuk menguji ketangguhan redundansi serta mengidentifikasi <em>common-cause failure</em> (CCF) (Shultis &amp; Faw, 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Target desain Gen III/III+: CDF $&lt; 10^{-6}$/reaktor-tahun, LRF $&lt; 10^{-7}$/reaktor-tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung sederhana: untuk dua jalur independen paralel dengan peluang gagal masing-masing $p_1$ dan $p_2$, peluang gagal bersama adalah $P_{\text{gagal}} = p_1 p_2$ (gerbang AND), sedangkan pada kegagalan penyebab bersama (CCF) peluangnya jauh lebih tinggi dari $p_1 p_2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika satu pompa darurat memiliki peluang gagal start $p = 10^{-2}$, dua pompa independen memberi peluang gagal bersama $(10^{-2})^2 = 10^{-4}$. Namun jika keduanya terpasang di satu ruang bawah tanah yang sama tanpa dinding kedap banjir, satu banjir besar dapat melumpuhkan keduanya sekaligus (CCF!). Latihan: Hitung peluang gagal tiga pompa independen bila masing-masing memiliki $p = 2 \times 10^{-2}$.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan perangkat lunak PSA penuh (SAPHIRE/CAFTA) berada di ranah keandalan sistem teknik.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dan langsung dipakai untuk membedah tiga studi kasus kecelakaan besar di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menghitung redundansi sistem seolah-olah semua kegagalan 100% independen tanpa memperhitungkan potensi <em>common-cause failure</em> seperti banjir atau gempa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Analisis Transien dan Pelajaran Teknis Kecelakaan Besar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas secara ringkas dan berbasis fakta fisika akar penyebab teknis dari tiga insiden besar dalam sejarah reaktor daya (TMI-2, Chernobyl, Fukushima) serta perbaikan rekayasa yang lahir darinya.</p>
  <details>
  <summary><h3>A. Three Mile Island Unit 2 (1979): kehilangan inventori pendingin</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana katup pelepas tekan (PORV) macet terbuka dan salah tafsir level air pressurizer menyebabkan pelelehan sebagian teras PWR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan rantai kegagalan teknis pada TMI-2 serta menjelaskan peran bangunan pengungkung yang berhasil menahan hampir seluruh radiasi.</p>
  <h4>Poin bahasan</h4><p>Urutan inti: pompa air umpan berhenti $\to$ scram berhasil (<em>Control</em> sukses) $\to$ tekanan naik $\to$ PORV terbuka namun macet terbuka (<em>LOCA kecil</em>) $\to$ indikator menunjukkan katup sudah menerima perintah tutup (bukan posisi fisik aktual!) $\to$ operator mematikan HPI akibat salah baca level pressurizer $\to$ teras terbuka dan meleleh sebagian; pengungkung PWR menahan rilis masif ke lingkungan (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi skala INES: Level 5 (<em>accident with wider consequences</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis akar masalah: pisahkan kegagalan perangkat keras (PORV macet), kegagalan instrumentasi (indikator perintah vs posisi aktual), dan kegagalan prosedur (mematikan HPI).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pelajaran utama: setelah 1979, seluruh PWR dunia memasang indikator posisi aktual katup PORV, pengukur suhu subcooling margin di atas teras, dan kewajiban pelatihan simulator intensif serta pendirian INPO. Latihan: Mengapa level air di dalam pressurizer sempat tetap tampak tinggi meskipun air di dalam bejana reaktor sendiri mulai berkurang parah?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup dampak sosial atau liputan media terhadap industri nuklir Amerika Serikat.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep pressurizer (Bab 8) dan ECCS (Bab 14) pada kasus nyata.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan kecelakaan TMI-2 melepaskan radiasi sebesar Chernobyl; pengungkung beton PWR TMI-2 berfungsi penuh sehingga dosis masyarakat sekitar jauh di bawah batas tahunan alami.</p>
  </details>
  <details>
  <summary><h3>B. Chernobyl Unit 4 (1986): lonjakan reaktivitas pada RBMK</h3></summary>
  <p><strong>Catatan:</strong> Merangkum keterkaitan fisik antara cacat desain RBMK (koefisien void positif, ujung grafit) dengan kondisi uji daya rendah yang melanggar batas stabilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengurutkan empat faktor fisika-rekayasa yang memicu lonjakan daya ratusan kali lipat dalam beberapa detik pada Chernobyl Unit 4.</p>
  <h4>Poin bahasan</h4><p>Sinergi fatal: (1) koefisien void positif besar pada RBMK; (2) keracunan xenon pasca-penundaan uji memicu penarikan batang kendali melebihi batas ORM; (3) tekanan tombol AZ-5 (<em>scram</em>) mengaktifkan <em>positive scram effect</em> ujung grafit; (4) ketiadaan bangunan pengungkung tekan penuh mengakibatkan ledakan uap-hidrogen merusak atap dan membakar grafit (Shultis &amp; Faw, 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi skala INES: Level 7 (<em>major accident</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perbandingan teknis: cocokkan masing-masing dari empat faktor tersebut terhadap modifikasi pasca-1986 di Subbab 11.E.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sesaat setelah lonjakan prompt-critical, daya termal melonjak dari $200$ MWt ke sekitar $30.000$ MWt dalam beberapa detik, menguapkan pendingin seketika dan meretakkan seluruh bahan bakar sebelum batang lambat sempat masuk separuh jalan. Latihan: Jelaskan mengapa insiden serupa dengan <em>positive scram effect</em> mustahil terjadi pada reaktor PWR modern.</p>
  <h4>Batas Cakupan</h4><p>Detail penyebaran atmosferik isotop $^{137}\text{Cs}$ dan dampak ekosistem dibahas pada bidang Ilmu Lingkungan dan Buku 23.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung uraian teknis Bab 11 ke dalam ringkasan keselamatan terpadu.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan faktor manusia semata-mata tanpa mencatat adanya cacat desain fisika mendasar (koefisien void positif dan ujung grafit) yang disembunyikan dari operator.</p>
  </details>
  <details>
  <summary><h3>C. Fukushima Daiichi (2011): hilangnya pembuang panas akhir akibat tsunami</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana pembangkit BWR yang berhasil scram saat gempa justru mengalami pelelehan teras akibat terendamnya generator diesel darurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan keberhasilan fungsi <em>Control</em> saat gempa dari kegagalan fungsi <em>Cool</em> akibat <em>extended station blackout</em>.</p>
  <h4>Poin bahasan</h4><p>Gempa magnitudo 9,0 memadamkan jaringan listrik luar $\to$ seluruh unit BWR yang beroperasi <strong>berhasil scram otomatis</strong> $\to$ generator diesel darurat hidup sesuai desain $\to$ tsunami $\sim 14$ m melampaui tanggul laut $5{,}7$ m, membanjiri ruang bawah tanah generator diesel dan panel baterai DC $\to$ pendinginan panas peluruhan terhenti $\to$ oksidasi zirkonium-uap menghasilkan ledakan $\text{H}_2$ (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi skala INES: Level 7; tinggi gelombang tsunami lokal $\sim 14$ m vs desain tanggul awal $\sim 5{,}7$ m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis sistemik: petakan ketergantungan <em>common-cause failure</em> (tsunami melumpuhkan listrik AC luar, generator diesel, sekaligus baterai DC secara serentak).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh perbaikan global pasca-2011: penambahan generator cadangan kedap air di elevasi tinggi, penyediaan peralatan mobile <em>FLEX</em>, pemasangan rekombinator hidrogen pasif (PAR), serta filter ventilasi pengungkung (FCVS). Latihan: Mengapa ledakan hidrogen di Fukushima terjadi 1 hingga 3 hari setelah gempa, bukan seketika saat gempa terjadi?</p>
  <h4>Batas Cakupan</h4><p>Detail evakuasi penduduk dan pemantauan laut Pasifik berada di ranah Ilmu Lingkungan dan Buku 23.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung mekanisme oksidasi zirkonium Subbab 14.D dan pengungkung BWR Subbab 9.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira gempa bumi meruntuhkan bangunan reaktor sehingga reaksi berantai lepas kendali; seluruh reaktor justru berhasil dipadamkan secara neutronik saat gempa terjadi.</p>
  </details>
  <details>
  <summary><h3>D. Matriks perbandingan akar penyebab tiga kecelakaan besar</h3></summary>
  <p><strong>Catatan:</strong> Menyusun sintesis ringkas agar pembaca tidak mencampuradukkan mekanisme pemicu TMI-2, Chernobyl, dan Fukushima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan ketiga kecelakaan berdasarkan jenis reaktor, status scram, keberadaan pengungkung, dan sumber utama energi perusak.</p>
  <h4>Poin bahasan</h4><p>TMI-2 (PWR, scram sukses, pengungkung utuh, kegagalan panas peluruhan + indikator); Chernobyl (RBMK, lonjakan reaktivitas gagal tertahan, tanpa pengungkung penuh); Fukushima (BWR, scram sukses, pengungkung gagal akibat tekanan dan ledakan hidrogen pasca-hilang listrik total).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga sumbu perbandingan: <em>Control</em> (sukses/gagal), <em>Cool</em> (sukses/gagal), <em>Contain</em> (utuh/rusak).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji pemahaman: isi matriks 3C untuk masing-masing kecelakaan guna membedakan kecelakaan <em>reactivity-initiated</em> dari kecelakaan <em>loss-of-cooling</em> (Shultis &amp; Faw, 2016).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh klasifikasi cepat: Chernobyl adalah kecelakaan <em>reactivity-initiated</em> (gagal <em>Control</em> + <em>Contain</em>), sedangkan TMI-2 dan Fukushima adalah kecelakaan <em>loss-of-cooling</em> (sukses <em>Control</em>, gagal <em>Cool</em>). Latihan: Kaitkan masing-masing kecelakaan dengan satu fitur keselamatan baru pada generasi III+ (AP1000/ESBWR).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup insiden fasilitas siklus bahan bakar seperti Tokaimura (lebih relevan ke Buku 19/23).</p>
  <h4>Keterkaitan</h4><p>Menyatukan Subbab 15.A–15.C ke dalam kerangka fungsi 3C Subbab 14.A.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan penyebab ledakan Chernobyl (lonjakan energi fisi + uap) dengan penyebab ledakan Fukushima (oksidasi zirkonium menghasilkan gas hidrogen kimia).</p>
  </details>
  <details>
  <summary><h3>E. Budaya keselamatan dan prinsip peningkatan berkesinambungan</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan bagaimana setiap pelajaran teknis diubah menjadi standar rekayasa, audit independen, dan budaya organisasi keselamatan global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan minimal tiga prinsip rekayasa operasional untuk mencegah kesalahan serupa pada pembangkit baru.</p>
  <h4>Poin bahasan</h4><p>Pemisahan tegas badan pengawas independen dari operator; kewajiban tinjauan desain berkala (<em>periodic safety review</em>); keutamaan keselamatan pasif yang tidak bergantung pada listrik AC selama $72$ jam pertama; mekanisme pelaporan terbuka tanpa menyalahkan individu (Shultis &amp; Faw, 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep standar IAEA SSG dan kerangka <em>safety culture</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi keselamatan fasilitas baru: periksa apakah desain sanggup bertahan dari <em>station blackout</em> dan kehilangan pendingin eksternal secara mandiri tanpa intervensi operator dalam $72$ jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh penerapan: Standar baru pasca-2011 menuntut setiap pembangkit memiliki skenario <em>extended loss of AC power</em> dengan pasokan pompa portabel teruji serta akses ke sumber air alternatif. Latihan: Jelaskan mengapa badan pengawas nuklir wajib independen secara struktur dan pendanaan dari perusahaan listrik pemilik reaktor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pasal hukum undang-undang ketenaganukliran spesifik negara tertentu.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dan menjadi dasar komparatif utuh pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kemajuan teknologi semata sudah meniadakan perlunya pengawasan independen dan pemeliharaan disiplin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Perbandingan Kuantitatif Lintas Desain Reaktor Fisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan evaluasi perbandingan menyeluruh antara PWR, BWR, CANDU, RBMK, HTGR, dan SFR menggunakan metrik rekayasa seragam agar pembaca dapat menimbang trade-off desain secara objektif.</p>
  <details>
  <summary><h3>A. Matriks parameter neutronik: spektrum, moderator, dan pengayaan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan karakteristik neutronik inti dari keenam keluarga reaktor fisi utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan setiap desain berdasarkan spektrum neutron, moderator, pengayaan bahan bakar, dan tanda koefisien void.</p>
  <h4>Poin bahasan</h4><p>PWR/BWR (termal, $\text{H}_2\text{O}$, LEU $3\%–5\%$, $\alpha_v &lt; 0$); CANDU (termal, $\text{D}_2\text{O}$, uranium alam $0{,}72\%$, $\alpha_v &gt; 0$ terkendali); RBMK (termal, grafit, LEU $2{,}4\%–2{,}8\%$, $\alpha_v &gt; 0$); HTGR (termal, grafit, TRISO $8\%–15\%$, $\alpha_T &lt; 0$); SFR (cepat, tanpa moderator, $15\%–20\%$ Pu/U) (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter pembanding: spektrum, moderator, pengayaan $^{235}\text{U}/^{239}\text{Pu}$, tanda $\alpha_v$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis komparatif: hubungkan keberadaan moderator dan serapan parasitnya langsung terhadap kebutuhan pengayaan bahan bakar minimum (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengayaan bergerak naik seiring turunnya rasio moderasi efektif atau pergeseran ke spektrum cepat: CANDU ($0{,}72\%$) $\lt$ RBMK ($2{,}4\%$) $\lt$ PWR/BWR ($4\%$) $\lt$ HTGR ($10\%$) $\lt$ SFR ($18\%$). Latihan: Jelaskan mengapa koefisien void bukanlah parameter utama keselamatan pada HTGR berpendingin helium.</p>
  <h4>Batas Cakupan</h4><p>Angka pengayaan berupa rentang desain tipikal komersial, dapat sedikit bergeser menurut target panjang siklus.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh data Bab 8–12 ke dalam satu peta komparatif.</p>
  <h4>Kesalahan umum</h4><p>Menilai suatu reaktor lebih boros hanya karena pengayaannya tinggi tanpa memeriksa berapa kali lipat burnup dan efisiensi konversi energinya.</p>
  </details>
  <details>
  <summary><h3>B. Matriks parameter termal-hidraulik: suhu, tekanan, dan efisiensi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kinerja termodinamik keenam desain reaktor dalam menghasilkan uap dan daya listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung efisiensi Carnot ideal dan membandingkannya terhadap efisiensi termal bersih tiap desain.</p>
  <h4>Poin bahasan</h4><p>PWR ($325^\circ$C, $15{,}5$ MPa, $\eta \sim 33\%$); BWR ($288^\circ$C, $7{,}2$ MPa, $\eta \sim 34\%$); CANDU ($310^\circ$C, $10$ MPa, $\eta \sim 31\%$); SFR ($550^\circ$C, $0{,}1$ MPa, $\eta \sim 40\%$); HTGR ($850^\circ$C, $7$ MPa, $\eta \sim 46\%$) (Shultis &amp; Faw, 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi termal bersih $\eta_{\text{th}} = P_e / P_{\text{th}}$; tekanan kerja primer $P$ (MPa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur bandingkan: hitung $\eta_{\text{Carnot}} = 1 - T_c / T_h$ (K) lalu bandingkan dengan efisiensi aktual bersih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk memproduksi daya listrik bersih yang sama ($1000$ MWe), sebuah PWR ($\eta = 33\%$) harus melepaskan panas buang ke laut/udara sekitar $2030$ MWt, sedangkan HTGR ($\eta = 46\%$) hanya membuang sekitar $1174$ MWt: penghematan air pendingin kondensor lebih dari $40\%$! Latihan: Hitung daya termal dan panas buang SFR ($\eta = 40\%$) untuk keluaran $1000$ MWe.</p>
  <h4>Batas Cakupan</h4><p>Analisis menara pendingin basah vs kering berada pada ranah Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pilihan fluida pendingin Bab 5 dengan efisiensi pembangkitan global.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan tekanan tinggi dengan efisiensi tinggi; natrium cair dan garam cair justru bertekanan atmosfer tetapi menghasilkan efisiensi jauh lebih tinggi berkat suhu operasinya.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan densitas daya dan inersia termal teras</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi kaitan antara kepadatan daya per meter kubik dengan waktu yang tersedia bagi operator saat pendinginan gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu pemanasan adiabatik sederhana teras dari densitas daya dan kapasitas panas materialnya.</p>
  <h4>Poin bahasan</h4><p>PWR ($\sim 100\text{ MWt/m}^3$, inersia termal rendah, butuh pendinginan amat cepat); BWR ($\sim 54\text{ MWt/m}^3$); CANDU ($\sim 12\text{ MWt/m}^3$); HTGR ($\sim 3–6\text{ MWt/m}^3$, inersia grafit sangat tinggi); SFR ($\sim 200–300\text{ MWt/m}^3$, namun kapasitas kalor logam cair kolam tinggi) (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Densitas daya teras $q'''$ ($\text{MWt/m}^3$); laju naik suhu adiabatik $dT/dt = q'''_{\text{decay}} / (\rho c_p)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung taksiran cepat: ambil panas peluruhan $1\%$ dari $q'''$, bagi dengan $\rho c_p$ efektif teras untuk memperkirakan berapa detik/jam waktu tunda sebelum batas suhu dicapai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada HTGR ($q''' = 4\text{ MWt/m}^3$, $1\% = 40\text{ kW/m}^3$) yang didominasi grafit ($\rho c_p \approx 2{,}5\text{ MJ m}^{-3}\text{K}^{-1}$), laju naik suhu adiabatik hanya $0{,}016$ K/s ($\sim 58$ K per jam!). Berbeda jauh dengan teras padat tanpa kapasitas panas moderator besar. Latihan: Bandingkan waktu yang diperlukan untuk menaikkan suhu sebesar $300$ K pada kondisi adiabatik di HTGR tersebut.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan adiabatik mengabaikan kehilangan panas konduksi dan radiasi keluar bejana, sehingga memberi estimasi paling konservatif.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara kuantitatif mengapa HTGR dan SMR menawarkan waktu respons keselamatan jauh lebih panjang.</p>
  <h4>Kesalahan umum</h4><p>Mengira densitas daya tinggi selalu lebih baik karena hemat ruang; kepadatan daya tinggi selalu memperketat margin keselamatan dan memperpendek waktu respons darurat.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan kemampuan *load following* dan keekonomian bahan bakar</h3></summary>
  <p><strong>Catatan:</strong> Menilai fleksibilitas pembangkit nuklir dalam mengikuti perubahan permintaan jaringan listrik harian (siang vs malam).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa BWR dan PWR modern dapat menyesuaikan daya listrik harian dan bagaimana karakteristik racun xenon membatasinya.</p>
  <h4>Poin bahasan</h4><p>BWR: pengaturan laju aliran resirkulasi amat cepat; PWR modern (misalnya armada Prancis): mampu turun dari $100\%$ ke $20\%$ daya dalam $30$ menit memakai batang kendali abu-abu (<em>gray rods</em>); CANDU dan HTGR juga fleksibel; tantangan utama semua reaktor termal adalah dinamika <em>xenon pit</em> saat manuver daya berulang (Shultis &amp; Faw, 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Laju ramp daya tipikal <em>load following</em>: $1\%–5\%$ daya penuh per menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi jaringan: cocokkan kemampuan ramp daya reaktor dengan variasi beban puncak dan penetrasi energi surya/angin intermiten.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika sebuah PWR $1000$ MWe menurunkan daya pada laju $3\%$/menit dari $100\%$ ke $40\%$ untuk memberi ruang bagi listrik tenaga surya siang hari, manuver tersebut tuntas dalam waktu $20$ menit. Latihan: Mengapa di akhir siklus bahan bakar (EOC) kemampuan <em>load following</em> PWR menjadi lebih terbatas dibanding awal siklus (BOC)?</p>
  <h4>Batas Cakupan</h4><p>Model tarif pasar listrik bervariasi per negara dan tidak dihitung secara finansial rinci di sini.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan dinamika xenon Subbab 6.D dengan kebutuhan jaringan energi modern.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh pembangkit nuklir mutlak hanya bisa beroperasi kaku pada beban dasar $100\%$ sepanjang tahun.</p>
  </details>
  <details>
  <summary><h3>E. Kerangka pemilihan teknologi reaktor sesuai kebutuhan wilayah</h3></summary>
  <p><strong>Catatan:</strong> Menyusun metode pengambilan keputusan berbasis kebutuhan teknis lokal tanpa bias terhadap satu desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merekomendasikan kandidat tipe reaktor yang masuk akal untuk tiga skenario wilayah berbeda berdasarkan parameter teknis.</p>
  <h4>Poin bahasan</h4><p>Skenario 1: jaringan besar berkapasitas gigawatt dengan pasokan air melimpah (PWR Gen III+ / ABWR); Skenario 2: negara dengan cadangan uranium alam tanpa teknologi pengayaan (CANDU); Skenario 3: kawasan industri suhu tinggi atau lokasi terpencil berdaya kecil (HTGR / SMR) (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria keputusan: kapasitas grid (MWe), ketersediaan air pendingin, akses pengayaan LEU/HALEU, kebutuhan suhu panas proses.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah seleksi: (1) pastikan satu unit reaktor tidak melebihi $\sim 10\%$ total kapasitas jaringan listrik lokal; (2) periksa ketersediaan pengayaan; (3) pilih rentang suhu dan fitur keselamatan pasif sesuai infrastruktur setempat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah sistem kelistrikan pulau dengan total kapasitas beban puncak $1500$ MWe sebaiknya TIDAK memasang satu unit tunggal $1200$ MWe (risiko padam total jika unit itu trip). Pilihan lebih sehat adalah $2–4$ modul SMR berukuran $100–300$ MWe. Latihan: Tentukan pilihan tipe reaktor paling cocok untuk kompleks industri baja rendah karbon yang butuh pasokan uap $850^\circ$C dan listrik $200$ MWe.</p>
  <h4>Batas Cakupan</h4><p>Studi kelayakan lokasi seismik dan hidrologi penuh berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 sebelum membahas siklus hidup material dan decommissioning di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memilih kapasitas reaktor sebesar mungkin semata-mata demi efisiensi per MW tanpa memperhatikan batas stabilitas grid lokal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Degradasi Material Teras, Perpanjangan Umur, dan Decommissioning</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana radiasi neutron dan suhu tinggi membatasi umur pakai komponen utama reaktor, khususnya penggetasan bejana tekan baja (RPV) dan prosedur penonaktifan pembangkit.</p>
  <details>
  <summary><h3>A. Kerusakan radiasi neutron pada baja bejana tekan (RPV)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana tumbukan neutron cepat ($E &gt; 1$ MeV) menggeser atom besi dari kisi kristal dan menaikkan suhu transisi ulet-ke-getas baja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan pergeseran suhu transisi DBTT dan mengapa laju fluks neutron cepat di dinding RPV wajib ditekan.</p>
  <h4>Poin bahasan</h4><p>Satuan kerusakan atom <em>displacement per atom</em> (dpa); penggetasan baja feritik RPV akibat fluks neutron cepat (terutama sensitif terhadap pengotor tembaga Cu dan nikel Ni); pemantauan melalui spesimen uji (<em>surveillance capsules</em>) yang diletakkan di dekat dinding RPV (Shultis &amp; Faw, 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Fluens neutron cepat $\Phi_f t$ ($\text{n/cm}^2$, $E &gt; 1$ MeV); pergeseran suhu transisi getas $\Delta RT_{\text{NDT}}$ ($^\circ$C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencegahan: gunakan pola muat <em>low-leakage</em> (Subbab 8.D) dan selubung air tebal sebagai pelindung dinding RPV agar fluens kumulatif selama 60–80 tahun tetap aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah RPV yang dioperasikan dengan pola muat <em>low-leakage</em> dapat memangkas fluens neutron cepat di garis las kritis hingga $40\%$, menurunkan laju kenaikan suhu transisi getas sehingga memungkinkan perpanjangan izin operasi dari $40$ menjadi $60$ bahkan $80$ tahun. Latihan: Jelaskan mengapa risiko patah getas RPV paling tinggi saat injeksi air dingin mendadak (<em>pressurized thermal shock</em>), bukan saat operasi normal panas.</p>
  <h4>Batas Cakupan</h4><p>Detail metalurgi mikroskopis kekosongan-interstisial (Frenkel pair) dibahas pada bidang Fisika Zat Padat / Teknik Material.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan manajemen bahan bakar Bab 8 dengan umur fisik infrastruktur utama.</p>
  <h4>Kesalahan umum</h4><p>Menganggap baja bejana tekan RPV hanya menua akibat korosi kimia air, padahal pemboman neutron cepatlah yang menentukan batas umur strukturnya.</p>
  </details>
  <details>
  <summary><h3>B. Korosi, retak korosi tegangan (SCC), dan pertumbuhan tabung tekan</h3></summary>
  <p><strong>Catatan:</strong> Mengulas mekanisme degradasi kimia-mekanik utama pada pipa stainless steel, tabung steam generator, dan tabung tekan CANDU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan <em>stress corrosion cracking</em> (SCC) dari penggetasan radiasi dan menjelaskan metode pencegahan kimia airnya.</p>
  <h4>Poin bahasan</h4><p>Tiga syarat kemunculan SCC: material rentan, tegangan tarik mekanik, dan lingkungan air agresif (oksigen terlarut tinggi); pencegahan dengan kontrol kimia hidrogen dan pemilihan paduan tahan korosi (misalnya Inconel 690 menggantikan Inconel 600); pemanjangan aksial (<em>irradiation creep</em>) tabung tekan CANDU akibat neutron cepat (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Paduan pengganti modern: Inconel 690 (kadar Cr $\sim 30\%$) untuk tabung steam generator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah mitigasi: hilangkan salah satu dari tiga syarat SCC (kurangi oksigen terlarut, perbaiki perlakuan panas untuk menurunkan tegangan sisa, atau ganti paduan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Banyak PWR generasi awal harus mengganti steam generator mereka setelah $20–30$ tahun akibat retak SCC pada tabung Inconel 600. Generasi modern memakai Inconel 690 yang dirancang tahan melampaui $60$ tahun operasi. Latihan: Mengapa jadwal pemeliharaan pertengahan umur (<em>mid-life refurbishment</em>) pada CANDU mencakup penggantian seluruh tabung tekan?</p>
  <h4>Batas Cakupan</h4><p>Metode inspeksi arus eddy (<em>eddy current testing</em>) berada pada bidang pengujian tak merusak (NDT).</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis degradasi material Subbab 17.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh komponen pembangkit nuklir harus bertahan utuh tanpa penggantian satu pun selama 80 tahun; komponen selain RPV seperti steam generator dan pompa dapat diganti.</p>
  </details>
  <details>
  <summary><h3>C. Perpanjangan umur operasi (40 ke 60 hingga 80 tahun)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dasar teknis dan inspeksi ketat yang membolehkan reaktor komersial beroperasi melampaui izin desain awal $40$ tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan komponen yang dapat diganti (turbin, pompa, steam generator) dari komponen yang menentukan batas umur (RPV dan pengungkung beton).</p>
  <h4>Poin bahasan</h4><p>Angka awal $40$ tahun dahulu banyak ditetapkan karena pertimbangan amortisasi ekonomi bank, bukan batas fisik material; evaluasi ulang umur berfokus pada RPV, kabel listrik penuaan, dan integritas struktur beton pengungkung (Shultis &amp; Faw, 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Izin awal: $40$ tahun; perpanjangan tahap 1 (<em>LR</em>): $60$ tahun; tahap 2 (<em>SLR</em>): $80$ tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit perpanjangan umur: (1) uji spesimen baja RPV; (2) periksa seluruh pengukur retak las; (3) uji kekuatan tekan dan retak beton pengungkung; (4) perbarui analisis keselamatan terhadap standar terkini.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika RPV masih memiliki margin ketangguhan retak yang memadai setelah $40$ tahun dan steam generator sudah diganti, pembangkit dapat menghasilkan listrik berkarbon rendah selama tambahan $20–40$ tahun dengan biaya investasi jauh lebih murah daripada membangun pembangkit baru. Latihan: Sebutkan dua komponen tak tergantikan (<em>non-replaceable</em>) yang paling menentukan batas maksimum umur sebuah PWR.</p>
  <h4>Batas Cakupan</h4><p>Aspek perizinan administratif badan pengawas berbeda antar negara dan tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemantauan degradasi Subbab 17.A–17.B dengan keputusan strategis akhir umur.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perpanjangan izin operasi otomatis melonggarkan standar keselamatan; justru syarat inspeksi dan perbaikan wajib dinaikkan mengikuti standar terbaru.</p>
  </details>
  <details>
  <summary><h3>D. Strategi decommissioning reaktor: DECON, SAFSTOR, dan ENTOMB</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan tiga strategi utama untuk membongkar dan mengembalikan lahan pembangkit nuklir ke penggunaan umum setelah operasi berakhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan keuntungan serta konsekuensi radiologis antara pembongkaran segera (DECON) dan pembongkaran tertunda (SAFSTOR).</p>
  <h4>Poin bahasan</h4><p>DECON (<em>Immediate Dismantling</em>): dekontaminasi dan pembongkaran segera dalam $5–15$ tahun (memakai tenaga kerja ahli yang masih ada); SAFSTOR (<em>Deferred Dismantling</em>): menutup fasilitas selama $30–60$ tahun agar isotop berwaktu paruh pendek seperti $^{60}\text{Co}$ ($T_{1/2} = 5{,}27$ tahun) meluruh jauh terlebih dahulu; ENTOMB: mengubur struktur dalam beton permanen (jarang dipakai untuk reaktor daya besar) (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Isotop aktivasi utama baja teras: $^{60}\text{Co}$ ($T_{1/2} = 5{,}27$ tahun); $^{63}\text{Ni}$ ($T_{1/2} = 100$ tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung peluruhan dosis aktivasi: gunakan $A(t)/A_0 = (1/2)^{t/T_{1/2}}$ untuk menghitung penurunan aktivitas $^{60}\text{Co}$ selama periode tunda SAFSTOR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika pengelola memilih SAFSTOR selama $52{,}7$ tahun ($10$ kali waktu paruh $^{60}\text{Co}$), aktivitas radiasi gamma $^{60}\text{Co}$ di sekitar baja bejana merosot hingga $(1/2)^{10} = 1/1024$ ($\lt 0{,}1\%$ nilai awal!), secara drastis mempermudah pekerjaan pembongkaran manusia. Latihan: Hitung fraksi $^{60}\text{Co}$ yang tersisa setelah menunggu selama $26{,}35$ tahun.</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan limbah akhir di repositori geologi dalam dibahas secara lengkap di Buku 19.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus hidup fisik bangunan reaktor secara bertanggung jawab.</p>
  <h4>Kesalahan umum</h4><p>Menganggap lahan bekas pembangkit nuklir otomatis tak dapat digunakan kembali selamanya; banyak lokasi pasca-DECON telah kembali status <em>greenfield</em>.</p>
  </details>
  <details>
  <summary><h3>E. Aktivasi neutron pada beton perisai biologis</h3></summary>
  <p><strong>Catatan:</strong> Menerangkan bagaimana dinding beton di sekeliling bejana tekan ikut teraktivasi oleh neutron bocor selama puluhan tahun operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kontaminasi permukaan yang mudah dicuci dari aktivasi volumetrik yang tertanam di dalam atom beton dan baja.</p>
  <h4>Poin bahasan</h4><p>Isotop aktivasi umur panjang dalam beton/baja: $^{152}\text{Eu}$ ($T_{1/2} = 13{,}5$ tahun), $^{3}\text{H}$, $^{14}\text{C}$, dan $^{60}\text{Co}$ (di besi tulangan); klasifikasi limbah pembongkaran (lebih dari $90\%$ volume pembongkaran berupa beton non-radioaktif biasa atau limbah aktivitas amat rendah) (Shultis &amp; Faw, 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Fraksi limbah radioaktif teraktivasi: umumnya hanya sebagian kecil bagian dalam perisai biologis beton yang berhadapan langsung dengan RPV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemisahan limbah: lakukan pengukuran spektrometri gamma pada sampel inti bor beton untuk memetakan batas kedalaman aktivasi agar tidak mencampur beton bersih dengan beton teraktivasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari total ratusan ribu ton beton sebuah pembangkit daya, hanya lapisan bagian dalam setebal $\sim 0{,}5–1{,}0$ m pada dinding perisai biologis yang menunjukkan aktivasi signifikan; seluruh struktur bangunan turbin dan kantor luar bebas aktivasi neutron. Latihan: Mengapa kontaminasi permukaan dapat dibersihkan dengan pencucian/abrasif, sedangkan aktivasi neutron tidak?</p>
  <h4>Batas Cakupan</h4><p>Metode radiokimia deteksi $^{14}\text{C}$ atau $^{3}\text{H}$ berada pada ranah analisis proteksi radiasi Buku 23.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 sebelum masuk ke sintesis akhir dan jembatan lintas buku di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh bangunan gedung pembangkit nuklir termasuk kantor administrasi menjadi radioaktif tinggi saat masa pensiun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Desain Reaktor Fisi dan Jembatan ke Siklus Bahan Bakar serta Fusi</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh kaidah fisika dan keselamatan reaktor fisi Buku 18, melatih daftar periksa verifikasi desain, serta mengarahkan pembaca menuju siklus bahan bakar (Buku 19), fusi (Buku 20), dan proteksi radiasi (Buku 23).</p>
  <details>
  <summary><h3>A. Ringkasan keterpaduan neutronik, termal, dan keselamatan teras</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan tiga pilar utama rekayasa reaktor fisi ke dalam satu peta konseptual terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keterkaitan timbal balik antara faktor enam rumus, suhu bahan bakar/pendingin, dan mekanisme umpan balik keselamatan.</p>
  <h4>Poin bahasan</h4><p>Tiga pilar terpadu: (1) <strong>Neutronik</strong> ($k_{\text{eff}}$, moderator, $p$, $f$, $P_{\text{NL}}$, racun xenon); (2) <strong>Termohidraulik</strong> ($q'$, suhu pusat $\text{UO}_2$, CHF/DNBR, panas peluruhan); (3) <strong>Keselamatan &amp; Kontrol</strong> ($\beta$, efek Doppler, koefisien void, batang kendali, 3C, <em>defense-in-depth</em>) (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter jangkar: $k_{\text{eff}} = 1$, $\alpha_f &lt; 0$, $\text{DNBR} \ge 1{,}3$, $\text{SDM} \ge 1000$ pcm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur evaluasi terpadu: apabila satu parameter berubah (misalnya kenaikan daya $10\%$), lacak dampaknya sekaligus pada fluks neutron, suhu pusat pelet, fraksi void, produksi xenon, dan margin DNBR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh sintesis: Pada PWR, kenaikan daya mendadak menaikkan suhu pelet $\to$ efek Doppler negatif ($\alpha_f &lt; 0$) langsung menekan fisi dalam milidetik; suhu air naik $\to$ $\alpha_m &lt; 0$ menambah rem negatif dalam detik; sehingga daya kembali terkunci stabil. Latihan: Gambarkan diagram umpan balik tertutup (<em>feedback loop</em>) serupa untuk desain BWR saat terjadi penutupan sebagian katup uap turbin.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperkenalkan rumus baru; berfungsi merangkum keterhubungan seluruh Bab 1–17.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh alur isi inti Buku 18.</p>
  <h4>Kesalahan umum</h4><p>Menganalisis satu desain reaktor hanya dari sisi neutroniknya (misalnya $k_\infty$ tertinggi) tanpa memeriksa apakah panasnya dapat diekstrak secara aman di bawah batas DNBR.</p>
  </details>
  <details>
  <summary><h3>B. Daftar periksa verifikasi angka dan kewarasan fisis teras</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan <em>sanity check</em> cepat untuk mendeteksi kekeliruan urutan besaran pada perhitungan reaktor fisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit sekumpulan angka parameter teras dan menangkap nilai yang tidak realistis secara fisik.</p>
  <h4>Poin bahasan</h4><p>Lima uji kewarasan: (1) reaktivitas operasi normal dekat nol pcm dan selalu di bawah $\beta$ ($650$ pcm untuk $^{235}\text{U}$); (2) suhu pusat pelet jauh di bawah $2865^\circ$C; (3) efisiensi termal bersih reaktor air ringan sekitar $31\%–35\%$; (4) panas peluruhan 1 jam pasca-scram sekitar $1\%$ daya penuh; (5) dimensi teras PWR jauh lebih kompak dibanding CANDU/RBMK (Shultis &amp; Faw, 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas kewarasan: $\eta_{\text{LWR}} \approx 33\%$, $\beta_{235} \approx 0{,}0065$, $T_{\text{leleh,UO}_2} \approx 2865^\circ$C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit: periksa (1) satuan barn vs $\text{cm}^2$ ($10^{-24}$); (2) pcm vs fraksi murni ($10^{-5}$); (3) MWt vs MWe (rasio $\eta_{\text{th}}$); (4) tanda negatif koefisien umpan balik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh audit: Sebuah laporan menyatakan bahwa PWR $3000$ MWt menghasilkan listrik $2500$ MWe dan memiliki efisiensi $83\%$, dengan konsumsi $^{235}\text{U}$ hanya $0{,}1$ kg/hari. Dua kesalahan besar terdeteksi: efisiensi melampaui batas Carnot ($83\% &gt; 48{,}5\%$!), dan konsumsi harian $^{235}\text{U}$ meleset lebih dari faktor $30$ (seharusnya $\sim 3{,}7$ kg/hari). Latihan: Audit klaim bahwa memasukkan $\text{H}_2\text{O}$ murni ke calandria CANDU menaikkan $k_{\text{eff}}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk estimasi orde besaran awal sebelum simulasi kode numerik desain resmi.</p>
  <h4>Keterkaitan</h4><p>Mengumpulkan seluruh pelajaran dari label 'Kesalahan umum' di Bab 1–17.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor $10^{-24}$ saat mengonversi barn ke $\text{cm}^2$ atau salah satu orde pada konversi pcm ($10^{-5}$ vs $10^{-4}$).</p>
  </details>
  <details>
  <summary><h3>C. Studi kasus terpadu: evaluasi desain konsep PWR 1000 MWe</h3></summary>
  <p><strong>Catatan:</strong> Melaksanakan satu rangkaian perhitungan terpadu dari daya termal hingga laju aliran, suhu pelet, dan kebutuhan margin shutdown.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung lima parameter kunci desain PWR $1000$ MWe secara berurutan dan konsisten.</p>
  <h4>Poin bahasan</h4><p>Integrasi: dari target $P_e = 1000$ MWe dan $\eta = 33\%$ $\to$ $P_{\text{th}} = 3030$ MWt $\to$ laju fisi $9{,}46 \times 10^{19}$ fisi/s $\to$ aliran pendingin ($\Delta T = 35$ K) $\to$ daya linear rata-rata batang $\to$ panas peluruhan 1 jam pasca-scram (Lamarsh &amp; Baratta, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter terpadu: $P_e = 1000$ MWe, $\eta_{\text{th}} = 0{,}33$, $N_{\text{rakitan}} = 193$ ($264$ batang/rakitan), $L = 3{,}66$ m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah berurutan: (1) hitung $P_{\text{th}}$; (2) hitung $R_f$; (3) hitung $\dot{m} = P_{\text{th}}/(c_p\Delta T)$; (4) hitung $\bar{q}'$; (5) hitung $P_d(3600\text{ s})$ dengan Way-Wigner.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh hasil terverifikasi: $P_{\text{th}} \approx 3030$ MWt; $R_f \approx 9{,}46 \times 10^{19}$ fisi/s; $\dot{m} \approx 15{,}46 \times 10^3$ kg/s; $\bar{q}' \approx 16{,}2$ kW/m; panas peluruhan 1 jam ($t_0 = 1$ tahun) $\approx 32{,}5$ MWt. Seluruh angka berada tepat dalam rentang komersial nyata. Latihan: Ulangi perhitungan nomor (3) dan (4) untuk desain BWR $1000$ MWe ($\eta = 34\%$).</p>
  <h4>Batas Cakupan</h4><p>Bukan desain rekayasa berlisensi; dipakai murni sebagai sintesis kuantitatif pedagogis.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan rumus Subbab 1.D, 5.A, 5.B, 5.D, dan 8.C dalam satu kasus penuh.</p>
  <h4>Kesalahan umum</h4><p>Mengubah satu asumsi ($P_e$ atau $\eta$) tanpa memperbarui besaran turunannya secara konsisten.</p>
  </details>
  <details>
  <summary><h3>D. Jembatan ke Buku 19 (siklus bahan bakar) dan Buku 23 (proteksi radiasi)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dengan tepat bagaimana keluaran bahan bakar bekas dan profil aktivasi teras Buku 18 diteruskan ke dua buku tetangga terdekat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan kebutuhan pasokan bahan bakar (hulu) dan pengelolaan limbah serta dosis (hilir) ke Buku 19 dan Buku 23.</p>
  <h4>Poin bahasan</h4><p>Ke hulu (Buku 19): penambangan, konversi $\text{UF}_6$, pengayaan sentrifugal untuk memasok LEU $3\%–5\%$ atau HALEU, serta fabrikasi pelet. Ke hilir (Buku 19): penyimpanan kolam/kering, pengolahan ulang, repositori geologi. Keselamatan radiasi pekerja/publik (Buku 23): ALARA, dosis ICRP, perisai beton/air (Shultis &amp; Faw, 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Peta estafet: Buku 17 (fisi mikro) $\to$ <strong>Buku 18 (reaktor fisi)</strong> $\to$ Buku 19 (siklus bahan bakar) &amp; Buku 23 (proteksi radiasi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah navigasi baca: bila pertanyaan berfokus pada 'bagaimana membuat uranium terpakai/disimpan?', buka Buku 19; bila pertanyaan berfokus pada 'berapa mSv batas dosis dan tebal beton?', buka Buku 23.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Reaktor PWR $1000$ MWe Buku 18 membakar $\sim 20–25$ ton LEU per tahun; bagaimana menambang dan memperkaya uranium alam $\sim 180$ ton menjadi $22$ ton LEU tersebut dijelaskan tuntas di Buku 19. Latihan: Tentukan tiga parameter keluaran teras Buku 18 yang langsung menjadi masukan desain kolam penyimpanan bahan bakar bekas di Buku 19.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang penjelasan proses kimia pengayaan atau perhitungan dosis ekuivalen Sievert.</p>
  <h4>Keterkaitan</h4><p>Menjaga batas tegas tanpa tumpang tindih di dalam rumpun Energi Nuklir.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyelesaikan masalah limbah geologi dalam atau batas dosis pekerja secara penuh di dalam pembahasan arsitektur teras.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan ke Buku 20–22: membandingkan fisi dengan fusi nuklir</h3></summary>
  <p><strong>Catatan:</strong> Menutup Buku 18 dengan membandingkan secara jernih karakteristik dasar reaktor fisi terhadap proyek energi fusi termonuklir yang mulai dibahas di Buku 20.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan tiga perbedaan fisis utama antara reaktor fisi dan reaktor fusi dalam hal bahan bakar, risiko lonjakan daya, dan limbah radioaktif.</p>
  <h4>Poin bahasan</h4><p>Fisi: membelah inti berat ($^{235}\text{U}$), menghasilkan $\sim 200$ MeV/reaksi, reaksi berantai harus dijaga agar tidak superkritis, menghasilkan limbah produk fisi berumur panjang. Fusi (Buku 20–22): menggabungkan inti ringan (D-T), $\sim 17{,}6$ MeV/reaksi, tidak ada reaksi berantai (reaksi padam instan bila plasma terganggu), limbah utama hanya aktivasi neutron struktur (tanpa produk fisi berat) (Krane, 1988).</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan energi: $\sim 200$ MeV/fisi ($\sim 0{,}85$ MeV/nukleon) vs $17{,}6$ MeV/fusi D-T ($\sim 3{,}5$ MeV/nukleon).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembandingan energi per massa: energi fusi per satuan massa bahan bakar sekitar $4$ kali lebih besar dibandingkan fisi karena massa nukleon reaktan D-T ($5$ u) jauh lebih kecil daripada $^{235}\text{U}$ ($235$ u).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Per gram bahan bakar, fusi D-T melepaskan energi $\sim 3{,}4\times 10^{11}$ J/g, sedangkan fisi $^{235}\text{U}$ melepaskan $\sim 8{,}2\times 10^{10}$ J/g (sekitar $4{,}1$ kali lebih rendah). Namun tantangan rekayasa fusi (mengungkung plasma $150$ juta K di Buku 20–22) masih jauh lebih berat dibanding fisi komersial saat ini. Latihan: Sebutkan dua keunggulan keselamatan intrinsik fusi D-T dibandingkan fisi $^{235}\text{U}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rumus kriteria Lawson atau geometri tokamak ITER karena seluruhnya merupakan cakupan Buku 20–22.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh 18 bab Buku 18 dan membuka transisi langsung menuju bagian fusi pada rumpun Energi Nuklir.</p>
  <h4>Kesalahan umum</h4><p>Menganggap energi per reaksi fisi ($200$ MeV) lebih padat per kilogram bahan bakar dibanding fusi D-T ($17{,}6$ MeV); per satuan MASSA, fusi justru $4$ kali lebih padat.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li><strong>Lamarsh, J. R., &amp; Baratta, A. J. (2018).</strong> <em>Introduction to Nuclear Engineering</em> (ed. ke-4). Pearson. ISBN 978-0-13-457005-1. (Rujukan utama fisika moderasi, difusi neutron, PWR, BWR, CANDU, RBMK, batang kendali, dan keselamatan teras.)</li>
  <li><strong>Shultis, J. K., &amp; Faw, R. E. (2016).</strong> <em>Fundamentals of Nuclear Science and Engineering</em> (ed. ke-3). CRC Press. ISBN 978-1-4987-6929-7. (Rujukan utama siklus neutron, termohidraulika dasar, panas peluruhan Way-Wigner, kinetika reaktor, Generasi IV, SMR, dan PSA.)</li>
  <li><strong>Krane, K. S. (1988).</strong> <em>Introductory Nuclear Physics</em>. John Wiley &amp; Sons. ISBN 978-0-471-80553-3. (Rujukan utama energetika fisi, penampang lintang makroskopik, kinematika tumbukan elastik, dan perbandingan energi fisi terhadap fusi.)</li>
</ol>

<h1>Simpan untuk Nanti: Penyimpanan Energi Utilitas</h1>

<h2>Daftar Bab Buku 34</h2>

<p><strong>Batas Cakupan:</strong> Penyimpanan energi skala utilitas: <em>pumped-storage hydro</em> (PLTA pompa); baterai (Li-ion LFP/NMC dan <em>flow battery</em> VRFB) — <em>round-trip efficiency</em>, degradasi, LCOS dasar; penyimpanan hidrogen (<em>electrolyzer–fuel cell loop</em>) pengantar; <em>compressed air energy storage</em> (CAES) diabatik, adiabatik, dan isotermal; <em>flywheel</em> untuk regulasi cepat; integrasi jaringan (PCS, <em>grid-forming</em>, IEEE 1547); aplikasi <em>peak shaving</em>, arbitrase, regulasi frekuensi, dan <em>black start</em>; keselamatan dan standar (NFPA 855, UL 9540/9540A); studi kasus Indonesia (PLTA Pompa Upper Cisokan 1.040 MW) dan dunia (Huntorf, McIntosh, Beacon Power, BESS utilitas). TIDAK membahas kimia baterai tingkat atom dan manufaktur sel, desain sipil/hidrolik bendungan dan <em>penstock</em> PLTA pompa secara rinci (milik Buku 32), maupun ekonomi proyek penuh, pajak, dan bauran EBT nasional Indonesia (milik Buku 35).</p>

<p><strong>Rujukan Primer &amp; Standar Utama:</strong> U.S. Department of Energy (2020), <em>Electricity Storage Technologies Report</em>; NREL (2025), <em>Cost Projections for Utility-Scale Battery Storage: 2025 Update</em>; Lazard (2025/2026), <em>Levelized Cost of Energy+ &amp; Levelized Cost of Storage (LCOS)</em>; IEA (2024), <em>Renewables 2024</em>; World Bank (2019), <em>Development of Pumped Storage Hydropower in Java-Bali System Project (P172256)</em>; PT PLN (Persero) (2019), <em>Upper Cisokan Pumped Storage Hydropower Documentation</em>; Cleary et al. / Geological Society (2023), <em>Compressed Air Energy Storage (CAES): Current Status</em>; Beacon Power (2014), <em>Flywheel Energy Storage Systems Technical Overview</em>; IEEE 1547-2018; NFPA 855; UL 9540 / UL 9540A.</p>

<details>
<summary><h2>Bab 1: Peta Penyimpanan Energi Skala Utilitas dan Batas Cakupan Buku 34</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan peran penyimpanan energi skala utilitas dalam sistem tenaga listrik modern, mengklasifikasikan keluarga teknologi berdasarkan durasi dan mekanisme fisik, serta menetapkan batas cakupan Buku 34 terhadap Buku 32 (PLTA konvensional) dan Buku 35 (ekonomi proyek serta bauran energi Indonesia).</p>

  <details>
  <summary><h3>A. Mengapa sistem listrik memerlukan penyimpanan energi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada mengapa sistem listrik memerlukan penyimpanan energi dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan ketidakseimbangan waktu antara pembangkitan dan beban serta kebutuhan menjaga frekuensi jaringan.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan daya sesaat ($P_{\text{gen}} = P_{\text{load}} + P_{\text{loss}}$); pergeseran waktu energi (<em>energy shifting</em>); pemangkasan kelebihan energi terbarukan (<em>curtailment</em>); perbedaan penyimpanan listrik dengan cadangan bahan bakar fosil.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya aktif ($P$, MW); energi tersimpan ($E$, MWh); durasi pengosongan nominal ($d = E/P$, jam); ketidakseimbangan daya ($\Delta P = P_{\text{gen}} - P_{\text{load}}$, MW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung defisit atau surplus energi pada jendela waktu $\Delta t$ dengan $E = \sum \Delta P_i \Delta t_i$. Tentukan kapasitas penyimpanan minimum $E_{\text{min}} = E_{\text{surplus}} \cdot \eta_{\text{ch}}$ bila seluruh surplus ingin diserap.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika jaringan memiliki surplus daya $100\,\text{MW}$ selama $3\,\text{jam}$ siang hari, energi surplus sebesar $300\,\text{MWh}$. Dengan efisiensi pengisian satu arah $\eta_{\text{ch}} = 0{,}94$, kapasitas penyimpanan efektif minimum adalah $300\,\text{MWh} \times 0{,}94 = 282\,\text{MWh}$. Latihan: hitung energi surplus bila kelebihan daya $150\,\text{MW}$ berlangsung selama $2{,}5\,\text{jam}$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada peran fungsional di tingkat sistem tenaga listrik tanpa membahas detail rangkaian elektronika daya (lihat Bab 12). Sumber: U.S. DOE (2020), Electricity Storage Technologies Report; NREL (2025), Cost Projections for Utility-Scale Battery Storage.</p>
  <h4>Keterkaitan</h4><p>Fondasi konseptual untuk seluruh bab Buku 34 dan mengantar analisis variabilitas EBT pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan satuan daya (MW) dengan satuan energi (MWh) saat membandingkan ukuran fasilitas penyimpanan.</p>
  </details>
  <details>
  <summary><h3>B. Taksonomi teknologi penyimpanan berdasarkan domain fisik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada taksonomi teknologi penyimpanan berdasarkan domain fisik dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan teknologi penyimpanan skala utilitas ke dalam kategori mekanik, elektrokimia, kimia, termal, dan elektromagnetik.</p>
  <h4>Poin bahasan</h4><p>Penyimpanan mekanik (<em>pumped-storage hydro</em>, CAES, <em>flywheel</em>); elektrokimia (baterai Li-ion, <em>flow battery</em>); kimia (hidrogen hijau); perbandingan kepadatan energi gravimetrik dan volumetrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Kepadatan energi gravimetrik ($e_g$, Wh/kg); kepadatan energi volumetrik ($e_v$, Wh/L); densitas daya ($p_g$, W/kg); umur siklus (<em>cycle life</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan matriks empat kuadran (daya vs durasi) untuk menempatkan tiap teknologi: <em>flywheel</em> ($<15\,\text{menit}$), Li-ion ($1\text{–}4\,\text{jam}$), <em>flow battery</em> ($4\text{–}10\,\text{jam}$), PHS/CAES ($6\text{–}12+\,\text{jam}$), dan hidrogen (multi-hari hingga musiman).</p>
  <h4>Contoh &amp; latihan</h4><p>Berdasarkan data pembanding industri, rotor <em>flywheel</em> memiliki kepadatan energi $25\text{–}100\,\text{Wh/kg}$ namun sanggup melampaui $150.000$ siklus; paket baterai LFP berkisar $150\text{–}210\,\text{Wh/kg}$ dengan $4.000\text{–}8.000$ siklus. Latihan: klasifikasikan teknologi yang cocok untuk penyeimbangan frekuensi $5\,\text{menit}$ versus pergeseran beban harian $6\,\text{jam}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyimpanan termal bangunan (PCM/es) atau superkapasitor otomotif. Sumber: U.S. DOE (2020), Electricity Storage Technologies Report; NREL (2025), Cost Projections for Utility-Scale Battery Storage.</p>
  <h4>Keterkaitan</h4><p>Merujuk balik ke Bab 1A dan menjadi peta navigasi ke Bab 4–11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu jenis teknologi tunggal mampu menjadi solusi paling ekonomis untuk semua rentang durasi.</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi berdasarkan durasi layanan: daya versus energi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada klasifikasi berdasarkan durasi layanan: daya versus energi dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sistem penyimpanan berorientasi daya (<em>power-oriented</em>) dari sistem berorientasi energi (<em>energy-oriented</em>).</p>
  <h4>Poin bahasan</h4><p>Rasio energi-terhadap-daya ($E/P$ atau <em>C-rate</em>); perbedaan fungsi regulasi frekuensi cepat, <em>peak shaving</em> harian, dan penyimpanan jangka panjang (<em>long-duration energy storage</em>, LDES).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio durasi ($d = E/P$, jam); laju pengisian/pengosongan (<em>C-rate</em> $= 1/d$, $\text{h}^{-1}$); daya terpasang ($P_{\text{rated}}$, MW); kapasitas energi nominal ($E_{\text{nom}}$, MWh).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan kebutuhan <em>C-rate</em> maksimum dari durasi pelepasan desain: $C = P/E = 1/d$. Cocokkan rasio $E/P$ dengan kebutuhan kurva beban harian atau mingguan.</p>
  <h4>Contoh &amp; latihan</h4><p>Fasilitas BESS $100\,\text{MW}/400\,\text{MWh}$ memiliki durasi $d = 4\,\text{jam}$ ($0{,}25\,\text{C}$), sedangkan bank <em>flywheel</em> $20\,\text{MW}/5\,\text{MWh}$ memiliki durasi $d = 0{,}25\,\text{jam}$ ($4\,\text{C}$). Latihan: hitung kapasitas energi (MWh) yang diperlukan bila sistem $50\,\text{MW}$ harus menyuplai daya penuh selama $6\,\text{jam}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada parameter sistem; pemodelan degradasi sel akibat <em>C-rate</em> tinggi dibahas di Bab 7. Sumber: U.S. DOE (2020), Electricity Storage Technologies Report; NREL (2025), Cost Projections for Utility-Scale Battery Storage.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 1B dan menyiapkan perhitungan indikator kinerja di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Membeli sistem berdurasi $1\,\text{jam}$ ($1\,\text{C}$) untuk aplikasi <em>peak shaving</em> sore yang membutuhkan $4\,\text{jam}$ pelepasan.</p>
  </details>
  <details>
  <summary><h3>D. Evolusi kapasitas penyimpanan energi global dan peran PLTA pompa</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada evolusi kapasitas penyimpanan energi global dan peran plta pompa dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan proporsi historis PLTA pompa dibanding lonjakan cepat baterai skala utilitas dalam satu dekade terakhir.</p>
  <h4>Poin bahasan</h4><p>Dominasi kapasitas historis <em>pumped-storage hydro</em> ($>95\%$ kapasitas global sebelum 2020, sekitar $184\,\text{GW}$ pada 2017); pertumbuhan pesat PLTS + baterai sebagai paket kapasitas baru di jaringan modern.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas terpasang daya ($\text{GW}$); kapasitas energi ($\text{GWh}$); pangsa kapasitas teknologi ($\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan pangsa penambahan kapasitas baru tahunan ($\Delta P_i / \sum \Delta P$) terhadap total kapasitas terpasang kumulatif untuk memisahkan aset matang dari teknologi yang sedang tumbuh cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 2024, kombinasi surya dan baterai menyumbang $84\%$ dari penambahan kapasitas pembangkit baru di AS (SEIA &amp; Wood Mackenzie), sedangkan kapasitas global baterai terpasang mencapai sekitar $3\,\text{TWh}$ (mayoritas masih pada kendaraan listrik). Latihan: hitung rasio energi-terhadap-daya rata-rata bila $184\,\text{GW}$ PHS menyimpan $900\,\text{GWh}$.</p>
  <h4>Batas Cakupan</h4><p>Data historis bersumber dari laporan industri global; proyeksi kebijakan Indonesia dibahas khusus di Buku 35. Sumber: U.S. DOE (2020), Electricity Storage Technologies Report; NREL (2025), Cost Projections for Utility-Scale Battery Storage.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1A–1C ke studi kasus Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan total kapasitas baterai EV dunia dengan kapasitas baterai stasioner yang terhubung ke jaringan listrik.</p>
  </details>
  <details>
  <summary><h3>E. Hierarki skala penerapan: di belakang meter vs di depan meter</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada hierarki skala penerapan: di belakang meter vs di depan meter dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan konfigurasi <em>front-of-the-meter</em> (FTM) pada gardu/pembangkit utilitas dari <em>behind-the-meter</em> (BTM) di sisi pelanggan.</p>
  <h4>Poin bahasan</h4><p>Karakteristik FTM (10–500+ MW, interkoneksi tegangan menengah/tinggi, layanan sistem) versus BTM (kW–beberapa MW, pengelolaan tagihan beban puncak dan cadangan lokal); arsitektur <em>co-located</em> PLTS+BESS vs <em>standalone</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik interkoneksi (<em>point of common coupling</em>, PCC); faktor beban (<em>load factor</em>); kapasitas pengaman gardu ($S_{\text{tr}}$, MVA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi kepemilikan aset, struktur tarif, dan aturan pengiriman sinyal (<em>dispatch</em>) untuk menentukan apakah proyek tergolong FTM atau BTM sebelum memilih konfigurasi proteksi di Bab 12.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah PLTS $100\,\text{MWp}$ yang dipasangkan langsung dengan BESS $50\,\text{MW}/200\,\text{MWh}$ di balik satu gardu interkoneksi $150\,\text{kV}$ tergolong FTM <em>co-located</em>, sehingga dapat menahan lonjakan daya saat awan lewat dan membatasi <em>curtailment</em>. Latihan: sebutkan dua perbedaan regulasi operasi antara FTM dan BTM.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain instalasi baterai rumah tangga atau skema insentif atap surya residensial. Sumber: U.S. DOE (2020), Electricity Storage Technologies Report; NREL (2025), Cost Projections for Utility-Scale Battery Storage.</p>
  <h4>Keterkaitan</h4><p>Memperjelas ruang lingkup Buku 34 pada skala utilitas (FTM) menuju Bab 12–14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan asumsi biaya per kWh instalasi utilitas untuk memperkirakan harga sistem baterai rumah tangga.</p>
  </details>
  <details>
  <summary><h3>F. Batas cakupan Buku 34 terhadap Buku 32 dan Buku 35</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada batas cakupan buku 34 terhadap buku 32 dan buku 35 dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan pemisahan materi rekayasa penyimpanan skala utilitas dari desain sipil PLTA konvensional serta analisis ekonomi energi nasional.</p>
  <h4>Poin bahasan</h4><p>Materi yang dicakup (prinsip termomekanik/elektrokimia tingkat sistem, RTE, degradasi, LCOS dasar, aplikasi jaringan, studi kasus); materi yang dialihkan ke Buku 32 (bendungan, <em>penstock</em>, turbin hidrolik rinci) dan Buku 35 (bauran EBT, RUPTL, dan keekonomian proyek penuh).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas sistem (<em>system boundary</em>); rujukan lintas buku (Buku 32, Buku 34, Buku 35).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan uji cakupan tiga pertanyaan: (1) apakah fokus pada fungsi penyimpanan energi dua arah? (2) apakah berada pada tingkat sistem/mesin tanpa sintesis kimia sel? (3) apakah analisis biaya terbatas pada LCOS komparatif?</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk PLTA pompa Upper Cisokan $1.040\,\text{MW}$, neraca energi pompa-turbin, efisiensi siklus $70\text{–}80\%$, dan peran <em>peak shaving</em> Jawa-Bali dibahas di Buku 34, sedangkan perhitungan tebal dinding <em>penstock</em> dan stabilitas lereng bendungan dirujuk ke Buku 32. Latihan: tentukan buku rujukan untuk analisis tarif jual beli listrik (PPA) nasional.</p>
  <h4>Batas Cakupan</h4><p>Menjadi pedoman batas isi seluruh 18 bab Buku 34 dan mencegah tumpang tindih dengan rumpun tetangga. Sumber: U.S. DOE (2020), Electricity Storage Technologies Report; NREL (2025), Cost Projections for Utility-Scale Battery Storage.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan mengantar masuk ke Bab 2 mengenai kebutuhan fleksibilitas jaringan EBT variabel.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan pembahasan kimia katoda tingkat atom atau pemodelan keuangan pajak proyek lengkap ke dalam Buku 34.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Kebutuhan Fleksibilitas Jaringan dan Variabilitas EBT</h2></summary>

<p><strong>Catatan:</strong> Bab ini menganalisis tantangan operasi jaringan tenaga listrik ketika penetrasi pembangkit energi terbarukan variabel (VRE) seperti PLTS dan PLTB meningkat tajam, termasuk fenomena duck curve, kebutuhan laju tanjak daya (ramping), serta peran penyimpanan sebagai peredam ketidakpastian.</p>

  <details>
  <summary><h3>A. Karakteristik intermitensi PLTS dan PLTB pada skala jaringan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada karakteristik intermitensi plts dan pltb pada skala jaringan dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan variabilitas periodik yang dapat diprediksi dari fluktuasi stokastik jangka pendek akibat awan dan hembusan angin.</p>
  <h4>Poin bahasan</h4><p>Profil pembangkitan PLTS (siklus siang-malam, penurunan tajam akibat awan lewat); profil PLTB (fluktuasi kecepatan angin dan variabilitas musiman); perbedaan kapasitas terpasang dan faktor kapasitas (CF).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor kapasitas ($\text{CF} = E_{\text{aktual}}/(P_{\text{rated}} \cdot 8760)$); daya rata-rata ($P_{\text{avg}}$, MW); simpangan baku fluktuasi daya ($\sigma_P$, MW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung faktor kapasitas tahunan dari data energi tahunan, lalu pisahkan tren harian (deterministik) dari residu cuaca (stokastik) untuk menentukan ukuran cadangan cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>PLTS skala utilitas dengan faktor kapasitas $17\text{–}28\%$ (rata-rata $\sim 20\%$) menghasilkan sekitar $1.752\,\text{MWh}$ per tahun per $1\,\text{MWp}$, namun daya sesaatnya bisa turun dari $90\%$ ke $25\%$ dalam hitungan menit saat tertutup awan tebal. Latihan: hitung energi tahunan PLTS $50\,\text{MWp}$ pada CF $21\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas peramalan meteorologi satelit atau aerodinamika bilah turbin angin. Sumber: IEA (2024), Renewables 2024; U.S. DOE (2020), Electricity Storage Technologies Report.</p>
  <h4>Keterkaitan</h4><p>Menggunakan dasar Bab 1A untuk memodelkan beban bersih pada Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Mengira faktor kapasitas $20\%$ berarti pembangkit selalu menyalurkan $20\%$ daya secara konstan sepanjang hari.</p>
  </details>
  <details>
  <summary><h3>B. Fenomena duck curve dan lonjakan beban bersih sore hari</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada fenomena duck curve dan lonjakan beban bersih sore hari dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami perubahan kurva beban bersih (<em>net load</em>) akibat produksi surya tinggi di siang hari yang menghilang cepat menjelang puncak beban malam.</p>
  <h4>Poin bahasan</h4><p>Definisi beban bersih ($P_{\text{net}}(t) = P_{\text{load}}(t) - P_{\text{VRE}}(t)$); bagian perut (<em>belly</em>) siang hari berisiko <em>over-generation</em>; leher (<em>neck</em>) sore hari yang menuntut <em>ramping</em> tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban bersih ($P_{\text{net}}$, MW); beban total ($P_{\text{load}}$, MW); keluaran EBT variabel ($P_{\text{VRE}}$, MW); kedalaman penurunan siang ($\Delta P_{\text{belly}}$, MW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan deret waktu pembangkitan VRE dari deret waktu beban jam-jaman selama 24 jam. Identifikasi nilai minimum siang hari dan gradien kenaikan maksimum antara pukul 15.00 hingga 19.00.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika beban sistem pukul 13.00 adalah $1.200\,\text{MW}$ dan produksi PLTS mencapai $600\,\text{MW}$, beban bersih turun menjadi $600\,\text{MW}$. Pada pukul 18.00 saat PLTS menjadi $0\,\text{MW}$ dan beban naik ke $1.500\,\text{MW}$, sistem harus menanjak $900\,\text{MW}$ dalam $5\,\text{jam}$ ($180\,\text{MW/jam}$). Latihan: hitung gradien rata-rata bila beban pukul 19.00 mencapai $1.650\,\text{MW}$.</p>
  <h4>Batas Cakupan</h4><p>Analisis bersifat konseptual pada skala sistem harian; studi jaringan regional Indonesia dibahas di Buku 35. Sumber: IEA (2024), Renewables 2024; U.S. DOE (2020), Electricity Storage Technologies Report.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 2A dan menjadi dasar perhitungan laju tanjak daya di Bab 2C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap surplus daya siang hari dapat diatasi selamanya dengan mematikan pembangkit termal baseload yang memiliki batas minimum operasi teknis.</p>
  </details>
  <details>
  <summary><h3>C. Kebutuhan laju tanjak daya (ramping) dan fleksibilitas termal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada kebutuhan laju tanjak daya (ramping) dan fleksibilitas termal dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung laju perubahan daya maksimum (MW/menit) yang diperlukan pembangkit konvensional atau penyimpanan energi.</p>
  <h4>Poin bahasan</h4><p>Batas laju tanjak pembangkit uap/batu bara versus turbin gas siklus terbuka (OCGT) dan penyimpanan energi; dampak <em>cycling</em> termal terhadap biaya perawatan pembangkit fosil.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju tanjak daya ($R = dP/dt$, MW/menit atau $\%\,P_{\text{rated}}/\text{menit}$); waktu mulai (<em>start-up time</em>, menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan $R_{\text{req}} = \max |\Delta P_{\text{net}} / \Delta t|$ pada jendela $15\,\text{menit}$ dan $1\,\text{jam}$. Bandingkan terhadap laju tanjak gabungan armada termal yang sedang beroperasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika beban bersih melonjak $300\,\text{MW}$ dalam $30\,\text{menit}$, diperlukan $R_{\text{req}} = 10\,\text{MW/menit}$. BESS $100\,\text{MW}$ sanggup menanjak penuh dalam kurang dari $2\,\text{detik}$, sedangkan PLTU batu bara besar biasanya terbatas sekitar $1\text{–}3\%\,P_{\text{rated}}/\text{menit}$. Latihan: hitung jumlah unit PLTU $400\,\text{MW}$ ($2\%/\text{menit}$) yang dibutuhkan untuk mengejar $R_{\text{req}} = 24\,\text{MW/menit}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan kelelahan termal rotor turbin uap (lihat Buku 27–30). Sumber: IEA (2024), Renewables 2024; U.S. DOE (2020), Electricity Storage Technologies Report.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2B ke mitigasi pemangkasan energi pada Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengevaluasi kecukupan energi harian (MWh) tanpa memeriksa apakah armada sanggup memenuhi kecepatan tanjak (MW/menit).</p>
  </details>
  <details>
  <summary><h3>D. Curtailment energi terbarukan dan batas serapan jaringan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada curtailment energi terbarukan dan batas serapan jaringan dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis penyebab pemangkasan produksi EBT (<em>curtailment</em>) baik akibat surplus sistem maupun kemacetan transmisi lokal.</p>
  <h4>Poin bahasan</h4><p>Perbedaan <em>economic curtailment</em> (surplus sistem) dan <em>congestion curtailment</em> (batas termal saluran transmisi); nilai ekonomi energi yang terbuang; peran penyimpanan untuk menangkap energi terbuang.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio pemangkasan ($c = E_{\text{curt}} / E_{\text{pot}} \times 100\%$); kapasitas saluran ($P_{\text{line,max}}$, MW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung potensi energi hilang per hari dari luas area di atas batas serapan sistem: $E_{\text{curt}} = \int \max(0, P_{\text{avail}}(t) - P_{\text{cap}}(t))\,dt$. Evaluasi apakah biaya penyimpanan lebih rendah daripada nilai energi yang diselamatkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah PLTS $100\,\text{MWp}$ yang tersambung ke saluran terbatas $70\,\text{MW}$ akan mengalami pemangkasan hingga $30\,\text{MW}$ saat terik. Jika kondisi ini terjadi selama $2{,}5\,\text{jam/hari}$, energi yang terbuang sekitar $75\,\text{MWh/hari}$ atau $\sim 27.375\,\text{MWh/tahun}$ (bila seragam). Latihan: hitung kapasitas BESS $2\text{–}3\,\text{jam}$ yang diperlukan untuk menyerap $75\,\text{MWh}$ tersebut dengan $\eta_{\text{ch}} = 0{,}93$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema kompensasi regulasi <em>deemed dispatch</em> pada kontrak PPA. Sumber: IEA (2024), Renewables 2024; U.S. DOE (2020), Electricity Storage Technologies Report.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 2C dan menyiapkan perhitungan kebutuhan durasi penyimpanan di Bab 2E.</p>
  <h4>Kesalahan umum</h4><p>Memasang BESS di lokasi gardu yang salah (di luar titik kemacetan saluran) sehingga tetap tidak mampu menyerap surplus PLTS.</p>
  </details>
  <details>
  <summary><h3>E. Menentukan durasi penyimpanan minimum dari penetrasi VRE</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada menentukan durasi penyimpanan minimum dari penetrasi vre dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan kualitatif dan kuantitatif antara persentase penetrasi EBT variabel dan kebutuhan durasi penyimpanan (jam hingga musiman).</p>
  <h4>Poin bahasan</h4><p>Tahapan penetrasi: rendah ($<15\%$, fokus cadangan putar &amp; frekuensi); menengah ($15\text{–}40\%$, pergeseran harian $2\text{–}6\,\text{jam}$); tinggi ($>60\%$, kebutuhan multi-hari dan musiman).</p>
  <h4>Definisi &amp; notasi</h4><p>Pangsa VRE ($s_{\text{VRE}} = E_{\text{VRE}}/E_{\text{total}}$); durasi penyimpanan ($d$, jam); kehilangan penyimpanan (<em>storage loss</em>, $\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan selisih kumulatif energi ($\int (P_{\text{VRE}} - P_{\text{load}})\,dt$) selama $24\,\text{jam}$ (untuk harian) atau $365\,\text{hari}$ (untuk musiman). Amplitudo puncak-ke-lembah kurva kumulatif menunjukkan kapasitas energi penyimpanan yang diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem mikro atau pulau terpencil dengan penetrasi PLTS $40\%$, pergeseran beban siang ke malam membutuhkan $4\text{–}6\,\text{jam}$ durasi penyimpanan. Pada skenario harian $E_{\text{geser}} = 240\,\text{MWh}$ dengan beban malam $40\,\text{MW}$, durasi desain adalah $240/40 = 6\,\text{jam}$. Latihan: hitung kapasitas nominal BESS bila jendela <em>state-of-charge</em> (SoC) operasional dibatasi $10\text{–}90\%$ ($\Delta\text{SoC} = 0{,}8$).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan neraca energi awal; optimasi ekspansi kapasitas jaringan multi-tahun berada di Buku 35. Sumber: IEA (2024), Renewables 2024; U.S. DOE (2020), Electricity Storage Technologies Report.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan mengantar pembaca ke indikator kuantitatif inti di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kapasitas baterai hanya dari energi malam tanpa memperhitungkan batas jendela SoC yang dapat dipakai (<em>usable energy</em>).</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Besaran Dasar, Round-Trip Efficiency, dan Indikator Kinerja</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan indikator teknis baku untuk membandingkan berbagai teknologi penyimpanan secara adil: kapasitas nominal versus guna pakai, State of Charge (SoC), Depth of Discharge (DoD), efisiensi bolak-balik (round-trip efficiency/RTE), rugi-rugi diam (self-discharge), dan waktu respons.</p>

  <details>
  <summary><h3>A. Kapasitas nominal, kapasitas guna pakai, SoC, dan DoD</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada kapasitas nominal, kapasitas guna pakai, soc, dan dod dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan energi nameplate dari energi bersih yang benar-benar dapat dikirim ke jaringan listrik.</p>
  <h4>Poin bahasan</h4><p>Definisi <em>State of Charge</em> (SoC), <em>Depth of Discharge</em> (DoD), batas pengamanan atas/bawah ($\text{SoC}_{\min}, \text{SoC}_{\max}$), serta <em>usable energy</em> di sisi AC (<em>point of interconnection</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{SoC} = E_{\text{avail}}/E_{\text{nom}} \times 100\%$; $\text{DoD} = 100\% - \text{SoC}$; $E_{\text{usable}} = E_{\text{nom}} \cdot (\text{SoC}_{\max} - \text{SoC}_{\min}) \cdot \eta_{\text{dch}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan batas cadangan penyangga (buffer) serta rugi-rugi inverter dan transformator dari kapasitas DC nominal untuk memperoleh energi AC guna pakai yang dijanjikan pada kontrak.</p>
  <h4>Contoh &amp; latihan</h4><p>BESS dengan kapasitas DC nominal $100\,\text{MWh}$, jendela operasi $\text{SoC} = 10\text{–}90\%$ ($\Delta\text{SoC} = 0{,}80$), dan efisiensi pengosongan AC $\eta_{\text{dch}} = 0{,}94$ menghasilkan energi AC guna pakai sebesar $100 \times 0{,}80 \times 0{,}94 = 75{,}2\,\text{MWh}$. Latihan: berapa kapasitas DC nominal yang diperlukan jika kontrak mensyaratkan $100\,\text{MWh}$ AC guna pakai?</p>
  <h4>Batas Cakupan</h4><p>Parameter berlaku lintas teknologi baterai; pembahasan penuaan kapasitas akibat DoD dibahas di Bab 7. Sumber: U.S. DOE (2020), Electricity Storage Technologies Report; Lazard (2025), LCOE+ & LCOS.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 2E dan menjadi dasar perhitungan RTE pada Bab 3B.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan harga USD/kWh kapasitas DC mentah dengan USD/kWh energi AC guna pakai seolah keduanya sama.</p>
  </details>
  <details>
  <summary><h3>B. Efisiensi bolak-balik (Round-Trip Efficiency / RTE) AC-ke-AC</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada efisiensi bolak-balik (round-trip efficiency / rte) ac-ke-ac dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio energi listrik bersih yang dilepas kembali terhadap total energi listrik yang diserap pada titik sambung jaringan.</p>
  <h4>Poin bahasan</h4><p>Perbedaan RTE DC-DC vs AC-AC; komponen rugi-rugi pengisian, penyimpanan, pengosongan, dan beban bantu (<em>auxiliary load</em>: HVAC, pompa, kontrol); perbandingan RTE tipikal lintas teknologi.</p>
  <h4>Definisi &amp; notasi</h4><p>$\eta_{\text{RT}} = \frac{E_{\text{out,AC}}}{E_{\text{in,AC}} + E_{\text{aux}}} \times 100\%$; energi hilang $E_{\text{loss}} = E_{\text{in,AC}} + E_{\text{aux}} - E_{\text{out,AC}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan efisiensi tiap sub-komponen sepanjang rantai konversi (transformator $\times$ inverter $\times$ sel/media $\times$ inverter $\times$ transformator), lalu masukkan energi beban bantu selama siklus penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem BESS LFP dengan $\eta_{\text{inv}} = 0{,}97$, $\eta_{\text{DC-RT}} = 0{,}94$, dan rugi transformator $\eta_{\text{tr}} = 0{,}99$ memiliki RTE tanpa beban bantu sebesar $(0{,}99 \times 0{,}97)^2 \times 0{,}94 = 0{,}867$ ($86{,}7\%$). Jika beban bantu HVAC memakan $2\%$ dari energi masuk, RTE AC-AC bersih turun ke sekitar $85{,}0\%$. Latihan: hitung energi keluar jika $200\,\text{MWh}$ dimasukkan ke sistem dengan RTE $85\%$.</p>
  <h4>Batas Cakupan</h4><p>Definisi RTE di sini berlaku untuk sistem listrik-ke-listrik tanpa input bahan bakar tambahan (pengecualian CAES diabatik dijelaskan di Bab 9). Sumber: U.S. DOE (2020), Electricity Storage Technologies Report; Lazard (2025), LCOE+ & LCOS.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Bab 3A ke perhitungan rugi diam di Bab 3C serta pembandingan teknologi di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan RTE sel laboratorium ($>94\%$) sebagai RTE proyek skala utilitas di titik sambung AC ($80\text{–}88\%$).</p>
  </details>
  <details>
  <summary><h3>C. Rugi-rugi diam (self-discharge) dan waktu tahan penyimpanan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada rugi-rugi diam (self-discharge) dan waktu tahan penyimpanan dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur penurunan energi tersimpan selama sistem berada pada status siaga (<em>standby</em>) tanpa aliran daya utama ke jaringan.</p>
  <h4>Poin bahasan</h4><p>Perbedaan laju <em>self-discharge</em> sangat rendah pada PHS (penguapan) dan Li-ion ($0{,}05\text{–}0{,}15\%/\text{hari}$ + HVAC) dibanding laju tinggi pada <em>flywheel</em> ($0{,}5\text{–}2{,}0\%/\text{jam}$ akibat rugi bantalan magnetik/vakum).</p>
  <h4>Definisi &amp; notasi</h4><p>Laju pengosongan sendiri ($k_{\text{sd}}$, $\%/\text{jam}$ atau $\%/\text{hari}$); energi tersisa $E(t) = E_0 (1 - k_{\text{sd}})^t \approx E_0 e^{-k_{\text{sd}} t}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan rasio energi yang bertahan setelah durasi siaga $t_{\text{idle}}$ dan masukkan rugi daya parasitik ($P_{\text{idle}}$) ke dalam perhitungan biaya energi siaga.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah <em>flywheel</em> bermuatan $30\,\text{kWh}$ dengan rugi siaga $3\,\text{kW}$ kehilangan sekitar $10\%$ kapasitas per jam jika dibiarkan menganggur tanpa siklus (atau $\sim 50\%$ dalam $5\,\text{jam}$). Bandingkan dengan BESS LFP yang hanya kehilangan $\sim 0{,}1\%/\text{hari}$ di sel (ditambah daya HVAC). Latihan: hitung sisa energi awal $100\,\text{MWh}$ setelah siaga $10\,\text{hari}$ dengan $k_{\text{sd}} = 0{,}15\%/\text{hari}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan evaporasi waduk iklim tropis rinci (rujuk hidrologi Buku 32). Sumber: U.S. DOE (2020), Electricity Storage Technologies Report; Lazard (2025), LCOE+ & LCOS.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 3B sebelum membahas profil respons dinamis di Bab 3D.</p>
  <h4>Kesalahan umum</h4><p>Memakai <em>flywheel</em> untuk menahan energi cadangan berhari-hari tanpa memperhitungkan rugi siaga parasitiknya.</p>
  </details>
  <details>
  <summary><h3>D. Waktu respons, ramp rate, dan throughput energi tahunan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada waktu respons, ramp rate, dan throughput energi tahunan dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kelincahan respon daya serta beban kerja kumulatif tahunan suatu sistem penyimpanan energi.</p>
  <h4>Poin bahasan</h4><p>Perbedaan <em>step response time</em> (milidetik ke detik) untuk <em>flywheel</em>/BESS dibanding waktu mulai PLTA pompa ($1\text{–}3\,\text{menit}$) dan CAES ($5\text{–}15\,\text{menit}$); definisi <em>equivalent full cycles</em> (EFC) dan <em>throughput</em> tahunan.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{EFC} = \frac{E_{\text{discharged,annual}}}{E_{\text{usable}}}$; $\text{Throughput} = E_{\text{discharged,annual}}$ (MWh/tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat total energi keluar selama setahun penuh dari meteran AC, lalu bagi dengan energi guna pakai satu siklus untuk mendapatkan jumlah EFC sebagai masukan umur pakai.</p>
  <h4>Contoh &amp; latihan</h4><p>BESS $100\,\text{MWh}$ guna pakai yang melakukan satu siklus harian penuh selama $330\,\text{hari/tahun}$ menghasilkan throughput $33.000\,\text{MWh/tahun}$ atau $330\,\text{EFC/tahun}$. Jika umur desain adalah $4.500\,\text{EFC}$, umur pakainya secara siklus sekitar $4.500/330 = 13{,}6\,\text{tahun}$. Latihan: hitung EFC tahunan untuk sistem $50\,\text{MWh}$ yang mengalirkan $45.000\,\text{MWh/tahun}$.</p>
  <h4>Batas Cakupan</h4><p>Throughput merupakan besaran operasional dasar; dampak degradasi dan strategi <em>augmentation</em> dibahas di Bab 7. Sumber: U.S. DOE (2020), Electricity Storage Technologies Report; Lazard (2025), LCOE+ & LCOS.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3C ke layanan bantu frekuensi (Bab 14) dan biaya LCOS (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas garansi <em>annual throughput</em> dari pabrikan baterai ketika mengikutsertakan aset dalam pasar regulasi frekuensi berfrekuensi tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Tabel komparatif kinerja lima keluarga teknologi penyimpanan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada tabel komparatif kinerja lima keluarga teknologi penyimpanan dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun acuan pembanding terpadu bagi lima teknologi utama yang dibahas dalam Buku 34 agar tidak terjadi perbandingan berat sebelah.</p>
  <h4>Poin bahasan</h4><p>Perbandingan PHS, Li-ion (LFP), VRFB (<em>flow battery</em>), CAES (diabatik &amp; adiabatik), <em>flywheel</em>, dan hidrogen (elektroliser–sel bahan bakar) pada parameter: durasi, RTE, umur siklus, umur kalender, dan waktu respons.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter pembanding terstandar: $d$ (jam), $\eta_{\text{RT}}$ ($\%$), $N_{\text{cyc}}$ (siklus), $L_{\text{cal}}$ (tahun), $t_{\text{resp}}$ (detik/menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan satu tabel pembanding dengan rentang tipikal berbasis literatur otoritatif; tandai jelas apakah efisiensi yang ditulis termasuk bahan bakar eksternal (CAES diabatik) atau murni listrik-ke-listrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Ringkasan verifikasi: PHS ($6\text{–}12+\,\text{jam}$, RTE $70\text{–}85\%$, $30\text{–}50\,\text{tahun}$); LFP ($1\text{–}4\,\text{jam}$, RTE $85\text{–}92\%$ DC / $80\text{–}88\%$ AC, $4.000\text{–}8.000$ siklus); VRFB ($4\text{–}10\,\text{jam}$, RTE $70\text{–}80\%$, $12.000\text{–}20.000+$ siklus); CAES diabatik ($42\text{–}54\%$) / adiabatik ($60\text{–}75\%$); <em>flywheel</em> ($<15\,\text{menit}$, RTE $85\text{–}90\%$, $150.000+$ siklus); hidrogen ($31\text{–}45\%$ listrik-ke-listrik). Latihan: pilih dua kandidat terbaik untuk pergeseran beban $8\,\text{jam}$ harian.</p>
  <h4>Batas Cakupan</h4><p>Nilai numerik berupa rentang referensi industri 2020–2026; angka spesifik proyek wajib diverifikasi dari lembar data pemasok. Sumber: U.S. DOE (2020), Electricity Storage Technologies Report; Lazard (2025), LCOE+ & LCOS.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dan menjadi peta acuan sepanjang pembahasan teknis Bab 4 hingga Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengambil nilai efisiensi tertinggi dari studi laboratorium satu teknologi lalu membandingkannya dengan nilai AC-AC rata-rata teknologi lain.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Pumped-Storage Hydro (PLTA Pompa): Prinsip dan Neraca Energi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas fisika dasar dan neraca energi sistem pumped-storage hydro (PHS/PLTA pompa) sebagai teknologi penyimpanan energi mekanik berskala terbesar dan paling matang di dunia, dengan mengacu pada data proyek riil tanpa mengambil alih desain sipil bendungan di Buku 32.</p>

  <details>
  <summary><h3>A. Konfigurasi dasar dua waduk: closed-loop vs open-loop</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada konfigurasi dasar dua waduk: closed-loop vs open-loop dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan PLTA pompa berdaur tertutup (<em>closed-loop</em>) yang tidak terhubung langsung dengan sungai alami dari sistem <em>open-loop</em>.</p>
  <h4>Poin bahasan</h4><p>Waduk atas (<em>upper reservoir</em>), waduk bawah (<em>lower reservoir</em>), jalur tekan (<em>waterway/penstock</em>), rumah daya bawah tanah/permukaan; keuntungan lingkungan dan perizinan <em>closed-loop</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Tinggi jatuh bruto ($H_g$, m); volume waduk aktif ($V$, $\text{m}^3$); beda elevasi ($\Delta z = z_{\text{atas}} - z_{\text{bawah}}$, m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi apakah aliran alami sungai masuk ke waduk bawah/atas untuk mengklasifikasikan sistem sebagai <em>open-loop</em> atau <em>closed-loop</em>, lalu petakan volume air aktif yang dapat dipompa bolak-balik.</p>
  <h4>Contoh &amp; latihan</h4><p>PLTA pompa Upper Cisokan di Jawa Barat dirancang memanfaatkan dua waduk pada aliran sungai Cisokan dan Cirumamis (tipe <em>open-loop</em>) dengan kapasitas terpasang $4 \times 260\,\text{MW} = 1.040\,\text{MW}$. Latihan: sebutkan satu keunggulan utama sistem <em>closed-loop</em> dari sisi ekosistem sungai.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas geoteknik bendungan, stabilitas lereng, atau dimensi beton tubuh bendungan (lihat Buku 32). Sumber: World Bank (2019), P172256 Java-Bali PSH; U.S. DOE (2020), Electricity Storage Technologies Report.</p>
  <h4>Keterkaitan</h4><p>Membuka pembahasan teknologi mekanik setelah Bab 3E menuju neraca energi di Bab 4B.</p>
  <h4>Kesalahan umum</h4><p>Mengira waduk PLTA pompa selalu mengonsumsi air bersih terus-menerus seperti pembangkit uap berpendingin basah.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan energi potensial gravitasi dan volume waduk</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada persamaan energi potensial gravitasi dan volume waduk dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kapasitas energi tersimpan (MWh) suatu waduk PLTA pompa dari massa jenis air, volume aktif, tinggi jatuh efektif, dan efisiensi turbin.</p>
  <h4>Poin bahasan</h4><p>Turunan energi potensial $E_p = \rho g V H$; faktor rugi gesekan pipa (<em>head loss</em>); perbedaan daya mode pembangkitan ($P_{\text{gen}}$) dan daya serapan mode pompa ($P_{\text{pump}}$).</p>
  <h4>Definisi &amp; notasi</h4><p>$E_{\text{gen}} = \frac{\rho g V H_{\text{net}} \eta_t}{3{,}6 \times 10^9}$ (MWh); $\rho = 1.000\,\text{kg/m}^3$; $g = 9{,}81\,\text{m/s}^2$; $H_{\text{net}}$ (m); $\eta_t$ (efisiensi turbin-generator).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan tinggi jatuh bersih $H_{\text{net}} = H_g - h_f$, substitusikan volume aktif $V$ dalam $\text{m}^3$, dan bagi Joule dengan $3{,}6 \times 10^9$ untuk memperoleh MWh.</p>
  <h4>Contoh &amp; latihan</h4><p>Waduk aktif bervolume $V = 10 \times 10^6\,\text{m}^3$ pada tinggi jatuh efektif $H_{\text{net}} = 250\,\text{m}$ dan efisiensi turbin-generator $\eta_t = 0{,}88$ menghasilkan energi $E_{\text{gen}} = (1000 \times 9{,}81 \times 10^7 \times 250 \times 0{,}88)/(3{,}6 \times 10^9) = 5.995\,\text{MWh} \approx 6{,}0\,\text{GWh}$. Latihan: hitung volume waduk aktif minimum untuk menyimpan $4.000\,\text{MWh}$ pada $H_{\text{net}} = 300\,\text{m}$ dan $\eta_t = 0{,}86$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi tinggi jatuh efektif konstan selama pengosongan; variasi muka air sesaat dianalisis secara lebih detail di Buku 32. Sumber: World Bank (2019), P172256 Java-Bali PSH; U.S. DOE (2020), Electricity Storage Technologies Report.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 4A dan menjadi masukan perhitungan efisiensi bolak-balik PHS di Bab 4C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tinggi jatuh bruto $H_g$ tanpa mengurangi rugi gesekan hidrolik $h_f$ sehingga kapasitas energi terlalu tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Rincian rugi-rugi dan efisiensi siklus PLTA pompa</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada rincian rugi-rugi dan efisiensi siklus plta pompa dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan efisiensi tiap tahap pada mode pompa dan mode turbin untuk menjelaskan mengapa RTE tipikal PHS berada pada rentang $70\text{–}85\%$.</p>
  <h4>Poin bahasan</h4><p>Rugi listrik transformator/motor-generator, rugi mekanik bantalan, rugi hidrolik pompa ($\eta_p$), rugi gesekan <em>penstock</em> dua arah ($h_{f,p}$ dan $h_{f,t}$), dan rugi turbin ($\eta_t$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\eta_{\text{RT,PHS}} = \left(\frac{H_g - h_{f,t}}{H_g + h_{f,p}}\right) \cdot \eta_p \cdot \eta_t \cdot \eta_{\text{em}}^2 \cdot \eta_{\text{tr}}^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan efisiensi hidrolik bersih untuk kedua arah operasi (pompa melawan $H_g + h_{f,p}$, turbin mendapat $H_g - h_{f,t}$), kemudian kalikan efisiensi mesin listrik dan transformator.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $H_g = 250\,\text{m}$, $h_{f,p} = h_{f,t} = 10\,\text{m}$, $\eta_p = 0{,}92$, $\eta_t = 0{,}90$, $\eta_{\text{em}} = 0{,}98$, dan $\eta_{\text{tr}} = 0{,}99$, maka $\eta_{\text{RT,PHS}} = (240/260) \times 0{,}92 \times 0{,}90 \times 0{,}98^2 \times 0{,}99^2 = 0{,}719$ ($71{,}9\%$). Latihan: berapa kenaikan RTE jika rugi gesekan pipa berhasil dipangkas dari $10\,\text{m}$ menjadi $5\,\text{m}$?</p>
  <h4>Batas Cakupan</h4><p>Persamaan mengasumsikan debit rancangan nominal; kinerja beban parsial dibahas di Bab 5B. Sumber: World Bank (2019), P172256 Java-Bali PSH; U.S. DOE (2020), Electricity Storage Technologies Report.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 4B dan terhubung langsung ke tabel pembanding Bab 3E.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan efisiensi pompa dan turbin saja ($0{,}92 \times 0{,}90 = 82{,}8\%$) tanpa memasukkan faktor rasio tinggi jatuh dan rugi listrik.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan debit aliran dan waktu pengisian/pengosongan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada perhitungan debit aliran dan waktu pengisian/pengosongan dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung laju aliran volumetrik air ($Q$) yang diperlukan untuk mencapai daya keluaran target dan menentukan durasi operasi penuh.</p>
  <h4>Poin bahasan</h4><p>Hubungan daya hidrolik-listrik ($P = \rho g Q H_{\text{net}} \eta$); perbandingan debit mode pompa ($Q_p$) terhadap mode turbin ($Q_t$); durasi pelepasan $d = V/Q_t$.</p>
  <h4>Definisi &amp; notasi</h4><p>$Q_t = \frac{P_{\text{gen}}}{\rho g H_{\text{net}} \eta_t}$ ($\text{m}^3/\text{s}$); $d = \frac{V}{3.600 \cdot Q_t}$ (jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan daya dari MW ke Watt, lalu hitung debit air per unit dan total seluruh unit. Periksa bahwa volume waduk aktif cukup untuk durasi beban puncak yang ditargetkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu unit turbin $260\,\text{MW}$ pada $H_{\text{net}} = 270\,\text{m}$ dan $\eta_t = 0{,}90$ membutuhkan debit $Q_t = 260 \times 10^6 / (1000 \times 9{,}81 \times 270 \times 0{,}90) = 109{,}1\,\text{m}^3/\text{s}$. Untuk 4 unit serentak ($1.040\,\text{MW}$), debit total $436{,}4\,\text{m}^3/\text{s}$. Latihan: hitung berapa jam penuh waduk $10 \times 10^6\,\text{m}^3$ dapat beroperasi pada debit total tersebut.</p>
  <h4>Batas Cakupan</h4><p>Debit bersifat tunak tanpa perhitungan gelombang tekanan <em>water hammer</em> (dibahas di Buku 32). Sumber: World Bank (2019), P172256 Java-Bali PSH; U.S. DOE (2020), Electricity Storage Technologies Report.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 4B–4C menuju pilihan mesin pompa-turbin di Bab 5A.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengonversi satuan detik ke jam ($3.600$) saat menghitung durasi operasi dari volume waduk.</p>
  </details>
  <details>
  <summary><h3>E. Kelebihan, keterbatasan geografis, dan umur aset PHS</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada kelebihan, keterbatasan geografis, dan umur aset phs dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai posisi strategis PLTA pompa untuk penyimpanan daya besar berumur panjang sekaligus menyoroti kendala waktu konstruksi dan topografi.</p>
  <h4>Poin bahasan</h4><p>Umur layanan $40\text{–}60\,\text{tahun}$ tanpa degradasi kapasitas energi; waktu konstruksi panjang ($7\text{–}12\,\text{tahun}$); ketergantungan pada beda elevasi dan geologi; biaya modal awal tinggi namun biaya siklus rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketersediaan aset (<em>availability</em>, $\%$); masa konstruksi (tahun); masa manfaat desain ($L_{\text{cal}}$, tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kelayakan awal lokasi berdasarkan rasio panjang terowongan terhadap tinggi jatuh ($L/H < 10$ umumnya dianggap ekonomis) dan jarak terhadap jaringan transmisi utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Proyek Upper Cisokan dirancang dengan kapasitas $1.040\,\text{MW}$ untuk menopang keandalan sistem Jawa-Bali; riwayat perencanaannya dimulai sejak studi 1990-an hingga pembiayaan ulang pasca 2017 menunjukkan panjangnya siklus pengembangan PLTA pompa dibanding BESS ($1\text{–}2\,\text{tahun}$). Latihan: sebutkan dua syarat topografi utama untuk calon lokasi PHS.</p>
  <h4>Batas Cakupan</h4><p>Analisis geologi rinci dan kelayakan sosial lingkungan dibahas pada dokumen AMDAL/LARAP khusus, bukan di Buku 34. Sumber: World Bank (2019), P172256 Java-Bali PSH; U.S. DOE (2020), Electricity Storage Technologies Report.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dan mengantar ke desain operasional mesin di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap PLTA pompa dapat dibangun cepat di daerah dataran rendah hanya karena dekat dengan pusat beban listrik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Desain Sistem, Pengendalian Kecepatan, dan Batas Cakupan PLTA Pompa</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan konfigurasi mesin pompa-turbin (reversible Francis vs ternary), keuntungan teknologi kecepatan variabel (variable-speed PSH) untuk menyeimbangkan EBT, serta batas cakupan terhadap desain hidrolik rinci di Buku 32.</p>

  <details>
  <summary><h3>A. Unit Francis reversibel versus konfigurasi ternary</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada unit francis reversibel versus konfigurasi ternary dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan dua arsitektur mesin utama PLTA pompa modern dari sudut pandang waktu transisi pompa-ke-turbin dan biaya.</p>
  <h4>Poin bahasan</h4><p><em>Reversible Francis pump-turbine</em> (satu rotor berputar balik arah saat berganti mode, paling hemat biaya, digunakan di mayoritas proyek modern seperti Upper Cisokan); unit <em>ternary</em> (poros sama berisi turbin dan pompa terpisah untuk transisi lebih cepat).</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu peralihan mode ($t_{\text{switch}}$, detik/menit); kecepatan putar sinkron ($n_s = 120 f / p$, rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kebutuhan kecepatan transisi mode jaringan terhadap anggaran biaya modal untuk memilih apakah unit reversibel atau <em>ternary</em> yang lebih sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p>Upper Cisokan memakai $4$ unit <em>Francis pump-turbine</em> reversibel berkapasitas $260\,\text{MW}$ mode turbin ($275\,\text{MW}$ mode pompa). Sistem <em>ternary</em> dapat berpindah dari pompa ke turbin dalam hitungan puluhan detik karena arah putar poros tidak berubah. Latihan: hitung kecepatan sinkron generator $50\,\text{Hz}$ dengan $p = 12$ kutub.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan bentuk profil sudu Francis atau analisis CFD kavitasi (rujuk Buku 32). Sumber: World Bank (2019), P172256 Java-Bali PSH; PLN (2019), Upper Cisokan PSH Documentation.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 4D menuju teknologi kecepatan variabel pada Bab 5B.</p>
  <h4>Kesalahan umum</h4><p>Mengira daya input mode pompa selalu sama persis dengan daya output nominal mode turbin.</p>
  </details>
  <details>
  <summary><h3>B. PLTA pompa kecepatan variabel (variable-speed PSH)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada plta pompa kecepatan variabel (variable-speed psh) dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana generator asinkron terumpan ganda (DFIG) atau konverter penuh memungkinkan pengaturan daya saat memompa.</p>
  <h4>Poin bahasan</h4><p>Keterbatasan unit kecepatan tetap (pompa hanya bisa beroperasi di daya penuh atau mati); keuntungan <em>variable-speed</em>: dapat mengikuti fluktuasi daya PLTS/PLTB saat memompa dan meningkatkan efisiensi beban parsial.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang slip kecepatan ($s = (n_s - n)/n_s$, biasanya $\pm 5\text{–}10\%$); efisiensi beban parsial ($\eta(P)$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva konsumsi daya mode pompa kecepatan tetap (diskrit) dengan mode kecepatan variabel (kontinu, biasanya $60\text{–}100\%$ daya nominal) untuk menilai kemampuan penyerapan EBT variabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada PLTA pompa kecepatan tetap $250\,\text{MW}$, jika surplus PLTS hanya $120\,\text{MW}$, pompa tidak bisa menyerapnya tanpa menarik sisa $130\,\text{MW}$ dari pembangkit lain. Unit kecepatan variabel yang dapat turun ke $60\%$ ($150\,\text{MW}$) jauh lebih fleksibel merespons EBT. Latihan: hitung daya minimum mode pompa untuk unit $300\,\text{MW}$ dengan rentang operasi $65\text{–}100\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema modulasi elektronika daya inverter DFIG secara rinci (lihat Bab 12 untuk pengantar PCS). Sumber: World Bank (2019), P172256 Java-Bali PSH; PLN (2019), Upper Cisokan PSH Documentation.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5A dan menjelaskan kontribusi PHS pada layanan bantu di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua PLTA pompa mampu mengatur daya mode pompa secara mulus dari $0\%$ hingga $100\%$.</p>
  </details>
  <details>
  <summary><h3>C. Inersia mekanik, gubernur, dan stabilitas frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada inersia mekanik, gubernur, dan stabilitas frekuensi dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran massa berputar (rotor generator-turbin) pada PLTA pompa sebagai penyedia inersia fisik bagi sistem tenaga listrik.</p>
  <h4>Poin bahasan</h4><p>Konstanta inersia mekanik ($H_i$, detik); aksi gubernur kecepatan (<em>droop</em> $4\text{–}5\%$) dalam merespons penurunan frekuensi; keuntungan inersia fisik dibanding inersia sintetik berbasis inverter.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta inersia $H_i = \frac{\frac{1}{2} J \omega_s^2}{S_{\text{rated}}}$ (detik); laju perubahan frekuensi ($\text{RoCoF} = \frac{f_0 \Delta P}{2 H_{\text{sys}} S_{\text{sys}}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung energi kinetik total rotor sinkron yang terhubung langsung ke jaringan untuk memperkirakan seberapa besar sumbangan PLTA pompa dalam memperlambat laju jatuh frekuensi saat pembangkit besar lepas.</p>
  <h4>Contoh &amp; latihan</h4><p>Unit PLTA pompa $260\,\text{MW}$ dengan faktor daya $0{,}9$ ($S = 289\,\text{MVA}$) dan konstanta inersia $H_i = 3{,}5\,\text{s}$ menyimpan energi kinetik putar sekitar $3{,}5 \times 289 = 1.011{,}5\,\text{MJ}$ yang secara alami menopang kestabilan jaringan selama detik-detik awal gangguan. Latihan: hitung energi kinetik total dari 4 unit serupa yang berputar serentak.</p>
  <h4>Batas Cakupan</h4><p>Analisis transien stabilitas jaringan multi-mesin berada di luar cakupan Buku 34. Sumber: World Bank (2019), P172256 Java-Bali PSH; PLN (2019), Upper Cisokan PSH Documentation.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5B ke layanan inersia dan regulasi frekuensi Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap PLTA pompa tidak memberikan kontribusi stabilitas jaringan saat tidak sedang menghasilkan daya penuh.</p>
  </details>
  <details>
  <summary><h3>D. Pertimbangan lingkungan, sedimentasi, dan manajemen air</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada pertimbangan lingkungan, sedimentasi, dan manajemen air dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tantangan operasional non-listrik utama pada fasilitas PLTA pompa di iklim tropis seperti Indonesia.</p>
  <h4>Poin bahasan</h4><p>Fluktuasi muka air waduk cepat (<em>rapid drawdown</em>) yang memicu risiko longsor tebing; pengendapan sedimen pada waduk; evaporasi dan pemeliharaan kualitas air pada sistem <em>open-loop</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju penurunan muka air ($dh/dt$, m/jam); laju sedimentasi tahunan ($\text{m}^3/\text{tahun}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kesesuaian laju penurunan muka air operasional terhadap batas stabilitas lereng serta jadwalkan pengerukan sedimen berkala agar volume aktif waduk tidak menyusut.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika luas permukaan waduk atas $1{,}0\,\text{km}^2$ ($10^6\,\text{m}^2$) dan debit pengosongan penuh $400\,\text{m}^3/\text{s}$, maka laju turun muka air mencapai $(400 \times 3600)/10^6 = 1{,}44\,\text{m/jam}$. Latihan: hitung penurunan muka air dalam $3\,\text{jam}$ operasi penuh dengan asumsi dinding waduk vertikal.</p>
  <h4>Batas Cakupan</h4><p>Mitigasi sosial dan pembebasan lahan dirujuk ke dokumen AMDAL/LARAP resmi. Sumber: World Bank (2019), P172256 Java-Bali PSH; PLN (2019), Upper Cisokan PSH Documentation.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 4E dengan aspek pemeliharaan jangka panjang.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan dampak fluktuasi muka air harian yang tinggi terhadap keamanan tepian waduk.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan batas cakupan PLTA pompa terhadap Buku 32</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada ringkasan batas cakupan plta pompa terhadap buku 32 dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan garis batas topik antara Buku 34 (operasi penyimpanan energi dua arah) dan Buku 32 (rekayasa sipil dan turbin PLTA).</p>
  <h4>Poin bahasan</h4><p>Pembagian bahasan: Buku 34 mencakup neraca energi simpan-lepas, RTE siklus, fleksibilitas daya, dan peran jaringan; Buku 32 mencakup hidrologi, struktur bendungan, <em>penstock</em>, katup pengaman, dan desain detail turbin hidrolik.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar periksa batas cakupan: 5 topik di Buku 34 vs 5 topik di Buku 32.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar periksa cakupan untuk memastikan pembahasan PLTA pompa di naskah tidak menyalin teori mekanika fluida <em>penstock</em> atau desain tulangan bendungan dari Buku 32.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagai contoh, perhitungan koefisien kerugian gesek Darcy-Weisbach di <em>penstock</em> sepanjang $2\,\text{km}$ dan analisis gelombang tekanan <em>water hammer</em> diserahkan ke Buku 32; di Buku 34, rugi tersebut cukup diringkas sebagai $h_f = 10\,\text{m}$ untuk menghitung $\eta_{\text{RT,PHS}}$. Latihan: sebutkan dua parameter dari Buku 32 yang dipakai langsung sebagai input di Buku 34.</p>
  <h4>Batas Cakupan</h4><p>Menutup bagian PLTA pompa (Bab 4–5) sebelum beralih ke baterai skala utilitas (Bab 6–8). Sumber: World Bank (2019), P172256 Java-Bali PSH; PLN (2019), Upper Cisokan PSH Documentation.</p>
  <h4>Keterkaitan</h4><p>Berpindah dari teknologi mekanik air (Bab 4–5) menuju penyimpanan elektrokimia di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan persamaan desain hidrolik detail di dalam buku penyimpanan utilitas sehingga menduplikasi Buku 32.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Sistem Penyimpanan Baterai Lithium-Ion (BESS Li-ion)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas arsitektur sistem penyimpanan baterai skala utilitas berbasis lithium-ion (khususnya LFP dan NMC), mulai dari sel ke rak dan kontainer, komposisi biaya terpasang, hingga peran Battery Management System (BMS) pada operasi jaringan.</p>

  <details>
  <summary><h3>A. Perbandingan kimia LFP versus NMC untuk skala utilitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada perbandingan kimia lfp versus nmc untuk skala utilitas dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan dua kimia Li-ion paling umum di jaringan listrik dari sisi keselamatan termal, umur siklus, kepadatan energi, dan biaya.</p>
  <h4>Poin bahasan</h4><p>Lithium Iron Phosphate (LFP) sebagai standar dominan skala utilitas berkat kestabilan termal tinggi dan bebas kobalt; Nickel Manganese Cobalt (NMC) untuk lokasi dengan keterbatasan lahan karena kepadatan energi lebih tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan nominal sel ($V_{\text{nom}}$: LFP $3{,}2\,\text{V}$, NMC $3{,}6\text{–}3{,}7\,\text{V}$); kepadatan energi paket ($e_g$, Wh/kg); umur siklus ($N_{\text{cyc}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan kriteria proyek: bila lahan tersedia dan siklus harian tinggi, pilih LFP; bila jejak ruang sangat sempit (misalnya gardu perkotaan), evaluasi NMC beserta proteksi kebakaran ekstra.</p>
  <h4>Contoh &amp; latihan</h4><p>Data pembanding 2025–2026 menunjukkan LFP mencapai $4.000\text{–}8.000$ siklus dengan RTE AC-AC $86\text{–}90\%$ dan LCOS $2\text{–}4\,\text{jam}$ sekitar USD $90\text{–}140/\text{MWh}$, sedangkan NMC berada di kisaran $4.000\text{–}7.000$ siklus dengan biaya sedikit lebih tinggi. Latihan: sebutkan dua alasan mengapa LFP menggeser NMC pada proyek BESS stasioner.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sintesis material katoda atau proses tambang litium/kobalt. Sumber: NREL (2025), Cost Projections for Utility-Scale Battery Storage; Lazard (2025), LCOE+ & LCOS.</p>
  <h4>Keterkaitan</h4><p>Mengantar pembaca dari PLTA pompa (Bab 4–5) ke teknologi baterai utama.</p>
  <h4>Kesalahan umum</h4><p>Memilih NMC semata-mata karena kepadatan energinya tinggi seperti pada mobil listrik, padahal BESS utilitas tidak menuntut bobot ringan.</p>
  </details>
  <details>
  <summary><h3>B. Hierarki perangkat keras: sel, modul, rak, dan kontainer</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada hierarki perangkat keras: sel, modul, rak, dan kontainer dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana tegangan dan kapasitas diskalakan dari sel tunggal hingga mencapai sistem ratusan MWh.</p>
  <h4>Poin bahasan</h4><p>Susunan seri untuk menaikkan tegangan DC (biasanya $1.000\text{–}1.500\,\text{V}_{\text{DC}}$) dan susunan paralel untuk memperbesar kapasitas arus/energi; kontainer 20–40 kaki berkapasitas $3\text{–}5+\,\text{MWh}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan string $V_{\text{str}} = N_s \cdot V_{\text{sel}}$; kapasitas total $E_{\text{rak}} = N_s \cdot N_p \cdot V_{\text{sel}} \cdot Q_{\text{sel}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah sel seri yang dibutuhkan untuk mencapai tegangan bus DC inverter nominal, lalu tentukan jumlah string paralel untuk memenuhi kebutuhan MWh kontrak.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk membangun bus DC nominal $1.331\,\text{V}$ dari sel LFP $3{,}2\,\text{V}$, diperlukan $N_s = 1331/3{,}2 \approx 416$ sel seri. Jika satu kontainer menampung $4\,\text{MWh}$, maka proyek BESS $100\,\text{MW}/400\,\text{MWh}$ memerlukan $100$ kontainer baterai. Latihan: hitung tegangan nominal string bila dipakai $384$ sel LFP seri.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain papan sirkuit sel atau pengelasan laser busbar pabrikan. Sumber: NREL (2025), Cost Projections for Utility-Scale Battery Storage; Lazard (2025), LCOE+ & LCOS.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 6A menuju peran BMS di Bab 6C.</p>
  <h4>Kesalahan umum</h4><p>Menyambung paralel string dengan tingkat SoC yang berbeda jauh sehingga memicu arus sirkulasi besar.</p>
  </details>
  <details>
  <summary><h3>C. Fungsi Battery Management System (BMS) pada skala utilitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada fungsi battery management system (bms) pada skala utilitas dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami arsitektur pemantauan tegangan, arus, dan suhu berjenjang serta algoritma penyeimbangan sel (<em>cell balancing</em>).</p>
  <h4>Poin bahasan</h4><p>Pemantauan <em>State of Charge</em> (SoC) dan <em>State of Health</em> (SoH); proteksi <em>over-voltage</em>, <em>under-voltage</em>, <em>over-current</em>, dan <em>over-temperature</em>; komunikasi BMS ke <em>Energy Management System</em> (EMS).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas sel ($V_{\min}, V_{\max}$); ketidakseimbangan tegangan ($\Delta V_{\text{cell}}$, mV); laju penyeimbangan pasif/aktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa rantai sinyal tiga lapis: BMS sel/modul melaporkan batas arus aman ($I_{\text{ch,max}}, I_{\text{dch,max}}$) ke EMS, lalu EMS membagi perintah daya ke tiap PCS (Bab 12).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada baterai LFP, kurva tegangan terhadap SoC sangat datar di rentang $20\text{–}80\%$ (hanya berubah beberapa puluh mV), sehingga BMS tidak boleh mengandalkan pembacaan tegangan semata dan wajib memadukan <em>coulomb counting</em> dengan kalibrasi penuh ($100\%$ SoC) berkala. Latihan: sebutkan dua risiko bila BMS gagal mendeteksi satu sel lemah di dalam string seri.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kode firmware tertanam atau filter Kalman matematis tingkat lanjut. Sumber: NREL (2025), Cost Projections for Utility-Scale Battery Storage; Lazard (2025), LCOE+ & LCOS.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6B dan menyiapkan pembahasan degradasi serta termal di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan indikator SoC dari sistem tanpa prosedur kalibrasi periodik pada kimia LFP yang berpelat tegangan datar.</p>
  </details>
  <details>
  <summary><h3>D. Komposisi biaya terpasang BESS (pack vs balance-of-plant)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada komposisi biaya terpasang bess (pack vs balance-of-plant) dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan harga paket baterai (USD/kWh pack) dari biaya total sistem terpasang di lapangan (<em>turnkey installed CAPEX</em>).</p>
  <h4>Poin bahasan</h4><p>Komponen biaya: paket baterai/rak, inverter/PCS, transformator &amp; <em>switchgear</em>, HVAC/pendingin cair, pekerjaan sipil, proteksi kebakaran, biaya EPC, dan interkoneksi jaringan.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya paket ($C_{\text{pack}}$, USD/kWh); biaya terpasang ($C_{\text{inst}}$, USD/kWh atau USD/kW); rasio <em>balance-of-plant</em> (BoP).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan komponen biaya berbasis daya (PCS, transformator, interkoneksi; USD/kW) dari komponen biaya berbasis energi (rak baterai, kontainer; USD/kWh) saat membandingkan durasi $2\,\text{jam}$ versus $4\,\text{jam}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Berdasarkan acuan BloombergNEF (2024) dan NREL (2025), harga rata-rata paket sel Li-ion turun sekitar USD $115/\text{kWh}$, namun biaya BESS utilitas terpasang tetap berada di rentang USD $125\text{–}334/\text{kWh}$ karena adanya PCS, pendingin, sipil, dan interkoneksi. Latihan: hitung perkiraan CAPEX proyek $50\,\text{MW}/200\,\text{MWh}$ pada biaya terpasang USD $250/\text{kWh}$.</p>
  <h4>Batas Cakupan</h4><p>Analisis harga hanya untuk pembandingan teknis; pemodelan pajak dan pembiayaan proyek penuh ada di Buku 35. Sumber: NREL (2025), Cost Projections for Utility-Scale Battery Storage; Lazard (2025), LCOE+ & LCOS.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung bagi perhitungan LCOS pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan berita harga sel pabrik USD $100/\text{kWh}$ sebagai anggaran total pembangunan fasilitas BESS di gardu induk.</p>
  </details>
  <details>
  <summary><h3>E. Arsitektur pendingin udara versus pendingin cair (liquid cooling)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada arsitektur pendingin udara versus pendingin cair (liquid cooling) dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efektivitas manajemen termal pada kontainer BESS padat energi.</p>
  <h4>Poin bahasan</h4><p>Pendinginan udara paksa (HVAC konvensional, biaya awal rendah namun gradien suhu antarsel lebih lebar) versus pendinginan cair (<em>cold plate</em> glikol-air, keseragaman suhu $\Delta T < 3\text{–}5^\circ\text{C}$, kepadatan kontainer lebih tinggi).</p>
  <h4>Definisi &amp; notasi</h4><p>Gradien suhu maksimum dalam rak ($\Delta T_{\max}$, $^\circ\text{C}$); daya parasitik pendingin ($P_{\text{cool}}$, kW atau $\%$ beban bantu).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kebutuhan pembuangan kalor Joule maksimum $Q_{\text{gen}} = I^2 R_{\text{int}}$ saat siklus pengosongan penuh di suhu lingkungan tropis ($35\text{–}40^\circ\text{C}$) untuk menentukan kapasitas chiller/HVAC.</p>
  <h4>Contoh &amp; latihan</h4><p>Kontainer $4\,\text{MWh}$ yang bekerja pada $0{,}5\,\text{C}$ ($2\,\text{MW}$) dengan efisiensi satu arah $95\%$ melepas kalor internal sekitar $100\,\text{kW}$. Pendingin cair menjaga sel tetap di rentang ideal $20\text{–}30^\circ\text{C}$ dengan deviasi antarsel $<3^\circ\text{C}$ sehingga menekan laju degradasi. Latihan: hitung beban panas total bila efisiensi satu arah turun menjadi $92\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain pipa chiller bangunan atau fluida refrigeran rinci. Sumber: NREL (2025), Cost Projections for Utility-Scale Battery Storage; Lazard (2025), LCOE+ & LCOS.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6D ke mekanisme penuaan termal pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Merancang kapasitas HVAC berdasarkan suhu rata-rata harian tahunan alih-alih suhu maksimum siang hari saat BESS melepaskan daya penuh.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Degradasi, Cycle Life, Calendar Aging, dan Manajemen Termal BESS</h2></summary>

<p><strong>Catatan:</strong> Bab ini menganalisis penurunan kapasitas dan kenaikan resistansi internal baterai selama operasi jangka panjang, membedakan penuaan kalender dari penuaan siklus, serta merancang strategi oversizing dan augmentation agar energi kontrak tetap terpenuhi sepanjang umur proyek.</p>

  <details>
  <summary><h3>A. Mekanisme penuaan kalender versus penuaan siklus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada mekanisme penuaan kalender versus penuaan siklus dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan degradasi akibat waktu dan suhu simpan (<em>calendar aging</em>) dari degradasi akibat arus dan DoD berulang (<em>cycle aging</em>).</p>
  <h4>Poin bahasan</h4><p>Pertumbuhan lapisan <em>solid electrolyte interphase</em> (SEI) yang mengonsumsi ion litium aktif; pengaruh suhu tinggi dan SoC tinggi pada <em>calendar aging</em>; pengaruh DoD dalam dan <em>C-rate</em> tinggi pada <em>cycle aging</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{SoH} = \frac{E_{\text{aktual}}}{E_{\text{BOL}}} \times 100\%$; kehilangan kapasitas total $\Delta Q_{\text{tot}} \approx \Delta Q_{\text{cal}}(T, \text{SoC}, t) + \Delta Q_{\text{cyc}}(T, \text{DoD}, C, \text{EFC})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kedua komponen secara terpisah: proyek yang jarang bersiklus (cadangan) didominasi penuaan kalender, sedangkan proyek regulasi frekuensi harian didominasi penuaan siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada umur pakai utilitas tipikal $10\text{–}13\,\text{tahun}$, batas akhir umur (<em>End of Life</em>, EoL) sering ditetapkan pada $\text{SoH} = 70\text{–}80\%$. Jika sel kehilangan $1{,}2\%/\text{tahun}$ akibat kalender dan $1{,}5\%/\text{tahun}$ akibat $330\,\text{EFC/tahun}$, total susut linear kasar adalah $2{,}7\%/\text{tahun}$ sehingga mencapai $80\%$ dalam $\sim 7{,}4\,\text{tahun}$. Latihan: hitung sisa SoH di tahun ke-10 bila laju susut total $2{,}0\%/\text{tahun}$.</p>
  <h4>Batas Cakupan</h4><p>Model penuaan riil bersifat non-linear (pelambatan laju setelah tahun awal); gunakan kurva pabrikan untuk garansi resmi. Sumber: NREL (2025), Cost Projections for Utility-Scale Battery Storage; U.S. DOE (2020), Electricity Storage Technologies Report.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 6E menuju pengaruh suhu dan hukum Arrhenius pada Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan BESS berhari-hari pada kondisi $100\%$ SoC di suhu gudang panas $40^\circ\text{C}$ karena mengira baterai hanya menua saat dipakai.</p>
  </details>
  <details>
  <summary><h3>B. Sensitivitas degradasi terhadap suhu lingkungan tropis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada sensitivitas degradasi terhadap suhu lingkungan tropis dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan pendekatan Arrhenius untuk menjelaskan mengapa kenaikan suhu beberapa derajat saja mempercepat laju penuaan elektrokimia.</p>
  <h4>Poin bahasan</h4><p>Percepatan reaksi samping parasitik pada suhu $>35^\circ\text{C}$; aturan praktis bahwa kenaikan suhu rata-rata $10^\circ\text{C}$ dapat menggandakan laju penuaan kalender; peran pengaturan set-point HVAC.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan laju Arrhenius: $k(T) = A \exp\left(-\frac{E_a}{R T}\right)$, dengan $T$ dalam Kelvin, $R = 8{,}314\,\text{J/(mol}\cdot\text{K)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio laju penuaan antara dua suhu operasional $T_2$ dan $T_1$: $k_2/k_1 = \exp\left[\frac{E_a}{R}\left(\frac{1}{T_1} - \frac{1}{T_2}\right)\right]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika energi aktivasi efektif $E_a = 50\,\text{kJ/mol}$, menaikkan suhu sel rata-rata dari $25^\circ\text{C}$ ($298{,}15\,\text{K}$) menjadi $35^\circ\text{C}$ ($308{,}15\,\text{K}$) mempercepat reaksi degradasi sebesar $\exp[(50.000/8{,}314)(1/298{,}15 - 1/308{,}15)] = 1{,}92$ kali lipat. Latihan: hitung rasio percepatan bila suhu sel naik dari $25^\circ\text{C}$ ke $30^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Nilai $E_a$ bergantung pada kimia dan formulasi elektrolit pabrikan. Sumber: NREL (2025), Cost Projections for Utility-Scale Battery Storage; U.S. DOE (2020), Electricity Storage Technologies Report.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 7A dan memvalidasi pilihan pendingin cair pada Bab 6E.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan suhu dalam derajat Celsius alih-alih Kelvin ke dalam eksponensial Arrhenius.</p>
  </details>
  <details>
  <summary><h3>C. Dampak DoD dan jendela operasi terhadap umur siklus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada dampak dod dan jendela operasi terhadap umur siklus dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kompromi antara memaksimalkan energi guna pakai per siklus dan memperpanjang umur siklus baterai.</p>
  <h4>Poin bahasan</h4><p>Kurva <em>cycle life vs DoD</em> yang bersifat non-linear; manfaat membatasi operasi pada rentang tengah ($10\text{–}90\%$ atau $20\text{–}80\%$ SoC) untuk mencegah tegangan sel ekstrem.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas siklus efektif $= N_{\text{cyc}}(\text{DoD}) \times \text{DoD} \times E_{\text{nom}}$ (total MWh throughput seumur hidup).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan jumlah siklus yang diizinkan pabrikan dengan DoD untuk mencari total throughput energi maksimum pada berbagai opsi jendela SoC, lalu pilih nilai tertinggi yang memenuhi kontrak.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan sel menghasilkan $4.000$ siklus pada $\text{DoD} = 100\%$ ($4.000\,\text{EFC}$), tetapi $6.500$ siklus pada $\text{DoD} = 80\%$ ($6.500 \times 0{,}8 = 5.200\,\text{EFC}$). Membatasi jendela ke $80\%$ menaikkan total energi seumur hidup sebesar $30\%$! Latihan: bandingkan throughput $10.000$ siklus pada $\text{DoD} = 50\%$ terhadap $4.000$ siklus pada $\text{DoD} = 100\%$.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan hanya ilustratif; verifikasi garansi pabrikan pada tingkat sel dan modul. Sumber: NREL (2025), Cost Projections for Utility-Scale Battery Storage; U.S. DOE (2020), Electricity Storage Technologies Report.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7A–7B ke strategi <em>oversizing</em> di Bab 7D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pengurangan DoD menjadi $50\%$ selalu menggandakan umur secara linear semata-mata.</p>
  </details>
  <details>
  <summary><h3>D. Strategi oversizing awal versus augmentation berkala</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada strategi oversizing awal versus augmentation berkala dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang rencana pemeliharaan kapasitas agar energi AC bersih tetap di atas target kontrak selama $15\text{–}20\,\text{tahun}$.</p>
  <h4>Poin bahasan</h4><p><em>Initial oversizing</em> (memasang kapasitas berlebih sejak awal di tahun ke-0 agar cukup saat menyusut di tahun akhir) versus <em>augmentation</em> (menambah rak baterai baru pada tahun ke-5, ke-10, dll.); risiko ketidakcocokan sel baru dan lama.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas awal $E_{\text{BOL}} = \frac{E_{\text{kontrak}}}{\text{SoH}_{\text{EoL}} \cdot \eta_{\text{dch}}}$; jadwal penambahan $\Delta E_{\text{aug}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan kurva target energi kontrak selama $20\,\text{tahun}$, plot kurva degradasi, dan hitung apakah penambahan kontainer baru di tahun ke-7 lebih murah secara nilai kini dibanding memperbesar kapasitas sejak hari pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kontrak menuntut $100\,\text{MWh}$ AC bersih selama $10\,\text{tahun}$ dengan proyeksi $\text{SoH} = 80\%$ pada tahun ke-10 dan efisiensi pengosongan AC $\eta_{\text{dch}} = 0{,}94$, kapasitas DC awal (<em>oversizing</em>) tanpa <em>augmentation</em> adalah $100/(0{,}80 \times 0{,}94) = 133\,\text{MWh}$. Latihan: berapa kapasitas DC awal jika digunakan satu kali <em>augmentation</em> sehingga SoH terendah sebelum ditambah hanya turun ke $88\%$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan arus kas diskonto rinci untuk penentuan tahun <em>augmentation</em> (pengantar LCOS di Bab 15). Sumber: NREL (2025), Cost Projections for Utility-Scale Battery Storage; U.S. DOE (2020), Electricity Storage Technologies Report.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 7C menuju aspek keandalan dan penutupan siklus hidup pada Bab 7E.</p>
  <h4>Kesalahan umum</h4><p>Memasang rak baterai kimia berbeda di bus DC paralel yang sama saat melakukan <em>augmentation</em> tanpa konverter DC-DC pemisah.</p>
  </details>
  <details>
  <summary><h3>E. Daur ulang, second-life, dan batas umur operasional</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada daur ulang, second-life, dan batas umur operasional dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami opsi pengelolaan baterai pasca-utilitas setelah kapasitas turun di bawah $70\text{–}80\%$.</p>
  <h4>Poin bahasan</h4><p>Pemakaian ulang (<em>second-life</em> untuk beban tidak kritis berkecepatan rendah), daur ulang hidrometalurgi/pirometalurgi untuk memulihkan litium, nikel, dan tembaga; tantangan pencatatan riwayat SoH.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang <em>End of Life</em> (EoL: $70\text{–}80\%$ SoH); tingkat pemulihan material daur ulang ($\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat riwayat suhu, jumlah siklus, dan resistansi internal sejak awal operasi sebagai paspor baterai untuk menentukan apakah paket layak untuk <em>second-life</em> atau langsung didaur ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Paket baterai LFP utilitas yang menyusut ke $75\%$ kapasitas masih menyimpan $75\,\text{MWh}$ dari $100\,\text{MWh}$ awal, namun peningkatan resistansi internalnya menurunkan efisiensi bolak-balik dan menaikkan beban pendingin sehingga biaya energi rugi naik. Latihan: sebutkan satu risiko keselamatan jika modul bekas dengan sel rusak dicampur ulang untuk sistem <em>second-life</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses kimia ekstraksi logam hidrometalurgi di pabrik daur ulang. Sumber: NREL (2025), Cost Projections for Utility-Scale Battery Storage; U.S. DOE (2020), Electricity Storage Technologies Report.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan baterai Li-ion (Bab 6–7) menuju alternatif <em>flow battery</em> di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira baterai yang sudah mencapai EoL utilitas ($80\%$ SoH) langsung menjadi sampah nol nilai tanpa mempertimbangkan biaya dan nilai pemulihan material.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Flow Battery (VRFB dan Alternatif): Pemisahan Daya dan Energi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas teknologi baterai aliran (flow battery), terutama Vanadium Redox Flow Battery (VRFB), yang secara fisik memisahkan kapasitas daya (stack) dari kapasitas energi (tangki elektrolit) untuk aplikasi durasi panjang 4–10+ jam.</p>

  <details>
  <summary><h3>A. Prinsip kerja VRFB dan pemisahan daya dari energi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada prinsip kerja vrfb dan pemisahan daya dari energi dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana elektrolit cair yang dipompa melewati <em>cell stack</em> memungkinkan penskalaan energi independen dari daya.</p>
  <h4>Poin bahasan</h4><p>Dua tangki elektrolit (anolit dan katolit vanadium dalam larutan asam sulfat), pompa sirkulasi, membran penukar ion, dan <em>stack</em> elektroda; perubahan bilangan oksidasi ion vanadium ($V^{2+}/V^{3+}$ dan $V^{4+}/V^{5+}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Daya ditentukan oleh luas &amp; jumlah <em>stack</em> ($P \propto A_{\text{stack}} N_{\text{cell}}$); energi ditentukan oleh volume tangki ($E \propto V_{\text{tank}} \cdot C_V$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan perhitungan ukuran <em>stack</em> (MW) dari ukuran tangki elektrolit (MWh). Untuk memperpanjang durasi dari $4\,\text{jam}$ ke $8\,\text{jam}$, cukup gandakan volume tangki dan elektrolit tanpa menggandakan <em>stack</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem VRFB $10\,\text{MW}/40\,\text{MWh}$ ($4\,\text{jam}$) memakai <em>stack</em> $10\,\text{MW}$. Jika operator ingin meningkatkannya menjadi $10\,\text{MW}/80\,\text{MWh}$ ($8\,\text{jam}$), biaya tambahan didominasi oleh tangki dan elektrolit tambahan sementara biaya <em>stack</em> dan PCS tetap sama. Latihan: sebutkan perbedaan struktural mendasar antara VRFB dan Li-ion saat durasi ditingkatkan dari $4\,\text{jam}$ ke $10\,\text{jam}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sintesis membran Nafion atau kinetika elektrokimia tingkat molekuler. Sumber: U.S. DOE (2020), Electricity Storage Technologies Report; Lazard (2025), LCOE+ & LCOS.</p>
  <h4>Keterkaitan</h4><p>Berpindah dari Li-ion (Bab 6–7) ke alternatif penyimpanan durasi panjang elektrokimia.</p>
  <h4>Kesalahan umum</h4><p>Mengira kapasitas energi VRFB juga terkunci tetap di dalam modul sel seperti pada baterai Li-ion.</p>
  </details>
  <details>
  <summary><h3>B. Efisiensi bolak-balik dan beban parasitik pompa elektrolit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada efisiensi bolak-balik dan beban parasitik pompa elektrolit dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis mengapa RTE sistem VRFB ($70\text{–}80\%$) umumnya lebih rendah daripada Li-ion ($85\text{–}92\%$ DC).</p>
  <h4>Poin bahasan</h4><p>Rugi aktivasi dan ohmik di <em>stack</em>, <em>crossover</em> ion melewati membran, arus pintas (<em>shunt current</em>), serta daya listrik untuk memompa elektrolit terus-menerus saat beroperasi.</p>
  <h4>Definisi &amp; notasi</h4><p>$\eta_{\text{RT,VRFB}} = \eta_V \cdot \eta_C \cdot \eta_{\text{sys,aux}}$; efisiensi tegangan ($\eta_V$), efisiensi Coulomb ($\eta_C$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rugi daya pompa sirkulasi sebagai fraksi daya nominal, lalu kalikan efisiensi tegangan dan efisiensi Coulomb untuk mendapatkan RTE bersih.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan efisiensi tegangan $\eta_V = 0{,}82$, efisiensi Coulomb $\eta_C = 0{,}96$, dan efisiensi beban bantu/PCS $\eta_{\text{sys,aux}} = 0{,}93$, RTE bersih VRFB adalah $0{,}82 \times 0{,}96 \times 0{,}93 = 0{,}732$ ($73{,}2\%$). Latihan: hitung selisih energi hilang per siklus $100\,\text{MWh}$ antara VRFB ($73\%$) dan LFP AC-AC ($86\%$).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan mengacu pada beban nominal; rugi pompa relatif lebih besar pada beban sangat rendah. Sumber: U.S. DOE (2020), Electricity Storage Technologies Report; Lazard (2025), LCOE+ & LCOS.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 8A dan menjelaskan posisi komparatif VRFB di Bab 3E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan konsumsi daya pompa saat menghitung efisiensi operasi beban parsial VRFB.</p>
  </details>
  <details>
  <summary><h3>C. Keunggulan umur siklus tinggi dan minim degradasi kapasitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada keunggulan umur siklus tinggi dan minim degradasi kapasitas dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa elektrolit vanadium berair tahan hingga $12.000\text{–}20.000+$ siklus dengan kehilangan kapasitas permanen minimal.</p>
  <h4>Poin bahasan</h4><p>Tidak ada perubahan struktur fasa kristal padat seperti pada Li-ion; kedua setengah sel memakai elemen vanadium sama sehingga <em>crossover</em> tidak merusak permanen (dapat diseimbangkan ulang); risiko <em>thermal runaway</em> sangat rendah karena berbasis air.</p>
  <h4>Definisi &amp; notasi</h4><p>Umur siklus ($12.000\text{–}20.000+$ siklus); umur kalender ($20\text{–}25\,\text{tahun}$); nilai sisa elektrolit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan biaya per siklus (USD/MWh-throughput) antara VRFB berumur panjang tanpa <em>augmentation</em> elektrolit dan Li-ion yang membutuhkan penggantian sel di tengah umur proyek $20\,\text{tahun}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sistem yang bersiklus penuh $2$ kali sehari ($730\,\text{EFC/tahun}$), dalam $20\,\text{tahun}$ terjadi $14.600$ siklus. VRFB sanggup melewati beban tersebut tanpa kehilangan kapasitas signifikan, sedangkan LFP ($5.000\text{–}6.000$ siklus) memerlukan $2\text{–}3$ kali penggantian/<em>augmentation</em> rak. Latihan: sebutkan satu keunggulan keselamatan kebakaran VRFB dibanding BESS NMC.</p>
  <h4>Batas Cakupan</h4><p>Pemeliharaan pompa dan segel mekanis tetap diperlukan berkala. Sumber: U.S. DOE (2020), Electricity Storage Technologies Report; Lazard (2025), LCOE+ & LCOS.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 8B dan menghubungkannya dengan aspek keselamatan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa VRFB bebas perawatan sama sekali hanya karena elektrolitnya tidak mengalami degradasi siklus.</p>
  </details>
  <details>
  <summary><h3>D. Keterbatasan kepadatan energi, biaya modal, dan jejak lahan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada keterbatasan kepadatan energi, biaya modal, dan jejak lahan dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kendala utama yang membuat adopsi VRFB skala utilitas masih lebih kecil dibanding LFP.</p>
  <h4>Poin bahasan</h4><p>Kepadatan energi rendah ($15\text{–}25\,\text{Wh/L}$ untuk elektrolit vanadium sehingga tangki berukuran besar); harga pasar vanadium yang fluktuatif; biaya LCOS 2026 sekitar USD $140\text{–}230/\text{MWh}$ untuk $4\text{–}10\,\text{jam}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kepadatan energi volumetrik elektrolit ($e_v$, Wh/L); volume elektrolit ($V = E/e_v$, liter).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung volume minimum elektrolit yang dibutuhkan untuk suatu proyek dan periksa ketersediaan luas lahan serta beban struktur pondasi tangki.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menyimpan $40\,\text{MWh}$ ($40 \times 10^6\,\text{Wh}$) dengan kepadatan energi elektrolit $20\,\text{Wh/L}$, dibutuhkan volume elektrolit sekitar $2.000.000\,\text{liter}$ atau $2.000\,\text{m}^3$ (setara kolam renang ukuran besar!). Latihan: hitung volume tangki yang dibutuhkan untuk fasilitas $100\,\text{MWh}$ pada $e_v = 25\,\text{Wh/L}$.</p>
  <h4>Batas Cakupan</h4><p>Solusi sewa elektrolit (<em>leasing</em>) dapat mengubah struktur biaya modal awal, tetapi model bisnis finansial rinci berada di Buku 35. Sumber: U.S. DOE (2020), Electricity Storage Technologies Report; Lazard (2025), LCOE+ & LCOS.</p>
  <h4>Keterkaitan</h4><p>Menimbang kelayakan VRFB sebelum beralih ke teknologi alternatif di Bab 8E.</p>
  <h4>Kesalahan umum</h4><p>Merencanakan pemasangan VRFB skala besar di basement gedung padat perkotaan tanpa memperhitungkan berat dan volume tangki cairan.</p>
  </details>
  <details>
  <summary><h3>E. Teknologi flow battery alternatif dan baterai besi-udara (sekilas)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada teknologi flow battery alternatif dan baterai besi-udara (sekilas) dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan varian alternatif di luar vanadium seperti <em>iron-flow</em> dan <em>iron-air</em> yang menargetkan penyimpanan multi-hari.</p>
  <h4>Poin bahasan</h4><p>Motivasi substitusi vanadium: kelimpahan bahan baku besi dan harga sangat rendah; <em>zinc-bromine</em>; konsep baterai <em>iron-air</em> untuk durasi $100\,\text{jam}$ meski dengan efisiensi bolak-balik lebih rendah ($\sim 40\text{–}45\%$).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter perbandingan: ketersediaan bahan baku, RTE, durasi target (jam), dan tingkat kematangan komersial (TRL).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan filter pemilihan: jika proyek membutuhkan durasi $4\text{–}10\,\text{jam}$ dengan keandalan terbukti, pilih VRFB; jika membutuhkan $50\text{–}100\,\text{jam}$ dan RTE bukan prioritas utama, pantau perkembangan <em>iron-air</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah prototipe baterai besi-udara $10\,\text{MW}/1.000\,\text{MWh}$ ($100\,\text{jam}$) bertujuan menggantikan pembangkit cadangan multi-hari saat angin atau matahari redup selama beberapa hari berturut-turut. Latihan: sebutkan alasan mengapa baterai dengan RTE $45\%$ masih bisa dipertimbangkan pada durasi $100\,\text{jam}$.</p>
  <h4>Batas Cakupan</h4><p>Uraian bersifat pengantar tren industri tanpa mendalami elektrokimia sel non-vanadium. Sumber: U.S. DOE (2020), Electricity Storage Technologies Report; Lazard (2025), LCOE+ & LCOS.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian baterai elektrokimia (Bab 6–8) menuju teknologi mekanik udara terkompresi di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan teknologi ber-TRL rendah (uji coba) sama matang secara bankabilitas dengan PLTA pompa atau LFP.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Compressed Air Energy Storage (CAES): Diabatik, Adiabatik, dan Isotermal</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas dasar termodinamika sistem Compressed Air Energy Storage (CAES) sebagai teknologi penyimpanan mekanik skala besar berdurasi panjang, membedakan varian diabatik komersial dari rancangan adiabatik dan isotermal.</p>

  <details>
  <summary><h3>A. Prinsip dasar kompresi, penyimpanan bawah tanah, dan ekspansi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada prinsip dasar kompresi, penyimpanan bawah tanah, dan ekspansi dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan siklus konversi listrik-ke-energi-tekanan udara-ke-listrik menggunakan gua garam atau formasi geologi.</p>
  <h4>Poin bahasan</h4><p>Kompresor bertingkat (dengan <em>intercooler</em>) saat surplus listrik; penyimpanan udara bertekanan ($40\text{–}70\,\text{bar}$) di gua garam (<em>salt cavern</em>) atau akuifer; turbin ekspander saat beban puncak.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan simpan maksimum ($p_{\max}$, bar); volume gua ($V_c$, $\text{m}^3$); rasio tekanan ($r_p = p_{\max}/p_{\min}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan aliran massa udara dan kalor pada mode pengisian (kompresi) dan pengosongan (ekspansi) untuk menentukan apakah kalor kompresi dibuang atau disimpan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembangkit CAES Huntorf di Jerman (beroperasi sejak 1978, $321\,\text{MW}$) menggunakan gua garam bawah tanah sedalam $\sim 650\,\text{m}$ untuk menyimpan udara bertekanan dan melepaskannya saat beban puncak. Latihan: sebutkan mengapa gua garam bawah tanah lebih ekonomis dibanding tangki baja permukaan untuk kapasitas ratusan MWh.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanika batuan geologi atau proses pelarutan gua garam (<em>solution mining</em>). Sumber: Cleary et al. / Geological Society (2023), Compressed Air Energy Storage; U.S. DOE (2020).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan keluarga penyimpanan mekanik setelah PHS (Bab 4–5).</p>
  <h4>Kesalahan umum</h4><p>Menganggap CAES komersial konvensional (diabatik) tidak menggunakan bahan bakar sama sekali.</p>
  </details>
  <details>
  <summary><h3>B. CAES diabatik konvensional dan definisi efisiensi ganda</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada caes diabatik konvensional dan definisi efisiensi ganda dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa CAES diabatik membakar gas alam sebelum ekspander dan bagaimana menghitung efisiensinya secara adil.</p>
  <h4>Poin bahasan</h4><p>Alasan pemanasan ulang: mencegah udara mengembang menjadi terlalu dingin/beku di turbin ekspander; input energi ganda berupa listrik kompresi ($E_M$) dan kalor bahan bakar gas alam ($E_T$); perbandingan tanpa dan dengan <em>recuperator</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>$\eta_{\text{RT,CAES}} = \frac{E_{\text{out}}}{E_M + \eta_T E_T}$, di mana $\eta_T$ adalah efisiensi pembangkit termal pembanding (mis. $0{,}45$–$0{,}55$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan input listrik kompresor dengan energi listrik ekuivalen dari gas alam yang dibakar, lalu bagi energi listrik keluar dengan total tersebut. Gunakan <em>recuperator</em> untuk menurunkan konsumsi gas.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem diabatik konvensional seperti Huntorf (tanpa <em>recuperator</em>) mencapai RTE sekitar $42\%$, sementara McIntosh di Alabama ($110\,\text{MW}$, beroperasi sejak 1991 dengan <em>recuperator</em> panas gas buang) mencapai sekitar $54\%$. Latihan: hitung energi listrik keluar bila input kompresi $100\,\text{MWh}$ pada efisiensi konversi setara $54\%$ (ilustrasi neraca sederhana).</p>
  <h4>Batas Cakupan</h4><p>Model energi tidak membahas stoikiometri ruang bakar turbin gas secara rinci (lihat Buku 16/27). Sumber: Cleary et al. / Geological Society (2023), Compressed Air Energy Storage; U.S. DOE (2020).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 9A menuju alternatif bebas gas alam pada Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Menghitung efisiensi CAES diabatik hanya sebagai $E_{\text{out}}/E_M$ tanpa memasukkan energi gas alam yang dibakar.</p>
  </details>
  <details>
  <summary><h3>C. CAES adiabatik maju (AA-CAES) dengan penyimpanan termal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada caes adiabatik maju (aa-caes) dengan penyimpanan termal dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep penangkapan panas kompresi dalam tangki termal (TES) untuk memanaskan kembali udara saat ekspansi tanpa gas alam.</p>
  <h4>Poin bahasan</h4><p>Penghilangan pembakaran gas alam (nol emisi lokal); media TES berupa batuan, keramik, atau garam cair; target RTE meningkat dari $42\text{–}54\%$ menjadi $60\text{–}75\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi penangkapan termal ($\eta_{\text{TES}}$); suhu panas kompresi ($T_c$, $200\text{–}600^\circ\text{C}$ tergantung tahap kompresi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lacak neraca energi panas: kalor yang dibangkitkan saat kompresi harus cukup untuk memanaskan ulang laju massa udara yang sama saat ekspansi dikurangi rugi termal dinding TES.</p>
  <h4>Contoh &amp; latihan</h4><p>Proyek AA-CAES skala jaringan modern menargetkan RTE $70\text{–}75\%$, sehingga menghilangkan ketergantungan pada gas alam seperti yang dialami Huntorf dan McIntosh. Latihan: sebutkan satu tantangan desain utama kompresor pada suhu keluar $>500^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Masih banyak dalam tahap demonstrasi dan komersialisasi awal dibanding PHS atau LFP. Sumber: Cleary et al. / Geological Society (2023), Compressed Air Energy Storage; U.S. DOE (2020).</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 9B dan membuka bahasan varian isotermal di Bab 9D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap AA-CAES sudah tersedia luas di semua wilayah tanpa kendala geologi gua penyimpanan.</p>
  </details>
  <details>
  <summary><h3>D. Konsep CAES isotermal dan pendekatan suhu konstan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada konsep caes isotermal dan pendekatan suhu konstan dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami prinsip termodinamika kompresi-ekspansi mendekati isotermal untuk meminimalkan kerja kompresor dan rugi kalor.</p>
  <h4>Poin bahasan</h4><p>Perbandingan kerja kompresi politropik/adiabatik terhadap kerja isotermal minimum ($w_{\text{iso}} = RT \ln(p_2/p_1)$); penggunaan injeksi semprotan air halus (<em>liquid piston</em>) untuk menyerap panas seketika.</p>
  <h4>Definisi &amp; notasi</h4><p>Kerja spesifik isotermal ideal: $w_{\text{iso}} = R_{\text{udara}} T_0 \ln\left(\frac{p_2}{p_1}\right)$ (kJ/kg), dengan $R_{\text{udara}} = 0{,}287\,\text{kJ/(kg}\cdot\text{K)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kerja spesifik kompresi isotermal terhadap adiabatik untuk rasio tekanan yang sama guna melihat potensi penghematan energi teoritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengompresi udara dari $p_1 = 1\,\text{bar}$ ke $p_2 = 50\,\text{bar}$ secara isotermal pada $T_0 = 300\,\text{K}$ membutuhkan kerja ideal $w_{\text{iso}} = 0{,}287 \times 300 \times \ln(50) = 336{,}8\,\text{kJ/kg}$ ($93{,}6\,\text{Wh/kg}$). Secara teoritis RTE isotermal dapat mendekati $70\text{–}80\%$, namun tantangan laju perpindahan panas membuatnya umumnya diarahkan ke skala kecil-menengah. Latihan: hitung $w_{\text{iso}}$ bila tekanan target $p_2 = 20\,\text{bar}$.</p>
  <h4>Batas Cakupan</h4><p>Analisis bersifat ideal untuk gas sempurna; mengabaikan rugi pompa air dan gesekan katup. Sumber: Cleary et al. / Geological Society (2023), Compressed Air Energy Storage; U.S. DOE (2020).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 9C sebelum evaluasi kelayakan ruang bawah tanah di Bab 9E.</p>
  <h4>Kesalahan umum</h4><p>Mengira kompresi isotermal dapat tercapai pada kompresor sentrifugal kecepatan tinggi konvensional tanpa mekanisme pendingin langsung.</p>
  </details>
  <details>
  <summary><h3>E. Kendala lokasi geologis dan skala aplikasi CAES</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada kendala lokasi geologis dan skala aplikasi caes dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai keterbatasan geografis CAES dan membandingkan posisi ekonominya terhadap PLTA pompa dan baterai aliran.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan pada formasi geologi kedap udara (gua garam, gua batu keras, atau akuifer); biaya per kWh kapasitas gua rendah untuk durasi panjang ($8\text{–}24+\,\text{jam}$); waktu mulai sekitar $5\text{–}15\,\text{menit}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kepadatan energi volumetrik efektif ($\sim 2\text{–}6\,\text{kWh/m}^3$ tergantung tekanan dan siklus).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perkirakan volume gua minimum dari kapasitas energi target dibagi kepadatan energi volumetrik efektif, lalu periksa apakah formasi geologi lokal mendukung.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah instalasi CAES berkapasitas $200\,\text{MWh}$ dengan kepadatan energi efektif $4\,\text{kWh/m}^3$ memerlukan volume rongga bawah tanah sekitar $50.000\,\text{m}^3$ (setara balok $50\,\text{m} \times 50\,\text{m} \times 20\,\text{m}$). Latihan: sebutkan satu keunggulan waktu konstruksi/lingkungan CAES bawah tanah dibanding pembangunan bendungan besar di lembah sungai.</p>
  <h4>Batas Cakupan</h4><p>Penilaian geologi rinci Indonesia berada di luar cakupan buku ini. Sumber: Cleary et al. / Geological Society (2023), Compressed Air Energy Storage; U.S. DOE (2020).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan mengantar pembaca ke penyimpanan energi mekanik cepat (<em>flywheel</em>) di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Merencanakan pembangunan CAES skala utilitas hanya di atas tanah dengan tangki baja bertekanan tinggi tanpa menghitung lonjakan biaya modal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Penyimpanan Energi Roda Gila (Flywheel) untuk Regulasi Cepat</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas fisika rotasi, konstruksi rotor kecepatan tinggi, bantalan magnetik dalam ruang vakum, serta peran strategis flywheel sebagai penyedia regulasi frekuensi cepat dan inersia jaringan berdurasi pendek.</p>

  <details>
  <summary><h3>A. Fisika energi kinetik rotasi dan momen inersia</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada fisika energi kinetik rotasi dan momen inersia dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung energi kinetik maksimum dan energi guna pakai yang tersimpan dalam rotor berputar antara kecepatan maksimum dan minimum.</p>
  <h4>Poin bahasan</h4><p>Hubungan energi $E = \frac{1}{2} I \omega^2$; ketergantungan kuadratik terhadap kecepatan sudut ($\omega$); alasan pengoperasian antara $\omega_{\min}$ dan $\omega_{\max}$ (biasanya rasio $1:2$ atau $1:3$).</p>
  <h4>Definisi &amp; notasi</h4><p>$E_{\text{usable}} = \frac{1}{2} I \left(\omega_{\max}^2 - \omega_{\min}^2\right)$; dengan $\omega = \frac{2\pi N}{60}$ (rad/s); momen inersia silinder pejal $I = \frac{1}{2} m r^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung momen inersia dari massa dan radius rotor, konversikan rpm ke rad/s, lalu hitung selisih energi kinetik pada rentang kecepatan operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah rotor baja silinder pejal bermassa $m = 1.000\,\text{kg}$ dengan jari-jari $r = 0{,}5\,\text{m}$ memiliki $I = 0{,}5 \times 1000 \times 0{,}5^2 = 125\,\text{kg}\cdot\text{m}^2$. Jika berputar antara $8.000\,\text{rpm}$ ($837{,}8\,\text{rad/s}$) dan $16.000\,\text{rpm}$ ($1.675{,}5\,\text{rad/s}$), maka $E_{\text{usable}} = 0{,}5 \times 125 \times (1675{,}5^2 - 837{,}8^2) = 131{,}6\,\text{MJ} = 36{,}6\,\text{kWh}$. Latihan: hitung fraksi energi total yang tetap berada di rotor saat kecepatan turun ke setengah dari $\omega_{\max}$ ($25\%$).</p>
  <h4>Batas Cakupan</h4><p>Persamaan berlaku untuk benda tegar ideal; bentuk cincin/hollow komposit mengubah faktor geometri inersia. Sumber: Beacon Power (2014), Flywheel Energy Storage Systems; U.S. DOE (2020), Electricity Storage Technologies Report.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 9E menuju perbedaan material rotor di Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan nilai rpm langsung ke rumus $\frac{1}{2} I \omega^2$ tanpa mengonversinya terlebih dahulu ke satuan rad/s.</p>
  </details>
  <details>
  <summary><h3>B. Rotor baja kecepatan rendah vs komposit serat karbon kecepatan tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada rotor baja kecepatan rendah vs komposit serat karbon kecepatan tinggi dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan dua arsitektur rotor berdasarkan tegangan tarik material, kecepatan putar, dan biaya per kWh.</p>
  <h4>Poin bahasan</h4><p>Rotor baja tempa (berat, $3.000\text{–}10.000\,\text{rpm}$, biaya per kWh lebih rendah, tahan lama); rotor komposit serat karbon (ringan, $16.000\text{–}50.000\,\text{rpm}$, kepadatan energi gravimetrik $25\text{–}100\,\text{Wh/kg}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas tegangan keliling (<em>hoop stress</em>): $\sigma_{\max} \propto \rho v_{\text{tip}}^2$; energi spesifik maksimum $e_{\max} = K \frac{\sigma_{\max}}{\rho}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi batas rasio kekuatan terhadap massa jenis ($\sigma_{\max}/\rho$) untuk memilih material rotor: semakin tinggi rasio ini, semakin tinggi kecepatan ujung yang aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Rotor serat karbon komersial utilitas (seperti kelas Beacon Power) bermassa $\sim 1.134\,\text{kg}$ ($2.500\,\text{lb}$) berputar hingga $16.000\,\text{rpm}$ dan menyimpan sekitar $25\text{–}30\,\text{kWh}$ energi guna pakai. Latihan: mengapa menaikkan massa rotor hanya menaikkan energi secara linear, sedangkan menaikkan kecepatan dua kali lipat menaikkannya empat kali lipat?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis tegangan elemen hingga (FEA) laminasi komposit. Sumber: Beacon Power (2014), Flywheel Energy Storage Systems; U.S. DOE (2020), Electricity Storage Technologies Report.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 10A ke pengurangan rugi gesekan melalui vakum dan bantalan magnetik pada Bab 10C.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan kecepatan putar rotor baja melampaui batas tegangan tarik luluh sehingga berisiko pecah sentrifugal.</p>
  </details>
  <details>
  <summary><h3>C. Bantalan magnetik dan selubung vakum untuk menekan rugi siaga</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada bantalan magnetik dan selubung vakum untuk menekan rugi siaga dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran levitasi magnetik aktif/pasif dan ruang vakum dalam menurunkan rugi angin (<em>windage loss</em>) dan gesekan.</p>
  <h4>Poin bahasan</h4><p>Pengurangan gesekan mekanik nyaris nol lewat <em>magnetic bearings</em>; pompa vakum untuk menjaga tekanan sangat rendah di dalam rumah rotor; bantalan pengaman cadangan (<em>touch-down bearings</em>) saat listrik hilang.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya rugi siaga ($P_{\text{idle}}$, kW); tingkat kevakuman ($p_{\text{vac}}$, Pa atau mbar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa besar rugi siaga relatif terhadap kapasitas energi: pastikan siklus regulasi frekuensi berlangsung cukup rapat agar persentase rugi siaga tetap kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu unit modul <em>flywheel</em> utilitas berkapasitas guna pakai $\sim 30\,\text{kWh}$ tipikal memiliki rugi siaga sekitar $3\,\text{kW}$. Pada aplikasi regulasi frekuensi yang terus menyerap dan melepas daya setiap beberapa menit, RTE sesaatnya dapat melampaui $85\text{–}90\%$. Latihan: hitung efisiensi bersih bila unit menerima $100\,\text{kWh}$ dan mengalami rugi siaga $3\,\text{kW}$ selama $1\,\text{jam}$ penuh.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain rangkaian kontrol levitasi magnetik PID aktif. Sumber: Beacon Power (2014), Flywheel Energy Storage Systems; U.S. DOE (2020), Electricity Storage Technologies Report.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 10B dan terhubung ke perbandingan rugi diam Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pemeliharaan pompa vakum dan inspeksi berkala <em>touch-down bearings</em> (setiap 3–12 tahun).</p>
  </details>
  <details>
  <summary><h3>D. Keunggulan umur siklus tak terbatas dan nol degradasi kapasitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada keunggulan umur siklus tak terbatas dan nol degradasi kapasitas dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa <em>flywheel</em> unggul pada aplikasi berkecepatan tinggi dengan ribuan siklus penuh per tahun.</p>
  <h4>Poin bahasan</h4><p>Umur layanan $20\text{–}25\,\text{tahun}$; kemampuan $100.000\text{–}1.000.000+$ siklus penuh tanpa penyusutan kapasitas; tidak memakai bahan kimia mudah terbakar sehingga bebas risiko <em>thermal runaway</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah siklus per tahun ($1.700\text{–}4.000$ siklus penuh/tahun pada operasi regulasi utilitas); throughput seumur hidup (MWh).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung biaya per MWh-throughput selama $20\,\text{tahun}$ operasi regulasi frekuensi intensif dan bandingkan terhadap baterai LFP yang memerlukan <em>augmentation</em> berulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu modul <em>flywheel</em> $160\,\text{kW}$ dirancang mencapai $175.000$ siklus pada $100\%$ DoD (atau throughput seumur hidup $>4.375\,\text{MWh}$), jauh melampaui LFP pada skenario ayunan tajam $4.000$ siklus/tahun. Latihan: hitung berapa tahun modul BESS $5.000$ siklus bertahan jika dipaksa menerima $2.500$ siklus penuh per tahun.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi kelayakan biaya hanya berlaku untuk layanan daya cepat, bukan pergeseran energi harian. Sumber: Beacon Power (2014), Flywheel Energy Storage Systems; U.S. DOE (2020), Electricity Storage Technologies Report.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 10C ke sistem hibrida di Bab 10E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan biaya USD/kWh untuk membandingkan <em>flywheel</em> dengan baterai 4 jam; indikator yang adil adalah USD/kW-bulan atau USD/MWh-regulasi.</p>
  </details>
  <details>
  <summary><h3>E. Arsitektur hibrida flywheel + baterai (high-pass filter)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada arsitektur hibrida flywheel + baterai (high-pass filter) dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keuntungan menggabungkan porsi kecil daya <em>flywheel</em> di samping bank baterai LFP untuk memperpanjang umur baterai.</p>
  <h4>Poin bahasan</h4><p>Pemisahan frekuensi sinyal daya: <em>flywheel</em> menyerap lonjakan cepat sub-menit (<em>high-pass filter</em>), sedangkan LFP menangani tren pergeseran daya lambat berdurasi menit hingga jam.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembagian daya hibrida (mis. $20\%$ <em>flywheel</em> + $80\%$ LFP); penurunan kenaikan suhu sel dan laju susut kapasitas baterai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan filter <em>low-pass</em> pada sinyal permintaan AGC/frekuensi jaringan: komponen frekuensi tinggi dialirkan ke <em>flywheel</em>, komponen lambat ke BESS LFP.</p>
  <h4>Contoh &amp; latihan</h4><p>Kombinasi $20\%$ daya <em>flywheel</em> di samping $80\%$ LFP dilaporkan dapat mengurangi lonjakan arus mikro dan menekan laju pudar kapasitas tahunan LFP secara signifikan, sambil menurunkan risiko termal. Latihan: sebutkan satu kerugian kompleksitas tambahan dari sistem hibrida dua teknologi ini.</p>
  <h4>Batas Cakupan</h4><p>Penalaan konstanta waktu filter digital dilakukan oleh kontroler EMS (Bab 12). Sumber: Beacon Power (2014), Flywheel Energy Storage Systems; U.S. DOE (2020), Electricity Storage Technologies Report.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 10D ke layanan bantu regulasi frekuensi Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan baterai LFP menyerap semua getaran daya mikro ketika sebuah <em>flywheel</em> tersedia pada bus AC yang sama.</p>
  </details>
  <details>
  <summary><h3>F. Keselamatan selubung penahan (containment) dan siting</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada keselamatan selubung penahan (containment) dan siting dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan persyaratan mekanis pengamanan rotor berkecepatan tinggi agar aman ditempatkan dekat gardu induk maupun pusat kota.</p>
  <h4>Poin bahasan</h4><p>Risiko kegagalan mekanis energi kinetik tinggi (<em>rotor burst</em>); selubung penahan baja/beton bawah tanah; ketiadaan gas beracun atau risiko kebakaran kimia sehingga mudah memperoleh izin lokasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi kinetik maksimum tersimpan ($E_{\max}$, MJ); ruang pemasangan bawah tanah (<em>vault</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan selubung pengaman dirancang mampu menahan energi pelepasan seketika penuh (merujuk prinsip UL 9540 / ASME Section VIII) tanpa memicu serpihan ke luar area.</p>
  <h4>Contoh &amp; latihan</h4><p>Rotor $36{,}6\,\text{kWh}$ menyimpan energi kinetik $\sim 131{,}6\,\text{MJ}$ (setara energi tumbukan mobil penumpang melaju kencang berlipat ganda), sehingga pemasangan dalam sumur beton tertutup bawah tanah sekaligus berfungsi sebagai peredam getaran dan penahan keamanan mekanis. Latihan: bandingkan risiko keselamatan utama <em>flywheel</em> dengan baterai Li-ion NMC.</p>
  <h4>Batas Cakupan</h4><p>Rincian desain tebal dinding baja <em>containment</em> berada di luar cakupan buku ini. Sumber: Beacon Power (2014), Flywheel Energy Storage Systems; U.S. DOE (2020), Electricity Storage Technologies Report.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan mengantar masuk ke penyimpanan hidrogen durasi panjang di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Meremehkan bahaya pelepasan energi mekanik <em>flywheel</em> hanya karena perangkat tersebut tidak menyimpan bahan kimia mudah terbakar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Penyimpanan Hidrogen (Electrolyzer–Fuel Cell Loop) Pengantar</h2></summary>

<p><strong>Catatan:</strong> Bab ini memberikan pengantar tingkat sistem mengenai siklus penyimpanan energi hidrogen hijau (power-to-hydrogen-to-power): elektrolisis air, penyimpanan gas bertekanan/bawah tanah, konversi balik via sel bahan bakar atau turbin gas, serta batas efisiensi bolak-baliknya.</p>

  <details>
  <summary><h3>A. Arsitektur loop listrik–hidrogen–listrik (P2H2P)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada arsitektur loop listrik–hidrogen–listrik (p2h2p) dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan rantai konversi energi dari listrik surplus menuju hidrogen, penyimpanan jangka panjang, hingga pembangkitan kembali menjadi listrik.</p>
  <h4>Poin bahasan</h4><p>Empat tahap utama: (1) elektrolisis air ($2\,\text{H}_2\text{O} \to 2\,\text{H}_2 + \text{O}_2$); (2) kompresi/pencairan dan penyimpanan; (3) transportasi bila diperlukan; (4) konversi balik memakai <em>fuel cell</em> atau turbin gas hidrogen.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai kalor bawah hidrogen ($\text{LHV}_{\text{H}_2} = 33{,}3\,\text{kWh/kg}$); nilai kalor atas ($\text{HHV}_{\text{H}_2} = 39{,}4\,\text{kWh/kg}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemetaan aliran energi terpisah antara kapasitas daya elektroliser (MW), kapasitas tangki/gua penyimpan (MWh atau ton $\text{H}_2$), dan daya keluaran <em>fuel cell</em> (MW).</p>
  <h4>Contoh &amp; latihan</h4><p>Satu tangki berisi $1.000\,\text{kg}$ hidrogen menyimpan energi kimia bersih (basis LHV) sebesar $33.300\,\text{kWh} = 33{,}3\,\text{MWh}$, terlepas dari ukuran MW elektroliser pengisinya. Latihan: hitung massa hidrogen minimum (basis LHV) untuk menyimpan energi kimia $100\,\text{MWh}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pengantar tingkat sistem; tidak membahas desain katalis membran PEM atau material tangki komposit kriogenik. Sumber: IEA (2024), Renewables 2024; U.S. DOE (2020), Hydrogen Storage & Technical Targets.</p>
  <h4>Keterkaitan</h4><p>Melengkapi lima teknologi penyimpanan utama setelah PHS, Li-ion, VRFB, CAES, dan <em>flywheel</em>.</p>
  <h4>Kesalahan umum</h4><p>Menganggap loop listrik-hidrogen-listrik sebagai pengganti baterai untuk penyimpanan harian berdurasi pendek.</p>
  </details>
  <details>
  <summary><h3>B. Efisiensi elektroliser dan beban bantu sistem</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada efisiensi elektroliser dan beban bantu sistem dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan efisiensi tumpukan sel (<em>stack efficiency</em>) dari efisiensi sistem elektroliser utuh di terminal AC.</p>
  <h4>Poin bahasan</h4><p>Perbandingan elektroliser Alkaline (AEL, matang, biaya rendah) dan PEM (respons cepat cocok mengikuti PLTS/PLTB); konsumsi energi listrik total termasuk penyearah, pompa air, pemisah gas, dan pengering.</p>
  <h4>Definisi &amp; notasi</h4><p>$\eta_{\text{el}} = \frac{\text{LHV}_{\text{H}_2}}{e_{\text{sys}}}$, dengan konsumsi spesifik sistem ($e_{\text{sys}}$, kWh/kg $\text{H}_2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi nilai kalor bawah ($33{,}3\,\text{kWh/kg}$) dengan kebutuhan listrik nyata sistem (misalnya $54\,\text{kWh/kg}$) untuk mendapatkan efisiensi bersih tahap pengisian.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tingkat sistem AC utuh, jika elektroliser menarik $54\,\text{kWh}$ untuk memproduksi $1\,\text{kg}$ $\text{H}_2$ ($33{,}3\,\text{kWh}$ LHV), maka efisiensi tahap pengisiannya adalah $33{,}3/54 = 61{,}7\%$. Di tingkat <em>stack</em> semata, efisiensi bisa tampak jauh lebih tinggi (misalnya $44\,\text{kWh/kg}$). Latihan: hitung efisiensi sistem jika konsumsi listrik turun ke $50\,\text{kWh/kg}$.</p>
  <h4>Batas Cakupan</h4><p>Data menggunakan basis LHV yang baku untuk pembangkitan listrik. Sumber: IEA (2024), Renewables 2024; U.S. DOE (2020), Hydrogen Storage & Technical Targets.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 11A ke perhitungan RTE penuh pada Bab 11C.</p>
  <h4>Kesalahan umum</h4><p>Memakai efisiensi <em>stack</em> berbasis HHV lalu membandingkannya langsung dengan RTE baterai AC-AC.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa RTE listrik-ke-listrik hidrogen hanya 31–45%</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada mengapa rte listrik-ke-listrik hidrogen hanya 31–45% dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efisiensi bolak-balik siklus P2H2P dan menjelaskan implikasi besarnya rugi konversi dua tahap.</p>
  <h4>Poin bahasan</h4><p>Perkalian efisiensi elektroliser ($55\text{–}65\%$ sistem), kompresi/penyimpanan ($90\text{–}95\%$), dan <em>fuel cell</em> atau turbin siklus gabungan ($50\text{–}60\%$); perbandingan dengan LFP ($80\text{–}88\%$) dan PHS ($70\text{–}85\%$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\eta_{\text{RT,H}_2} = \eta_{\text{el}} \cdot \eta_{\text{comp/stor}} \cdot \eta_{\text{fc}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan ketiga tahap konversi secara berurutan. Hitung berapa MWh listrik input yang dibutuhkan untuk mengembalikan $1\,\text{MWh}$ listrik ke jaringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $54\,\text{kWh}$ listrik menghasilkan $1\,\text{kg}$ $\text{H}_2$ ($33{,}3\,\text{kWh}$ LHV), lalu dikonversi kembali oleh <em>fuel cell</em> berefisiensi $55\%$ (tanpa menghitung kompresi tambahan), listrik keluar adalah $33{,}3 \times 0{,}55 = 18{,}3\,\text{kWh}$. RTE penuhnya adalah $18{,}3/54 = 33{,}9\%$ (rentang industri tipikal $31\text{–}45\%$). Latihan: hitung listrik masuk yang dibutuhkan agar dapat menyalurkan $10\,\text{MWh}$ balik ke jaringan pada RTE $35\%$.</p>
  <h4>Batas Cakupan</h4><p>Pemanfaatan panas buang (CHP) tidak dihitung dalam RTE listrik murni. Sumber: IEA (2024), Renewables 2024; U.S. DOE (2020), Hydrogen Storage & Technical Targets.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 11B dan menjelaskan alasan ekonomi di Bab 11D.</p>
  <h4>Kesalahan umum</h4><p>Mengira hidrogen dapat menggeser baterai untuk pergeseran beban harian 4 jam meskipun dua pertiga listriknya hilang sebagai panas.</p>
  </details>
  <details>
  <summary><h3>D. Keunggulan penyimpanan musiman dan decoupling biaya</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada keunggulan penyimpanan musiman dan decoupling biaya dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami di mana hidrogen tetap unggul meski RTE rendah: penyimpanan berhari-hari, berminggu-minggu, hingga antar-musim.</p>
  <h4>Poin bahasan</h4><p>Pemisahan biaya daya (elektroliser &amp; <em>fuel cell</em>) dari biaya energi (tangki atau gua garam bertekanan); rugi siaga kimia mendekati nol untuk simpanan bulanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi titik impas (<em>crossover duration</em>): biaya tangki USD/kWh jauh lebih rendah daripada menambah rak baterai Li-ion untuk kapasitas ratusan jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan total biaya modal per MWh kapasitas untuk durasi $4\,\text{jam}$ versus $168\,\text{jam}$ (1 minggu) antara LFP dan hidrogen di gua garam.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk penyimpanan $4\,\text{jam}$, LFP memiliki RTE $85\%$ dan biaya jauh lebih murah. Sebaliknya, jika jaringan membutuhkan penyimpanan $1$ minggu atau musiman ($>100\,\text{jam}$), menambah volume tangki/gua hidrogen tidak mengharuskan penambahan kapasitas elektroliser atau <em>fuel cell</em>, sehingga biaya energi marjinal menjadi sangat rendah. Latihan: sebutkan satu sektor penggunaan langsung hidrogen yang tidak memerlukan konversi balik ke listrik.</p>
  <h4>Batas Cakupan</h4><p>Analisis keekonomian proyek hidrogen hijau nasional dirujuk ke Buku 35. Sumber: IEA (2024), Renewables 2024; U.S. DOE (2020), Hydrogen Storage & Technical Targets.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 11C ke aspek keselamatan gas hidrogen di Bab 11E.</p>
  <h4>Kesalahan umum</h4><p>Hanya membandingkan teknologi penyimpanan jangka panjang berdasarkan angka RTE tanpa memperhitungkan biaya kapasitas energi dan laju <em>self-discharge</em>.</p>
  </details>
  <details>
  <summary><h3>E. Keselamatan dasar dan batas cakupan hidrogen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada keselamatan dasar dan batas cakupan hidrogen dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi risiko teknis utama penanganan gas hidrogen bertekanan serta membatasi kedalaman topik dalam Buku 34.</p>
  <h4>Poin bahasan</h4><p>Sifat molekul sangat kecil (rentan bocor), rentang nyala lebar di udara ($4\text{–}75\%$ volume), nyala tidak tampak di siang hari, serta risiko penggetasan logam (<em>hydrogen embrittlement</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas bawah ledak (LFL: $4\%$ vol.); batas atas ledak (UFL: $75\%$ vol.); tekanan tangki tipikal ($200\text{–}700\,\text{bar}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan desain ventilasi atas (hidrogen sangat ringan dan cepat naik), detektor kebocoran khusus, serta pemilihan material pipa tahan penggetasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan batas bawah ledak $4\%$ volume di udara, ruang elektroliser tertutup wajib dirancang dengan laju pertukaran udara terus-menerus dan sensor pendeteksi pada titik tertinggi plafon agar konsentrasi gas selalu jauh di bawah $1\%$ volume (faktor aman $4\times$). Latihan: sebutkan dua sifat fisik hidrogen yang membedakan penanganannya dari gas alam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rekayasa perpipaan kriogenik hidrogen cair ($-253^\circ\text{C}$) atau pabrik amonia. Sumber: IEA (2024), Renewables 2024; U.S. DOE (2020), Hydrogen Storage & Technical Targets.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh bab pengenalan teknologi penyimpanan (Bab 4–11) menuju antarmuka jaringan di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan segel dan pipa baja karbon biasa tanpa mengevaluasi risiko difusi dan penggetasan hidrogen.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Konversi Daya (PCS), Proteksi, dan Integrasi Jaringan Listrik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan antarmuka kelistrikan yang menghubungkan media penyimpanan (baterai, flywheel, fuel cell) ke jaringan AC utilitas: Power Conversion System (PCS) dua arah, mode grid-following vs grid-forming, transformator, dan proteksi.</p>

  <details>
  <summary><h3>A. Fungsi Power Conversion System (PCS) dua arah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada fungsi power conversion system (pcs) dua arah dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana inverter dua arah (<em>bi-directional inverter</em>) mengatur aliran daya aktif ($P$) dan reaktif ($Q$) antara sisi DC dan AC.</p>
  <h4>Poin bahasan</h4><p>Konversi DC-ke-AC (pengosongan) dan AC-ke-DC (pengisian); operasi empat kuadran ($\pm P, \pm Q$); efisiensi konversi parsial inverter; fungsi harmonisa dan faktor daya.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya semu ($S = \sqrt{P^2 + Q^2}$, MVA); faktor daya ($\cos\phi = P/S$); distorsi harmonisa total (THD $< 5\%$ sesuai IEEE 1547).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan rating MVA PCS mencakup kebutuhan daya aktif maksimum sekaligus cadangan daya reaktif (biasanya faktor daya $0{,}9$ <em>leading/lagging</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah proyek BESS berdaya aktif kontrak $50\,\text{MW}$ yang disyaratkan mampu mendukung faktor daya $0{,}9$ harus dilengkapi PCS dengan daya semu minimal $S = 50/0{,}9 = 55{,}6\,\text{MVA}$. Ketika menyuplai daya reaktif $Q = 24{,}2\,\text{MVAr}$, keluaran daya aktif tetap aman di $50\,\text{MW}$. Latihan: hitung kapasitas daya reaktif maksimum bila PCS $100\,\text{MVA}$ sedang menyalurkan $P = 80\,\text{MW}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas topologi sakelar semikonduktor IGBT/SiC atau desain PCB inverter. Sumber: IEEE 1547-2018; NREL (2025), Cost Projections for Utility-Scale Battery Storage.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 6–11 menuju integrasi jaringan utilitas.</p>
  <h4>Kesalahan umum</h4><p>Menentukan ukuran PCS hanya sama persis dengan MW daya aktif kontrak tanpa menyediakan ruang bagi daya reaktif $Q$.</p>
  </details>
  <details>
  <summary><h3>B. Mode grid-following (GFL) versus grid-forming (GFM)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada mode grid-following (gfl) versus grid-forming (gfm) dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan inverter konvensional yang mengikuti tegangan/frekuensi jaringan dari inverter pembentuk jaringan yang mampu beroperasi mandiri.</p>
  <h4>Poin bahasan</h4><p>GFL (memakai <em>Phase-Locked Loop</em>/PLL, bertindak sebagai sumber arus, butuh jaringan kuat); GFM (bertindak sebagai sumber tegangan, mendukung inersia sintetik, mampu <em>islanded</em> dan <em>black start</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio hubung singkat (<em>Short Circuit Ratio</em>, SCR); impedansi jaringan; waktu respons pembentuk tegangan (milidetik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kekuatan jaringan pada titik sambung: jika $\text{SCR} < 2\text{–}3$ (jaringan lemah/terpencil) atau fasilitas ditugaskan melakukan <em>black start</em>, spesifikasi inverter GFM wajib diterapkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pulau kecil berpenetrasi PLTS tinggi dengan nilai $\text{SCR} = 1{,}8$, inverter GFL rentan kehilangan sinkronisasi saat terjadi gangguan tegangan. Beralih ke PCS GFM memungkinkan BESS bertindak sebagai jangkar tegangan layaknya generator sinkron. Latihan: sebutkan dua fungsi sistem yang tidak dapat dijalankan inverter GFL murni saat terjadi pemadaman total (<em>blackout</em>).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berada pada tingkat fungsional sistem; stabilitas kendali <em>virtual synchronous machine</em> dibahas pada literatur kelistrikan khusus. Sumber: IEEE 1547-2018; NREL (2025), Cost Projections for Utility-Scale Battery Storage.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 12A dan menjadi syarat teknis layanan <em>black start</em> di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan klaim kemampuan <em>black start</em> ke dalam dokumen tender tanpa mewajibkan spesifikasi inverter <em>grid-forming</em>.</p>
  </details>
  <details>
  <summary><h3>C. Kopling AC versus kopling DC pada sistem PLTS + BESS</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada kopling ac versus kopling dc pada sistem plts + bess dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan dua arsitektur integrasi antara pembangkit surya dan baterai pada fasilitas <em>co-located</em>.</p>
  <h4>Poin bahasan</h4><p><em>AC-coupled</em> (masing-masing punya inverter sendiri, lebih fleksibel untuk <em>retrofit</em> dan pengisian dari jaringan); <em>DC-coupled</em> (berbagi inverter melalui konverter DC-DC, dapat menangkap energi <em>clipping</em> panel surya langsung).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio DC/AC (<em>Inverter Loading Ratio</em>, ILR); efisiensi jalur pengisian (2 tahap konversi pada DC-coupled vs 3–4 tahap pada AC-coupled).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi apakah proyek berupa penambahan baterai ke PLTS yang sudah ada (pilih AC-coupled) atau proyek baru dengan rasio DC/AC tinggi $>1{,}3$ (evaluasi DC-coupled untuk menangkap daya terpotong).</p>
  <h4>Contoh &amp; latihan</h4><p>PLTS $130\,\text{MWp}$ dengan inverter $100\,\text{MW}_{\text{AC}}$ (ILR $= 1{,}30$) memotong kelebihan daya siang di atas $100\,\text{MW}$. Dengan arsitektur DC-coupled, energi <em>clipping</em> tersebut dapat langsung mengisi BESS di sisi DC tanpa terhalang batas inverter AC. Latihan: sebutkan satu keunggulan operasional konfigurasi AC-coupled dibanding DC-coupled.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain rangkaian MPPT panel surya atau kabel DC ladang surya. Sumber: IEEE 1547-2018; NREL (2025), Cost Projections for Utility-Scale Battery Storage.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2D (<em>curtailment/clipping</em>) ke pilihan arsitektur integrasi Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pembatasan regulasi atau tarif saat mengizinkan pengisian baterai DC-coupled langsung dari jaringan AC.</p>
  </details>
  <details>
  <summary><h3>D. Peran EMS, SCADA, dan proteksi interkoneksi (IEEE 1547)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada peran ems, scada, dan proteksi interkoneksi (ieee 1547) dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami arsitektur kendali otomatis, komunikasi data waktu nyata, dan syarat proteksi tegangan/frekuensi pada titik interkoneksi.</p>
  <h4>Poin bahasan</h4><p>Peran <em>Energy Management System</em> (EMS) dalam penjadwalan <em>dispatch</em> dan optimasi multi-layanan; protokol komunikasi SCADA (IEC 61850, DNP3, Modbus); fungsi proteksi <em>anti-islanding</em> serta <em>ride-through</em> (LVRT/FRT).</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu tunda komunikasi (milidetik ke detik); batas toleransi tegangan/frekuensi sesuai standar interkoneksi IEEE 1547-2018 atau <em>grid code</em> nasional.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun matriks koordinasi tiga lapis: BMS (keamanan sel) $\to$ PCS (pengaturan tegangan/arus milidetik) $\to$ EMS/SCADA (jadwal operasi sistem dan sinyal operator jaringan).</p>
  <h4>Contoh &amp; latihan</h4><p>Sesuai standar interkoneksi modern (IEEE 1547-2018), BESS tidak boleh langsung trip saat tegangan turun sesaat ke $0{,}7\,\text{p.u.}$ selama $0{,}5\,\text{detik}$; sistem wajib bertahan (<em>low-voltage ride-through</em>) untuk mencegah efek domino pemadaman. Latihan: jelaskan perbedaan tugas BMS dan EMS pada fasilitas BESS utilitas.</p>
  <h4>Batas Cakupan</h4><p>Ketentuan detail <em>grid code</em> mengikuti aturan operator sistem setempat (mis. Grid Code PLN Jawa-Bali). Sumber: IEEE 1547-2018; NREL (2025), Cost Projections for Utility-Scale Battery Storage.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 12A–12C menuju keselamatan proteksi listrik di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan fungsi <em>ride-through</em> secara default sehingga fasilitas penyimpanan ikut trip bersamaan saat terjadi gangguan hubung singkat sesaat di jaringan.</p>
  </details>
  <details>
  <summary><h3>E. Rugi transformator, switchgear, dan beban bantu gardu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada rugi transformator, switchgear, dan beban bantu gardu dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperhitungkan seluruh rugi kelistrikan di luar perangkat penyimpanan utama saat menghitung daya bersih di titik jual beli.</p>
  <h4>Poin bahasan</h4><p>Rugi inti (<em>no-load loss</em>) dan rugi tembaga (<em>load loss</em>) transformator penaik tegangan; rugi kabel MV/HV; daya listrik untuk penerangan, kontrol, HVAC ruang PCS, dan sistem proteksi kebakaran.</p>
  <h4>Definisi &amp; notasi</h4><p>$P_{\text{PCC}} = P_{\text{PCS}} - P_{\text{loss,tr}} - P_{\text{loss,cable}} - P_{\text{aux}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan rugi tetap dan rugi beban dari keluaran inverter sebelum menandatangani kapasitas daya bersih (MW) di titik interkoneksi (PCC).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika transformator step-up $100\,\text{MVA}$ memiliki rugi inti $60\,\text{kW}$ (terus-menerus selama $8.760\,\text{jam/tahun}$) dan rugi beban $400\,\text{kW}$ pada beban penuh, energi rugi inti saja sudah mencapai $525{,}6\,\text{MWh/tahun}$! Latihan: hitung total rugi pada beban penuh jika beban bantu gardu tambahan sebesar $250\,\text{kW}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada neraca daya sistem; desain detail gardu induk tegangan tinggi berada pada bidang Teknik Kelistrikan (Bidang 04). Sumber: IEEE 1547-2018; NREL (2025), Cost Projections for Utility-Scale Battery Storage.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan mengantar ke aplikasi ekonomi-teknis utama pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan rugi inti transformator saat fasilitas BESS banyak menghabiskan waktu dalam kondisi siaga.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Aplikasi Peak Shaving, Energy Arbitrage, dan Curtailment Mitigation</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara mengoperasikan penyimpanan energi skala utilitas untuk menggeser beban dari waktu puncak ke luar puncak (peak shaving), memanfaatkan selisih harga listrik (arbitrase), serta menyelamatkan energi EBT yang terbuang.</p>

  <details>
  <summary><h3>A. Mekanisme peak shaving dan penundaan investasi jaringan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada mekanisme peak shaving dan penundaan investasi jaringan dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana pemangkasan puncak beban sesaat dapat menunda pembangunan pembangkit puncak (<em>peaker</em>) atau peningkatan kapasitas gardu.</p>
  <h4>Poin bahasan</h4><p>Profil beban harian dengan puncak singkat ($2\text{–}4\,\text{jam}$); pemangkasan beban di atas ambang $P_{\text{target}}$; konsep <em>transmission &amp; distribution (T&amp;D) deferral</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi pangkas puncak ($E_{\text{shave}} = \int \max(0, P_{\text{load}}(t) - P_{\text{target}})\,dt$, MWh); pengurangan puncak ($\Delta P_{\text{peak}}$, MW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot kurva beban harian terburuk setahun, tarik garis horizontal pada batas kapasitas gardu/saluran, lalu hitung luas area di atas garis tersebut sebagai kebutuhan MWh minimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika gardu induk berbatas $100\,\text{MW}$ menghadapi puncak beban $120\,\text{MW}$ selama $2\,\text{jam}$ sore dengan bentuk segitiga, energi yang perlu dipangkas sekitar $\frac{1}{2} \times 20\,\text{MW} \times 2\,\text{jam} = 20\,\text{MWh}$. Dengan faktor aman SoC dan efisiensi, BESS $20\,\text{MW}/30\,\text{MWh}$ dapat menunda peningkatan kapasitas gardu bertahun-tahun. Latihan: hitung luas persegi energi bila puncak $120\,\text{MW}$ berlangsung datar selama $2\,\text{jam}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan tarif biaya permintaan (<em>demand charge</em>) komersial BTM rinci. Sumber: Lazard (2025), LCOE+ & LCOS; U.S. DOE (2020), Electricity Storage Technologies Report.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 12 ke aplikasi pasar energi pada Bab 13B.</p>
  <h4>Kesalahan umum</h4><p>Menentukan kapasitas energi hanya dari puncak MW tanpa memeriksa berapa lama puncak tersebut bertahan.</p>
  </details>
  <details>
  <summary><h3>B. Energy arbitrage dan ambang selisih harga impas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada energy arbitrage dan ambang selisih harga impas dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung selisih harga beli-jual listrik minimum yang dibutuhkan agar arbitrase energi tetap menguntungkan setelah memperhitungkan RTE.</p>
  <h4>Poin bahasan</h4><p>Konsep beli saat harga rendah (surplus siang/malam) dan jual saat harga puncak; pengaruh langsung RTE terhadap pendapatan bersih; biaya degradasi marjinal per siklus.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat impas sederhana: $p_{\text{sell}} \cdot \eta_{\text{RT}} - p_{\text{buy}} > c_{\text{deg}}$; atau $p_{\text{sell}} > \frac{p_{\text{buy}} + c_{\text{deg}}}{\eta_{\text{RT}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi harga beli listrik ditambah biaya degradasi per MWh dengan efisiensi bolak-balik AC-AC ($\eta_{\text{RT}}$) untuk memperoleh harga jual minimum impas.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika biaya pengisian listrik (<em>buy</em>) adalah USD $40/\text{MWh}$, biaya degradasi baterai USD $20/\text{MWh}$, dan $\eta_{\text{RT}} = 0{,}85$, maka harga jual minimum impas adalah $(40 + 20)/0{,}85 = \text{USD }70{,}6/\text{MWh}$ (selisih minimum $\text{USD }30{,}6/\text{MWh}$). Latihan: hitung harga jual minimum impas jika efisiensi sistem hanya $0{,}70$ (seperti VRFB/PHS).</p>
  <h4>Batas Cakupan</h4><p>Contoh tidak mencakup biaya pajak, biaya transmisi, atau struktur pasar listrik terregulasi Indonesia. Sumber: Lazard (2025), LCOE+ & LCOS; U.S. DOE (2020), Electricity Storage Technologies Report.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 13A dan menjadi jembatan ke sensitivitas LCOS di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan arbitrase untung selama $p_{\text{sell}} > p_{\text{buy}}$ tanpa memasukkan kerugian energi akibat RTE.</p>
  </details>
  <details>
  <summary><h3>C. Mitigasi curtailment PLTS dan PLTB (time-shifting)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada mitigasi curtailment plts dan pltb (time-shifting) dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkuantifikasi manfaat menyimpan energi EBT berbiaya marjinal nol yang seharusnya terbuang saat terjadi kelebihan produksi.</p>
  <h4>Poin bahasan</h4><p>Menangkap surplus siang hari untuk dilepas pada beban malam; pengaruh efisiensi pengisian terhadap kapasitas baterai; peningkatan nilai pemanfaatan aset transmisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi terselamatkan tahunan $E_{\text{saved}} = E_{\text{captured}} \cdot \eta_{\text{RT}}$ (MWh/tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan biaya energi hasil penyimpanan (LCOS) terhadap harga energi pengganti di malam hari (misalnya pembangkit diesel/peaker gas) untuk menilai kelayakan mitigasi <em>curtailment</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Suatu sistem PLTS membuang $100\,\text{MWh/hari}$ energi surya berbiaya marjinal nol. Jika diserap BESS dengan $\eta_{\text{RT}} = 0{,}85$, sistem menyuplai $85\,\text{MWh/hari}$ listrik malam yang menggantikan pembangkit gas/diesel mahal (misalnya USD $150/\text{MWh}$), menghasilkan nilai penghematan kotor USD $12.750/\text{hari}$. Latihan: hitung penghematan tahunan selama $300$ hari cerah per tahun.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme lelang pasar daya harian di negara lain. Sumber: Lazard (2025), LCOE+ & LCOS; U.S. DOE (2020), Electricity Storage Technologies Report.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung Bab 2D ke perhitungan nilai aplikasi nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan $100\%$ energi <em>curtailment</em> dapat dijual kembali pada malam hari tanpa mengurangkan rugi siklus RTE.</p>
  </details>
  <details>
  <summary><h3>D. Capacity firming untuk keluaran EBT yang lebih stabil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada capacity firming untuk keluaran ebt yang lebih stabil dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana penyimpanan energi meratakan fluktuasi daya PLTS/PLTB agar memenuhi batas <em>ramp rate</em> operator jaringan.</p>
  <h4>Poin bahasan</h4><p>Pengendalian batas tanjak (<em>ramp-rate control</em>) saat awan lewat cepat; pembentukan kurva produksi datar (<em>smoothed output</em>); kapasitas baterai yang dibutuhkan untuk <em>smoothing</em> jauh lebih kecil dibanding <em>time-shifting</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas laju perubahan daya maksimum ($R_{\text{max}}$, misalnya $\pm 10\%\,P_{\text{rated}}/\text{menit}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan keluaran mentah PLTS terhadap sinyal terhaluskan (<em>moving average</em> atau batas laju), lalu hitung selisih daya maksimum dan integral energi untuk menentukan ukuran BESS <em>firming</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>PLTS $50\,\text{MWp}$ mengalami penurunan tajam dari $45\,\text{MW}$ ke $15\,\text{MW}$ ($30\,\text{MW}$) dalam $1\,\text{menit}$ akibat awan tebal. Jika aturan jaringan membatasi penurunan maksimum $5\,\text{MW/menit}$, BESS perlu menyuntikkan daya awal $25\,\text{MW}$ lalu melandai turun selama $5\,\text{menit}$ (energi total hanya $\sim 1{,}25\,\text{MWh}$). Latihan: hitung durasi pelepasan energi yang dibutuhkan bila BESS berkapasitas $25\,\text{MW}/10\,\text{MWh}$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada konsep pengendalian daya aktif; algoritma filter digital tingkat lanjut berada di luar cakupan. Sumber: Lazard (2025), LCOE+ & LCOS; U.S. DOE (2020), Electricity Storage Technologies Report.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 13C dan menjadi pengantar ke layanan frekuensi cepat di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memasang baterai berdurasi $4\,\text{jam}$ hanya untuk memenuhi aturan perataan <em>ramp rate</em> awan yang sesungguhnya berdurasi beberapa menit.</p>
  </details>
  <details>
  <summary><h3>E. Value stacking: menggabungkan beberapa layanan secara simultan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada value stacking: menggabungkan beberapa layanan secara simultan dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami prinsip penumpukan pendapatan/manfaat (<em>value stacking</em>) dengan membagi kapasitas daya/energi antarlayanan tanpa saling berbenturan.</p>
  <h4>Poin bahasan</h4><p>Contoh kombinasi: cadangan <em>peak shaving</em> sore + regulasi frekuensi sepanjang siang + <em>spinning reserve</em>; kendala fisik SoC dan konflik prioritas antarlayanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Total manfaat $B_{\text{tot}} = \sum w_i B_i$ dengan syarat $\sum P_{i,\text{reserved}} \le P_{\text{rated}}$ dan jendela SoC tidak tumpang tindih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alokasikan pita daya dan jendela SoC secara eksplisit untuk tiap layanan agar aset tidak menjanjikan energi yang sama kepada dua kebutuhan berbeda secara bersamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>BESS $40\,\text{MW}/80\,\text{MWh}$ dapat mencadangkan $10\,\text{MW}$ pita daya untuk regulasi frekuensi cepat selama $20\,\text{jam/hari}$ sambil menjadwalkan sisa $30\,\text{MW}$ untuk <em>peak shaving</em> selama $2\,\text{jam}$ beban puncak sore. Latihan: sebutkan satu risiko operasional jika seluruh energi $80\,\text{MWh}$ habis dipakai arbitrase tepat sebelum jadwal layanan cadangan puncak.</p>
  <h4>Batas Cakupan</h4><p>Model optimasi penjadwalan multi-layanan stokastik berada di luar lingkup Buku 34. Sumber: Lazard (2025), LCOE+ & LCOS; U.S. DOE (2020), Electricity Storage Technologies Report.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan membuka pembahasan layanan bantu jaringan pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menghitung pendapatan penuh dari tiga layanan secara terpisah lalu menjumlahkannya $100\%$ seolah tidak ada konflik kapasitas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Layanan Bantu: Regulasi Frekuensi, Inersia Sintetik, dan Black Start</h2></summary>

<p><strong>Catatan:</strong> Bab ini menganalisis layanan bantu (ancillary services) bernilai tinggi yang diberikan fasilitas penyimpanan energi untuk menjaga stabilitas jaringan listrik dalam skala milidetik hingga puluhan menit.</p>

  <details>
  <summary><h3>A. Regulasi frekuensi primer dan sekunder (AGC)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada regulasi frekuensi primer dan sekunder (agc) dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan respon otomatis cepat berbasis droop (primer) dari perintah pusat pengatur beban (sekunder/AGC).</p>
  <h4>Poin bahasan</h4><p>Rentang frekuensi nominal jaringan ($50\,\text{Hz}$ di Indonesia, pita mati/<em>deadband</em> $\pm 0{,}02\text{–}0{,}05\,\text{Hz}$); kecepatan tanggap <em>flywheel</em>/BESS ($<1\text{–}2\,\text{detik}$) dibanding pembangkit termal ($30\text{–}60\,\text{detik}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Respon <em>droop</em>: $\Delta P = -\frac{P_{\text{rated}}}{R_{\text{droop}}} \cdot \frac{\Delta f}{f_0}$, dengan $R_{\text{droop}}$ umumnya $2\text{–}5\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung perubahan daya keluaran yang harus diberikan BESS saat frekuensi jaringan turun sebesar $\Delta f$ di luar pita mati, dan pastikan SoC cukup untuk menahan daya selama periode regulasi.</p>
  <h4>Contoh &amp; latihan</h4><p>BESS $50\,\text{MW}$ di jaringan $50\,\text{Hz}$ dengan pengaturan <em>droop</em> $4\%$ ($0{,}04$) yang mengalami penurunan frekuensi $\Delta f = -0{,}25\,\text{Hz}$ ($-0{,}5\%$) akan menyuntikkan daya $\Delta P = -50/0{,}04 \times (-0{,}005) = +6{,}25\,\text{MW}$ secara otomatis dalam hitungan milidetik hingga detik. Latihan: berapa keluaran daya jika frekuensi justru melonjak naik $+0{,}20\,\text{Hz}$?</p>
  <h4>Batas Cakupan</h4><p>Parameter <em>deadband</em> dan <em>droop</em> wajib mengikuti <em>grid code</em> operator sistem lokal. Sumber: U.S. DOE (2020), Electricity Storage Technologies Report; Beacon Power (2014), Flywheel Energy Storage Systems.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 13E dan memanfaatkan kelincahan <em>flywheel</em> (Bab 10) serta BESS (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan SoC baterai berada di $100\%$ atau $0\%$ selama layanan regulasi frekuensi sehingga gagal menyerap atau melepas daya saat dibutuhkan.</p>
  </details>
  <details>
  <summary><h3>B. Inersia sintetik dan pengendalian RoCoF</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada inersia sintetik dan pengendalian rocof dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana jaringan berpenetrasi EBT tinggi kehilangan inersia mekanik dan bagaimana inverter <em>grid-forming</em> menirunya.</p>
  <h4>Poin bahasan</h4><p>Dampak penurunan jumlah generator sinkron terhadap lonjakan <em>Rate of Change of Frequency</em> (RoCoF); konsep <em>virtual/synthetic inertia</em> ($P_{\text{inert}} \propto -df/dt$) yang merespons dalam $4\text{–}20\,\text{ms}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$P_{\text{inert}} = -2 H_v S_{\text{rated}} \frac{1}{f_0} \frac{df}{dt}$; batas aman RoCoF jaringan (mis. $0{,}5\text{–}1{,}0\,\text{Hz/s}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi besar energi pulsa singkat yang dibutuhkan untuk menahan laju jatuh frekuensi selama $1\text{–}2\,\text{detik}$ pertama pasca-trip pembangkit terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk meniru konstanta inersia virtual $H_v = 4\,\text{s}$ pada unit BESS $50\,\text{MVA}$ di sistem $50\,\text{Hz}$ ketika terjadi kemiringan jatuh frekuensi $df/dt = -0{,}5\,\text{Hz/s}$, daya suntikan sesaat adalah $P_{\text{inert}} = -2 \times 4 \times 50 \times (-0{,}5/50) = +4{,}0\,\text{MW}$. Latihan: sebutkan perbedaan fisik utama antara inersia rotor PLTA pompa (Bab 5C) dan inersia sintetik BESS.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan dinamik elektromagnetik transien (EMT) jaringan. Sumber: U.S. DOE (2020), Electricity Storage Technologies Report; Beacon Power (2014), Flywheel Energy Storage Systems.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5C dan Bab 12B pada peran stabilitas jaringan.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan respon frekuensi lambat (berbasis <em>droop</em> 1–2 detik) dengan respon inersia sejati yang wajib aktif dalam puluhan milidetik.</p>
  </details>
  <details>
  <summary><h3>C. Cadangan putar (spinning reserve) cepat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada cadangan putar (spinning reserve) cepat dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai bagaimana penyimpanan energi menggantikan sebagian pembangkit termal yang harus menyala pada beban parsial semata-mata demi cadangan.</p>
  <h4>Poin bahasan</h4><p>Konsep <em>spinning reserve</em> untuk menanggung lepasnya unit pembangkit terbesar ($N-1$ contingency); penghematan bahan bakar dan emisi karena pembangkit fosil tidak perlu berputar menganggur.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas cadangan tersambung ($P_{\text{res}}$, MW); durasi penyaluran cadangan (umumnya $15\text{–}60\,\text{menit}$ sampai pembangkit cadangan dingin menyala).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kapasitas energi minimum BESS untuk menanggung kontingensi daya $P_{\text{res}}$ selama waktu mulai ($t_{\text{start}}$) pembangkit cadangan termal terdekat.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pulau memiliki pembangkit terbesar $20\,\text{MW}$ dan waktu mulai mesin diesel cadangan selama $15\,\text{menit}$ ($0{,}25\,\text{jam}$). BESS $20\,\text{MW}/10\,\text{MWh}$ (durasi $30\,\text{menit}$) cukup menanggung seluruh kontingensi selama $15\,\text{menit}$ pertama dengan margin energi $2\times$. Latihan: hitung energi cadangan minimum bila waktu mulai pembangkit cadangan adalah $30\,\text{menit}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aturan biaya sewa kapasitas cadangan pasar listrik asing. Sumber: U.S. DOE (2020), Electricity Storage Technologies Report; Beacon Power (2014), Flywheel Energy Storage Systems.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 14A–14B menuju operasi pemulihan sistem pada Bab 14D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan baterai tanpa cadangan SoC minimum (misalnya dibiarkan habis di $10\%$) padahal terdaftar sebagai cadangan putar $N-1$.</p>
  </details>
  <details>
  <summary><h3>D. Kemampuan black start untuk pemulihan jaringan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada kemampuan black start untuk pemulihan jaringan dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami prosedur penggunaan PLTA pompa atau BESS <em>grid-forming</em> untuk menghidupkan kembali pembangkit besar pasca-pemadaman total.</p>
  <h4>Poin bahasan</h4><p>Tahap <em>black start</em>: (1) membentuk tegangan/frekuensi lokal stabil; (2) mengenergisasi transformator dan saluran (tahan arus <em>inrush</em> magnetisasi); (3) memberi daya bantu (<em>auxiliary power</em>) kepada pembangkit termal utama hingga sinkron.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas arus hubung singkat sementara (<em>overload capability</em> PCS: biasanya $1{,}2\text{–}1{,}5\times$ arus nominal selama beberapa detik); cadangan energi baterai untuk beberapa jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kebutuhan lonjakan arus magnetisasi transformator dan motor besar (pompa air umpan boiler) sebelum menetapkan apakah BESS atau PLTA pompa sanggup bertindak sebagai sumber <em>black start</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Unit PLTA pompa sejak lama dikenal sebagai aset <em>black start</em> handal karena sanggup menyuplai arus magnetisasi besar secara alami. Untuk BESS, syarat utamanya adalah PCS <em>grid-forming</em> yang tahan arus lebih sesaat dan kapasitas energi tersimpan cukup untuk memasok beban bantu PLTU (mis. $20\,\text{MW}$ selama $2\text{–}4\,\text{jam} = 40\text{–}80\,\text{MWh}$). Latihan: sebutkan mengapa BESS dengan PCS <em>grid-following</em> tidak dapat memulai <em>black start</em>.</p>
  <h4>Batas Cakupan</h4><p>Prosedur operasional pemulihan sistem (<em>restoration plan</em>) ditetapkan resmi oleh pengatur beban nasional. Sumber: U.S. DOE (2020), Electricity Storage Technologies Report; Beacon Power (2014), Flywheel Energy Storage Systems.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung konsep <em>grid-forming</em> dari Bab 12B.</p>
  <h4>Kesalahan umum</h4><p>Mengira BESS berdurasi $15\,\text{menit}$ memadai untuk proses <em>black start</em> pembangkit uap yang memerlukan pasokan daya bantu berjam-jam.</p>
  </details>
  <details>
  <summary><h3>E. Dukungan tegangan lokal dan kompensasi daya reaktif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada dukungan tegangan lokal dan kompensasi daya reaktif dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pemanfaatan kemampuan empat kuadran PCS penyimpanan untuk menjaga profil tegangan gardu tetap dalam batas aman.</p>
  <h4>Poin bahasan</h4><p>Injeksi atau penyerapan daya reaktif ($\pm Q$) guna mencegah <em>over-voltage</em> saat siang hari (PLTS tinggi) maupun <em>under-voltage</em> saat puncak beban malam; fungsi <em>Volt-VAR control</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Perubahan tegangan pendekatan linear: $\Delta V \approx \frac{R P + X Q}{V_0}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan kebutuhan daya reaktif (MVAr) untuk menjaga tegangan ujung penyulang berada dalam rentang standar ($\pm 5\%$ hingga $\pm 10\%$ dari nominal).</p>
  <h4>Contoh &amp; latihan</h4><p>Di gardu ujung penyulang panjang berimpedansi reaktif dominan ($X \gg R$), BESS yang menyerap $Q$ (mode induktif) saat produksi PLTS memuncak dapat menekan tegangan yang naik berlebih tanpa harus memotong daya aktif surya ($P$). Latihan: jelaskan mengapa layanan daya reaktif dapat tetap berjalan meski SoC baterai sedang berada di posisi netral ($50\%$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip dasar; optimasi aliran daya reaktif sistem multi-bus berada pada bidang Kelistrikan (Bidang 04). Sumber: U.S. DOE (2020), Electricity Storage Technologies Report; Beacon Power (2014), Flywheel Energy Storage Systems.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dan mengantar pembaca ke analisis biaya LCOS di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira penyediaan daya reaktif $Q$ oleh PCS akan menguras energi baterai (MWh) secepat penyaluran daya aktif $P$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Dasar Levelized Cost of Storage (LCOS) dan Sensitivitas Biaya</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan metode pembandingan biaya penyimpanan energi berbasis siklus hidup (Levelized Cost of Storage/LCOS), beserta sensitivitas terhadap suku bunga modal (WACC), jumlah siklus tahunan, dan biaya pengisian listrik. Analisis keuangan proyek nasional lengkap dialihkan ke Buku 35.</p>

  <details>
  <summary><h3>A. Definisi dan rumus dasar Levelized Cost of Storage (LCOS)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada definisi dan rumus dasar levelized cost of storage (lcos) dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung biaya rata-rata terdiskonto per MWh listrik yang berhasil dilepas keluar oleh fasilitas penyimpanan sepanjang umur pakainya.</p>
  <h4>Poin bahasan</h4><p>Perbedaan LCOE (biaya pembangkitan baru) dan LCOS (biaya menyimpan dan melepas kembali listrik); komponen pembilang: CAPEX awal, biaya <em>augmentation</em>, OPEX tahunan, dan biaya listrik pengisian; penyebut: total MWh keluar terdiskonto.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{LCOS} = \frac{I_0 + \sum_{t=1}^{N} \frac{O_t + C_{\text{ch},t} + A_t}{(1+r)^t}}{\sum_{t=1}^{N} \frac{E_{\text{out},t}}{(1+r)^t}}$ (USD/MWh).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun arus biaya tahunan (O&amp;M, pembelian listrik pengisian, dan <em>augmentation</em> jika ada), diskontokan dengan tingkat diskonto $r$ (WACC), lalu bagi dengan jumlah energi keluar terdiskonto.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suatu BESS $1\,\text{MWh}$ memiliki CAPEX terpasang USD $250.000$ ($I_0$), biaya tahunan O&amp;M + pengisian USD $15.000$/tahun, umur $N = 10\,\text{tahun}$, $r = 8\%$ (CRF $= 0{,}149$), dan keluaran bersih $300\,\text{MWh/tahun}$, maka biaya teranualisasi adalah $250.000 \times 0{,}149 + 15.000 = \text{USD }52.250$/tahun, sehingga $\text{LCOS} \approx 52.250/300 = \text{USD }174/\text{MWh}$. Latihan: hitung LCOS bila keluaran energi tahunan naik menjadi $400\,\text{MWh/tahun}$ dengan biaya tetap sama.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan disederhanakan tanpa pajak korporasi, depresiasi, atau insentif fiskal (dibahas di Buku 35). Sumber: Lazard (2025), LCOE+ & LCOS; NREL (2025), Cost Projections for Utility-Scale Battery Storage.</p>
  <h4>Keterkaitan</h4><p>Meneruskan parameter CAPEX Bab 6D dan EFC Bab 3D menuju analisis sensitivitas di Bab 15B.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan LCOS satu proyek yang sudah memasukkan biaya listrik pengisian dengan proyek lain yang mengasumsikan biaya pengisian nol.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan rentang LCOS LFP, NMC, dan VRFB (2025–2026)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada perbandingan rentang lcos lfp, nmc, dan vrfb (2025–2026) dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan acuan industri terkini bagi biaya penyimpanan skala utilitas untuk berbagai teknologi baterai.</p>
  <h4>Poin bahasan</h4><p>Tren penurunan biaya sel Li-ion akibat kelebihan pasokan manufaktur; rentang LCOS Lazard 2025 ($115\text{–}254/\text{MWh}$ untuk BESS $100\,\text{MW}/4\,\text{jam}$ standalone AS); estimasi regional Asia-Pasifik (USD $85\text{–}130/\text{MWh}$ LFP).</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang LCOS referensi: LFP ($2\text{–}4\,\text{jam}$: USD $90\text{–}140/\text{MWh}$); NMC ($110\text{–}180/\text{MWh}$); VRFB ($4\text{–}10\,\text{jam}$: USD $140\text{–}230/\text{MWh}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu cantumkan tahun laporan, durasi (jam), jumlah siklus per tahun, dan asumsi biaya modal saat mengutip angka LCOS agar perbandingan adil.</p>
  <h4>Contoh &amp; latihan</h4><p>Menurut acuan global 2025–2026, proyek LFP $2\text{–}4\,\text{jam}$ di kawasan Asia-Pasifik mencatat LCOS terendah rata-rata (USD $85\text{–}130/\text{MWh}$) dibanding Amerika Utara (USD $100\text{–}150/\text{MWh}$) dan Eropa (USD $105\text{–}160/\text{MWh}$) karena skala rantai pasok dan biaya tenaga kerja konstruksi. Latihan: sebutkan dua faktor non-baterai yang menyebabkan perbedaan LCOS antarbenua.</p>
  <h4>Batas Cakupan</h4><p>Angka bersumber dari publikasi industri publik; penawaran aktual proyek wajib merujuk tender terbaru. Sumber: Lazard (2025), LCOE+ & LCOS; NREL (2025), Cost Projections for Utility-Scale Battery Storage.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 15A ke analisis sensitivitas biaya modal di Bab 15C.</p>
  <h4>Kesalahan umum</h4><p>Mengambil nilai LCOS terendah di pasar Tiongkok untuk langsung dipakai sebagai tarif proyek di pulau terpencil Indonesia.</p>
  </details>
  <details>
  <summary><h3>C. Sensitivitas LCOS terhadap suku bunga modal (WACC)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada sensitivitas lcos terhadap suku bunga modal (wacc) dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan mengapa biaya pembiayaan sangat menentukan daya saing proyek penyimpanan yang padat modal di awal.</p>
  <h4>Poin bahasan</h4><p>Sifat <em>capital-intensive</em> penyimpanan energi (terutama PHS, CAES, dan BESS berdurasi panjang); lonjakan LCOS $12\text{–}25\%$ ketika WACC bergeser dari $6\%$ ke $10\%$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Capital Recovery Factor</em>: $\text{CRF}(r, N) = \frac{r(1+r)^N}{(1+r)^N - 1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai CRF pada dua suku bunga ($6\%$ dan $10\%$) untuk umur proyek $N = 15\,\text{tahun}$ guna mengukur kenaikan beban pembayaran modal tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada umur $N = 15\,\text{tahun}$, $\text{CRF}(6\%, 15) = 0{,}1030$, sedangkan $\text{CRF}(10\%, 15) = 0{,}1315$. Kenaikan $4$ poin persentase bunga menaikkan cicilan modal tahunan sebesar $(0{,}1315 - 0{,}1030)/0{,}1030 = +27{,}7\%$! Latihan: hitung rasio kenaikan CRF pada umur aset panjang PHS ($N = 40\,\text{tahun}$) saat bunga naik dari $6\%$ ke $10\%$.</p>
  <h4>Batas Cakupan</h4><p>Struktur utang-ekuitas proyek (mis. 60/40) dan risiko kedaulatan dibahas lebih mendalam di Buku 35. Sumber: Lazard (2025), LCOE+ & LCOS; NREL (2025), Cost Projections for Utility-Scale Battery Storage.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 15B dan menjelaskan mengapa proyek PHS sering membutuhkan dukungan pembiayaan lunak (mis. Bank Dunia).</p>
  <h4>Kesalahan umum</h4><p>Berfokus memangkas harga sel baterai $5\%$ sambil mengabaikan biaya bunga pinjaman proyek yang menggerus keekonomian jauh lebih besar.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh jumlah siklus tahunan dan biaya listrik pengisian</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada pengaruh jumlah siklus tahunan dan biaya listrik pengisian dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dampak tingkat utilisasi aset serta harga listrik pengisian terhadap biaya akhir per MWh keluaran.</p>
  <h4>Poin bahasan</h4><p>Penyebaran biaya tetap modal (CAPEX) pada jumlah EFC yang semakin besar menurunkan LCOS per MWh, hingga batas degradasi siklus; dampak harga listrik pengisian dibagi RTE.</p>
  <h4>Definisi &amp; notasi</h4><p>Komponen biaya pengisian per MWh keluar: $c_{\text{ch,out}} = \frac{p_{\text{buy}}}{\eta_{\text{RT}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi harga listrik pengisian dengan $\eta_{\text{RT}}$ untuk mengetahui biaya energi dasar saja, lalu tambahkan komponen CAPEX/OPEX tahunan terbagi total EFC.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem LFP dengan $\eta_{\text{RT}} = 0{,}85$, jika biaya listrik pengisian $p_{\text{buy}} = \text{USD }40/\text{MWh}$, kontribusi biaya listrik keluar saja sudah $\text{USD }47{,}1/\text{MWh}$. Pada sistem hidrogen ($\eta_{\text{RT}} = 0{,}35$), biaya listrik keluar dari harga beli yang sama melonjak menjadi $\text{USD }114{,}3/\text{MWh}$! Latihan: hitung komponen biaya listrik keluar bila $p_{\text{buy}} = \text{USD }0/\text{MWh}$ (energi <em>curtailment</em> terbuang).</p>
  <h4>Batas Cakupan</h4><p>Asumsi utilitas tetap sepanjang tahun; tidak menyertakan model kurva harga pasar real-time. Sumber: Lazard (2025), LCOE+ & LCOS; NREL (2025), Cost Projections for Utility-Scale Battery Storage.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung Bab 13B–13C ke komponen biaya LCOS.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan proyek berutilisasi rendah (50 siklus/tahun) dengan asumsi LCOS yang dihitung untuk 365 siklus/tahun.</p>
  </details>
  <details>
  <summary><h3>E. Batas cakupan analisis ekonomi Buku 34 vs Buku 35</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada batas cakupan analisis ekonomi buku 34 vs buku 35 dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan bahwa Buku 34 hanya membandingkan biaya tingkat teknologi (LCOS), sedangkan keekonomian sistem tenaga nasional berada di Buku 35.</p>
  <h4>Poin bahasan</h4><p>Materi Buku 34: LCOS komparatif lintas teknologi, dampak WACC, RTE, dan siklus; materi Buku 35: bauran energi nasional, kebijakan tarif, skema pembiayaan PLN/IPP, pajak, dan analisis NPV/IRR proyek penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas ruang lingkup ekonomi: indikator LCOS teknis vs studi kelayakan finansial penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hentikan analisis ekonomi di tingkat perbandingan USD/MWh dan sensitivitas teknis utama; rujuk pembaca ke Buku 35 untuk strategi investasi dan transisi energi Indonesia.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat menilai alternatif $100\,\text{MW}/400\,\text{MWh}$ LFP vs VRFB, Buku 34 cukup membandingkan LCOS dasar dan kebutuhan <em>augmentation</em>; keputusan apakah pemerintah harus memprioritaskan subsidi atau skema RUPTL tertentu dirujuk ke Buku 35. Latihan: sebutkan dua parameter kebijakan nasional yang sengaja tidak dibahas di Buku 34.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 15 dan mengantar pembaca ke aspek keselamatan dan standar di Bab 16. Sumber: Lazard (2025), LCOE+ & LCOS; NREL (2025), Cost Projections for Utility-Scale Battery Storage.</p>
  <h4>Keterkaitan</h4><p>Menjaga batas bersih antar-buku dalam rumpun Pembangkit Daya Termal dan Mesin Energi Terbarukan.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan model proyeksi tarif listrik nasional atau laporan keuangan pajak korporasi ke dalam buku rekayasa penyimpanan energi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Keselamatan, Standar, dan Manajemen Risiko Fasilitas Penyimpanan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas risiko keselamatan utama pada fasilitas penyimpanan skala utilitas—khususnya thermal runaway baterai Li-ion, bahaya mekanis flywheel, kebocoran hidrogen, serta standar internasional relevan seperti NFPA 855, UL 9540/9540A, dan IEEE 1547.</p>

  <details>
  <summary><h3>A. Mekanisme thermal runaway pada baterai Li-ion</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada mekanisme thermal runaway pada baterai li-ion dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan rantai reaksi eksotermik yang dapat menyebabkan kebakaran baterai serta perbedaan tingkat risiko LFP dibanding NMC.</p>
  <h4>Poin bahasan</h4><p>Pemicu: korsleting internal, pengisian berlebih (<em>overcharge</em>), kerusakan mekanis, atau pemanasan luar; tahapan peningkatan suhu, pelepasan gas mudah terbakar/beracun (<em>off-gassing</em>), dan perambatan antarsel (<em>thermal propagation</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu pemicu awal (<em>onset temperature</em>: NMC lebih rendah, LFP lebih tinggi &gt;$250^\circ\text{C}$); laju pelepasan panas (HRR).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan tiga lapis mitigasi: pencegahan (BMS akurat &amp; pendingin), deteksi dini (sensor gas CO/H$_2$/VOC sebelum asap muncul), dan penahanan (sekat tahan api antarmodul serta pemadaman terkendali).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji kebakaran skala penuh menunjukkan kimia LFP melepaskan lebih sedikit oksigen internal saat mengalami kegagalan termal dibanding NMC, namun tetap menghasilkan gas mudah terbakar (seperti hidrogen dan karbon monoksida) yang berisiko memicu ledakan ruang tertutup bila ventilasi tidak berfungsi. Latihan: sebutkan mengapa detektor gas lebih dini menyelamatkan sistem dibanding sekadar detektor asap konvensional.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pemadaman lapangan pemadam kebakaran rinci (lihat pedoman otoritas kebakaran setempat). Sumber: U.S. DOE (2020), Electricity Storage Technologies Report; IEEE 1547-2018 & NFPA 855 Principles.</p>
  <h4>Keterkaitan</h4><p>Meneruskan aspek desain termal Bab 6E ke standar keselamatan instalasi di Bab 16B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap baterai LFP mustahil terbakar sehingga meniadakan sistem deteksi gas dan ventilasi darurat di dalam kontainer.</p>
  </details>
  <details>
  <summary><h3>B. Standar keselamatan NFPA 855, UL 9540, dan pengujian UL 9540A</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada standar keselamatan nfpa 855, ul 9540, dan pengujian ul 9540a dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali peran tiga standar acuan industri utama untuk instalasi penyimpanan energi stasioner skala utilitas.</p>
  <h4>Poin bahasan</h4><p>UL 9540 (sertifikasi sistem BESS terpadu); UL 9540A (metode uji perambatan api termal dari sel ke modul ke unit); NFPA 855 (standar jarak aman antar-kontainer, ventilasi, dan proteksi kebakaran lokasi).</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak pisah aman (<em>spacing</em> antar-kontainer); kapasitas semprotan air pendingin darurat; ambang batas kapasitas energi per unit tertutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi ketiga dokumen (sertifikasi UL 9540, laporan uji UL 9540A, dan kepatuhan tata letak NFPA 855) dalam tahap tinjauan desain sebelum konstruksi dimulai.</p>
  <h4>Contoh &amp; latihan</h4><p>Apabila hasil uji UL 9540A membuktikan api tidak merambat antarrak di dalam satu kontainer, otoritas perizinan dapat menyetujui tata letak jarak antar-kontainer yang lebih rapat sesuai panduan NFPA 855, sehingga menghemat luas lahan gardu induk. Latihan: bedakan fungsi sertifikasi UL 9540 dari metode uji UL 9540A.</p>
  <h4>Batas Cakupan</h4><p>Penerapan hukum wajib mengikuti regulasi K3 dan kelistrikan nasional masing-masing negara. Sumber: U.S. DOE (2020), Electricity Storage Technologies Report; IEEE 1547-2018 & NFPA 855 Principles.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 16A dan menyiapkan pembahasan proteksi lingkungan Bab 16C.</p>
  <h4>Kesalahan umum</h4><p>Hanya meminta sertifikat UL pada level sel tunggal tanpa memeriksa sertifikasi tingkat sistem kontainer lengkap (UL 9540).</p>
  </details>
  <details>
  <summary><h3>C. Mitigasi risiko lingkungan: tumpahan elektrolit, limbah, dan kebisingan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada mitigasi risiko lingkungan: tumpahan elektrolit, limbah, dan kebisingan dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi potensi bahaya lingkungan non-kebakaran pada VRFB, PHS, CAES, dan BESS.</p>
  <h4>Poin bahasan</h4><p>Kolam penampung sekunder (<em>secondary containment</em>) pada tangki asam sulfat VRFB; pengelolaan air limbah pemadaman kebakaran baterai; kebisingan inverter/HVAC/kompresor di dekat permukiman.</p>
  <h4>Definisi &amp; notasi</h4><p>Volume tangkapan sekunder minimum ($\ge 110\%$ dari volume tangki tunggal terbesar); batas tingkat kebisingan lingkungan (dBA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kelengkapan tanggul penahan kebocoran pada fasilitas berbasis cairan (VRFB/transformator oli) dan rancang peredam akustik pada jarak batas lahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada fasilitas VRFB berkapasitas tangki elektrolit tunggal $1.000\,\text{m}^3$, tanggul penahan sekunder wajib memiliki daya tampung minimal $1.100\,\text{m}^3$ ($110\%$) agar cairan asam tidak mencemari tanah jika tangki retak. Latihan: sebutkan dua risiko lingkungan yang unik pada PLTA pompa dibanding BESS.</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan limbah B3 dan perizinan lingkungan detail merujuk pada regulasi nasional (AMDAL/UKL-UPL). Sumber: U.S. DOE (2020), Electricity Storage Technologies Report; IEEE 1547-2018 & NFPA 855 Principles.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aspek keselamatan teknis Bab 16A–16B.</p>
  <h4>Kesalahan umum</h4><p>Melupakan daya tampung tanggul tumpahan saat menempatkan tangki elektrolit VRFB atau oli transformator dekat saluran air alami.</p>
  </details>
  <details>
  <summary><h3>D. Keamanan siber (OT/SCADA) pada sistem kendali penyimpanan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada keamanan siber (ot/scada) pada sistem kendali penyimpanan dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami risiko akses tidak sah ke sistem kontrol EMS/BMS/PCS yang terhubung ke jaringan transmisi listrik.</p>
  <h4>Poin bahasan</h4><p>Pemisahan jaringan teknologi operasional (OT) dari jaringan TI kantor; enkripsi komunikasi SCADA (IEC 61850/DNP3); risiko serangan siber yang dapat memicu pengosongan serentak atau pemutusan frekuensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Lapisan pertahanan (<em>defense-in-depth</em>); protokol otentikasi akses jarak jauh; standar keamanan industri (mis. IEC 62443).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan arsitektur segmentasi jaringan dengan <em>firewall</em> industri, nonaktifkan port USB/remote yang tidak terpakai, dan lakukan pencadangan konfigurasi kontroler secara luring.</p>
  <h4>Contoh &amp; latihan</h4><p>Fasilitas BESS $100\,\text{MW}$ yang tersambung ke pusat pengatur beban apabila diretas dapat diperintahkan berubah mendadak dari $-100\,\text{MW}$ (mengisi) ke $+100\,\text{MW}$ (melepas), menciptakan lonjakan gangguan sebesar $200\,\text{MW}$ di jaringan. Latihan: sebutkan dua langkah pengamanan dasar pada jalur komunikasi EMS ke SCADA.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pengujian penetrasi perangkat lunak (bidang Ilmu Komputer/Bidang 08). Sumber: U.S. DOE (2020), Electricity Storage Technologies Report; IEEE 1547-2018 & NFPA 855 Principles.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan arsitektur komunikasi Bab 12D dengan tata kelola risiko operasional.</p>
  <h4>Kesalahan umum</h4><p>Menyambungkan komputer EMS gardu induk langsung ke internet publik tanpa VPN atau segmentasi jaringan.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur keselamatan listrik tegangan tinggi dan LOTO</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada prosedur keselamatan listrik tegangan tinggi dan loto dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggarisbawahi bahaya tegangan DC tetap tinggi pada rak baterai yang tidak dapat sekadar 'dimatikan' dengan satu sakelar.</p>
  <h4>Poin bahasan</h4><p>Prosedur <em>Lockout-Tagout</em> (LOTO); bahaya busur listrik (<em>arc flash</em>) sisi DC $1.500\,\text{V}$; kewajiban alat pelindung diri (APD) tahan busur dan pembumian aman saat perawatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi insiden <em>arc flash</em> ($\text{cal/cm}^2$); tegangan DC string ($1.000\text{–}1.500\,\text{V}_{\text{DC}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu isolasi rangkaian per modul/rak menggunakan pemutus beban DC berating tepat dan verifikasi ketiadaan tegangan sebelum menyentuh terminal busbar.</p>
  <h4>Contoh &amp; latihan</h4><p>Berbeda dengan panel AC yang dapat diputus total dari jaringan, string baterai LFP tetap bertegangan penuh hingga $1.500\,\text{V}_{\text{DC}}$ selama sel-selnya masih terhubung seri dan bermuatan, sehingga setiap pekerjaan perawatan menuntut disiplin LOTO ketat dan pemakaian APD sesuai kelas energi busur. Latihan: sebutkan satu perbedaan bahaya perawatan sisi DC baterai dibanding sisi AC transformator.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan SOP K3 resmi gardu induk atau pelatihan teknisi bersertifikat. Sumber: U.S. DOE (2020), Electricity Storage Technologies Report; IEEE 1547-2018 & NFPA 855 Principles.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan mengantar pembaca ke studi kasus nyata dunia dan Indonesia di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira mematikan pemutus sisi AC PCS sudah menghilangkan tegangan berbahaya di dalam rak baterai DC.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Studi Kasus Indonesia dan Global: Upper Cisokan, Huntorf, McIntosh, dan BESS Skala Utilitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini menelaah proyek penyimpanan energi riil sebagai pembuktian konsep dari seluruh bab sebelumnya: PLTA pompa Upper Cisokan di Indonesia, dua pembangkit CAES komersial tertua di dunia (Huntorf dan McIntosh), sistem flywheel utilitas, serta tren proyek BESS skala besar.</p>

  <details>
  <summary><h3>A. Studi kasus Indonesia: PLTA Pompa Upper Cisokan (1.040 MW)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada studi kasus indonesia: plta pompa upper cisokan (1.040 mw) dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis spesifikasi teknis, peran jaringan Jawa-Bali, dan pelajaran pelaksanaan proyek PLTA pompa pertama di Indonesia.</p>
  <h4>Poin bahasan</h4><p>Lokasi di Kabupaten Bandung Barat dan Cianjur, Jawa Barat (sekitar $40\,\text{km}$ barat Bandung); kapasitas $4 \times 260\,\text{MW} = 1.040\,\text{MW}$ (mode pompa $275\,\text{MW}$/unit); turbin Francis reversibel; peran <em>peak shaving</em> dan cadangan jaringan Jawa-Bali.</p>
  <h4>Definisi &amp; notasi</h4><p>Estimasi biaya historis $\sim \text{USD }800\,\text{juta}$; riwayat studi sejak 1990-an, pembatalan pinjaman sementara pada 2017 akibat risiko longsor jalan akses, dan pembaruan pembiayaan Bank Dunia (proyek P172256).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uraikan parameter teknis utama proyek lalu hubungkan dengan tantangan waktu pengembangan infrastruktur penyimpanan skala gigawatt.</p>
  <h4>Contoh &amp; latihan</h4><p>Upper Cisokan ($1.040\,\text{MW}$) dirancang untuk menggeser energi berbiaya rendah saat beban rendah ke waktu beban puncak malam di sistem Jawa-Bali. Proyek ini membuktikan dua pelajaran penting: (1) umur layanan dan skala daya PHS tak tertandingi, namun (2) risiko geoteknik akses jalan dan pembebasan lahan dapat menunda jadwal hingga bertahun-tahun. Latihan: hitung total daya serapan mode pompa bila keempat unit beroperasi penuh serentak ($4 \times 275 = 1.100\,\text{MW}$).</p>
  <h4>Batas Cakupan</h4><p>Status jadwal penyelesaian aktual mengikuti laporan resmi PLN terbaru dan tidak diasumsikan di luar dokumen terverifikasi. Sumber: World Bank (2019), P172256 Java-Bali PSH; PT PLN (Persero) (2019), Upper Cisokan PSH Documentation.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 4–5 pada konteks nyata ketenagalistrikan Indonesia.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tantangan jadwal konstruksi geoteknik ketika membandingkan rencana PLTA pompa dengan BESS modular.</p>
  </details>
  <details>
  <summary><h3>B. Studi kasus global: CAES Huntorf (Jerman) dan McIntosh (AS)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada studi kasus global: caes huntorf (jerman) dan mcintosh (as) dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan dua pembangkit CAES diabatik komersial yang telah membuktikan keandalan jangka panjang selama puluhan tahun.</p>
  <h4>Poin bahasan</h4><p>Huntorf (beroperasi sejak 1978, $321\,\text{MW}$, gua garam sedalam $\sim 650\,\text{m}$, tanpa <em>recuperator</em>, RTE $\sim 42\%$, fokus pergeseran beban jam-jaman); McIntosh (beroperasi sejak 1991, $110\,\text{MW}$, memakai <em>recuperator</em> panas buang, RTE $\sim 54\%$, fokus pergeseran mingguan).</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan kapasitas daya (MW), keberadaan <em>recuperator</em>, tahun mulai operasi, dan efisiensi siklus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis bagaimana penambahan <em>recuperator</em> pada McIntosh memangkas konsumsi bahan bakar gas alam dan menaikkan efisiensi siklus sebesar $\sim 12$ poin persentase dibanding Huntorf.</p>
  <h4>Contoh &amp; latihan</h4><p>Meski hanya berkapasitas $110\,\text{MW}$ dibanding Huntorf ($321\,\text{MW}$), pembangkit McIntosh mencatat lompatan efisiensi dari $\sim 42\%$ ke $\sim 54\%$ berkat pemulihan panas gas buang ekspander sebelum udara memasuki ruang bakar ulang. Latihan: sebutkan mengapa proyek CAES baru modern beralih ke rancangan adiabatik (AA-CAES) dibanding meniru desain diabatik Huntorf.</p>
  <h4>Batas Cakupan</h4><p>Rujukan spesifikasi historis mengacu pada literatur kajian CAES (2023). Sumber: Cleary et al. / Geological Society (2023), Compressed Air Energy Storage (CAES): Current Status; U.S. DOE (2020), Electricity Storage Technologies Report.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan langsung konsep termodinamika Bab 9 pada fasilitas komersial nyata.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan CAES gagal secara teknis hanya karena jumlah proyek lamanya sedikit; keterbatasan utamanya terletak pada ketersediaan geologi gua garam dan efisiensi diabatik.</p>
  </details>
  <details>
  <summary><h3>C. Studi kasus global: Flywheel Beacon Power (20 MW) untuk regulasi frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada studi kasus global: flywheel beacon power (20 mw) untuk regulasi frekuensi dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkaji penerapan modul <em>flywheel</em> kecepatan tinggi pada layanan regulasi frekuensi jaringan skala utilitas.</p>
  <h4>Poin bahasan</h4><p>Arsitektur modular blok daya $2\,\text{MW}$ dengan rotor serat karbon berputar hingga $16.000\,\text{rpm}$; daya reaksi penuh $100\,\text{ms}$ (atau $<4\,\text{detik}$ AGC); umur desain $20\,\text{tahun}$ dan $100.000\text{–}175.000$ siklus penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Throughput seumur hidup per modul $>4.375\,\text{MWh}$; efisiensi satu arah $>93\%$; RTE sesaat $>85\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi mengapa pasar layanan bantu berbasis kinerja (seperti FERC Order 755 <em>pay-for-performance</em>) sangat menguntungkan teknologi berkecepatan respon tinggi seperti <em>flywheel</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Modul <em>flywheel</em> tunggal berdimensi tinggi $\sim 208\,\text{cm}$ dan diameter $\sim 120\,\text{cm}$ dapat menghasilkan hingga $195\,\text{kW}$ terus-menerus selama menit-menit puncak koreksi frekuensi dengan $1.700\text{–}4.000$ siklus penuh per tahun tanpa mengalami degradasi kapasitas elektrokimia. Latihan: hitung jumlah modul $160\,\text{kW}$ yang dibutuhkan untuk menyusun fasilitas $20\,\text{MW}$ ($125$ modul).</p>
  <h4>Batas Cakupan</h4><p>Detail skema pembayaran pasar regulasi luar negeri hanya digunakan sebagai konteks teknis. Sumber: Beacon Power (2014), Flywheel Energy Storage Systems Technical Overview; U.S. DOE (2020), Electricity Storage Technologies Report.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan fisika rotasi Bab 10 dan layanan frekuensi Bab 14A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap fasilitas <em>flywheel</em> $20\,\text{MW}$ dapat digunakan sebagai cadangan listrik malam berdurasi $4\,\text{jam}$.</p>
  </details>
  <details>
  <summary><h3>D. Studi kasus BESS skala utilitas dan tren surya + baterai</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada studi kasus bess skala utilitas dan tren surya + baterai dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelaah bagaimana kombinasi PLTS + BESS menjadi tulang punggung penambahan kapasitas pembangkit baru secara global.</p>
  <h4>Poin bahasan</h4><p>Data pasar AS 2024: surya + penyimpanan menyumbang $84\%$ penambahan kapasitas pembangkit baru (SEIA &amp; Wood Mackenzie); ledakan pemasangan BESS skala utilitas Tiongkok ($11\,\text{GWh}$ hanya dalam satu bulan pada Mei 2025) serta pasar Australia untuk stabilisasi jaringan lemah.</p>
  <h4>Definisi &amp; notasi</h4><p>Skala proyek modern ($100\text{–}400+\,\text{MW}$ dengan durasi $2\text{–}4\,\text{jam}$); dominasi kimia LFP berpendingin cair.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kecepatan pembangunan BESS modular ($1\text{–}2\,\text{tahun}$) terhadap PLTA pompa ($7\text{–}12\,\text{tahun}$) untuk menjawab pertumbuhan cepat penetrasi surya.</p>
  <h4>Contoh &amp; latihan</h4><p>Penambahan $11\,\text{GWh}$ BESS skala utilitas dalam satu bulan (Mei 2025 di Tiongkok) setara dengan lebih dari $27$ fasilitas raksasa berkapasitas $100\,\text{MW}/400\,\text{MWh}$, menunjukkan kematangan rantai pasok kontainer LFP saat ini. Latihan: sebutkan dua keuntungan teknis memasang BESS bersebelahan dengan PLTS (<em>co-located</em>) dibanding terpisah.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas kebijakan subsidi pajak negara tertentu secara rinci. Sumber: NREL (2025), Cost Projections for Utility-Scale Battery Storage; IEA (2024), Renewables 2024; Lazard (2025), LCOE+ & LCOS.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1D, Bab 6, dan Bab 15 dalam satu gambaran adopsi dunia nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengira BESS skala utilitas hanya cocok untuk jaringan mikro pulau terpencil dan belum matang di sistem interkoneksi besar.</p>
  </details>
  <details>
  <summary><h3>E. Pelajaran strategis penerapan penyimpanan energi di kepulauan Indonesia</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada pelajaran strategis penerapan penyimpanan energi di kepulauan indonesia dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum kecocokan teknologi penyimpanan bagi karakteristik geografis Indonesia: sistem interkoneksi besar Jawa-Bali vs sistem terisolasi di luar Jawa.</p>
  <h4>Poin bahasan</h4><p>Sistem Jawa-Bali (membutuhkan PHS besar seperti Upper Cisokan untuk puncak malam &amp; BESS di simpul padat untuk frekuensi/kemacetan); sistem pulau kecil/3T (PLTS + BESS $4\text{–}6\,\text{jam}$ menggantikan PLTD diesel mahal); keterbatasan gua garam di sebagian wilayah untuk CAES.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesesuaian teknologi berdasarkan ukuran sistem (MW), durasi, dan kesiapan infrastruktur pelabuhan/akses logistik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan kebutuhan tiap pulau: pulau kecil berbeban $<50\,\text{MW}$ lebih cocok dengan kontainer LFP modular, sedangkan sistem gigawatt dengan topografi lembah curam dapat mengevaluasi PLTA pompa.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pulau terpencil dengan beban puncak malam $10\,\text{MW}$ yang saat ini bergantung pada PLTD diesel (biaya bahan bakar tinggi) akan memperoleh penurunan jam operasi diesel signifikan dengan memasang PLTS + BESS $10\,\text{MW}/40\,\text{MWh}$ ($4\,\text{jam}$) berfitur inverter <em>grid-forming</em>. Latihan: tentukan teknologi penyimpanan yang kurang cocok untuk pulau kecil berdataran rendah dan jelaskan alasannya.</p>
  <h4>Batas Cakupan</h4><p>Rekomendasi kebijakan dan peta jalan RUPTL nasional dibahas terpadu di Buku 35. Sumber: World Bank (2019), P172256 Java-Bali PSH; IEA (2024), Renewables 2024; NREL (2025), Cost Projections for Utility-Scale Battery Storage.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dan mengantar sintesis akhir di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyalin mentah solusi penyimpanan benua Eropa (mis. CAES gua garam besar) untuk diterapkan seragam di seluruh pulau kecil Indonesia.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Pemilihan Teknologi Multi-Durasi, Riset Terkini, dan Penutup Buku 34</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum kerangka keputusan teknik untuk memilih kombinasi teknologi penyimpanan multi-durasi yang tepat, meninjau arah perkembangan teknologi baru (sodium-ion, AA-CAES, LDES), serta menegaskan kesinambungan menuju Buku 35.</p>

  <details>
  <summary><h3>A. Matriks keputusan pemilihan teknologi berdasarkan durasi dan fungsi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada matriks keputusan pemilihan teknologi berdasarkan durasi dan fungsi dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun alur kerja terstruktur bagi insinyur untuk menyaring lima keluarga teknologi sesuai kebutuhan jaringan.</p>
  <h4>Poin bahasan</h4><p>Filter 4 langkah: (1) tentukan durasi target (detik, menit, jam, atau musiman); (2) periksa kendala lokasi (topografi/geologi/lahan); (3) periksa jumlah siklus tahunan &amp; RTE; (4) bandingkan LCOS indikatif dan kesiapan komersial (TRL).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan pencocokan ringkas: $<15\,\text{menit}$ (<em>flywheel</em>/LFP daya tinggi); $1\text{–}4\,\text{jam}$ (LFP); $4\text{–}10\,\text{jam}$ (VRFB/LFP/PHS); $>10\,\text{jam}$ (PHS/CAES/LDES/H$_2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan keempat filter secara berurutan agar teknologi yang secara fisik tidak cocok gugur lebih awal sebelum masuk ke analisis biaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah utilitas yang membutuhkan regulasi frekuensi cepat $20\,\text{MW}$ dengan $3.500$ siklus/tahun akan langsung mengeliminasi hidrogen dan CAES di tahap filter 1, lalu membandingkan <em>flywheel</em> terhadap LFP <em>high-power</em> di tahap biaya siklus hidup. Latihan: gunakan matriks 4 langkah untuk memilih dua kandidat teratas bagi pergeseran beban PLTS $8\,\text{jam}$ di daerah pegunungan.</p>
  <h4>Batas Cakupan</h4><p>Keputusan pengadaan akhir wajib disertai studi aliran daya dan simulasi keekonomian proyek penuh. Sumber: Lazard (2025), LCOE+ & LCOS; IEA (2024), Renewables 2024; NREL (2025).</p>
  <h4>Keterkaitan</h4><p>Mensintesiskan seluruh pembahasan teknis Bab 1–17 dalam satu kerangka keputusan.</p>
  <h4>Kesalahan umum</h4><p>Memulai pemilihan teknologi dari harga USD/kWh terendah tanpa memastikan durasi, laju tanjak, dan kecocokan geografis.</p>
  </details>
  <details>
  <summary><h3>B. Portofolio hibrida: menggabungkan penyimpanan jangka pendek dan panjang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada portofolio hibrida: menggabungkan penyimpanan jangka pendek dan panjang dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa sistem listrik masa depan berpenetrasi EBT tinggi membutuhkan portofolio campuran beberapa teknologi sekaligus.</p>
  <h4>Poin bahasan</h4><p>Sinergi antar-durasi: <em>flywheel</em>/BESS menjaga frekuensi dan <em>ramp rate</em> (detik–jam); PHS/VRFB/CAES menangani pergeseran beban harian (4–12 jam); hidrogen atau LDES mengatasi kekurangan energi multi-hari/musiman.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembagian fungsi berlapis (<em>layered storage architecture</em>) berdasarkan spektrum waktu gangguan jaringan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan kurva kekurangan energi jaringan menjadi komponen frekuensi tinggi (detik-menit), komponen harian (jam), dan komponen musiman (minggu), lalu pasangkan masing-masing dengan teknologi ber-LCOS terendah pada rentang tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengandalkan LFP murni untuk bertahan selama $7$ hari berturut-turut tanpa matahari akan menuntut kapasitas raksasa dengan utilitas tahunan sangat rendah dan biaya selangit. Menggabungkan LFP $4\,\text{jam}$ untuk operasi harian dengan cadangan multi-hari (PHS/hidrogen/termal) menekan total biaya sistem secara drastis. Latihan: sebutkan satu keunggulan kombinasi PHS + BESS dibanding membangun salah satu saja.</p>
  <h4>Batas Cakupan</h4><p>Optimasi portofolio jaringan nasional berada di ruang lingkup Buku 35. Sumber: Lazard (2025), LCOE+ & LCOS; IEA (2024), Renewables 2024; NREL (2025).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 18A dan memperluas konsep hibrida dari Bab 10E.</p>
  <h4>Kesalahan umum</h4><p>Mencari satu 'teknologi perak' (<em>silver bullet</em>) tunggal untuk memikul kebutuhan milidetik hingga musiman sekaligus.</p>
  </details>
  <details>
  <summary><h3>C. Teknologi penyimpanan berkembang: sodium-ion, AA-CAES, dan LDES baru</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada teknologi penyimpanan berkembang: sodium-ion, aa-caes, dan ldes baru dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meninjau perkembangan terkini teknologi alternatif yang berpotensi menurunkan biaya dan mengurangi ketergantungan pada litium.</p>
  <h4>Poin bahasan</h4><p>Baterai <em>sodium-ion</em> (durasi $2\text{–}6\,\text{jam}$, RTE $80\text{–}88\%$, bahan baku natrium melimpah, kinerja suhu ekstrem lebih baik, LCOS tahap awal USD $120\text{–}190/\text{MWh}$); AA-CAES skala besar tanpa gas; baterai <em>iron-air</em> $100\,\text{jam}$; proyeksi IEA kapasitas elektroliser melampaui $50\,\text{GW/tahun}$ pada 2030.</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat kesiapan teknologi (TRL 6–9); target penurunan biaya USD/kWh kapasitas energi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau indikator kematangan komersial (jumlah proyek komersial &gt;100 MWh beroperasi penuh $>2\,\text{tahun}$ dan ketersediaan jaminan bankabilitas) sebelum menjadikannya opsi utama di tender utilitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Baterai <em>sodium-ion</em> kini memasuki tahap percontohan skala utilitas dengan umur siklus $3.000\text{–}6.000$ siklus sebagai pelengkap LFP di iklim panas, sedangkan proyeksi IEA (<em>Renewables 2024</em>) memperkirakan permintaan penyimpanan listrik global berlipat empat kali hingga 2030. Latihan: sebutkan satu alasan mengapa ketiadaan litium pada <em>sodium-ion</em> menarik bagi ketahanan rantai pasok.</p>
  <h4>Batas Cakupan</h4><p>Proyeksi pasar pasca-2026 mengandung ketidakpastian rantai pasok dan kebijakan energi global. Sumber: Lazard (2025), LCOE+ & LCOS; IEA (2024), Renewables 2024; NREL (2025).</p>
  <h4>Keterkaitan</h4><p>Melengkapi wawasan mutakhir sebelum daftar pustaka terpadu di Bab 18D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan target biaya riset laboratorium tahun 2035 untuk menyusun anggaran proyek pembangunan tahun depan.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi rujukan primer dan standar utama Buku 34</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada verifikasi rujukan primer dan standar utama buku 34 dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan daftar rujukan otoritatif yang menopang seluruh angka, persamaan, dan studi kasus sepanjang Buku 34.</p>
  <h4>Poin bahasan</h4><p>Laporan lembaga energi dan keuangan: U.S. DOE (2020), IEA (2024), NREL (2025), Lazard (2025/2026); studi proyek dan rekayasa: World Bank (2019, P172256 Java-Bali PSH), PLN (2019, Upper Cisokan), Geological Society / Cleary et al. (2015/2023, CAES), Beacon Power (2014, Flywheel); standar teknis: IEEE 1547-2018, UL 9540/9540A, NFPA 855.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelompok sumber: (1) lembaga riset pemerintah/internasional, (2) dokumentasi proyek riil, (3) standar keselamatan dan interkoneksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan setiap tabel angka dan rumus efisiensi di seluruh naskah merujuk ke dokumen primer bertahun terbit jelas, serta perbarui parameter biaya (NREL/Lazard) bila proyek dilaksanakan di tahun mendatang.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagai verifikasi silang, rentang efisiensi LFP AC-AC ($80\text{–}88\%$) dan PHS ($70\text{–}85\%$) konsisten di seluruh dokumen U.S. DOE (2020), NREL (2025), dan Lazard (2025), sedangkan kapasitas Upper Cisokan ($1.040\,\text{MW}$) terkonfirmasi oleh dokumen PLN (2019) dan World Bank (2019). Latihan: sebutkan standar resmi yang wajib dirujuk saat menyusun tata letak jarak aman antar-kontainer BESS.</p>
  <h4>Batas Cakupan</h4><p>Seluruh rujukan dipilih berdasarkan keterbukaan data publik yang dapat diverifikasi. Sumber: Lazard (2025), LCOE+ & LCOS; IEA (2024), Renewables 2024; NREL (2025).</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan bibliografis tunggal bagi penyusun naskah Buku 34.</p>
  <h4>Kesalahan umum</h4><p>Mengutip angka biaya atau efisiensi tanpa mencantumkan tahun laporan, durasi sistem, atau apakah angka tersebut berbasis DC atau AC.</p>
  </details>
  <details>
  <summary><h3>E. Transisi menuju Buku 35: Transisi Energi dan Bauran EBT Indonesia</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada transisi menuju buku 35: transisi energi dan bauran ebt indonesia dalam lingkup penyimpanan energi skala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup Buku 34 dengan menghubungkan konsep penyimpanan energi skala utilitas ke kajian kebijakan, bauran energi, dan keekonomian penuh di Buku 35.</p>
  <h4>Poin bahasan</h4><p>Rekapitulasi kompetensi Buku 34 (menguasai fisika, efisiensi, degradasi, keselamatan, dan LCOS komparatif penyimpanan energi); daftar pertanyaan strategis yang diserahkan ke Buku 35 (peta jalan dekarbonisasi, RUPTL, tarif listrik, skema pembiayaan transisi, dan target bauran EBT nasional).</p>
  <h4>Definisi &amp; notasi</h4><p>Kesinambungan seri: Buku 32 (PLTA) $\to$ Buku 33 (Energi Laut) $\to$ Buku 34 (Penyimpanan Energi Utilitas) $\to$ Buku 35 (Transisi Energi &amp; Bauran EBT Indonesia).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan seluruh output teknis Buku 34 (kebutuhan durasi jam, angka RTE, profil degradasi, dan LCOS dasar) sebagai parameter masukan bagi model bauran energi dan evaluasi biaya sistem di Buku 35.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagai contoh, angka LCOS LFP Asia-Pasifik USD $85\text{–}130/\text{MWh}$ dan profil <em>peak shaving</em> PLTA pompa Upper Cisokan $1.040\,\text{MW}$ yang telah dibahas di Buku 34 menjadi blok bangunan penting bagi pemodelan transisi listrik di Buku 35. Latihan: rumuskan satu pertanyaan kebijakan energi Indonesia yang tepat dijawab di Buku 35.</p>
  <h4>Batas Cakupan</h4><p>Menutup penuh Buku 34 tanpa mengambil alih analisis ekonomi makro energi nasional milik Buku 35. Sumber: Lazard (2025), LCOE+ & LCOS; IEA (2024), Renewables 2024; NREL (2025).</p>
  <h4>Keterkaitan</h4><p>Penutup resmi Blueprint Buku 34 dan penghubung ke buku terakhir rumpun (Buku 35).</p>
  <h4>Kesalahan umum</h4><p>Mengakhiri buku penyimpanan energi tanpa menyertakan jembatan yang jelas ke perencanaan sistem kelistrikan dan biaya bauran energi di Buku 35.</p>
  </details>

</details>

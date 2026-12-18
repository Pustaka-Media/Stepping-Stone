<h1>Elektronika Daya untuk EV dan Charger</h1>

<h2>Daftar Bab Buku 23</h2>

<p><strong>Batas Cakupan:</strong> On-board charger (OBC); DC-DC converter; battery management system (BMS) interface; CCS/CHAdeMO charging. TIDAK membahas motor listrik EV (di cabang Mesin Listrik, Motor, dan Transformator)</p>

<p><strong>Rujukan Utama:</strong> Texas Instruments TIDUF18A (PMP22650/TIDM-02013, 7,4-kW GaN Bidirectional OBC); Texas Instruments TIDUE54B (TIDA-01604, 6,6-kW SiC Totem-Pole PFC); IEC 61851-1 &amp; IEC 61851-23 (Sistem Pengisian Konduktif EV); ISO 15118 (Komunikasi PLC V2G &amp; Plug and Charge); IEC 61557-8 (Pemantauan Isolasi IMD); ISO 6469-3 (Keselamatan Listrik EV); Erickson &amp; Maksimović (2020), <em>Fundamentals of Power Electronics</em> (3rd ed., Springer); Rashid (2014), <em>Power Electronics</em> (4th ed., Pearson).</p>

<details>
<summary><h2>Bab 1: Arsitektur Sistem Elektronika Daya Kendaraan Listrik (EV)</h2></summary>
<p><strong>Catatan:</strong> Memetakan subsistem pengisian dan konversi DC-DC pada arsitektur EV 400 V dan 800 V secara menyeluruh.</p>
  <details>
  <summary><h3>A. Peta Arsitektur Pengisian AC, DC, dan Konversi Tegangan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan aliran daya dari EVSE menuju baterai traksi dan bus tegangan rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah subbab ini, pembaca mampu memetakan fungsi OBC, HV-to-LV DC-DC, port DC fast charging, serta batasnya dengan traksi motor.</p>
  <h4>Poin bahasan</h4>
  <p>Alur daya pengisian AC (EVSE -> OBC -> bus HV -> baterai); pengisian DC cepat (DCFC -> kontaktor DC -> baterai); konverter DC-DC bantu (bus HV -> 12 V/48 V); pembagian ranah keselamatan tegangan tinggi (Kelas B > 60 V DC).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>OBC (<em>On-Board Charger</em>): konverter AC-DC terisolasi di dalam kendaraan; EVSE (<em>Electric Vehicle Supply Equipment</em>): peralatan pengisi daya eksternal; HV (<em>High Voltage</em>): bus 400 V atau 800 V DC; LV (<em>Low Voltage</em>): bus bantu 12 V/24 V/48 V DC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Neraca daya pengisian: $P_{\mathrm{bat}} = \eta_{\mathrm{OBC}} \cdot P_{\mathrm{AC}}$, dengan $\eta_{\mathrm{OBC}} \ge 95\%$ pada beban nominal. Waktu pengisian perkiraan: $t_{\mathrm{chg}} \approx E_{\mathrm{bat}}(\mathrm{SoC}_2 - \mathrm{SoC}_1) / (\eta \cdot P_{\mathrm{chg}})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baterai 60 kWh dari SoC 20% ke 80% ($\Delta E = 36\text{ kWh}$) diisi oleh OBC 7,4 kW ($\eta = 0,96$) memerlukan waktu $\approx 5,07\text{ jam}$. Latihan: Hitung durasi pengisian serupa pada DCFC 150 kW (asumsi rata-rata 110 kW, $\eta = 0,95$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain inverter traksi dan motor listrik EV. Sumber: TI TIDUF18A (2023); IEC 61851-1 (2017); ISO 6469-3 (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan seluruh bab arsitektur OBC, DC-DC, BMS, dan standar pengisian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan fungsi EVSE AC (yang hanya menyediakan sakelar dan sinyal pilot) dengan pengisi daya AC-DC sejati.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Arsitektur Bus Baterai 400 V versus 800 V</h3></summary>
  <p><strong>Catatan:</strong> Menilai konsekuensi tegangan bus terhadap arus kabel, pemilihan semikonduktor, dan rugi konduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi untung-rugi sistem 400 V dan 800 V bagi OBC, DC-DC, dan pengisian cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Pengurangan arus sebesar faktor 2 pada daya sama; penurunan rugi $I^2 R$ sebesar faktor 4 pada kabel dan konektor; kebutuhan rating tegangan MOSFET/IGBT 650 V (400 V) vs 1200 V (800 V); kompatibilitas mundur dengan stasiun DCFC 400 V.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bus Kelas 400 V: rentang operasional tipikal 250–450 V DC; Bus Kelas 800 V: rentang operasional tipikal 500–920 V DC; faktor penurunan rugi konduksi $\propto (I_2/I_1)^2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk daya tetap $P = V I$: bila $V_2 = 2 V_1$, maka $I_2 = I_1/2$ dan $P_{\mathrm{loss},2} = I_2^2 R = \tfrac{1}{4} P_{\mathrm{loss},1}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Daya pengisian 250 kW pada 400 V memerlukan arus 625 A (melampaui batas 500 A CCS2), sedangkan pada 800 V hanya 312,5 A. Latihan: Tentukan arus nominal pengisian 350 kW pada tegangan paket 820 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Parameter rating berdasarkan spesifikasi konektor CCS2 umum. Sumber: TI TIDUF18A (2023); TI TIDUE54B (2018); WattEcho CCS vs CHAdeMO (2024).</p>
  <h4>Keterkaitan</h4>
  <p>Mempengaruhi pemilihan topologi OBC (Bab 4–6) dan isolasi HV (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan MOSFET Si 650 V langsung pada bus baterai 800 V tanpa arsitektur bertingkat.</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi Level Pengisian AC dan DC Menurut IEC 61851 &amp; SAE J1772</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan mode pengisian internasional terhadap desain tahap daya OBC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan Mode 1–4 (IEC) serta Level 1–3 (SAE) beserta profil daya nominalnya.</p>
  <h4>Poin bahasan</h4>
  <p>Mode 1 (colokan rumah tanpa kontrol pilot); Mode 2 (dengan ICCB); Mode 3 (wallbox AC terkelola, 3,7–22 kW 1-fasa/3-fasa); Mode 4 (pengisian DC cepat 50–350+ kW). Padanan SAE J1772 Level 1 (120 V), Level 2 (240 V), dan DCFC.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ICCB (<em>In-Cable Control Box</em>): modul proteksi dan pilot di kabel Mode 2; PWM CP (<em>Control Pilot</em>): sinyal siklus kerja pengatur batas arus EVSE.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus batas arus CP IEC 61851-1 (untuk duty cycle $D$ 10%–85%): $I_{\max} = D \times 0{,}6\text{ A}$ (di bawah 85%). Untuk 85%–96%: $I_{\max} = (D - 64) \times 2{,}5\text{ A}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sinyal CP dengan duty cycle 53% memberi tahu OBC batas arus maksimum $53 \times 0{,}6 = 31{,}8\text{ A}$ (mode 32 A). Latihan: Hitung arus maksimum untuk duty cycle 25%.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada batas daya masukan OBC dan antarmuka pilot. Sumber: IEC 61851-1 (2017); LearnEVCharging Connectors Guide (2024).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1 ke Bab 10 (CCS, CHAdeMO, dan ISO 15118).</p>
  <h4>Kesalahan umum</h4>
  <p>Memprogram OBC menarik arus penuh 32 A tanpa membaca sinyal duty cycle CP dari EVSE.</p>
  </details>
  <details>
  <summary><h3>D. Peran Semikonduktor Wide-Bandgap (SiC dan GaN) pada EV</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan lonjakan efisiensi dan densitas daya akibat transisi dari Si ke SiC/GaN.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara Si MOSFET, SiC MOSFET, dan GaN HEMT untuk tiap tahap OBC dan DC-DC.</p>
  <h4>Poin bahasan</h4>
  <p>Ketiadaan <em>reverse recovery</em> ($Q_{rr} \approx 0$) pada GaN dan sangat rendah pada SiC; frekuensi switching 100 kHz–500 kHz untuk memperkecil magnetik; penghematan rugi konduksi dan ukuran pendingin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>WBG (<em>Wide-Bandgap</em>): semikonduktor dengan celah pita energi > 2 eV (SiC ~3,26 eV, GaN ~3,4 eV vs Si ~1,1 eV); $FOM = R_{\mathrm{DS(on)}} \cdot Q_g$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rugi switching perkiraan: $P_{\mathrm{sw}} = \tfrac{1}{2} V_{\mathrm{ds}} I_d (t_r + t_f) f_s + \tfrac{1}{2} C_{\mathrm{oss}} V_{\mathrm{ds}}^2 f_s$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Desain TI PMP22650 (7,4 kW GaN) menjalankan tahap resonansi CLLLC pada 500 kHz dan mencapai efisiensi puncak 96,5%. Latihan: Bandingkan pengaruh $Q_{rr} = 0$ pada totem-pole PFC CCM.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengacu pada laporan referensi pabrikan resmi. Sumber: TI TIDUF18A (2023); TI TIDUE54B (2018); Erickson &amp; Maksimović (2020).</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari pemilihan sakelar pada Bab 3, 4, 5, dan 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan induktansi parasitik jalur gate saat mengoperasikan GaN pada kecepatan $dv/dt > 50\text{ V/ns}$.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan Sistem Pengisian versus Penggerak Motor Traksi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan fokus buku tetap tajam pada OBC, DC-DC, BMS interface, dan standar pengisian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami pemisahan kurikulum antara elektronika daya pengisian dan sistem penggerak motor.</p>
  <h4>Poin bahasan</h4>
  <p>Cakupan buku: OBC satu/dua arah, DC-DC terisolasi &amp; bantu, antarmuka BMS (CAN/HVIL/IMD), konektor dan protokol CCS/CHAdeMO/ISO 15118. Di luar cakupan: inverter traksi 3-fasa untuk motor PMSM/induksi (dibahas di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Antarmuka bus DC traksi: titik sambung paralel tempat OBC, DCFC, dan inverter traksi berbagi tegangan baterai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi lingkup: setiap desain pengisi daya berhenti pada terminal DC paket baterai melalui kontaktor utama dan sekering piroteknik/HV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada paket baterai 400 V, OBC menyuplai arus pengisian CC/CV ke bus HV, sementara inverter traksi dalam keadaan nonaktif/standby saat mode parkir pengisian. Latihan: Tentukan subsistem mana yang masuk buku ini bila terjadi gangguan komunikasi PLC.</p>
  <h4>Batas Cakupan</h4>
  <p>Sesuai Batas Cakupan resmi Buku 23. Sumber: dokumen kurikulum bidang 04. KELISTRIKAN (2026).</p>
  <h4>Keterkaitan</h4>
  <p>Mengunci cakupan seluruh bab berikutnya hingga Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan kontrol vektor FOC motor listrik EV ke dalam desain kontroler OBC.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Persyaratan Keselamatan, Regulasi, dan Standar Kualitas Daya EV</h2></summary>
<p><strong>Catatan:</strong> Menguraikan standar isolasi, kebocoran arus, harmonisa masukan, dan proteksi pengisian.</p>
  <details>
  <summary><h3>A. Standar Keselamatan Listrik EV: IEC 61851-1, IEC 61851-23, dan ISO 6469-3</h3></summary>
  <p><strong>Catatan:</strong> Memetakan syarat proteksi sentuh tidak langsung dan isolasi ganda pada EV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan syarat isolasi dasar, penguat (<em>reinforced</em>), dan pemutusan cepat ke dalam desain PCB dan kabel.</p>
  <h4>Poin bahasan</h4>
  <p>Batas tegangan sentuh aman (60 V DC / 30 V AC RMS); waktu pelepasan tegangan kapasitor bus (< 1 s hingga < 60 V); syarat pemutusan kontaktor saat kondisi gangguan atau interlock terbuka.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Reinforced insulation</em>: isolasi tunggal yang setara dengan isolasi ganda; <em>Active discharge</em>: rangkaian pelepas muatan kapasitor link DC; <em>Passive bleed</em>: resistor pelepas kontinu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konstanta waktu pengosongan kapasitor: $t_d = R_d C_{\mathrm{bus}} \ln(V_0 / 60)$. Untuk $C_{\mathrm{bus}} = 1\text{ mF}$ dan $V_0 = 450\text{ V}$, agar $t_d \le 1\text{ s}$ dibutuhkan $R_d \le 496\,\Omega$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghitung disipasi daya resistor <em>bleed</em> 500 $\Omega$ yang dipasang permanen pada 450 V ($P = V^2/R = 405\text{ W}$ — tidak mungkin), sehingga wajib memakai <em>active discharge</em> terpicu relai/MOSFET. Latihan: Hitung energi tersimpan pada kapasitor 1,5 mF di 800 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengacu pada ketentuan dasar keselamatan tegangan tinggi EV. Sumber: IEC 61851-1 (2017); ISO 6469-3 (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Berlanjut ke desain isolasi galvanik pada Bab 5, 8, dan 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang resistor <em>passive bleed</em> kecil tanpa menghitung disipasi daya kontinu.</p>
  </details>
  <details>
  <summary><h3>B. Batas Arus Bocor Tanah, RCD Tipe B, dan Kapasitansi Y</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan interaksi antara filter EMI kapasitor Y dengan proteksi arus sisa (RCD) EVSE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membatasi nilai kapasitor Y agar arus bocor 50/60 Hz tidak memicu trip palsu RCD 30 mA.</p>
  <h4>Poin bahasan</h4>
  <p>Arus bocor AC 50/60 Hz dan komponen arus sisa DC halus (> 6 mA DC dapat menjenuhkan RCD Tipe A); kewajiban RDC-DD (6 mA DC) atau RCD Tipe B di EVSE; batas total kapasitansi Y terhadap sasis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RCD (<em>Residual Current Device</em>): gawai arus sisa; RDC-DD (<em>Residual Direct Current Detecting Device</em>): detektor arus sisa DC 6 mA untuk pengisian EV.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arus bocor kapasitif AC per fasa: $I_{\mathrm{leak}} = 2\pi f_1 C_Y V_{\mathrm{ph}}$. Dengan $V_{\mathrm{ph}} = 230\text{ V}$, $f_1 = 50\text{ Hz}$, dan $C_Y = 4{,}7\text{ nF}$: $I_{\mathrm{leak}} \approx 0{,}34\text{ mA}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada OBC 3-fasa, ketidakseimbangan tegangan transien dapat mendorong arus bocor melebihi batas aman jika $C_Y$ terlalu besar (misalnya > 100 nF total ke PE). Latihan: Hitung batas maksimum $C_Y$ bila arus bocor steady-state dibatasi $\le 3{,}5\text{ mA}$ pada 230 V/50 Hz.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai tipikal batas RCD Tipe A/B sesuai IEC 61851-1 &amp; IEC 62955. Sumber: IEC 61851-1 (2017); TI TIDUE54B (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan perancangan filter EMI pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperbesar kapasitor Y secara sembarangan untuk mengejar uji EMI tanpa mengecek arus bocor sasis.</p>
  </details>
  <details>
  <summary><h3>C. Kepatuhan Harmonisa dan Faktor Daya Masukan OBC (IEC 61000-3-2 / 3-12)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan target PF dan iTHD bagi OBC daya menengah dan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan batas emisi arus harmonisa pada tahap penyearah PFC OBC.</p>
  <h4>Poin bahasan</h4>
  <p>Batas IEC 61000-3-2 untuk arus masukan $\le 16\text{ A}$ per fasa (3,7 kW pada 230 V); batas IEC 61000-3-12 untuk 16–75 A per fasa (7,4–22 kW); target praktis PF $\ge 0{,}99$ dan THDi $< 5\%$ (referensi TI TIDA-01604 mencapai $< 2\%$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>THDi (<em>Total Harmonic Distortion of current</em>): rasio RMS seluruh harmonisa arus terhadap arus fundamental; PF: faktor daya total ($\mathrm{DPF} \times \mathrm{DF}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungan PF dan THDi untuk gelombang tegangan sinus murni: $\mathrm{PF} = \dfrac{\cos\phi_1}{\sqrt{1 + \mathrm{THDi}^2}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila $\cos\phi_1 = 0{,}999$ dan $\mathrm{THDi} = 2\%$ (seperti TIDA-01604), maka $\mathrm{PF} = 0{,}999 / \sqrt{1 + 0{,}0004} \approx 0{,}9988$. Latihan: Hitung PF bila $\mathrm{THDi} = 15\%$ dan $\cos\phi_1 = 1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Merujuk batas standar internasional. Sumber: IEC 61000-3-2 (2018); TI TIDUE54B (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Tersambung ke Buku 22 (PFC) dan Bab 4 buku ini (Totem-Pole PFC OBC).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengejar PF 0,99 pada beban penuh 100% sambil membiarkan iTHD melambung di beban ringan 20%.</p>
  </details>
  <details>
  <summary><h3>D. Jarak Clearance, Creepage, dan Derating Ketinggian</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jarak fisik isolasi antar jalur HV dan LV pada PCB OBC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan <em>clearance</em> dan <em>creepage</em> untuk bus 400 V dan 800 V pada kondisi Pollution Degree 2/3.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan <em>clearance</em> (lewat udara) vs <em>creepage</em> (sepanjang permukaan PCB); peran CTI (<em>Comparative Tracking Index</em>); penggunaan slot isolasi dan <em>conformal coating</em>; faktor koreksi ketinggian (> 2000 m dpl).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CTI: indeks ketahanan permukaan isolator terhadap pembentukan jalur konduktif; PD2 (<em>Pollution Degree 2</em>): lingkungan dengan kondensasi sesekali non-konduktif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk isolasi diperkuat (<em>reinforced</em>) pada bus DC 400 V RMS/DC (Material Group IIIa, PD2), creepage tipikal $\ge 6{,}4\text{ mm}$–$8{,}0\text{ mm}$; pada 800 V meningkat secara proporsional atau membutuhkan <em>conformal coating</em> terverifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada PCB OBC 7,4 kW yang ringkas, pembuatan <em>milled slot</em> selebar 2 mm di bawah <em>optocoupler</em> atau <em>isolated gate driver</em> secara efektif memutus jalur creepage permukaan. Latihan: Tentukan dampak pengoperasian kendaraan di pegunungan 3000 m terhadap <em>clearance</em> udara.</p>
  <h4>Batas Cakupan</h4>
  <p>Wajib dikonfirmasi terhadap tabel standar resmi saat sertifikasi. Sumber: ISO 6469-3 (2021); IEC 62368-1 (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai dalam pedoman tata letak PCB Bab 13 dan uji Hi-Pot Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur jarak <em>clearance</em> dari tengah pad solder alih-alih tepi tembaga terluar.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Persyaratan Uji Sertifikasi Produk (UL 2202 &amp; UN ECE R100)</h3></summary>
  <p><strong>Catatan:</strong> Memberikan gambaran syarat lolos uji keselamatan untuk modul EV dan charger komersial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar periksa verifikasi desain sebelum pengujian laboratorium eksternal.</p>
  <h4>Poin bahasan</h4>
  <p>Uji ketahanan dielektrik (Hi-Pot AC/DC), resistansi isolasi ($> 500\,\Omega/\text{V}$), uji hubung singkat, uji getaran/kejut termal otomotif (ISO 16750), dan uji EMC kendaraan (CISPR 25 / UN ECE R10).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hi-Pot: uji tegangan tinggi sementara untuk memastikan isolasi tidak tembus; AEC-Q100/Q101/Q200: standar kualifikasi komponen otomotif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas resistansi isolasi minimum ISO 6469-3 untuk bus DC: $R_{\mathrm{iso,min}} = 500\,\Omega/\text{V} \times V_{\mathrm{max}}$. Untuk bus 400 V: $200\text{ k}\Omega$; untuk bus 800 V: $400\text{ k}\Omega$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah paket 450 V memerlukan resistansi isolasi terhadap sasis minimal $225\text{ k}\Omega$; ambang peringatan IMD biasanya dipasang jauh lebih tinggi (misalnya $500\,\Omega/\text{V}$ atau $1\text{ M}\Omega$). Latihan: Hitung ambang isolasi minimum untuk baterai 900 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Rangkuman tingkat rekayasa, bukan nasihat hukum sertifikasi resmi. Sumber: ISO 6469-3 (2021); IEC 61851-23 (2014).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan Bab 16 (Pengujian Bangku Uji &amp; Validasi Prototipe).</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang OBC komersial hanya menggunakan komponen kelas konsumen tanpa kualifikasi suhu otomotif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Arsitektur On-Board Charger (OBC) Satu Arah dan Dua Arah</h2></summary>
<p><strong>Catatan:</strong> Membandingkan struktur dua tahap (PFC + DC-DC terisolasi) dan skenario OBC 1-fasa vs 3-fasa.</p>
  <details>
  <summary><h3>A. Topologi OBC Dua Tahap: Front-End PFC + Tahap DC-DC Terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pembagian tugas antara regulasi faktor daya jala AC dan regulasi arus baterai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang anggaran tegangan dan daya di antara tahap PFC, bus DC antara, dan tahap DC-DC terisolasi.</p>
  <h4>Poin bahasan</h4>
  <p>Tahap 1 (AC-DC PFC): membentuk arus jala sinus dan menstabilkan bus DC 400 V (atau 700–800 V untuk 3-fasa); Tahap 2 (DC-DC terisolasi): menyediakan isolasi galvanik dan menyesuaikan tegangan lebar baterai (250–450 V atau 500–850 V); kapasitor <em>bulk</em> menyerap riak $2f_1$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Riak daya 1-fasa ($2f_1$): daya sesaat berosilasi dua kali frekuensi jala (100/120 Hz); kapasitor link DC ($C_{\mathrm{link}}$) menjaga agar riak tegangan bus terkendali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kapasitas link DC 1-fasa: $C_{\mathrm{link}} \ge \dfrac{P_o}{2\pi f_1 V_{\mathrm{dc}} \Delta V_{\mathrm{dc,pk-pk}}}$. Untuk $P_o = 6{,}6\text{ kW}$, $f_1 = 50\text{ Hz}$, $V_{\mathrm{dc}} = 400\text{ V}$, $\Delta V = 40\text{ V}$: $C_{\mathrm{link}} \approx 1{,}31\text{ mF}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada TI PMP22650 (7,4 kW 1-fasa), bank kapasitor <em>bulk</em> dirancang cukup untuk menahan riak 100 Hz tanpa mengganggu stabilitas kontrol CLLLC. Latihan: Mengapa OBC 3-fasa membutuhkan $C_{\mathrm{link}}$ jauh lebih kecil per kW?</p>
  <h4>Batas Cakupan</h4>
  <p>Mengacu pada arsitektur standar industri. Sumber: TI TIDUF18A (2023); Erickson &amp; Maksimović (2020).</p>
  <h4>Keterkaitan</h4>
  <p>Diperinci pada Bab 4 (PFC OBC) dan Bab 5–6 (DC-DC terisolasi).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai kapasitor link DC terlalu kecil pada OBC 1-fasa sehingga tegangan bus merosot saat puncak arus.</p>
  </details>
  <details>
  <summary><h3>B. OBC Satu Fasa (3,3–7,4 kW) versus Tiga Fasa (11–22 kW)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan struktur sakelar, beban kabel, dan rating komponen pada pengisian perumahan vs komersial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih arsitektur fasa berdasarkan daya target dan ketersediaan jaringan AC.</p>
  <h4>Poin bahasan</h4>
  <p>1-fasa 230 V/16 A (3,7 kW) hingga 32 A (7,4 kW); 3-fasa 400 V/16 A (11 kW) hingga 32 A (22 kW); opsi <em>dual-mode</em> yang dapat berjalan pada 1-fasa maupun 3-fasa (misalnya Vienna rectifier atau 3-arm totem-pole).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Three-phase 3-leg PFC</em>: jembatan aktif 6-sakelar untuk arus 3-fasa dua arah; Vienna rectifier: penyearah 3-fasa 3-level satu arah dengan efisiensi tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daya AC 3-fasa seimbang: $P_{\mathrm{3ph}} = \sqrt{3}\, V_{LL}\, I_L\, \mathrm{PF}$. Pada $V_{LL} = 400\text{ V}$, $I_L = 16\text{ A}$, $\mathrm{PF} = 0{,}99$: $P_{\mathrm{3ph}} \approx 10{,}97\text{ kW}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggabungkan 3 modul 1-fasa 3,7 kW atau memakai 3-leg totem-pole memungkinkan kendaraan yang sama diisi di rumah (1-fasa 7,4 kW) dan di kantor (3-fasa 11 kW). Latihan: Hitung arus lini per fasa untuk OBC 22 kW pada 400 V AC.</p>
  <h4>Batas Cakupan</h4>
  <p>Berdasarkan tegangan nominal Eropa/Indonesia 230 V / 400 V 50 Hz. Sumber: IEC 61851-1 (2017); TI TIDUE54B (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Mengarahkan pemilihan tegangan bus antara pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan bus DC 400 V pada penyearah 3-fasa 400 V AC (tegangan puncak lini $565\text{ V} > 400\text{ V}$).</p>
  </details>
  <details>
  <summary><h3>C. Arsitektur Dua Arah (Bidirectional) untuk V2L, V2H, dan V2G</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi modifikasi topologi yang diperlukan agar OBC mampu mengalirkan daya balik dari baterai ke beban/jala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan perbedaan perangkat keras dan kendali antara OBC searah dan dua arah.</p>
  <h4>Poin bahasan</h4>
  <p>Ganti dioda jembatan dan dioda boost dengan MOSFET/SiC/GaN aktif; ganti tahap DC-DC LLC searah menjadi CLLLC atau DAB dua arah; tambahkan sinkronisasi PLL jala dan deteksi <em>anti-islanding</em> untuk mode V2G.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V2L (<em>Vehicle-to-Load</em>): suplai peralatan AC standalone; V2H (<em>Vehicle-to-Home</em>): suplai rumah; V2G (<em>Vehicle-to-Grid</em>): injeksi daya ke jaringan utilitas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arah daya balik: mode V2L membentuk tegangan referensi $v_o(t) = 230\sqrt{2}\sin(2\pi 50 t)$ secara <em>grid-forming</em>; mode V2G mengatur arus $i_g(t)$ sinkron dengan tegangan jala (<em>grid-following</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: TI TIDUF18A (PMP22650) mendukung pengisian 7,4 kW serta pengosongan balik ke jala AC 240 V melalui kontrol <em>interleaved totem-pole</em> dan CLLLC simetris. Latihan: Sebutkan 2 proteksi tambahan wajib saat beralih dari mode V2L ke mode V2G.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan detail V2G berada pada Bab 11; sertifikasi <em>grid-tie</em> dibahas terpisah. Sumber: TI TIDUF18A (2023); WattEcho (2024).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan menuju Bab 5 (CLLLC) dan Bab 11 (V2G/V2H).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambungkan keluaran mode V2L langsung ke jala PLN tanpa proteksi <em>anti-islanding</em> dan <em>grid-tie sync</em>.</p>
  </details>
  <details>
  <summary><h3>D. Profil Pengisian Baterai CC-CV dan Penyesuaian Kurva Daya</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan batas arus/tegangan sel litium-ion terhadap spesifikasi kendali OBC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan kurva pengisian CC-CV baterai menjadi batas kerja tegangan-arus konverter.</p>
  <h4>Poin bahasan</h4>
  <p>Tahap <em>pre-charge</em> (arus sangat kecil bila tegangan sel rendah); tahap <em>Constant Current</em> (CC) sampai batas tegangan paket; tahap <em>Constant Voltage</em> (CV) dengan penurunan arus hingga <em>cutoff</em> (C/20–C/10); kompensasi suhu sel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CC (<em>Constant Current</em>): mode arus tetap; CV (<em>Constant Voltage</em>): mode tegangan tetap; SoC (<em>State of Charge</em>): persentase muatan baterai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daya maksimum kurva OBC berbentuk hiperbola $I_o = P_{\max} / V_{\mathrm{bat}}$ selama arus di bawah $I_{\max}$ dan tegangan di antara $V_{\min}$–$V_{\max}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: OBC 6,6 kW dengan $V_{\mathrm{bat}} = 250$–$450\text{ V}$ dan $I_{\max} = 20\text{ A}$ hanya mampu menyalurkan daya penuh 6,6 kW mulai $V_{\mathrm{bat}} \ge 330\text{ V}$. Latihan: Hitung daya maksimum pada $V_{\mathrm{bat}} = 280\text{ V}$ bila dibatasi $I_{\max} = 20\text{ A}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Profil umum sel litium-ion NMC/LFP. Sumber: TI TIDUF18A (2023); TI TIDUE54B (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3 ke Bab 9 (Antarmuka BMS).</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan batas arus keluaran konverter hanya di satu titik tegangan nominal tanpa memeriksa rentang $V_{\min}$.</p>
  </details>
  <details>
  <summary><h3>E. Target Efisiensi, Densitas Daya, dan Kurva Derating Termal</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan KPI rekayasa modern bagi modul OBC terintegrasi EV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan target W/L, W/kg, dan efisiensi puncak serta beban parsial pada spesifikasi proyek OBC.</p>
  <h4>Poin bahasan</h4>
  <p>Evolusi densitas daya dari ~1 kW/L (generasi Si) menuju 3–4+ kW/L (generasi SiC/GaN terintegrasi pendingin cair); pentingnya efisiensi beban parsial 25–75%; kurva <em>derating</em> di atas suhu pendingin nominal (misalnya 65 °C).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Densitas daya gravimetrik (kW/kg) dan volumetrik (kW/L); <em>derating</em>: pengurangan daya keluaran sengaja guna menjaga suhu sambungan ($T_j$) aman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perhitungan volume rugi panas: $P_{\mathrm{loss}} = P_o \left(\frac{1}{\eta} - 1\right)$. Pada OBC 1-fasa $P_o = 3{,}7\text{ kW}$ dan $\eta = 95{,}0\%$, $P_{\mathrm{loss}} = 3700 \times (1/0{,}95 - 1) \approx 194{,}7\text{ W}$ yang harus dibuang ke pelat pendingin cair.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peningkatan efisiensi dari 94% ke 97% pada OBC 11 kW memangkas panas buangan dari 702 W menjadi 340 W (hemat lebih dari 50% beban pendinginan). Latihan: Hitung panas buangan OBC 22 kW pada $\eta = 96\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Rentang efisiensi nominal 94–97% merujuk tren industri OBC terintegrasi SiC/GaN (target spesifik PMP22650 7,4 kW dibahas terpisah pada Bab 15.B). Sumber: TI TIDUF18A (2023); TI TIDUE54B (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Berlanjut ke Bab 12 (Manajemen Termal OBC dan DC-DC).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menargetkan efisiensi puncak 100% beban namun mengabaikan rugi <em>standby</em> dan <em>light-load</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Tahap Front-End AC-DC: Totem-Pole Bridgeless PFC untuk OBC</h2></summary>
<p><strong>Catatan:</strong> Membahas secara mendalam topologi PFC tanpa jembatan yang menjadi standar OBC efisiensi tinggi.</p>
  <details>
  <summary><h3>A. Arsitektur Interleaved Totem-Pole PFC Dua Fasa</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan menggandakan lengan cepat untuk meredam riak arus masukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis prinsip kerja lengan cepat (GaN/SiC) dan lengan lambat (Si) pada totem-pole PFC.</p>
  <h4>Poin bahasan</h4>
  <p>Lengan cepat (65–100 kHz, dua fasa bergeser 180°); lengan lambat (50/60 Hz, penyearah sinkron tanpa rugi jembatan dioda); pengurangan riak arus bersih akibat pembatalan antar fasa (<em>ripple cancellation</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Interleaving</em> 2-fasa: dua konverter boost paralel dengan pergeseran fasa sinyal PWM sebesar $180^\circ$; lengan cepat: sakelar HF; lengan lambat: sakelar LF sinkron.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Faktor pembatalan riak arus 2-fasa: $K(D) = \dfrac{1 - 2D}{1 - D}$ untuk $D \le 0{,}5$, mencapai nol sempurna (riak nol) pada $D = 0{,}5$ ($|v_{\mathrm{in}}| = V_o/2$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Referensi TI TIDA-01604 (TIDUE54B) memakai totem-pole PFC 6,6 kW dengan SiC 100 kHz dan mencapai efisiensi puncak 98,86% dengan keluaran 400–600 V DC. Latihan: Hitung daya rugi dioda jembatan yang berhasil dihemat pada arus 28 A ($2 \times 0{,}8\text{ V} \times 28\text{ A}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Berdasarkan referensi TI TIDUE54B (2018) &amp; TIDUF18A (2023). Sumber: TI TIDUE54B (2018); TI TIDUF18A (2023).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan materi PFC dasar di Buku 22 ke level daya tinggi EV.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan MOSFET Si biasa sebagai lengan cepat pada mode CCM sehingga <em>reverse recovery</em> memicu kegagalan <em>shoot-through</em>.</p>
  </details>
  <details>
  <summary><h3>B. Desain Induktor PFC Daya Tinggi dan Pembatalan Riak</h3></summary>
  <p><strong>Catatan:</strong> Menghitung nilai induktansi, arus puncak, dan pemilihan inti magnetik untuk daya 6,6–7,4 kW.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan $L_{\mathrm{pfc}}$, celah udara inti, dan kawat Litz/pelat tembaga agar tidak saturasi.</p>
  <h4>Poin bahasan</h4>
  <p>Target rasio riak arus $\Delta I_L / I_{\mathrm{pk}} = 20\%$–$40\%$; kerugian inti (<em>core loss</em> Steinmetz) vs tembaga (efek kulit &amp; proksimitas); pemilihan inti Sendust/High-Flux/ferit bercelah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$I_{\mathrm{pk}}$: arus puncak fundamental per fasa; $B_{\mathrm{sat}}$: rapat fluks saturasi inti; $L_{\mathrm{pfc}}$: induktansi per fasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus induktansi boost PFC per fasa: $L \ge \dfrac{V_o}{4\, f_s\, \Delta I_{L,\max}}$. Pada $V_o = 400\text{ V}$, $f_s = 100\text{ kHz}$, $\Delta I_L = 5\text{ A}$: $L = 200\,\mu\text{H}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 6,6 kW di 230 V ($I_{\mathrm{rms}} \approx 29\text{ A}$), membagi menjadi 2 fasa menghasilkan $\approx 14{,}5\text{ A rms}$ ($20{,}5\text{ A pk}$) per induktor sehingga ukuran inti menyusut drastis. Latihan: Hitung energi puncak per induktor $\tfrac{1}{2} L I_{\mathrm{pk}}^2$ pada 200 $\mu$H dan 23 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan ideal orde pertama; wajib cek derating saturasi DC-bias inti serbuk. Sumber: TI TIDUE54B (2018); Erickson &amp; Maksimović (2020).</p>
  <h4>Keterkaitan</h4>
  <p>Berinteraksi langsung dengan manajemen termal Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai induktansi nominal tanpa beban saat memeriksa saturasi arus puncak di 20 A+.</p>
  </details>
  <details>
  <summary><h3>C. Mitigasi Lonjakan Arus Zero-Crossing pada Lengan Lambat</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme lonjakan arus saat tegangan jala AC melewati nol dan cara meredamnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan urutan <em>blanking</em> dan <em>soft-start</em> PWM di sekitar titik <em>zero-crossing</em> jala AC.</p>
  <h4>Poin bahasan</h4>
  <p>Penyebab lonjakan: ketidakmampuan mengontrol tegangan seketika akibat muatan $C_{\mathrm{oss}}$ saat sakelar LF bertukar polaritas; prosedur <em>soft-switching</em> ramp duty cycle saat $|v_{\mathrm{ac}}| < V_{\mathrm{zc}}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Zero-crossing spike</em>: pulsa arus sempit beramplitudo tinggi saat polaritas AC berbalik; <em>blanking window</em>: jeda mati PWM singkat di sekitar nol volt.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Durasi jeda aman tipikal ~100–300 $\mu$s (di sekitar sudut 0° dan 180° pada 50 Hz = 20 ms/siklus) dengan penaikan <em>duty cycle</em> bertahap selama beberapa siklus switching.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penerapan strategi <em>soft-transition</em> pada TI TIDUE54B menekan lonjakan arus <em>zero-crossing</em> sehingga THDi total tetap di bawah 2%. Latihan: Hitung berapa persen siklus 50 Hz yang ditempati oleh jeda 200 $\mu$s.</p>
  <h4>Batas Cakupan</h4>
  <p>Memerlukan deteksi <em>zero-crossing</em> presisi via PLL digital. Sumber: TI TIDUE54B (2018); TI TIDUF18A (2023).</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan pada firmware DSP/MCU di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik status gate MOSFET lengan lambat tanpa mematikan PWM lengan cepat terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>D. Loop Kontrol Digital Ganda PFC dan PLL Jala</h3></summary>
  <p><strong>Catatan:</strong> Merancang kendali arus cepat dalam DSP dan kendali tegangan bus lambat agar harmonisa tetap rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan bandwidth loop arus, bandwidth loop tegangan, serta struktur <em>Phase-Locked Loop</em> (PLL).</p>
  <h4>Poin bahasan</h4>
  <p>Loop arus (bandwidth 2–5 kHz, PI + <em>feed-forward</em> tegangan jala); loop tegangan (bandwidth 5–15 Hz dengan <em>notch filter</em> 100/120 Hz); PLL ortogonal SOGI untuk melacak fasa dan frekuensi 50/60 Hz meski tegangan jala terdistorsi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SOGI-PLL (<em>Second-Order Generalized Integrator PLL</em>): algoritma pembentuk sinyal kuadratur 90° untuk sistem 1-fasa; <em>notch filter</em>: penapis penolak frekuensi tunggal ($2f_1$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan referensi arus PFC: $i_L^* = K_v (V_o^* - V_o) \cdot \dfrac{v_{\mathrm{in}}}{V_{\mathrm{in,rms}}^2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penggunaan <em>notch filter</em> pada 100 Hz menekan riak tegangan bus masuk ke referensi arus, menjaga THDi tetap rendah pada daya penuh 6,6 kW. Latihan: Mengapa bandwidth loop tegangan tidak boleh dipasang 200 Hz pada PFC 1-fasa?</p>
  <h4>Batas Cakupan</h4>
  <p>Merujuk arsitektur kontrol C2000 pada dokumen referensi TI. Sumber: TI TIDUE54B (2018); TI TIDUF18A (2023).</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari implementasi firmware kontrol di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyumpankan sinyal tegangan bus yang penuh riak 100 Hz langsung ke regulator PI tegangan.</p>
  </details>
  <details>
  <summary><h3>E. Rangkaian Pre-Charge, Proteksi Inrush, dan Relai Bypass</h3></summary>
  <p><strong>Catatan:</strong> Merancang proteksi pengisian awal kapasitor <em>bulk</em> agar tidak merusak sakelar dan sekering.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung resistansi <em>pre-charge</em> dan waktu penutupan relai bypass saat <em>power-up</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Bahaya arus inrush tanpa pembatas saat bus DC kosong dihubungkan ke puncak 325 V; perbandingan NTC <em>thermistor</em> vs resistor <em>pre-charge</em> + relai/SCR bypass; deteksi <em>brownout</em> dan AC <em>surge</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Inrush current</em>: lonjakan arus pengisian awal kapasitor saat tersambung ke sumber AC; <em>bypass relay</em>: sakelar mekanis/solid-state yang menghubung singkat resistor pembatas setelah tegangan bus mencapai ~85–90% puncak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Energi disipasi pada resistor <em>pre-charge</em> saat pengisian awal: $E_R \approx \tfrac{1}{2} C_{\mathrm{link}} V_{\mathrm{pk}}^2$. Pada $C = 1{,}3\text{ mF}$, $V_{\mathrm{pk}} = 325\text{ V}$: $E_R \approx 68{,}7\text{ J}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika dipakai resistor <em>wirewound</em> 22 $\Omega$ (tahan pulsa 100 J), arus puncak awal terbatas menjadi $325 / 22 \approx 14{,}8\text{ A}$. Latihan: Hitung waktu pengisian $3\tau$ pada $R = 22\,\Omega$ dan $C = 1{,}3\text{ mF}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai energi harus dicek terhadap rating <em>single-pulse</em> datasheet resistor. Sumber: TI TIDUE54B (2018); Rashid (2014).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan perlindungan masukan ke prosedur uji Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan NTC tanpa relai bypass pada OBC 7,4 kW sehingga disipasi panas kontinu merusak efisiensi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Tahap DC-DC Terisolasi HV-ke-Baterai: CLLLC dan DAB</h2></summary>
<p><strong>Catatan:</strong> Membandingkan dan merancang tahap resonansi dua arah untuk mengisolasi dan mengatur tegangan baterai.</p>
  <details>
  <summary><h3>A. Topologi Resonansi CLLLC Dua Arah untuk Rentang Baterai Lebar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan simetri tank resonansi CLLLC dibandingkan LLC tradisional pada mode V2G.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan daerah kerja ZVS primer dan ZCS sekunder pada CLLLC 500 kHz.</p>
  <h4>Poin bahasan</h4>
  <p>Penambahan induktor dan kapasitor resonansi di sisi sekunder membuat fungsi alih <em>forward</em> dan <em>reverse</em> simetris; pengoperasian <em>zero-voltage switching</em> (ZVS) penuh; tantangan rentang tegangan baterai lebar (250–450 V).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CLLLC: konverter resonansi kapasitor-induktor-induktor-induktor-kapasitor simetris; ZVS (<em>Zero-Voltage Switching</em>): pensaklaran saat tegangan melintasi nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Frekuensi resonansi seri primer: $f_r = \dfrac{1}{2\pi\sqrt{L_{r1} C_{r1}}}$. Pada rasio simetris: $L_{r2} = L_{r1}/n^2$ dan $C_{r2} = n^2 C_{r1}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: TI PMP22650 (TIDUF18A) mengoperasikan full-bridge CLLLC berbasiskan GaN pada 500 kHz dengan rentang keluaran 250–450 V DC dan efisiensi puncak sistem 96,5%. Latihan: Jelaskan mengapa LLC standar tidak cocok langsung untuk aliran daya balik penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Merujuk desain referensi resmi TI PMP22650. Sumber: TI TIDUF18A (2023); Erickson &amp; Maksimović (2020).</p>
  <h4>Keterkaitan</h4>
  <p>Berdampingan dengan alternatif DAB pada subbab B dan C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengoperasikan CLLLC jauh di bawah frekuensi resonansi hingga keluar dari wilayah induktif ZVS.</p>
  </details>
  <details>
  <summary><h3>B. Topologi Dual Active Bridge (DAB) dan Modulasi Pergeseran Fasa</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kontrol aliran daya dua arah menggunakan sudut fasa antara jembatan primer dan sekunder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan daya <em>Single Phase Shift</em> (SPS) dan memahami batas arus reaktifnya.</p>
  <h4>Poin bahasan</h4>
  <p>Dua full-bridge aktif dihubungkan oleh transformator dan induktor bocor $L_{\mathrm{lk}}$; kemudahan kendali arah daya hanya dengan membalik tanda sudut fasa $\phi$; kendala <em>circulating current</em> pada rasio tegangan jauh dari 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SPS (<em>Single Phase Shift</em>): pergeseran fasa tunggal $\phi$ antara jembatan primer dan sekunder; DPS/TPS: modulasi dua/tiga derajat kebebasan untuk menekan rugi beban ringan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daya transfer ideal SPS: $P = \dfrac{n V_1 V_2}{2\pi f_s L_{\mathrm{lk}}} \phi \left(1 - \dfrac{|\phi|}{\pi}\right)$, daya maksimum tercapai pada $|\phi| = \pi/2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $V_1 = 400\text{ V}$, $V_2 = 400\text{ V}$, $n = 1$, $f_s = 100\text{ kHz}$, dan $L_{\mathrm{lk}} = 10\,\mu\text{H}$, daya puncak teoretis mencapai tepat $20{,}0\text{ kW}$ ($P_{\max} = \frac{1 \cdot 400 \cdot 400}{2\pi \cdot 10^5 \cdot 10^{-5}} \cdot \frac{\pi}{2}(1 - \frac{1}{2}) = 20{.}000\text{ W}$). Latihan: Hitung sudut fasa $\phi$ untuk menyalurkan daya 6,6 kW.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi komponen ideal tanpa resistansi seri dan <em>dead-time</em>. Sumber: Rashid (2014); Erickson &amp; Maksimović (2020).</p>
  <h4>Keterkaitan</h4>
  <p>Alternatif langsung bagi CLLLC di arsitektur OBC dua arah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan modulasi SPS biasa pada seluruh rentang tegangan baterai 200–450 V sehingga efisiensi beban ringan merosot.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Perbandingan: CLLLC versus DAB versus PSFB</h3></summary>
  <p><strong>Catatan:</strong> Membuat keputusan topologi yang tepat sesuai target daya, arah arus, dan kompleksitas kontrol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara PSFB (searah), CLLLC, dan DAB berdasarkan spesifikasi OBC.</p>
  <h4>Poin bahasan</h4>
  <p>PSFB (<em>Phase-Shifted Full Bridge</em>): matang untuk OBC searah, butuh induktor keluaran besar; CLLLC: efisiensi tertinggi dan EMI rendah pada GaN/SiC 250–500 kHz namun sulit di rentang tegangan sangat lebar; DAB: kendali sederhana, kuat di rentang lebar dan tegangan 800 V.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Soft-switching range</em>: rentang tegangan dan beban tempat sakelar tetap mempertahankan ZVS.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria keputusan: searah + biaya minimal -> PSFB/LLC; dua arah + densitas tinggi -> CLLLC (bus DC adaptif); dua arah + rentang baterai sangat lebar -> DAB TPS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengombinasikan bus DC adaptif PFC (400–520 V) dengan CLLLC menjaga rasio gain tetap dekat 1,0 sehingga efisiensi tetap tinggi. Latihan: Topologi mana yang paling sesuai untuk OBC 22 kW 800 V dua arah?</p>
  <h4>Batas Cakupan</h4>
  <p>Sintesis perbandingan rekayasa. Sumber: TI TIDUF18A (2023); Erickson &amp; Maksimović (2020).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi panduan keputusan arsitektur Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih CLLLC dengan bus DC tetap 400 V untuk baterai yang turun hingga 200 V tanpa mode <em>pulse skipping</em>.</p>
  </details>
  <details>
  <summary><h3>D. Desain Transformator Frekuensi Tinggi (Planar &amp; Kawat Litz)</h3></summary>
  <p><strong>Catatan:</strong> Merancang transformator isolasi 100–500 kHz yang ringkas, minim rugi kulit, dan memenuhi isolasi diperkuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio lilitan, luas inti, dan strategi lilitan <em>interleaved</em> untuk menekan induktansi bocor.</p>
  <h4>Poin bahasan</h4>
  <p>Perhitungan jumlah lilitan primer via Hukum Faraday; integrasi <em>leakage inductance</em> ke dalam tank resonansi; perbandingan transformator planar PCB vs inti PQ/EE kawat Litz; syarat isolasi kawat <em>triple-insulated</em> (TIW).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Skin depth</em> ($\delta$): kedalaman penetrasi arus bolak-balik di tembaga; TIW (<em>Triple Insulated Wire</em>): kawat berlapis isolasi tiga lapis yang lolos syarat <em>reinforced insulation</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah lilitan minimum primer (gelombang persegi 50% duty): $N_p = \dfrac{V_1}{4\, f_s\, B_{\max}\, A_e}$. Kedalaman kulit tembaga pada 500 kHz: $\delta \approx 93\,\mu\text{m}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $f_s = 500\text{ kHz}$, memakai kawat Litz serabut tipis ($< 2\delta \approx 0{,}18\text{ mm}$) atau foil tembaga PCB 2 oz (70 $\mu$m) efektif menekan rugi AC. Latihan: Hitung $N_p$ jika $V_1 = 400\text{ V}$, $f_s = 200\text{ kHz}$, $B_{\max} = 0{,}12\text{ T}$, dan $A_e = 2{,}5\text{ cm}^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Wajib menguji suhu titik panas inti dengan termokamera. Sumber: TI TIDUF18A (2023); Mohan et al. (2003).</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan pengujian dielektrik Bab 2 dan manajemen termal Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kawat email tunggal tebal 1,5 mm pada frekuensi 300 kHz sehingga rugi <em>eddy current</em> membakar belitan.</p>
  </details>
  <details>
  <summary><h3>E. Penyearahan Sinkron Sekunder dan Deteksi Arus Balik</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan sisi sekunder agar rugi konduksi dioda digantikan oleh MOSFET resistansi rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang kendali <em>synchronous rectification</em> (SR) yang aman terhadap arus balik.</p>
  <h4>Poin bahasan</h4>
  <p>Penghematan rugi konduksi dari $V_f I_o$ menjadi $I_o^2 R_{\mathrm{DS(on)}}$; algoritma deteksi waktu mati SR pada CLLLC di atas dan di bawah $f_r$; proteksi terhadap <em>shoot-through</em> bila arus berbalik arah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SR (<em>Synchronous Rectification</em>): penggantian dioda penyearah pasif oleh sakelar aktif yang disulut sinkron dengan polaritas arus sekunder.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Titik impas rugi: $I_o^2 R_{\mathrm{DS(on)}} < V_f I_o \implies I_o R_{\mathrm{DS(on)}} < V_f$. Pada $R_{\mathrm{DS(on)}} = 15\text{ m}\Omega$ dan $V_f = 1{,}0\text{ V}$, SR menguntungkan di bawah 66 A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada arus keluaran 20 A, dioda SiC ($V_f \approx 1{,}2\text{ V}$) membuang 24 W per jalur, sedangkan MOSFET 20 m$\Omega$ hanya membuang 8 W. Latihan: Jelaskan bahaya mengaktifkan SR saat mode <em>light load</em> DCM.</p>
  <h4>Batas Cakupan</h4>
  <p>Merujuk teknik kendali SR digital. Sumber: TI TIDUF18A (2023); Rashid (2014).</p>
  <h4>Keterkaitan</h4>
  <p>Diintegrasikan ke firmware kontrol pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mematikan gate SR terlambat saat frekuensi operasi di bawah $f_r$ sehingga baterai mengirim arus balik ke transformator.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Konverter DC-DC Bantu HV-ke-LV (APM: 400/800 V ke 12 V / 48 V)</h2></summary>
<p><strong>Catatan:</strong> Menguraikan konverter pengganti alternator pada EV untuk menyuplai sistem kontrol, lampu, dan pompa.</p>
  <details>
  <summary><h3>A. Fungsi Auxiliary Power Module (APM) dan Profil Beban 12 V / 48 V</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa EV tetap membutuhkan bus tegangan rendah yang andal dari baterai traksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan spesifikasi daya, arus puncak transien, dan keandalan fungsional APM.</p>
  <h4>Poin bahasan</h4>
  <p>Menggantikan alternator mesin bensin; daya tipikal 1,5–3,5 kW (bus 12 V: arus 125–290 A!) atau transisi menuju bus 48 V (arus turun 4×); suplai beban keselamatan kritis (rem, kemudi EPS, BMS, ECU).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>APM (<em>Auxiliary Power Module</em>): konverter DC-DC terisolasi penurun tegangan HV ke LV; ASIL: tingkat integritas keselamatan otomotif menurut ISO 26262.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arus keluaran APM pada 3 kW / 13,8 V: $I_o = 3000 / 13{,}8 \approx 217{,}4\text{ A}$. Pada bus 48 V: $I_o = 62{,}5\text{ A}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kenaikan beban mendadak saat pompa ABS aktif dapat menarik lonjakan arus 50–100 A selama ratusan milidetik sehingga baterai 12 V LV tetap berperan sebagai penyangga (<em>buffer</em>). Latihan: Hitung rugi daya pada resistansi sambungan $2\text{ m}\Omega$ saat arus 200 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar sistem kelistrikan LV otomotif LV124/LV148. Sumber: ISO 6469-3 (2021); Rashid (2014).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan bus HV utama ke sistem kontrol BMS di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang kabel dan terminal busbar APM 12 V tanpa memperhitungkan arus 200 A+ kontinu.</p>
  </details>
  <details>
  <summary><h3>B. Topologi PSFB dan LLC Arus Tinggi untuk APM</h3></summary>
  <p><strong>Catatan:</strong> Memilih dan menghitung komponen tahap penurunan tegangan rasio besar (400:14 atau 800:14).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan rasio belitan, rugi konduksi sekunder, dan desain penyearah <em>center-tap</em> vs <em>current doubler</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio belitan sangat besar (misalnya $N_p : N_s = 28 : 1$ untuk 400 V ke 14 V); keunggulan <em>current doubler</em> untuk memangkas arus per induktor menjadi $I_o/2$; tantangan paralelisasi MOSFET sekunder berresistansi $< 1\text{ m}\Omega$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Current doubler rectifier</em>: penyearah sekunder dengan dua induktor identik yang masing-masing membawa setengah arus beban rata-rata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio tegangan ideal <em>current doubler</em> PSFB: $V_o = \dfrac{D_{\mathrm{eff}} V_{\mathrm{in}}}{2 n}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 200 A keluaran, struktur <em>current doubler</em> menggunakan dua induktor 100 A dengan frekuensi riak efektif $2f_s$, mengurangi panas tembaga pada PCB sekunder. Latihan: Tentukan rasio belitan ideal untuk APM 800 V ke 14 V dengan $D_{\mathrm{eff}} = 0{,}7$.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan ideal belum memasukkan jatuh tegangan parasitik jalur tembaga. Sumber: Erickson &amp; Maksimović (2020); Rashid (2014).</p>
  <h4>Keterkaitan</h4>
  <p>Terkait dengan desain PCB arus tinggi pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang hanya satu MOSFET di sisi sekunder untuk arus 200 A sehingga jatuh tegangan dan panas melampaui batas.</p>
  </details>
  <details>
  <summary><h3>C. Integrasi Fisik OBC dan APM dalam Satu Enklosur (Combo Unit)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penghematan biaya, bobot, dan pendinginan dengan menyatukan OBC dan APM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi risiko interferensi EMI dan pembagian saluran air pendingin pada unit <em>combo</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Berbagi pelat pendingin cair (<em>cold plate</em>), konektor HV, sekering masukan, dan kontroler pengawas; isolasi saluran sinyal LV dari switching daya tinggi OBC; kemudahan perakitan di ruang mesin EV.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Combo OBC+DC/DC</em>: unit tunggal yang menggabungkan fungsi pengisian AC dan konversi HV-ke-12 V.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Anggaran termal gabungan: $Q_{\mathrm{tot}} = P_{\mathrm{loss,OBC}} + P_{\mathrm{loss,APM}}$. Contoh: 270 W + 150 W = 420 W harus dikelola dalam satu pelat pendingin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Banyak EV modern mengintegrasikan OBC 11 kW dan APM 3 kW dalam satu rumah aluminium kedap air IP67 untuk menghemat kabel HV eksternal. Latihan: Apa konsekuensi jika kontroler tunggal mengalami gangguan <em>reset</em>?</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan arsitektur industri otomotif. Sumber: TI TIDUF18A (2023); ISO 6469-3 (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Dibahas lanjut pada manajemen termal Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan jalur ground daya APM 200 A langsung dengan ground analog sensor tegangan baterai.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Paralelisasi dan Redundansi Bus 12 V / 48 V</h3></summary>
  <p><strong>Catatan:</strong> Menjamin ketersediaan daya kritis meskipun satu modul mengalami gangguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan pembagian arus (<em>current sharing</em>) aktif maupun <em>droop</em> antara dua konverter.</p>
  <h4>Poin bahasan</h4>
  <p>Metode <em>droop control</em> (sederhana tanpa kabel komunikasi) vs <em>active current sharing</em>; fungsi sakelar <em>OR-ing</em> MOSFET ideal; mode operasi <em>wake-up</em> saat pengisian agar baterai LV tidak terkuras.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Droop control</em>: penurunan sengaja tegangan keluaran seiring naiknya arus beban untuk menyeimbangkan pembagian beban paralel secara alami.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan karakteristik <em>droop</em>: $V_o = V_{o0} - R_{\mathrm{droop}} I_o$. Pada $R_{\mathrm{droop}} = 5\text{ m}\Omega$, lonjakan 100 A menurunkan tegangan sebesar 0,5 V.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selama sesi pengisian AC 6 jam, OBC menyalakan APM atau mengaktifkan <em>12 V maintenance mode</em> untuk menjaga muatan aki 12 V tetap penuh. Latihan: Hitung selisih arus antara dua modul identik jika $V_{o0}$ berbeda 50 mV dan $R_{\mathrm{droop}} = 5\text{ m}\Omega$.</p>
  <h4>Batas Cakupan</h4>
  <p>Sesuai praktik keselamatan sistem LV EV. Sumber: Erickson &amp; Maksimović (2020); ISO 6469-3 (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Berinteraksi dengan manajemen baterai pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan paralel dua keluaran tegangan tetap murni tanpa <em>droop</em> atau <em>current sharing</em>.</p>
  </details>
  <details>
  <summary><h3>E. Efisiensi Beban Ringan dan Mode Tidur (Low Quiescent Current)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar baterai traksi tidak terkuras habis ketika EV diparkir berminggu-minggu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang mode <em>standby</em> APM dengan arus tenang (<em>quiescent</em>) sangat rendah.</p>
  <h4>Poin bahasan</h4>
  <p>Mode <em>burst/skip</em> pada beban < 10%; catu daya bantu (<em>bias supply</em>) terpisah berbasis flyback kecil; pemutusan relai HV saat kendaraan <em>sleep</em> dan pengisian ulang terjadwal dari HV ke LV.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Quiescent current</em> ($I_q$): arus yang ditarik modul saat aktif namun tanpa beban nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Energi hilang selama 30 hari parkir: $E = V I_q t$. Bila $V = 400\text{ V}$ dan $I_q = 10\text{ mA}$ (4 W), kerugian mencapai $2{,}88\text{ kWh}$ per bulan!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menurunkan daya <em>standby</em> unit OBC+APM dari 4 W menjadi 0,2 W saat <em>sleep</em> menjaga baterai traksi kehilangan kurang dari 0,15 kWh/bulan. Latihan: Hitung berapa hari baterai 12 V 45 Ah bertahan pada arus bocor 100 mA.</p>
  <h4>Batas Cakupan</h4>
  <p>Praktik standar otomotif LV124. Sumber: TI TIDUF18A (2023); Rashid (2014).</p>
  <h4>Keterkaitan</h4>
  <p>Diuji pada verifikasi bangku uji Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan DSP utama dan <em>gate driver</em> aktif penuh 24 jam meski kunci kontak EV dalam keadaan mati.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Kendali Digital, Pengukuran, dan Firmware DSP/MCU</h2></summary>
<p><strong>Catatan:</strong> Membahas implementasi perangkat lunak kendali waktu nyata pada mikrokontroler kelas elektronika daya.</p>
  <details>
  <summary><h3>A. Arsitektur Mikrokontroler Real-Time dan Peripheral PWM Resolusi Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan kebutuhan periferal MCU/DSP untuk mengendalikan totem-pole PFC dan CLLLC 500 kHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan alokasi timer PWM, ADC sinkron, dan komparator analog pada kontroler OBC.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan HRPWM (resolusi pikodetik) untuk CLLLC 500 kHz; <em>shadow register</em> agar pembaruan duty/periode bebas <em>glitch</em>; pemicuan ADC tepat di tengah pulsa PWM; komparator internal (<em>trip-zone</em>) untuk proteksi siklus-per-siklus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>HRPWM (<em>High-Resolution PWM</em>): modulasi lebar pulsa dengan langkah sub-nanodetik; <em>Trip-Zone</em>: jalur perangkat keras yang mematikan PWM dalam hitungan puluhan nanodetik tanpa menunggu interupsi CPU.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Resolusi frekuensi CLLLC pada 500 kHz dengan clock PWM 200 MHz biasa hanya 1 langkah = 5 ns (~1,25 kHz!), sedangkan HRPWM (150 ps) memberikan resolusi ~37 Hz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: TI TIDUF18A memakai mikrokontroler real-time C2000 (TMS320F28003x/F28004x) untuk mengeksekusi kendali PFC dan CLLLC secara presisi. Latihan: Hitung resolusi <em>duty cycle</em> pada 100 kHz dengan clock 100 MHz.</p>
  <h4>Batas Cakupan</h4>
  <p>Berdasarkan arsitektur kontroler TI C2000 pada referensi resmi. Sumber: TI TIDUF18A (2023); TI TIDUE54B (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemrograman loop Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan interupsi perangkat lunak lambat untuk mematikan MOSFET saat terjadi hubung singkat.</p>
  </details>
  <details>
  <summary><h3>B. Sensor Arus, Tegangan, dan Isolasi Sinyal Ukur</h3></summary>
  <p><strong>Catatan:</strong> Memilih sensor arus Hall, shunt presisi, dan amplifier terisolasi dengan akurasi dan <em>bandwidth</em> tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang pengkondisian sinyal analog dari terminal HV ke pin ADC 3,3 V.</p>
  <h4>Poin bahasan</h4>
  <p>Shunt resistansi rendah + <em>isolated modulator/amplifier</em> (presisi tinggi, tahan DC offset); sensor arus Hall <em>closed-loop</em> (bandwidth lebar, isolasi alami); pembagi tegangan HV dengan proteksi TVS dan filter anti-aliasing.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CMTI (<em>Common-Mode Transient Immunity</em>): ketahanan isolasi terhadap transien $dv/dt$ tinggi tanpa menghasilkan sinyal palsu (target > 50–100 kV/$\mu$s untuk GaN/SiC).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Filter anti-aliasing RC orde-1: $f_c = \dfrac{1}{2\pi R C}$, disetel pada $\approx 0{,}1$–$0{,}25\, f_{\mathrm{sample}}$ untuk mencegah <em>aliasing</em> harmonisa switching.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tegangan 450 V, pembagi resistif 3 M$\Omega$ / 18 k$\Omega$ menghasilkan 2,68 V pada ADC 3,3 V dengan disipasi hanya 67 mW (dipakai 3–4 resistor seri agar rating tegangan aman). Latihan: Hitung disipasi resistor shunt 2 m$\Omega$ pada arus RMS 20 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengacu pada standar pengukuran daya terisolasi. Sumber: TI TIDUE54B (2018); TI TIDUF18A (2023).</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung akurasi batas proteksi dan komunikasi BMS Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hanya satu resistor SMD 0805 untuk membagi tegangan bus DC 800 V ke ground.</p>
  </details>
  <details>
  <summary><h3>C. Mesin Status (State Machine) dan Sekuens Penyalaan OBC</h3></summary>
  <p><strong>Catatan:</strong> Merancang alur transisi aman dari status <em>idle</em> hingga pengisian penuh dan pemadaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat diagram <em>state machine</em> deterministik untuk menangani mulai, isi, berhenti, dan gangguan.</p>
  <h4>Poin bahasan</h4>
  <p>Status utama: INIT -> STANDBY -> HANDSHAKE (CP/BMS/PLC) -> PRECHARGE -> PFC_SOFTSTART -> DCDC_RAMP (CC/CV) -> SHUTDOWN / FAULT_LATCH.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Fault latch</em>: status penguncian gangguan yang mengharuskan pelepasan pemicu atau reset manual sebelum sistem boleh menyala kembali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat transisi `PRECHARGE -> PFC_SOFTSTART`: $V_{\mathrm{bus}} \ge 0{,}85\, V_{\mathrm{ac,pk}}$ DAN tidak ada <em>flag</em> IMD/HVIL aktif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika pengguna menekan tombol pelepas kunci konektor saat mengisi 7,4 kW, perubahan tegangan CP memicu penurunan arus cepat ke 0 A sebelum kontaktor DC membuka (mencegah busur listrik). Latihan: Urutkan langkah pemadaman darurat akibat <em>over-temperature</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar rekayasa perangkat lunak keselamatan tertanam. Sumber: IEC 61851-1 (2017); TI TIDUF18A (2023).</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan protokol komunikasi Bab 9 dan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan kontaktor HV memutus arus penuh 20 A DC secara rutin pada penghentian normal.</p>
  </details>
  <details>
  <summary><h3>D. Proteksi Cepat OVP, OCP, OTP, dan Penanganan Gangguan</h3></summary>
  <p><strong>Catatan:</strong> Mengimplementasikan mekanisme pengamanan berlapis di tingkat perangkat keras dan perangkat lunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan ambang peringatan (<em>warning</em>), <em>derating</em>, dan <em>shutdown</em> keras (<em>trip</em>).</p>
  <h4>Poin bahasan</h4>
  <p>OVP (<em>Over-Voltage Protection</em>) bus DC dan baterai; OCP (<em>Over-Current Protection</em>) siklus-per-siklus; OTP (<em>Over-Temperature Protection</em>) NTC pada SiC/GaN dan magnetik; <em>watchdog timer</em> perangkat keras.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Hysteresis</em>: celah antara ambang pemicu gangguan dan ambang pemulihan agar sistem tidak berosilasi (<em>chattering</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambang berjenjang tipikal bus 400 V: nominal 400 V -> kontrol terbatas 420 V -> OVP perangkat lunak 435 V -> OVP komparator perangkat keras 450 V (rating kapasitor/MOSFET 500–650 V).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengukuran suhu <em>heatsink</em> memicu <em>derating</em> linier mulai 75 °C dan mematikan daya total di 90 °C dengan <em>hysteresis</em> pemulihan 10 °C. Latihan: Mengapa rating tegangan kapasitor harus memiliki <em>margin</em> minimal 15–20% di atas titik OVP keras?</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai ambang menyesuaikan spesifikasi komponen terpilih. Sumber: TI TIDUE54B (2018); TI TIDUF18A (2023).</p>
  <h4>Keterkaitan</h4>
  <p>Diuji satu per satu pada protokol validasi Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengatur titik OVP perangkat lunak persis sama dengan tegangan nominal batas atas kapasitor.</p>
  </details>
  <details>
  <summary><h3>E. Pemantauan Diagnostik, Bootloader, dan Keamanan Siber Dasar</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan antarmuka pemeliharaan firmware lapangan yang aman pada unit pengisi daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang pencatatan log gangguan (<em>black box</em>) dan pembaruan firmware terenkripsi.</p>
  <h4>Poin bahasan</h4>
  <p>Pencatatan kode gangguan UDS (ISO 14229) pada memori NVM/EEPROM; <em>bootloader</em> ganda (A/B bank) untuk mencegah <em>brick</em>; verifikasi tanda tangan kriptografi firmware (keamanan siber otomotif).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>DTC (<em>Diagnostic Trouble Code</em>): kode gangguan standar otomotif; UDS (<em>Unified Diagnostic Services</em>): protokol diagnostik di atas CAN.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Anggaran ukuran memori log: 1 rekaman <em>snapshot</em> gangguan (tegangan, arus, suhu, timestamp, status state) $\approx 64\text{ byte}$; 100 rekaman hanya membutuhkan $6{,}4\text{ KB}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat OBC menolak mengisi daya, teknisi membaca DTC via CAN untuk mengetahui apakah penyebabnya OVP grid, suhu konektor tinggi, atau gangguan IMD. Latihan: Sebutkan risiko keamanan jika OBC memungkinkan pembaruan firmware tanpa autentikasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan praktik rekayasa perangkat lunak otomotif. Sumber: ISO 15118 (2019); TI TIDUF18A (2023).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjang keandalan layanan pada ekosistem CCS/ISO 15118 (Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan pembaruan firmware tanpa mekanisme <em>rollback</em> bila listrik putus di tengah proses <em>flashing</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pengisian DC Cepat (DCFC) dan Jalur Daya Langsung ke Baterai</h2></summary>
<p><strong>Catatan:</strong> Membahas arsitektur koneksi pengisian DC berdaya 50–350+ kW yang memintas OBC.</p>
  <details>
  <summary><h3>A. Arsitektur Jalur Bypass DC Fast Charging menuju Paket Baterai</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan susunan kontaktor, sekering, dan sensor arus pada jalur pengisian DC langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan komponen kunci yang menghubungkan port DC+/DC- ke bus paket baterai.</p>
  <h4>Poin bahasan</h4>
  <p>Pemintasan penuh OBC; kontaktor DC positif &amp; negatif bertenaga tinggi (<em>HV DC contactor</em> dengan pemadam busur magnetik); sensor arus presisi; sekering HVDC berkecepatan tinggi; penguncian termal konektor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>DCFC (<em>DC Fast Charging</em>): pengisian baterai langsung menggunakan arus searah dari kabinet eksternal; <em>Arc chute / magnetic blowout</em>: ruang pemadam busur listrik di dalam kontaktor DC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daya maksimum pengisian cepat mengikuti kurva pengisian BMS dan batas konektor: $P_{\max} = \min(P_{\mathrm{EVSE}},\, V_{\mathrm{bat}} I_{\max,\mathrm{conn}},\, V_{\mathrm{bat}} I_{\max,\mathrm{BMS}})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baterai 800 V dengan batas konektor CCS2 500 A secara teoretis menerima hingga 400 kW, namun daya riil umumnya dibatasi oleh laju C-rate dan suhu sel di sekitar 250–350 kW. Latihan: Hitung daya maksimum pada bus 400 V jika batas arus kabel non-cair adalah 200 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada sisi antarmuka kendaraan dan manajemen daya. Sumber: WattEcho CCS vs CHAdeMO (2024); IEC 61851-23 (2014).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 8 ke Bab 9 (BMS) dan Bab 10 (CCS/CHAdeMO).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kontaktor AC standar untuk memutus jalur pengisian DC bertegangan 400–800 V.</p>
  </details>
  <details>
  <summary><h3>B. Penyesuaian Tegangan Baterai dan Pengecekan Isolasi Pra-Pengisian</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan urutan keselamatan penyamaan tegangan sebelum kontaktor DC menutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang alur <em>cable check</em> dan <em>pre-charge matching</em> antara DCFC dan EV.</p>
  <h4>Poin bahasan</h4>
  <p>Tahap <em>cable check</em> oleh DCFC (uji tegangan tinggi 500–1000 V untuk memastikan isolasi kabel tidak bocor); penyesuaian tegangan keluaran DCFC hingga selisih $|V_{\mathrm{EVSE}} - V_{\mathrm{bat}}| < 20\text{ V}$ sebelum kontaktor menutup.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Cable check</em>: verifikasi isolasi otomatis kabel pengisian sebelum daya dialirkan; <em>welding detection</em>: pemeriksaan apakah kontak relai menempel/meleleh pasca pengisian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selisih tegangan izin penutupan kontaktor standar IEC 61851-23: $|\Delta V| \le 20\text{ V}$ untuk menghindari arus transien pengelasan kontak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika baterai berada di 385 V, stasiun DCFC menaikkan keluaran ke 385 V pada arus sangat kecil; setelah terkonfirmasi oleh BMS, kontaktor menutup nyaris tanpa lonjakan arus. Latihan: Mengapa kontaktor tidak boleh menutup jika tegangan kabel masih 0 V sementara baterai 400 V?</p>
  <h4>Batas Cakupan</h4>
  <p>Sesuai sekuens IEC 61851-23 / DIN 70121. Sumber: IEC 61851-23 (2014); LearnEVCharging (2024).</p>
  <h4>Keterkaitan</h4>
  <p>Dipasangkan dengan logika BMS pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pemeriksaan <em>welding detection</em> sehingga pin port DC berisiko bertegangan saat konektor dicabut.</p>
  </details>
  <details>
  <summary><h3>C. Boosting Tegangan 400 V ke 800 V untuk Kompatibilitas Stasiun Lama</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan solusi rekayasa agar EV 800 V tetap dapat mengisi pada stasiun DCFC 400 V.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan pendekatan boost converter terpisah, rekonfigurasi paket 2×400 V, dan penggunaan motor/inverter boost.</p>
  <h4>Poin bahasan</h4>
  <p>Arsitektur boost converter DC-DC terpisah (25–50 kW); pemecahan paket baterai 800 V menjadi dua sub-paket 400 V paralel saat pengisian; batas arus keluaran dan efisiensi konversi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Split-pack reconfiguration</em>: teknik menyambung dua setengah paket baterai secara seri saat berkendara (800 V) dan paralel saat mengisi daya di DCFC 400 V.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daya maksimum pengisian EV 800 V di DCFC 400 V dengan boost 50 kW adalah 50 kW, sedangkan dengan <em>split-pack</em> paralel dapat memanfaatkan kapasitas penuh stasiun 400 V (misalnya 150 kW).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rekonfigurasi paket, kontaktor tambahan memastikan tegangan kedua blok seimbang dalam batas ketat sebelum diparalelkan. Latihan: Sebutkan 2 risiko utama jika kedua sub-paket berbeda SoC saat disambung paralel.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada topologi daya pengisian tanpa merinci motor listrik EV. Sumber: WattEcho (2024); Rashid (2014).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan arsitektur 800 V (Bab 1) dengan infrastruktur DCFC.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambung paralel dua sub-paket baterai yang memiliki beda tegangan 10 V secara langsung.</p>
  </details>
  <details>
  <summary><h3>D. Pendinginan Kabel Cair (HPC) dan Manajemen Suhu Konektor</h3></summary>
  <p><strong>Catatan:</strong> Memahami batas kenaikan suhu pin daya pada arus pengisian 200–500 A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi pemantauan termistor PT1000/NTC di port pengisian kendaraan.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan pendingin cair di kabel HPC (<em>High Power Charging</em>) untuk arus > 250 A; sensor suhu pada setiap pin DC+ dan DC-; strategi <em>current derating</em> otomatis saat suhu pin mendekati 85–90 °C.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>HPC: pengisian berdaya tinggi ($\ge 150\text{ kW}$, umumnya 350–500 A); resistansi kontak pin tipikal $50$–$150\,\mu\Omega$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Disipasi panas per pin daya pada arus 500 A dengan resistansi kontak $100\,\mu\Omega$: $P_{\mathrm{pin}} = I^2 R = 500^2 \times 10^{-4} = 25\text{ W}$ per pin!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pin konektor yang kotor atau aus meningkatkan resistansi menjadi $400\,\mu\Omega$, menghasilkan panas 100 W yang harus segera dihentikan oleh proteksi suhu NTC di port kendaraan. Latihan: Hitung daya panas pada pin 200 A dengan resistansi 150 $\mu\Omega$.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas suhu maksimum pin mengikuti IEC 62196-3. Sumber: Ultrafastchargers CCS2 vs CHAdeMO (2024); IEC 61851-23 (2014).</p>
  <h4>Keterkaitan</h4>
  <p>Terkait dengan manajemen termal keseluruhan di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pembacaan sensor suhu pin port pengisian saat mengizinkan arus puncak 300 A+.</p>
  </details>
  <details>
  <summary><h3>E. Kualitas Daya DC, Riak Arus, dan Perlindungan Busur Listrik</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas riak arus yang diizinkan masuk ke sel baterai saat DCFC berlangsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi batas riak arus frekuensi tinggi dan rendah sesuai IEC 61851-23.</p>
  <h4>Poin bahasan</h4>
  <p>Batas riak arus puncak-ke-puncak agar tidak mempercepat pemanasan sel dan degradasi lithium plating; proteksi <em>short-circuit</em> eksternal; deteksi busur pada konektor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Current ripple</em>: komponen AC yang menumpang pada arus DC pengisian baterai; <em>lithium plating</em>: pengendapan logam litium berbahaya di anoda saat pengisian arus tinggi/dingin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas praktis riak arus DCFC IEC 61851-23 umumnya $\le 5\%$ pada frekuensi rendah ($< 50\text{ Hz}$) dan $\le 5$–$9\text{ A}_{\mathrm{rms}}$ untuk pita menengah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peningkatan riak arus 100 Hz dari modul AC-DC paralel menambah disipasi $I_{\mathrm{rms,ripple}}^2 R_{\mathrm{int}}$ di dalam paket baterai. Latihan: Mengapa baterai yang sangat dingin (< 0 °C) wajib dibatasi arus DCFC-nya oleh BMS?</p>
  <h4>Batas Cakupan</h4>
  <p>Merujuk parameter batas pengisian aman IEC 61851-23. Sumber: IEC 61851-23 (2014); Erickson &amp; Maksimović (2020).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani pembahasan menuju Bab 9 (Antarmuka BMS).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap arus keluaran DCFC murni rata tanpa memeriksa komponen riak 100/300 Hz.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Antarmuka Battery Management System (BMS)</h2></summary>
<p><strong>Catatan:</strong> Membahas komunikasi data, sinyal keselamatan perangkat keras, dan koordinasi antara OBC/DCFC dan BMS.</p>
  <details>
  <summary><h3>A. Komunikasi CAN / CAN-FD antara OBC, APM, dan BMS</h3></summary>
  <p><strong>Catatan:</strong> Merancang pertukaran pesan terstruktur untuk mengatur setpoint tegangan dan arus secara dinamis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun matriks sinyal CAN (ID, <em>cycle time</em>, timeout, CRC, <em>alive counter</em>) untuk pengisian aman.</p>
  <h4>Poin bahasan</h4>
  <p>Pesan dari BMS ke OBC: `V_req`, `I_req`, `Charge_Enable`, `Pack_Voltage`, `Max_Cell_V`, `Max_Temp`; pesan dari OBC ke BMS: `V_out`, `I_out`, `Fault_Status`, `AC_Limit`; proteksi <em>timeout</em> komunikasi (misalnya 200–500 ms).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CAN (<em>Controller Area Network</em>): bus komunikasi diferensial tahan derau otomotif (500 kbps / CAN-FD 2–5 Mbps); <em>Alive counter</em>: penghitung berputar untuk mendeteksi pesan macet (<em>frozen frame</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beban bus ideal CAN: $< 50\%$ untuk menjamin latensi rendah. Jika satu frame 128 bit dikirim tiap 10 ms pada 500 kbps, beban 1 pesan adalah $0{,}256 / 10 = 2{,}56\%$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika pesan `Charge_Enable` dari BMS terputus lebih dari 300 ms, OBC wajib menurunkan arus ke 0 A dan membuka kontaktor demi mencegah <em>overcharge</em>. Latihan: Mengapa <em>alive counter</em> dan CRC diperlukan di samping ID pesan standar?</p>
  <h4>Batas Cakupan</h4>
  <p>Standar komunikasi ISO 11898-1 (CAN). Sumber: TI TIDUF18A (2023); ISO 6469-3 (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Diintegrasikan dengan mesin status pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan OBC terus mengisi daya memakai nilai `I_req` terakhir ketika komunikasi CAN dengan BMS terputus.</p>
  </details>
  <details>
  <summary><h3>B. Rangkaian High-Voltage Interlock Loop (HVIL)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan loop kontinuitas fisik yang memastikan penutup dan konektor HV tidak terbuka saat bertegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang sirkuit deteksi HVIL berbasis sinyal arus lemah atau PWM termodulasi.</p>
  <h4>Poin bahasan</h4>
  <p>Konektor HV dilengkapi pin <em>first-make, last-break</em> yang lebih pendek; sinyal loop melewati semua penutup OBC, APM, port DC, dan baterai; pemutusan segera kontaktor bila loop terputus atau hubung singkat ke ground/12 V.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>HVIL (<em>High-Voltage Interlock Loop</em>): sirkuit keselamatan tegangan rendah yang memverifikasi integritas penutupan seluruh koneksi tegangan tinggi secara kontinu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Deteksi berbasis PWM (misalnya 80–100 Hz, duty 50%, 10 mA) memungkinkan sistem membedakan rangkaian putus (<em>open</em>), hubung singkat ke ground, dan hubung singkat ke 12 V secara pasti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat penutup servis OBC mulai dibuka, pin HVIL terputus beberapa milimeter sebelum pin daya HV terpisah, memberi waktu ~10–50 ms untuk mematikan bus. Latihan: Mengapa sinyal tegangan DC statis lebih lemah dibandingkan PWM untuk HVIL?</p>
  <h4>Batas Cakupan</h4>
  <p>Wajib pada kendaraan Kelas B sesuai ISO 6469-3. Sumber: ISO 6469-3 (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Menyokong keselamatan seluruh unit OBC, APM, dan DCFC.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan pin HVIL hanya di dalam satu kotak tanpa merangkai lintas konektor HV eksternal.</p>
  </details>
  <details>
  <summary><h3>C. Pemantauan Isolasi Aktif (IMD) Berdasarkan IEC 61557-8</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan prinsip pengukuran resistansi isolasi bus HV ke sasis selama pengisian berlangsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan cara kerja injeksi pulsa IMD dan konflik yang muncul bila dua IMD aktif bersamaan.</p>
  <h4>Poin bahasan</h4>
  <p>Pengukuran resistansi jalur positif ($R_{p}$) dan negatif ($R_{n}$) terhadap sasis PE; prinsip injeksi tegangan persegi frekuensi rendah; menonaktifkan IMD kendaraan saat DCFC aktif (DCFC mengambil alih pemantauan isolasi kabel+paket).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>IMD (<em>Insulation Monitoring Device</em>): gawai pengukur resistansi isolasi aktif kontinu tanpa memutus daya; PE (<em>Protective Earth</em>): ground sasis kendaraan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambang standar peringatan: $500\,\Omega/\text{V}$; ambang gangguan/trip kritis: $100\,\Omega/\text{V}$. Pada 400 V: peringatan $200\text{ k}\Omega$, trip $40\text{ k}\Omega$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila dua perangkat IMD (di EV dan di DCFC) sama-sama menyuntikkan pulsa pada bus yang terhubung, sinyal keduanya saling mengganggu dan menimbulkan <em>false alarm</em>. Latihan: Hitung resistansi trip kritis untuk baterai 800 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Merujuk ketentuan IEC 61557-8 &amp; ISO 6469-3. Sumber: IEC 61557-8 (2014); ISO 6469-3 (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Bekerja bersama tahap <em>cable check</em> Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan IMD internal kendaraan tetap aktif menyuntikkan pulsa saat sesi pengisian DCFC berjalan.</p>
  </details>
  <details>
  <summary><h3>D. Kontrol Kontaktor Utama dan Rangkaian Pre-Charge Baterai</h3></summary>
  <p><strong>Catatan:</strong> Menghitung nilai resistor <em>pre-charge</em> paket baterai untuk melindungi kontaktor dari percikan api.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang urutan penyalaan kontaktor negatif, <em>pre-charge</em>, kontaktor positif, lalu pemutusan <em>pre-charge</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Pengisian bertahap kapasitor link DC di OBC/inverter saat startup; pemilihan daya pulsa resistor <em>pre-charge</em>; deteksi <em>weld</em> (kontak lengket) dengan memeriksa tegangan sebelum dan sesudah penutupan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Pre-charge resistor</em>: resistor berdaya pulsa tinggi yang dipasang seri dengan relai <em>pre-charge</em> paralel terhadap kontaktor utama positif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu <em>pre-charge</em> hingga 95% tegangan baterai ($3\tau$): $t_{95} = 3 R_{\mathrm{pre}} C_{\mathrm{bus}}$. Pada $R = 30\,\Omega$ dan $C = 2\text{ mF}$: $t_{95} = 180\text{ ms}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Energi yang diserap resistor $R_{\mathrm{pre}}$ pada baterai 400 V dan $C = 2\text{ mF}$ adalah $E = \tfrac{1}{2} C V^2 = 160\text{ J}$. Latihan: Hitung arus puncak awal pada $R = 30\,\Omega$ dan $V = 400\text{ V}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Wajib memeriksa batas energi <em>single-pulse</em> resistor. Sumber: ISO 6469-3 (2021); TI TIDUF18A (2023).</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan proteksi <em>inrush</em> Bab 4 dan <em>cable check</em> Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan daya resistor <em>pre-charge</em> hanya berdasarkan <em>wattage</em> kontinu tanpa memeriksa rating energi pulsa (Joule).</p>
  </details>
  <details>
  <summary><h3>E. Penyeimbangan Sel (Cell Balancing) Selama Fase Akhir Pengisian</h3></summary>
  <p><strong>Catatan:</strong> Memahami peran pengurangan arus CV OBC agar BMS memiliki waktu menyeimbangkan tegangan sel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyinkronkan profil arus ekor OBC dengan permintaan <em>balancing</em> pasif/aktif dari BMS.</p>
  <h4>Poin bahasan</h4>
  <p>Terjadinya sel tercepat penuh pada tahap CV; penurunan arus bertahap oleh OBC sesuai batas sel tertinggi; perbedaan <em>passive balancing</em> (buang ke resistor) vs <em>active balancing</em> (transfer energi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Passive balancing</em>: menyalakan resistor bleeder kecil (50–200 mA) di paralel sel tertinggi; <em>delta-V</em>: selisih tegangan antara sel tertinggi dan terendah dalam satu paket.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu penyeimbangan untuk selisih kapasitas $\Delta Q = 1\text{ Ah}$ pada arus <em>passive bleed</em> 100 mA membutuhkan $t = \Delta Q / I_{\mathrm{bal}} = 10\text{ jam}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika satu sel lebih cepat mencapai 4,20 V sementara sel lain masih 4,05 V, BMS meminta OBC menurunkan arus dari 15 A ke 1 A agar semua sel mengejar dengan aman. Latihan: Mengapa <em>top balancing</em> paling efektif dilakukan di mendekati SoC 90–100%?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada interaksi OBC dan BMS (bukan kimia sel mendalam). Sumber: IEC 61851-1 (2017); Rashid (2014).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian integrasi baterai sebelum masuk ke standar konektor Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan sinyal penurunan arus permintaan BMS ketika satu sel sudah menyentuh batas tegangan atas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Standar Pengisian dan Protokol: CCS, CHAdeMO, dan ISO 15118</h2></summary>
<p><strong>Catatan:</strong> Membandingkan standar konektor global dan arsitektur komunikasi digital AC/DC.</p>
  <details>
  <summary><h3>A. Konektor CCS Type 1, CCS Type 2, dan Kompatibilitas Pin</h3></summary>
  <p><strong>Catatan:</strong> Memetakan fungsi setiap pin pada konektor gabungan AC/DC Amerika Utara (CCS1) dan Eropa/Indonesia (CCS2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi pin daya AC, pin DC+, DC-, PE, Control Pilot (CP), dan Proximity Pilot (PP).</p>
  <h4>Poin bahasan</h4>
  <p>CCS menggabungkan port AC (Type 1 atau Type 2) dengan dua pin DC besar di bagian bawah; satu set pin komunikasi (CP/PP) dipakai untuk AC maupun DC; adopsi luas CCS2 di Eropa dan Indonesia.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CCS (<em>Combined Charging System</em>): standar pengisian gabungan AC/DC; PP (<em>Proximity Pilot</em>): pendeteksi keberadaan konektor fisik dan kapasitas arus kabel lewat resistor pengkode.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai resistor PP umum pada kabel Type 2: 1500 $\Omega$ (13 A), 680 $\Omega$ (20 A), 220 $\Omega$ (32 A), 100 $\Omega$ (63 A).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat kabel Type 2 32 A dicolokkan, MCU OBC membaca tegangan pembagi untuk resistor 220 $\Omega$ guna membatasi arus kabel fisik meskipun EVSE mengiklankan 63 A. Latihan: Mengapa pin PE selalu dibuat lebih panjang daripada pin fasa L/N?</p>
  <h4>Batas Cakupan</h4>
  <p>Berdasarkan konfigurasi IEC 62196-2/-3. Sumber: LearnEVCharging (2024); Ultrafastchargers (2024).</p>
  <h4>Keterkaitan</h4>
  <p>Dibandingkan langsung dengan CHAdeMO pada subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghiraukan pembacaan resistor PP sehingga kabel 16 A dibebani arus 32 A.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur Konektor dan Komunikasi CHAdeMO (Termasuk Kemampuan V2G)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan antarmuka CAN terdedikasi serta keunggulan historis dua arah CHAdeMO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan arsitektur pin dan komunikasi CHAdeMO terhadap CCS.</p>
  <h4>Poin bahasan</h4>
  <p>Dua konektor terpisah pada kendaraan (AC + port DC CHAdeMO); komunikasi digital berbasis CAN bus (pin CAN-H/CAN-L terisolasi); sinyal analog keselamatan (`Start/Stop`, `Enable`); adopsi V2H/V2G awal di Jepang dan dukungan daya hingga 400 kW pada versi lanjut.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CHAdeMO: standar pengisian DC cepat asal Jepang yang memakai bus CAN terdedikasi dan dukungan aliran daya dua arah sejak generasi awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perbandingan utama: CCS memakai PLC di atas pin CP (1 sinyal untuk AC &amp; DC), sedangkan CHAdeMO memakai port DC terpisah dengan CAN bus terdedikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Banyak kendaraan armada Jepang memanfaatkan port CHAdeMO dengan <em>external bidirectional inverter</em> untuk V2H saat pemadaman listrik. Latihan: Sebutkan 2 kelebihan dan 2 kekurangan pendekatan dua port (AC + CHAdeMO) dibanding satu port gabungan CCS.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan netral teknis. Sumber: WattEcho CCS vs CHAdeMO (2024); Ultrafastchargers (2024).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan protokol pada subbab C–E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap protokol sinyal digital CCS dan CHAdeMO saling kompatibel langsung hanya dengan adaptor pasif.</p>
  </details>
  <details>
  <summary><h3>C. Komunikasi Analog Control Pilot (CP) versus Digital PLC</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana sinyal frekuensi tinggi menumpang di atas pin CP tanpa kabel tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan status tegangan DC/PWM CP (A–F) dan transisi menuju komunikasi digital 5% duty.</p>
  <h4>Poin bahasan</h4>
  <p>Status tegangan puncak CP: +12 V (A: belum terhubung), +9 V (B: terhubung), +6 V (C: siap isi), +3 V (D: butuh ventilasi), 0 V/-12 V (E/F: gangguan); sinyal PWM 1 kHz duty 5% memberi tanda dimulainya komunikasi PLC (<em>Power Line Communication</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>PLC HomePlug Green PHY: modulasi OFDM frekuensi tinggi (2–30 MHz) yang ditumpangkan di atas kawat Control Pilot (CP) dan PE.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jaringan pembagi tegangan CP di sisi EV: Status B memakai $R_2 = 2{,}74\text{ k}\Omega$; Status C menambahkan $R_3 = 1{,}3\text{ k}\Omega$ paralel ($\approx 882\,\Omega$) terhadap pull-up EVSE $R_1 = 1\text{ k}\Omega$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nilai tegangan puncak $+12\text{ V} \times \dfrac{882}{1000 + 882} \approx 5{,}62\text{ V}$ terdeteksi sebagai Status C (pengisian diizinkan). Latihan: Hitung tegangan puncak pada Status B ($R_2 = 2{,}74\text{ k}\Omega$).</p>
  <h4>Batas Cakupan</h4>
  <p>Berdasarkan tabel IEC 61851-1 Lampiran A. Sumber: IEC 61851-1 (2017); LearnEVCharging (2024).</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari lapisan protokol ISO 15118 di subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kapasitor besar dari pin CP ke ground yang meredam sinyal PLC frekuensi tinggi 2–30 MHz.</p>
  </details>
  <details>
  <summary><h3>D. Protokol ISO 15118, Plug &amp; Charge, dan ISO 15118-20</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan kemampuan komunikasi tingkat tinggi termasuk enkripsi TLS, autentikasi otomatis, dan V2G.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan perbedaan antara DIN 70121, ISO 15118-2, dan ISO 15118-20.</p>
  <h4>Poin bahasan</h4>
  <p>DIN 70121 (fokus pengisian DC dasar); ISO 15118-2 (menambahkan <em>Plug &amp; Charge</em> dengan sertifikat PKI/TLS); ISO 15118-20 (menambahkan <em>Bi-directional Power Transfer</em> AC/DC dan pengisian nirkabel).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Plug &amp; Charge</em> (PnC): fitur autentikasi dan penagihan otomatis tanpa kartu RFID melalui sertifikat digital terenkripsi TLS.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lapisan tumpukan ISO 15118: Fisik (HomePlug Green PHY) -> IPv6/SLAC -> TCP/TLS -> EXI (<em>Efficient XML Interchange</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat mobil berkemampuan ISO 15118-2 dicolokkan ke stasiun yang mendukung, sesi TLS terjalin otomatis, kontrak eMSP diverifikasi, dan pengisian mulai tanpa menekan tombol atau kartu. Latihan: Fitur kunci apa yang ditambahkan pada ISO 15118-20 untuk mendukung EV sebagai baterai rumah?</p>
  <h4>Batas Cakupan</h4>
  <p>Merujuk arsitektur standar ISO 15118. Sumber: WattEcho (2024); ISO 15118 (2019).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan aplikasi V2G/V2H pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengimplementasikan komunikasi pembayaran tanpa enkripsi TLS di atas sinyal PLC terbuka.</p>
  </details>
  <details>
  <summary><h3>E. Tabel Perbandingan Teknis: CCS1, CCS2, CHAdeMO, dan NACS</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan perbandingan cepat lintas standar pengisian utama dunia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan jumlah fasa AC, batas daya DC, protokol komunikasi, dan dukungan dua arah.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan ringkas: CCS1 (Amerika Utara, 1-fasa AC, DC hingga 350+ kW, ISO 15118); CCS2 (Eropa/Indonesia/Asia Tenggara, 1/3-fasa AC, DC hingga 350+ kW, ISO 15118); CHAdeMO (Jepang, port terpisah, CAN, V2G matang); NACS/SAE J3400 (pin gabungan kompak AC/DC, adopsi ISO 15118).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>NACS (<em>North American Charging Standard</em> / SAE J3400): konektor kompak yang menggunakan pin daya sama untuk AC dan DC melalui sakelar internal kendaraan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemilihan desain port kendaraan bergantung pada wilayah pemasaran: CCS2 dominan untuk pasar Indonesia dan Eropa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada CCS2, tidak dibutuhkan relai pengalih AC/DC internal seperti NACS karena pin daya AC dan DC terpisah secara fisik. Latihan: Identifikasi standar mana yang membutuhkan port AC terpisah pada bodi kendaraan.</p>
  <h4>Batas Cakupan</h4>
  <p>Fakta perbandingan teknis. Sumber: Ultrafastchargers (2024); WattEcho (2024); LearnEVCharging (2024).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab standar sebelum masuk ke aplikasi V2G Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang OBC untuk pasar Indonesia memakai konektor CCS1 alih-alih CCS2.</p>
  </details>
  <details>
  <summary><h3>F. Keamanan Siber Komunikasi Pengisian: Sertifikat PKI dan TLS</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme perlindungan data kontrak dan autentikasi mutual antara EV, EVSE, dan backend.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan rantai sertifikat PKI (Root CA -> Sub-CA -> Kontrak/OEM) pada ISO 15118-2/-20.</p>
  <h4>Poin bahasan</h4>
  <p>Perlindungan terhadap serangan <em>man-in-the-middle</em> dan pemalsuan tagihan; peran <em>Hardware Security Module</em> (HSM) untuk menyimpan kunci privat di EV; pembaruan sertifikat kontrak <em>over-the-air</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>PKI (<em>Public Key Infrastructure</em>): kerangka kriptografi kunci publik untuk autentikasi perangkat; TLS 1.2/1.3: protokol enkripsi lapisan transport di atas TCP/IPv6.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur <em>handshake</em> ringkas: EVSE mengirim sertifikat identitas -> EV memverifikasi rantai Root CA -> kedua pihak menyepakati kunci sesi terenkripsi sebelum data penagihan dikirim.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penyimpanan kunci privat kontrak di dalam elemen aman (<em>secure element</em> TPM/HSM) mencegah penyalinan identitas kendaraan meskipun memori flash MCU dibaca secara fisik. Latihan: Apa konsekuensi jika sertifikat Root CA kedaluwarsa di kendaraan tanpa jalur pembaruan?</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan aspek keamanan siber antarmuka ISO 15118. Sumber: ISO 15118 (2019); WattEcho (2024).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan protokol ISO 15118 subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan kunci privat sertifikat Plug &amp; Charge dalam bentuk teks biasa di memori flash tanpa enkripsi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pengisian Cerdas, V2L, V2H, dan V2G (Vehicle-to-Grid)</h2></summary>
<p><strong>Catatan:</strong> Membahas aliran daya dua arah, manajemen beban pintar, dan integrasi mikrogrid.</p>
  <details>
  <summary><h3>A. Mode Vehicle-to-Load (V2L) dan Pembentukan Tegangan Sinus Mandiri</h3></summary>
  <p><strong>Catatan:</strong> Merancang pengoperasian OBC dua arah dalam mode <em>grid-forming</em> untuk beban listrik eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengatur mode inverter lokal 230 V/50 Hz yang aman dari hubung singkat beban luar.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan adaptor V2L pada port pengisian; batas daya tipikal 2,2–3,6 kW; peralihan CLLLC ke mode <em>reverse</em> (bus 400 V) dan totem-pole ke mode inverter SPWM sinus murni; proteksi arus lebih dan batas SoC bawah (misalnya 20%).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V2L: fitur catu daya AC darurat dari EV ke peralatan eksternal; <em>Grid-forming</em>: kendali sumber tegangan mandiri yang menentukan frekuensi dan amplitudo AC sendiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Regulasi tegangan SPWM bipolar/unipolar: $V_{o,\mathrm{rms}} = \dfrac{m_a V_{\mathrm{dc}}}{\sqrt{2}}$. Pada $V_{\mathrm{dc}} = 400\text{ V}$ dan $V_{o,\mathrm{rms}} = 230\text{ V}$: $m_a \approx 0{,}813$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat pemadaman listrik, pemilik EV menyalakan kulkas dan lampu rumah (total 1,2 kW) selama 20 jam memakai baterai 60 kWh (mengurangi SoC sekitar 40%). Latihan: Mengapa fitur V2L harus otomatis berhenti saat SoC menyentuh batas cadangan?</p>
  <h4>Batas Cakupan</h4>
  <p>Terkait langsung dengan Buku 21 (Inverter PWM) dan TI TIDUF18A. Sumber: TI TIDUF18A (2023); WattEcho (2024).</p>
  <h4>Keterkaitan</h4>
  <p>Meningkat menuju integrasi rumah (V2H) di subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan pengguna menyalakan beban V2L hingga baterai traksi turun di bawah SoC aman dan mobil tidak bisa bergerak.</p>
  </details>
  <details>
  <summary><h3>B. Sistem Vehicle-to-Home (V2H) dan Sakelar Pemindah Otomatis (ATS)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan antarmuka antara EV, panel distribusi rumah, PV surya, dan isolasi jala utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami peran ATS dan proteksi <em>island mode</em> agar tidak menyuplai balik ke jaringan PLN saat padam.</p>
  <h4>Poin bahasan</h4>
  <p>Koneksi EV ke panel rumah via <em>wallbox</em> dua arah; peran <em>transfer switch</em> otomatis (ATS) memutus sambungan PLN saat <em>blackout</em>; integrasi dengan inverter PV hibrida untuk menyimpan surplus siang hari dan menggunakannya malam hari.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ATS (<em>Automatic Transfer Switch</em>): sakelar mekanis/elektromagnetik yang memastikan beban rumah terhubung hanya ke PLN atau hanya ke EV (tidak pernah paralel saat darurat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Anggaran otonomi rumah: $t_{\mathrm{backup}} = \dfrac{E_{\mathrm{usable}} \cdot \eta_{\mathrm{OBC}}}{P_{\mathrm{home}}}$. Untuk 40 kWh tersedia, $\eta = 0{,}94$, beban rata-rata 1,5 kW: $\approx 25\text{ jam}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat siang hari PV atap menghasilkan surplus 4 kW, sistem manajemen energi rumah (HEMS) menyalurkan kelebihan tersebut ke EV; malam hari EV menyuplai beban puncak rumah. Latihan: Apa bahaya jika ATS gagal membuka jalur PLN saat mode <em>backup</em> aktif?</p>
  <h4>Batas Cakupan</h4>
  <p>Catatan keselamatan: instalasi V2H wajib mematuhi kode kelistrikan setempat. Sumber: WattEcho (2024); ISO 15118 (2019).</p>
  <h4>Keterkaitan</h4>
  <p>Berlanjut ke mode V2G tersinkron jala pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan keluaran V2H langsung ke stopkontak rumah tanpa memutus sakelar utama jaringan PLN (<em>suicide cord</em>).</p>
  </details>
  <details>
  <summary><h3>C. Mode Vehicle-to-Grid (V2G): Arus Terkendali dan Anti-Islanding</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan syarat kendali <em>grid-following</em> untuk menginjeksi daya aktif ($P$) dan reaktif ($Q$) ke jala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang referensi arus sinkron fasa serta memahami kebutuhan deteksi <em>anti-islanding</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Mode <em>grid-following</em>: PLL mengunci fasa jala, arus diinjeksi berlawanan fasa 180° dari arus konsumsi; layanan <em>peak shaving</em>, <em>frequency response</em>, dan <em>reactive power support</em>; kewajiban <em>anti-islanding</em> (misalnya batas deteksi < 2 s).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V2G: injeksi daya terkendali dari baterai EV ke jaringan listrik utilitas; <em>Islanding</em>: kondisi berbahaya ketika EV terus menyuplai bagian jaringan yang telah diputus dari gardu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pengaturan daya aktif/reaktif via referensi sumbu $d$-$q$: $P = \tfrac{1}{2} V_d I_d$ dan $Q = -\tfrac{1}{2} V_d I_q$ (sistem 1-fasa skalar ortogonal).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 10.000 EV yang masing-masing menyuntikkan 5 kW saat beban puncak sore hari membentuk <em>Virtual Power Plant</em> (VPP) berkapasitas 50 MW. Latihan: Mengapa sertifikasi <em>grid-tie</em> untuk V2G diatur oleh kode jaringan utilitas (dibahas di rumpun Energi Terbarukan)?</p>
  <h4>Batas Cakupan</h4>
  <p>Sertifikasi <em>grid-tie</em> di luar cakupan buku ini. Sumber: WattEcho (2024); TI TIDUF18A (2023).</p>
  <h4>Keterkaitan</h4>
  <p>Berinteraksi dengan manajemen armada pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menginjeksi daya balik ke jala tanpa algoritma <em>anti-islanding</em> aktif sehingga membahayakan teknisi jaringan.</p>
  </details>
  <details>
  <summary><h3>D. Smart Charging, Load Balancing, dan Respons Permintaan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan algoritma penjadwalan arus pengisian agar tidak melampaui daya panel listrik gedung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang <em>dynamic load management</em> (DLM) untuk banyak pengisi daya dalam satu panel.</p>
  <h4>Poin bahasan</h4>
  <p>Protokol OCPP antara stasiun pengisi daya dan server CSMS; penyesuaian sinyal PWM CP secara dinamis sesuai daya tersisa rumah/gedung; penjadwalan tarif listrik murah (<em>off-peak</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>DLM (<em>Dynamic Load Management</em>): pembagian daya tersedia secara dinamis di antara beberapa EV yang sedang mengisi; OCPP: protokol terbuka komunikasi pengisi daya dan sistem pusat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alokasi daya merata: $I_i = \min\left(I_{\max,i},\; \dfrac{I_{\mathrm{panel}} - I_{\mathrm{building}}}{N_{\mathrm{active}}}\right)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada panel rumah 32 A dengan beban rumah saat ini 18 A, wallbox otomatis membatasi OBC menarik maksimum 14 A, lalu menaikkannya kembali saat beban rumah turun. Latihan: Hitung arus per EV bila 4 mobil berbagi sisa arus 40 A secara merata.</p>
  <h4>Batas Cakupan</h4>
  <p>Tingkat rekayasa manajemen beban. Sumber: IEC 61851-1 (2017); ISO 15118 (2019).</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung adopsi pengisian efisien pada perumahan dan armada.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan batas arus tetap tanpa memantau beban rumah saat peralatan besar lain aktif.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Siklus Pengisian/Pengosongan V2G terhadap Kesehatan Baterai</h3></summary>
  <p><strong>Catatan:</strong> Menilai keseimbangan antara manfaat finansial V2G dengan degradasi kapasitas sel (<em>State of Health</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membatasi jendela SoC dan laju C-rate V2G agar umur pakai baterai tetap panjang.</p>
  <h4>Poin bahasan</h4>
  <p>Kedalaman pengosongan dangkal (<em>shallow cycling</em> SoC 30–80%) menghasilkan umur siklus jauh lebih panjang; arus V2G rendah (< 0,2 C) hanya memicu panas minimal; strategi pembatasan suhu operasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SoH (<em>State of Health</em>): rasio kapasitas tersisa baterai terhadap kapasitas awal barunya; C-rate: laju arus dibagi kapasitas nominal (1 C pada 60 Ah = 60 A).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pengosongan 5 kW pada baterai 60 kWh setara hanya $5 / 60 \approx 0{,}083\text{ C}$ (sangat ringan dibanding beban akselerasi kendaraan yang mencapai 2–3 C).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menetapkan batas minimum V2G pada SoC 30% dan menghentikan ekspor saat suhu baterai > 40 °C meminimalkan dampak keausan baterai tahunan. Latihan: Bandingkan C-rate pengisian 7,4 kW pada baterai 40 kWh vs 80 kWh.</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan prinsip degradasi litium-ion. Sumber: Rashid (2014); WattEcho (2024).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bahasan sistem V2G sebelum masuk ke rekayasa fisik Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengosongkan baterai berulang kali hingga SoC 5% pada suhu lingkungan tinggi untuk arbitrase energi harian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Manajemen Termal OBC dan Konverter DC-DC</h2></summary>
<p><strong>Catatan:</strong> Merancang pembuangan panas yang kompak untuk mencapai densitas daya 3–4 kW/L.</p>
  <details>
  <summary><h3>A. Arsitektur Pelat Pendingin Cair (Liquid Cold Plate)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengintegrasian OBC/APM dengan siklus pendingin glikol-air kendaraan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung laju aliran pendingin dan kenaikan suhu cairan terhadap rugi daya total.</p>
  <h4>Poin bahasan</h4>
  <p>Sambungan seri/paralel dengan loop pendingin inverter/baterai; suhu cairan masuk tipikal 45–65 °C; profil saluran (<em>serpentine</em> vs <em>pin-fin</em>); ketahanan korosi aluminium dan penyegelan IP67.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Cold plate</em>: pelat penukar panas aluminium berongga tempat komponen daya dipasang dengan lapisan TIM.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kenaikan suhu cairan pendingin: $\Delta T = \dfrac{P_{\mathrm{loss}}}{\dot{m}\, c_p}$. Untuk air-glikol 50/50 ($c_p \approx 3400\text{ J/kg}\cdot\text{K}$), laju 6 L/min ($\dot{m} \approx 0{,}1\text{ kg/s}$), dan $P_{\mathrm{loss}} = 340\text{ W}$: $\Delta T = 1{,}0\text{ °C}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kenaikan suhu cairan hanya 1 °C menunjukkan resistansi termal dominan berada pada antarmuka TIM dan <em>case-to-junction</em>, bukan pada kapasitas panas cairan. Latihan: Hitung $\Delta T$ jika aliran turun menjadi 2 L/min pada rugi 500 W.</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat fluida glikol-air 50/50 tipikal otomotif. Sumber: Mohan et al. (2003); TI TIDUF18A (2023).</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari pemilihan TIM pada subbab B dan perhitungan $T_j$ pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang komponen daya langsung ke pelat logam tanpa lapisan isolator listrik termal (TIM) ketika <em>drain/tab</em> bertegangan tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Thermal Interface Material (TIM), Gap Pad, dan Isolasi Listrik</h3></summary>
  <p><strong>Catatan:</strong> Memilih material pengisi celah dengan kompromi optimal antara konduktivitas termal dan kekuatan dielektrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung resistansi termal lapisan TIM serta menjamin ketahanan tegangan tembusnya.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan <em>gap pad</em> silikon, <em>ceramic pad</em> (AlN/Al$_2$O$_3$), dan pasta termal; syarat isolasi 2,5–4 kV RMS; pengaruh tekanan mekanis klem dan toleransi kerataan permukaan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>TIM (<em>Thermal Interface Material</em>): lapisan penghantar panas antara bodi komponen dan pendingin; $k$: konduktivitas termal ($\text{W/m}\cdot\text{K}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Resistansi termal lapisan TIM: $R_{\theta,\mathrm{TIM}} = \dfrac{t}{k \cdot A}$. Untuk $t = 0{,}5\text{ mm}$, $k = 5\text{ W/m}\cdot\text{K}$, dan luas $A = 2\text{ cm}^2$: $R_{\theta,\mathrm{TIM}} = 0{,}5\text{ °C/W}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menambah ketebalan <em>gap pad</em> dari 0,5 mm ke 2 mm untuk mengejar toleransi mekanis meningkatkan resistansi termal 4× lipat, membuat $T_j$ melonjak drastis. Latihan: Hitung beda suhu $\Delta T_{\mathrm{TIM}}$ pada daya disipasi 15 W dan $R_{\theta,\mathrm{TIM}} = 0{,}5\text{ °C/W}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Wajib memeriksa ketahanan dielektrik sesuai suhu kerja. Sumber: Mohan et al. (2003); TI TIDUE54B (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan isolasi HV Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan celah udara mikroskopis akibat tekanan baut klem tidak merata pada pelat pendingin.</p>
  </details>
  <details>
  <summary><h3>C. Pemodelan Rangkaian Termal dan Perhitungan Suhu Sambungan ($T_j$)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung margin suhu puncak MOSFET SiC/GaN dan dioda pada kondisi terburuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun model jaringan resistansi termal $R_{\theta JC} + R_{\theta CS} + R_{\theta SA}$ untuk beban kontinu dan transien.</p>
  <h4>Poin bahasan</h4>
  <p>Batas $T_{j,\max}$ (150–175 °C untuk SiC, 150 °C untuk GaN); margin keamanan minimal 20–25 °C; impedansi termal transien $Z_{\theta JC}(t)$ untuk lonjakan arus singkat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$T_j$: suhu sambungan (<em>junction</em>); $T_c$: suhu <em>case</em> komponen; $T_a/T_{\mathrm{cool}}$: suhu fluida pendingin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan steady-state: $T_j = T_{\mathrm{cool}} + P_d \left(R_{\theta JC} + R_{\theta CS} + R_{\theta SA}\right)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan $T_{\mathrm{cool}} = 65\text{ °C}$, $P_d = 18\text{ W}$, $R_{\theta JC} = 0{,}8\text{ °C/W}$, $R_{\theta CS} = 0{,}6\text{ °C/W}$, $R_{\theta SA} = 0{,}4\text{ °C/W}$, maka $T_j = 65 + 18(1{,}8) = 97{,}4\text{ °C}$ (sangat aman). Latihan: Hitung daya maksimum yang boleh didisipasikan bila $T_{j,\max} = 125\text{ °C}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan ideal orde pertama tanpa memperhitungkan <em>thermal coupling</em> antar komponen berdekatan. Sumber: Rashid (2014); TI TIDUE54B (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari profil <em>derating</em> pada Bab 3 dan Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai $R_{\mathrm{DS(on)}}$ pada suhu 25 °C saat menghitung $P_d$ di suhu kerja 100 °C (mengabaikan koefisien suhu positif).</p>
  </details>
  <details>
  <summary><h3>D. Pendinginan Komponen Magnetik dan Kapasitor Bulk</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pemanasan berlebih pada induktor PFC, transformator planar, dan kapasitor elektrolitik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang <em>thermal potting</em> atau <em>heat spreader</em> untuk magnetik dan memperkirakan umur kapasitor.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan <em>thermal potting resin</em> untuk mengeluarkan panas dari inti induktor/trafo ke dinding aluminium; batas suhu kapasitor elektrolitik (105 °C); dampak panas tetangga terhadap umur pakai kapasitor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Thermal potting</em>: pengisian rongga komponen magnetik dengan resin konduktif termal untuk membuang panas sekaligus meredam getaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hukum Arrhenius umur kapasitor elektrolitik: $L = L_0 \cdot 2^{(T_0 - T_a)/10}$. Setiap penurunan suhu inti 10 °C melipatgandakan umur pakai hingga 2×.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kapasitor dengan rating 5000 jam @ 105 °C yang beroperasi di 75 °C memiliki perkiraan umur pakai $5000 \times 2^3 = 40.000\text{ jam}$. Latihan: Hitung dampak jika panas trafo menaikkan suhu kapasitor sebelah menjadi 95 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi umur mengikuti kurva pabrikan kapasitor. Sumber: Mohan et al. (2003); Erickson &amp; Maksimović (2020).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjang desain transformator Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Meletakkan kapasitor elektrolitik tepat bersebelahan dengan induktor PFC panas 110 °C tanpa sekat termal.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Derating Daya dan Proteksi Termal Adaptif</h3></summary>
  <p><strong>Catatan:</strong> Memastikan EV tetap dapat mengisi dengan aman di iklim tropis atau cuaca sangat panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun kurva <em>derating</em> arus yang halus berdasarkan pembacaan sensor NTC multi-titik.</p>
  <h4>Poin bahasan</h4>
  <p>Penempatan NTC pada MOSFET lengan cepat, transformator, pelat pendingin, dan port AC/DC; penurunan daya linier alih-alih mematikan sistem seketika (<em>graceful degradation</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Graceful degradation</em>: penurunan daya keluaran terkendali agar operasi tetap berlangsung aman tanpa <em>shutdown</em> mendadak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kurva linier: untuk $T_{\mathrm{warn}} < T < T_{\mathrm{trip}}$, $I_{\mathrm{lim}} = I_{\max} \cdot \dfrac{T_{\mathrm{trip}} - T}{T_{\mathrm{trip}} - T_{\mathrm{warn}}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di siang hari suhu 40 °C, jika pelat pendingin mencapai 75 °C (ambang peringatan) dengan batas mati 90 °C, arus dipotong menjadi 50% pada 82,5 °C. Latihan: Tentukan berapa suhu awal <em>derating</em> untuk melindungi port AC.</p>
  <h4>Batas Cakupan</h4>
  <p>Praktik keselamatan termal otomotif. Sumber: TI TIDUF18A (2023); IEC 61851-1 (2017).</p>
  <h4>Keterkaitan</h4>
  <p>Terkait dengan algoritma <em>state machine</em> Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu sensor suhu tunggal di pojok PCB tanpa memantau suhu inti transformator atau pin daya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kompatibilitas Elektromagnetik (EMI/EMC) dan Tata Letak PCB</h2></summary>
<p><strong>Catatan:</strong> Mengatasi tantangan derau <em>common-mode</em> dan <em>differential-mode</em> akibat kecepatan switching WBG.</p>
  <details>
  <summary><h3>A. Sumber Derau EMI pada Topologi Totem-Pole GaN/SiC dan CLLLC</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana $dv/dt$ dan $di/dt$ tinggi memicu emisi terkonduksi dan terpancar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi simpul <em>switching</em> panas (<em>hot loop</em>) sebagai sumber emisi utama.</p>
  <h4>Poin bahasan</h4>
  <p>Rangkaian <em>switching</em> $dv/dt > 50\text{ V/ns}$ menghasilkan arus kapasitif ke sasis ($I = C_p \, dv/dt$); arus pulsa cepat $di/dt$ menginduksi tegangan parasitik ($V = L_p \, di/dt$); resonansi parasitik gelombang dering (<em>ringing</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>DM (<em>Differential Mode</em>): arus derau yang mengalir berlawanan arah di jalur fasa dan netral; CM (<em>Common Mode</em>): arus derau searah yang kembali melalui sasis PE.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arus derau CM akibat kapasitansi parasitik 20 pF dari <em>drain</em> MOSFET ke pelat pendingin pada $dv/dt = 50\text{ V/ns}$: $I_{\mathrm{cm}} = 20\times 10^{-12} \times 50\times 10^9 = 1\text{ A}_{\mathrm{pk}}$!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menurunkan <em>dv/dt</em> sedikit melalui resistor gate atau menempatkan lapisan perisai (<em>shield</em>) terhubung ke <em>source</em> menekan emisi CM belasan dB. Latihan: Hitung tegangan <em>overshoot</em> parasitik pada $L_p = 10\text{ nH}$ dan $di/dt = 2\text{ A/ns}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada sumber derau utama OBC. Sumber: Mohan et al. (2003); TI TIDUE54B (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari desain filter EMI pada subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan jalur pengembali <em>drain</em> ke <em>heatsink</em> berisolator tipis tanpa menghitung kopling kapasitif ke sasis.</p>
  </details>
  <details>
  <summary><h3>B. Perancangan Filter EMI Masukan (CM Choke, Kapasitor X dan Y)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun filter multi-tahap agar emisi terkonduksi lolos standar CISPR 25 dan CISPR 32.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung frekuensi sudut filter DM dan CM dengan tetap mematuhi batas arus bocor kapasitor Y.</p>
  <h4>Poin bahasan</h4>
  <p>Pemilihan kapasitor X (kelas X1/X2, antara L dan N); kapasitor Y (kelas Y1/Y2, dari L/N ke PE, dibatasi arus bocor RCD Bab 2); <em>common-mode choke</em> (CMC) inti nanokristalin/ferit berimpedansi tinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CMC (<em>Common-Mode Choke</em>): dua belitan identik pada satu inti magnetik yang membatalkan fluks beban dan menghadirkan induktansi tinggi terhadap arus CM.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Frekuensi potong filter CM: $f_{c,\mathrm{CM}} = \dfrac{1}{2\pi\sqrt{L_{\mathrm{CM}} \cdot 2 C_Y}}$. Untuk $L_{\mathrm{CM}} = 2\text{ mH}$ dan $C_Y = 4{,}7\text{ nF}$: $f_c \approx 36{,}7\text{ kHz}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menambahkan filter DM menggunakan induktor bocor CMC dan kapasitor X 1 $\mu$F meredam harmonisa switching 100 kHz secara signifikan. Latihan: Mengapa penempatan CMC tepat di sebelah komponen switching panas dapat mengurangi efektivitasnya akibat <em>magnetic coupling</em>?</p>
  <h4>Batas Cakupan</h4>
  <p>Mengacu pada standar batas emisi CISPR 25 Kelas 3/5. Sumber: TI TIDUE54B (2018); Mohan et al. (2003).</p>
  <h4>Keterkaitan</h4>
  <p>Mengunci batasan kapasitor Y yang dibahas di Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan filter EMI di sisi berlawanan papan sehingga kabel AC internal menangkap derau kembali.</p>
  </details>
  <details>
  <summary><h3>C. Tata Letak PCB Daya Tinggi: Loop Arus Komutasi dan Kelvin Source</h3></summary>
  <p><strong>Catatan:</strong> Merancang tumpukan lapis (<em>stack-up</em>) PCB yang meminimalkan induktansi parasitik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan <em>Kelvin source</em>, <em>tight commutation loop</em>, dan pemisahan ground daya vs analog.</p>
  <h4>Poin bahasan</h4>
  <p>Minimasi luas area loop kapasitor <em>decoupling</em>-MOSFET; jalur <em>return</em> langsung di lapis tepat di bawah (<em>plane coupling</em> berjarak 0,1–0,2 mm); pin <em>Kelvin source</em> untuk mengisolasi arus beban dari loop pengemudi gate; pemilihan tembaga 2–4 oz atau <em>copper inlay</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Kelvin source</em>: sambungan pengembali terpisah dari pin <em>source</em> menuju <em>gate driver</em> sehingga tegangan $L_s\, di/dt$ tidak memperlambat penyalaan atau mematikan MOSFET secara palsu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Induktansi loop sebanding dengan luas area tertutupnya; menumpuk jalur maju dan jalur balik pada lapis berdekatan memotong induktansi parasitik hingga > 70%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memasang kapasitor <em>decoupling</em> keramik bertegangan tinggi tepat di samping <em>half-bridge</em> GaN pada TI PMP22650 mencegah lonjakan <em>ringing</em> di atas rating tegangan sakelar. Latihan: Mengapa jalur gate harus sependek mungkin (< 15 mm) dan berpasangan rapat dengan <em>Kelvin source</em>?</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan desain PCB WBG. Sumber: TI TIDUF18A (2023); TI TIDUE54B (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan stabilitas kendali Bab 4 dan 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatukan jalur <em>return</em> arus gate langsung ke pin <em>power source</em> bersama arus beban 30 A.</p>
  </details>
  <details>
  <summary><h3>D. Perisai (Shielding) dan Pembumian Sasis Logam Enklosur</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan emisi terpancar melalui integritas sangkar Faraday rumah aluminium OBC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang sambungan gasket konduktif, sekat logam internal, dan <em>filter feed-through</em> konektor.</p>
  <h4>Poin bahasan</h4>
  <p>Celah sambungan rumah aluminium berfungsi sebagai antena slot pada frekuensi tinggi; penggunaan gasket EMI; pemisahan kompartemen daya tinggi dari kompartemen kontrol digital dan filter EMI.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Faraday shield</em>: enklosur konduktif terhubung ke ground sasis untuk memblokir medan listrik dan meredam radiasi elektromagnetik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panjang celah slot maksimum diusahakan $\ll \lambda / 20$ pada frekuensi emisi tertinggi yang dituju (pada 100 MHz, $\lambda = 3\text{ m}$, $\lambda/20 = 15\text{ cm}$; pada 500 MHz hanya 3 cm).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menambahkan sekat pelat logam terbumikan di antara papan filter EMI masukan dan tahap PFC mencegah derau meloncat melewati filter secara radiatif. Latihan: Mengapa cat isolator di area kontak baut sasis harus dibersihkan (<em>masked</em>)?</p>
  <h4>Batas Cakupan</h4>
  <p>Praktik baku EMC otomotif. Sumber: Mohan et al. (2003); ISO 6469-3 (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi verifikasi EMC Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang filter EMI masukan namun membiarkan kabel input dan kabel output terikat dalam satu bundel (<em>wire harness</em>).</p>
  </details>
  <details>
  <summary><h3>E. Proteksi Surge Jala AC, ESD, dan Transien Otomotif ISO 7637-2</h3></summary>
  <p><strong>Catatan:</strong> Melindungi port masukan AC dan antarmuka LV dari lonjakan petir serta <em>load dump</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih MOV, GDT, dan TVS yang tepat di kedua sisi AC (HV) dan 12 V (LV).</p>
  <h4>Poin bahasan</h4>
  <p>Kombinasi MOV + GDT pada jalur AC L-N dan L/N-PE untuk uji <em>surge</em> 2–4 kV (IEC 61000-4-5); proteksi ESD pada pin CP/PP/CAN; penekanan pulsa <em>load dump</em> dan <em>reverse polarity</em> pada catu 12 V kontrol.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MOV (<em>Metal Oxide Varistor</em>): penekan lonjakan energi tinggi; GDT (<em>Gas Discharge Tube</em>): pemutus kebocoran paralel untuk mencegah penuaan MOV ke tanah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tegangan jepit (<em>clamping voltage</em>) TVS/MOV harus berada di bawah rating maksimum komponen hilir dengan <em>margin</em> keselamatan minimal 15–20%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sisi masukan 12 V kontrol, memasang dioda ideal (<em>reverse polarity protection</em>) dan TVS 36 V menjaga mikrokontroler aman saat aki dipasangkan terbalik atau terjadi transien. Latihan: Mengapa GDT dipasang seri dengan MOV pada jalur L-PE?</p>
  <h4>Batas Cakupan</h4>
  <p>Merujuk batas IEC 61000-4-5 dan ISO 7637-2. Sumber: IEC 61851-1 (2017); Rashid (2014).</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan ketahanan perangkat keras sebelum uji laboratorium.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang MOV langsung ke tanah PE tanpa pengaman termal atau GDT sehingga membahayakan saat MOV menua.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Simulasi Sistem: PFC, CLLLC, dan Pengisian Baterai</h2></summary>
<p><strong>Catatan:</strong> Memandu verifikasi desain secara virtual sebelum fabrikasi PCB prototipe berbiaya tinggi.</p>
  <details>
  <summary><h3>A. Pemodelan Tahap Totem-Pole PFC pada PLECS / LTspice / SIMPLIS</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan model switching dan model rata-rata untuk memeriksa THDi dan riak arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mensimulasikan startup, steady-state 230 V, dan transien beban pada tahap PFC.</p>
  <h4>Poin bahasan</h4>
  <p>Menghindari waktu simulasi terlalu lambat dengan memakai model sakelar ideal terlebih dahulu sebelum memasukkan model termal WBG; pengukuran spektrum FFT arus masukan; verifikasi lonjakan <em>zero-crossing</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Averaged model</em>: model yang mengabaikan riak switching berkecepatan tinggi guna mempercepat analisis kestabilan loop tegangan dan arus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi simulasi minimal: $\mathrm{PF} \ge 0{,}99$, $\mathrm{THDi} < 5\%$, overshoot tegangan bus $\le 10\%$ saat beban penuh dilepas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Simulasi langkah beban dari 10% ke 100% mengonfirmasi tegangan bus 400 V tidak anjlok di bawah tegangan puncak jala 325 V. Latihan: Parameter apa yang ditambahkan saat beralih dari model ideal ke model termal kerugian?</p>
  <h4>Batas Cakupan</h4>
  <p>Prinsip simulasi elektronika daya. Sumber: Erickson &amp; Maksimović (2020); TI TIDUE54B (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Diintegrasikan dengan simulasi CLLLC pada subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menjalankan simulasi model SPICE penuh dengan parasitik PCB untuk 50 siklus jala sehingga memakan waktu berjam-jam.</p>
  </details>
  <details>
  <summary><h3>B. Analisis Kurva Gain Frekuensi dan ZVS pada Tank CLLLC</h3></summary>
  <p><strong>Catatan:</strong> Memplot kurva penguatan tegangan terhadap rasio frekuensi ternormalisasi untuk berbagai beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi bahwa CLLLC tetap bekerja di daerah induktif ZVS di seluruh rentang 250–450 V.</p>
  <h4>Poin bahasan</h4>
  <p>Pembuatan kurva <em>First Harmonic Approximation</em> (FHA) di Python/MATLAB; pengecekan batas atas dan bawah frekuensi switching (misalnya 350–700 kHz); validasi terhadap simulasi transien domain waktu di PLECS/SIMPLIS.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>FHA (<em>First Harmonic Approximation</em>): penyederhanaan analisis konverter resonansi dengan hanya mengambil komponen harmonisa fundamental gelombang persegi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Frekuensi ternormalisasi: $f_n = f_s / f_r$; rasio induktansi $L_n = L_m / L_{r1}$; faktor kualitas $Q = \dfrac{\sqrt{L_{r1}/C_{r1}}}{R_{\mathrm{ac}}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di beban sangat ringan ($Q$ kecil), kurva gain menjadi datar sehingga perlu pembatasan <em>frequency clamping</em> atau mode <em>burst</em>. Latihan: Hitung resistansi beban ekuivalen $R_{\mathrm{ac}} = \dfrac{8 n^2}{\pi^2} R_o$ untuk jembatan penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>FHA akurat di dekat $f_n = 1$, tetapi meleset bila jauh dari resonansi. Sumber: TI TIDUF18A (2023); Erickson &amp; Maksimović (2020).</p>
  <h4>Keterkaitan</h4>
  <p>Menyokong validasi perangkat keras Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan sepenuhnya pada persamaan FHA pada beban ringan dan frekuensi sangat tinggi tanpa simulasi transien.</p>
  </details>
  <details>
  <summary><h3>C. Simulasi Co-Simulation Kontrol Digital dan Sirkuit Daya</h3></summary>
  <p><strong>Catatan:</strong> Menguji algoritma C-code kontroler asli (PI, SOGI-PLL, <em>state machine</em>) bersama model daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi masalah <em>fixed-point overflow</em>, kuantisasi ADC, dan <em>time delay</em> sampel.</p>
  <h4>Poin bahasan</h4>
  <p>Pemakaian blok C-script/DLL untuk menjalankan <em>interrupt service routine</em> (ISR) sesungguhnya; penambahan keterlambatan 1 siklus PWM akibat <em>computation delay</em>; uji ketahanan terhadap distorsi jala AC.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Co-simulation</em>: eksekusi bersamaan model fisika rangkaian analog dan kode perangkat lunak kendali diskrit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Penundaan fasa kontrol akibat sampling dan ZOH: $\Delta \phi \approx 1{,}5\, \omega_c\, T_s$. Pada $f_c = 3\text{ kHz}$ dan $f_s = 100\text{ kHz}$: $\Delta \phi \approx 16{,}2^\circ$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menemukan ketidakstabilan pada algoritma <em>zero-crossing</em> totem-pole saat tegangan jala mengandung harmonisa ke-5 sebesar 5% sebelum kode diunduh ke DSP nyata. Latihan: Apa dampak menurunkan frekuensi sampling loop arus setengahnya terhadap <em>phase margin</em>?</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan <em>Model-Based Design</em>. Sumber: TI TIDUE54B (2018); TI TIDUF18A (2023).</p>
  <h4>Keterkaitan</h4>
  <p>Mempersingkat waktu <em>debugging</em> firmware di bangku uji Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji kestabilan loop menggunakan sinyal kontinu ideal tanpa memodelkan penundaan ADC dan PWM.</p>
  </details>
  <details>
  <summary><h3>D. Simulasi Terpadu Profil Pengisian Baterai CC-CV dan Termal</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan model daya OBC dengan model termal resistor-kapasitor dan model baterai ekuivalen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan suhu puncak komponen dan durasi pengisian 10–80% secara otomatis.</p>
  <h4>Poin bahasan</h4>
  <p>Model baterai Thevenin RC; perubahan rugi konverter seiring perubahan tegangan paket selama kurva CC dan CV; evaluasi apakah batas <em>derating</em> termal tercapai sebelum pengisian selesai.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Thevenin battery model</em>: sumber tegangan OCV seri dengan resistansi internal $R_0$ dan cabang polarisasi RC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kenaikan tegangan terminal saat mengisi: $V_t = \mathrm{OCV}(\mathrm{SoC}) + I_{\mathrm{chg}} R_0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada baterai 60 kWh dengan $R_0 = 50\text{ m}\Omega$, arus pengisian 20 A menaikkan tegangan terminal sebesar 1 V di atas OCV. Latihan: Mengapa daya rugi OBC sering memuncak pada akhir tahap CC (tegangan dan arus sama-sama tinggi)?</p>
  <h4>Batas Cakupan</h4>
  <p>Simulasi tingkat sistem. Sumber: Rashid (2014); TI TIDUF18A (2023).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3, Bab 5, dan Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan beban pengisian baterai sebagai resistor murni bernilai tetap selama verifikasi sistem.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Silang Hasil Simulasi terhadap Datasheet dan Pengukuran</h3></summary>
  <p><strong>Catatan:</strong> Menyusun metrik toleransi penyimpangan antara kurva simulasi dan prototipe fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengkalibrasi parameter parasitik model berdasarkan pengukuran awal bangku uji.</p>
  <h4>Poin bahasan</h4>
  <p>Toleransi wajar efisiensi $\pm 0{,}3$–$0{,}5\%$; toleransi THDi $\pm 1\%$; penyebab penyimpangan terbesar biasanya berasal dari induktansi/kapasitansi parasitik PCB dan rugi inti transformator di suhu tinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Model correlation</em>: proses menyelaraskan parameter simulasi terhadap hasil uji perangkat keras nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Deviasi relatif: $\delta = \dfrac{|X_{\mathrm{sim}} - X_{\mathrm{meas}}|}{X_{\mathrm{meas}}} \times 100\%$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila efisiensi terukur 96,2% vs simulasi 96,8%, periksa kembali nilai $R_{\mathrm{DS(on)}}(T_j)$ dan rugi sambungan kabel/busbar. Latihan: Sebutkan 3 alat ukur wajib untuk melakukan korelasi gelombang <em>switching</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar verifikasi rekayasa. Sumber: TI TIDUF18A (2023); Erickson &amp; Maksimović (2020).</p>
  <h4>Keterkaitan</h4>
  <p>Mengarahkan langsung ke pengujian fisik Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang hasil simulasi alih-alih memperbarui nilai parasitiknya saat ditemukan deviasi di laboratorium.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Studi Kasus Desain Referensi: OBC 6,6–7,4 kW SiC dan GaN</h2></summary>
<p><strong>Catatan:</strong> Menganalisis dua desain referensi industri terkemuka dari Texas Instruments secara konkret.</p>
  <details>
  <summary><h3>A. Bedah Desain TI TIDA-01604: 6,6-kW SiC Totem-Pole PFC</h3></summary>
  <p><strong>Catatan:</strong> Meninjau spesifikasi, arsitektur, dan angka kinerja nyata dari desain referensi SiC TI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menarik pelajaran rekayasa praktis dari spesifikasi 6,6-kW SiC Totem-Pole PFC.</p>
  <h4>Poin bahasan</h4>
  <p>Arsitektur: <em>interleaved</em> 2-fasa totem-pole PFC CCM memakai SiC MOSFET; frekuensi switching 100 kHz; tegangan masukan 85–265 V AC; keluaran 400–600 V DC; efisiensi puncak 98,86%; PF $\ge 0{,}99$ dan harmonisa arus $< 2\%$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>TIDA-01604 (TIDUE54B): desain referensi OBC tahap depan berbasiskan kontroler real-time C2000.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perhitungan panas puncak tahap PFC pada 6,6 kW dengan $\eta = 98{,}86\%$: $P_{\mathrm{loss}} = 6600 \left(\frac{1}{0{,}9886} - 1\right) \approx 76{,}1\text{ W}$!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Efisiensi sangat tinggi tersebut memungkinkan pendinginan jauh lebih ringkas dan kepatuhan standar emisi harmonisa ketat tanpa filter pasif raksasa. Latihan: Hitung arus masukan RMS nominal pada 6,6 kW dan 240 V AC.</p>
  <h4>Batas Cakupan</h4>
  <p>Seluruh angka diambil langsung dari dokumen resmi TI TIDUE54B. Sumber: TI TIDUE54B (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Diteruskan pada bedah sistem dua arah lengkap pada subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan efisiensi keseluruhan OBC (PFC + DC-DC) sama dengan angka efisiensi tahap PFC saja (98,86%).</p>
  </details>
  <details>
  <summary><h3>B. Bedah Desain TI PMP22650: 7,4-kW GaN Bidirectional OBC</h3></summary>
  <p><strong>Catatan:</strong> Meninjau arsitektur lengkap AC-ke-baterai dua arah berbasis GaN berfrekuensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan keterkaitan tahap PFC dan tahap CLLLC 500 kHz pada desain referensi PMP22650.</p>
  <h4>Poin bahasan</h4>
  <p>Arsitektur: <em>interleaved</em> 2-fasa totem-pole PFC + full-bridge CLLLC simetris; switching 500 kHz pada CLLLC dengan GaN FET terintegrasi; keluaran baterai 250–450 V DC; efisiensi puncak ujung-ke-ujung 96,5% (daya 7,4 kW).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>PMP22650 / TIDM-02013 (TIDUF18A): desain referensi OBC dua arah kepadatan daya tinggi berbasiskan GaN.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rugi daya ujung-ke-ujung pada 7,4 kW dan $\eta = 96{,}5\%$: $P_{\mathrm{loss}} = 7400 \left(\frac{1}{0{,}965} - 1\right) \approx 268{,}4\text{ W}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Operasi 500 kHz memangkas volume transformator dan induktor resonansi secara drastis sehingga seluruh OBC 7,4 kW muat dalam enklosur berdensitas sangat tinggi. Latihan: Mengapa desain dua arah mengadopsi CLLLC alih-alih LLC standar?</p>
  <h4>Batas Cakupan</h4>
  <p>Seluruh angka diambil langsung dari dokumen resmi TI TIDUF18A. Sumber: TI TIDUF18A (2023).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur nyata bagi perhitungan efisiensi dan ukuran di seluruh buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan frekuensi CLLLC ke 500 kHz memakai dioda dan MOSFET Si konvensional (akan gagal akibat rugi switching).</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Desain SiC (100 kHz) versus GaN (500 kHz)</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi untung-rugi kedua teknologi WBG berdasarkan bukti referensi nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih platform SiC atau GaN sesuai prioritas tegangan, ukuran magnetik, dan kompleksitas PCB.</p>
  <h4>Poin bahasan</h4>
  <p>SiC unggul di rating tegangan tinggi (650/1200 V, arsitektur 800 V), ketahanan <em>avalanche</em>, dan suhu sambungan hingga 175 °C; GaN unggul di kecepatan switching (300–500+ kHz), ketiadaan $Q_{rr}$, dan penyusutan ukuran magnetik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Trade-off</em> desain: rugi magnetik dan kompleksitas EMI meningkat pada frekuensi sangat tinggi, namun volume dan berat modul menurun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Efisiensi sistem gabungan jika tahap PFC 98,5% dan tahap CLLLC 98,0%: $\eta_{\mathrm{sys}} = 0{,}985 \times 0{,}980 = 96{,}53\%$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk bus 800 V berdaya 11–22 kW, SiC 1200 V tetap menjadi pilihan utama; untuk OBC 1-fasa 6,6–7,4 kW 400 V yang menuntut ukuran paling kecil, GaN sangat kompetitif. Latihan: Hitung efisiensi sistem bila PFC 98,8% dan DC-DC 97,2%.</p>
  <h4>Batas Cakupan</h4>
  <p>Sintesis komparatif berdasarkan TIDUE54B dan TIDUF18A. Sumber: TI TIDUE54B (2018); TI TIDUF18A (2023).</p>
  <h4>Keterkaitan</h4>
  <p>Membantu pengambilan keputusan arsitektur Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih teknologi semikonduktor semata dari satu angka $R_{\mathrm{DS(on)}}$ tanpa mengevaluasi biaya <em>gate driver</em> dan layout PCB.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Daftar Komponen Kritis (BOM) dan Manajemen Rantai Pasok</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi komponen berwaktu tunggu panjang (<em>long-lead</em>) dan alternatif <em>pin-to-pin</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun strategi multi-sourcing untuk semikonduktor WBG, inti magnetik, dan kontaktor HV.</p>
  <h4>Poin bahasan</h4>
  <p>Rencana cadangan footprint PCB untuk dua vendor MOSFET/GaN berbeda; kualifikasi alternatif <em>isolated gate driver</em>; pemilihan kapasitor film/elektrolitik standar industri.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Second-source</em>: vendor komponen alternatif yang telah terverifikasi secara elektrik dan termal pada papan yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Proporsi biaya BOM tipikal OBC 7,4 kW: semikonduktor daya + driver (~35–40%), magnetik + kapasitor bulk (~25–30%), mekanis/pendingin/konektor HV (~20%), kontrol/PCB/sensor (~15%).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Merancang <em>pad</em> SMT yang mengakomodasi paket TO-247-4 maupun alternatif Kelvin-source serupa mengurangi risiko penghentian produksi. Latihan: Komponen apa yang paling sensitif terhadap perubahan frekuensi switching 100 ke 500 kHz?</p>
  <h4>Batas Cakupan</h4>
  <p>Persentase biaya bersifat ilustratif rekayasa umum. Sumber: TI TIDUF18A (2023); TI TIDUE54B (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani desain laboratorium ke produksi massal.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengunci desain produksi hanya pada satu jenis inti magnetik kustom tunggal tanpa opsi cadangan.</p>
  </details>
  <details>
  <summary><h3>E. Peta Pengukuran Kinerja di Berbagai Titik Beban</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan profil efisiensi datar dari beban 20% hingga 100%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kurva efisiensi multi-titik beserta strategi <em>phase-shedding</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Strategi mematikan 1 fasa PFC (<em>phase shedding</em>) saat daya di bawah ~30–40% untuk memangkas rugi switching dan inti; optimasi <em>dead-time</em> adaptif terhadap arus beban.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Phase shedding</em>: teknik menonaktifkan sementara satu atau lebih lengan konverter paralel saat beban ringan agar efisiensi tetap tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambang perpindahan <em>phase shedding</em> tipikal ditentukan pada titik potong rugi total 1 fasa vs 2 fasa (biasanya disertai <em>hysteresis</em> 5–10% beban agar tidak berosilasi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mematikan satu fasa di bawah 2,0 kW pada OBC 7,4 kW dapat menaikkan efisiensi beban 10–20% sebesar 1–2%. Latihan: Mengapa perlu ditambahkan <em>hysteresis</em> saat beralih dari 1 fasa kembali ke 2 fasa?</p>
  <h4>Batas Cakupan</h4>
  <p>Prinsip optimasi beban parsial. Sumber: TI TIDUE54B (2018); TI TIDUF18A (2023).</p>
  <h4>Keterkaitan</h4>
  <p>Diuji dalam rangkaian verifikasi Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghidupkan terus kedua fasa di beban sangat kecil 200 W sehingga efisiensi merosot tajam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pengujian Bangku Uji, Keselamatan Lab, dan Diagnosis Gangguan</h2></summary>
<p><strong>Catatan:</strong> Memberikan prosedur pengujian bertahap yang aman pada tegangan tinggi 400–800 V DC.</p>
  <details>
  <summary><h3>A. Persiapan Bangku Uji Tegangan Tinggi Aman dan Prosedur LOTO</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan disiplin kerja wajib saat menguji OBC dan DC-DC berdaya kilowatt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyiapkan sumber AC terisolasi, <em>battery simulator</em>, beban elektronik, dan APD tegangan tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan <em>isolation transformer</em> dan RCD Tipe B; <em>HV probe differential</em> terkalibrasi (bukan probe single-ended biasa!); batas kerja dua orang (<em>buddy system</em>); verifikasi pelepasan muatan kapasitor dengan <em>discharge wand</em> sebelum menyentuh PCB.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>LOTO (<em>Lockout/Tagout</em>): prosedur penguncian dan pelabelan sumber energi sebelum perawatan; CAT III/IV: kelas keamanan alat ukur terhadap energi transien jaringan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Energi kapasitor bus 2 mF pada 800 V: $E = \tfrac{1}{2} (2\times 10^{-3}) (800)^2 = 640\text{ J}$ (sangat mematikan!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghubungkan jepit ground osiloskop <em>single-ended</em> ke titik <em>half-bridge</em> bertegangan 400 V langsung memicu hubung singkat ke bumi dan merusak instrumen. Latihan: Sebutkan 3 alat wajib yang harus ada di sebelah meja uji HV.</p>
  <h4>Batas Cakupan</h4>
  <p>Keselamatan kerja laboratorium prioritas mutlak. Sumber: IEC 61851-1 (2017); ISO 6469-3 (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Melindungi seluruh tahapan uji pada subbab B–E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji papan PFC/OBC secara langsung ke jala listrik tanpa <em>isolation transformer</em> atau pembatas arus sumber.</p>
  </details>
  <details>
  <summary><h3>B. Prosedur Pengujian Bertahap (Bring-Up) dari Tegangan Rendah</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan pemeriksaan dingin, catu kontrol, uji loop terbuka, hingga uji beban penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menaikkan tegangan masukan secara bertahap sambil memantau arus, gelombang gate, dan suhu.</p>
  <h4>Poin bahasan</h4>
  <p>1. Uji resistansi &amp; hubung singkat dingin; 2. Uji catu bantu 12 V/3,3 V &amp; firmware tanpa daya HV; 3. Uji sinyal gate PWM &amp; <em>dead-time</em>; 4. Uji <em>low-voltage HV bus</em> (50–100 V DC) berbatas arus; 5. Uji tegangan nominal bertahap (25% -> 50% -> 100%).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Bring-up</em>: tahapan penghidupan perdana perangkat keras baru secara hati-hati dengan verifikasi bertingkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi <em>dead-time</em>: pastikan tidak ada tumpang tindih sinyal $V_{gs}$ sisi atas dan bawah pada beban ringan maupun penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memantau suhu PCB dengan kamera termal sejak daya 20% segera menangkap resistor <em>snubber</em> atau konektor yang panas tidak normal sebelum sempat terbakar. Latihan: Apa yang harus diperiksa bila arus tanpa beban tiba-tiba melonjak di tahap 50 V?</p>
  <h4>Batas Cakupan</h4>
  <p>Urutan baku laboratorium elektronika daya. Sumber: TI TIDUE54B (2018); TI TIDUF18A (2023).</p>
  <h4>Keterkaitan</h4>
  <p>Menghasilkan data valid untuk korelasi model Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyambungkan prototipe PCB perdana ke 230 V AC / beban penuh 7 kW tanpa pengujian bertahap.</p>
  </details>
  <details>
  <summary><h3>C. Uji Kinerja Utama: Efisiensi, PF, THDi, dan Profil CC-CV</h3></summary>
  <p><strong>Catatan:</strong> Mengukur metrik utama secara akurat dengan <em>power analyzer</em> presisi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun protokol pemindaian titik uji daya dan menganalisis hasil kepatuhan.</p>
  <h4>Poin bahasan</h4>
  <p>Pengukuran daya masuk AC ($P_{\mathrm{in}}$) dan daya keluar DC ($P_{\mathrm{out}}$) serempak; pemindaian beban 10%, 25%, 50%, 75%, 100%; pembacaan PF, THDi, dan harmonisa individu ganjil ke-3 hingga ke-40.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Power analyzer</em>: instrumen presisi kelas 0,05–0,1% untuk menghitung efisiensi konverter efisiensi tinggi ($> 96\%$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sensitivitas kesalahan efisiensi: pada $\eta = 98\%$, galat pengukuran daya 0,5% menghasilkan galat perhitungan rugi panas sebesar $25\%$!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengujian kurva CC-CV menggunakan <em>bidirectional battery simulator</em> memastikan peralihan dari mode arus tetap ke tegangan tetap berlangsung mulus tanpa <em>overshoot</em>. Latihan: Hitung rentang efisiensi bila $P_{\mathrm{in}}$ dan $P_{\mathrm{out}}$ masing-masing memiliki ketidakpastian 0,2%.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengacu pada prosedur uji IEC 61000-4-7 &amp; TI. Sumber: TI TIDUE54B (2018); IEC 61000-4-7 (2009).</p>
  <h4>Keterkaitan</h4>
  <p>Memverifikasi target spesifikasi Bab 1 dan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai multimeter murah untuk mengukur daya masuk non-sinus dan mengklaim angka efisiensi 98,5%.</p>
  </details>
  <details>
  <summary><h3>D. Uji Proteksi Gangguan: OVP, OCP, IMD, HVIL, dan Hubung Singkat</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh mekanisme keselamatan benar-benar bekerja saat kondisi ekstrem terjadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memicu simulasi gangguan terkendali untuk memvalidasi waktu respons proteksi.</p>
  <h4>Poin bahasan</h4>
  <p>Uji pemutusan HVIL saat berbeban; simulasi resistansi bocor 50 k$\Omega$ ke sasis (IMD trip); pelepasan beban mendadak (<em>load dump</em>); putusnya kabel CAN BMS; uji <em>short-circuit</em> arus keluaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Fault injection</em>: teknik menyuntikkan kondisi kesalahan terkendali untuk membuktikan keamanan sistem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas waktu respons <em>trip-zone</em> perangkat keras $< 1\,\mu\text{s}$ untuk OCP; pemutusan komunikasi CAN/HVIL $< 200$–$500\text{ ms}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memasang resistor 100 k$\Omega$ teruji antara DC+ dan PE pada tegangan 400 V harus segera memicu peringatan atau penghentian IMD. Latihan: Mengapa uji pelepasan kabel CAN harus dilakukan saat arus pengisian berada di beban penuh?</p>
  <h4>Batas Cakupan</h4>
  <p>Wajib sebelum integrasi ke kendaraan sesungguhnya. Sumber: ISO 6469-3 (2021); IEC 61851-1 (2017).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi uji kepatuhan keselamatan Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji perangkat keras pada kondisi ideal dan mengasumsikan fungsi proteksi bekerja tanpa pernah diuji nyata.</p>
  </details>
  <details>
  <summary><h3>E. Diagnosis Kegagalan Umum pada OBC dan DC-DC</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan masalah lapangan dan laboratorium secara sistematis berbasis gejala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaitkan gejala kerusakan spesifik dengan akar masalah elektrik/termal.</p>
  <h4>Poin bahasan</h4>
  <p>Gejala: THDi tinggi di beban ringan (penyebab: <em>zero-crossing</em>, offset sensor arus); <em>overheat</em> di 1 fasa (ketidakseimbangan <em>current sharing</em>); gagal <em>handshake</em> CCS (sinyal CP terdistorsi atau TLS gagal); MOSFET mati seketika saat <em>power-up</em> (<em>shoot-through</em>, $dv/dt$ <em>false turn-on</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>False turn-on</em> (Miller effect): penyalaan tidak sengaja sakelar bawah saat tegangan sisi atas melonjak cepat melalui kapasitansi $C_{gd}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus arus Miller: $I_M = C_{gd} \dfrac{dv}{dt}$. Bila $I_M \cdot R_{g,\mathrm{off}} > V_{th}$, sakelar dapat menyala sesaat dan memicu <em>shoot-through</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memeriksa jejak gelombang $V_{gs}$ tepat pada momen transisi PWM mengungkap adanya lonjakan Miller yang teratasi dengan <em>negative gate bias</em> (-3 V) atau fitur <em>active Miller clamp</em>. Latihan: Sebutkan 3 penyebab paling umum gagalnya komunikasi CAN antara OBC dan BMS.</p>
  <h4>Batas Cakupan</h4>
  <p>Berbasis pengalaman rekayasa pengujian daya tinggi. Sumber: TI TIDUF18A (2023); TI TIDUE54B (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus verifikasi sebelum tren masa depan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti MOSFET yang terbakar dan menyalakan ulang tanpa menganalisis bentuk gelombang gate atau <em>dead-time</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Tren Masa Depan: Pengisian Ultra-Cepat, Integrasi, dan Nirkabel</h2></summary>
<p><strong>Catatan:</strong> Meninjau perkembangan teknologi elektronika daya pengisian EV dalam dekade mendatang.</p>
  <details>
  <summary><h3>A. Pengisian Ultra-Cepat (400–800 kW) dan Standar Megawatt (MCS)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan evolusi daya tinggi bagi kendaraan berat, bus listrik, dan EV generasi baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi tantangan termal, kabel, dan isolasi pada daya kelas megawatt.</p>
  <h4>Poin bahasan</h4>
  <p>Migrasi luas dari 400 V ke 800 V/1000 V+; standar <em>Megawatt Charging System</em> (MCS) hingga 1250 V dan 3000 A (3,75 MW) untuk truk listrik; pendinginan cair langsung hingga ke dalam konektor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MCS (<em>Megawatt Charging System</em>): standar pengisian DC ultra-tinggi untuk kendaraan niaga berat yang dikembangkan bersama CharIN.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arus pada 1 MW dan 1000 V adalah 1000 A (vs 2500 A jika masih 400 V — menunjukkan keunggulan mutlak tegangan tinggi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada truk jarak jauh berkapasitas baterai 600 kWh, pengisian 1 MW mengisi ulang 50% kapasitas hanya dalam 18–20 menit waktu istirahat pengemudi. Latihan: Sebutkan 2 batas fisik utama kabel tembaga pada arus 1000 A ke atas.</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan tren industri standar global. Sumber: WattEcho (2024); LearnEVCharging (2024).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas diskusi DCFC Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan kenaikan daya 4× lipat dapat dicapai cukup dengan mempertebal kabel tanpa beralih ke tegangan lebih tinggi dan pendingin cair.</p>
  </details>
  <details>
  <summary><h3>B. Integrasi Multi-in-One Powertrain (e-Axle + OBC + APM)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep penyatuan elektronik pengisian, DC-DC bantu, dan unit kontrol dalam satu rumah ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai penghematan kabel HV, konektor, dan bobot pada arsitektur <em>x-in-1</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Integrasi 3-in-1 (motor, inverter, girboks) berkembang menjadi 6-in-1 hingga 8-in-1 (menambahkan OBC, APM, BMS, PDU); pemanfaatan bersama pelat pendingin dan kontroler berkinerja tinggi; tantangan kemudahan perbaikan saat salah satu subsistem rusak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>PDU (<em>Power Distribution Unit</em>): kotak distribusi tegangan tinggi berisi kontaktor, sekering, dan sensor arus; <em>x-in-1</em>: konsep integrasi tinggi komponen EV.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Penghematan bobot terutama datang dari penghapusan rumah aluminium ganda, braket terpisah, dan kabel tembaga pelindung HV antar kotak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menyatukan OBC dan PDU menghapus dua pasang konektor HV bernilai tinggi sekaligus menurunkan resistansi sambungan. Latihan: Apa kerugian utama dari sudut pandang servis purna jual bila OBC rusak di dalam unit 8-in-1 tertutup?</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan fokus pada sisi arsitektur pengisian/distribusi (bukan motor). Sumber: TI TIDUF18A (2023); ISO 6469-3 (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep <em>combo unit</em> Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan risiko gangguan servisabilitas dan biaya penggantian modul penuh pada desain terintegrasi ekstrem.</p>
  </details>
  <details>
  <summary><h3>C. Pengisian Nirkabel Induktif (WPT) dan Standar SAE J2954</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan dasar transfer daya induktif resonansi untuk pengisian EV tanpa kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan struktur koil pengirim (<em>ground assembly</em>) dan penerima (<em>vehicle assembly</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Frekuensi operasi standar SAE J2954 pada 85 kHz (pita 79–90 kHz); kelas daya WPT1–WPT3 (3,7–11 kW); kompensasi kapasitor seri-seri (SS) atau LCC; tantangan efisiensi akibat pergeseran posisi parkir (<em>misalignment</em>) dan benda asing logam (<em>FOD</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>WPT (<em>Wireless Power Transfer</em>): transfer daya listrik tanpa kontak logam melalui kopling medan magnet; FOD (<em>Foreign Object Detection</em>): deteksi benda logam panas di atas koil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Frekuensi resonansi koil primer/sekunder: $f_0 = \dfrac{1}{2\pi\sqrt{L_1 C_1}} = \dfrac{1}{2\pi\sqrt{L_2 C_2}} \approx 85\text{ kHz}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sistem WPT 11 kW standar mampu mencapai efisiensi ujung-ke-ujung 88–93% pada celah udara 15–20 cm dengan koreksi posisi otomatis. Latihan: Mengapa deteksi benda asing logam (kunci/kaleng) wajib sebelum menyalurkan daya 11 kW?</p>
  <h4>Batas Cakupan</h4>
  <p>Tinjauan pengenalan standar SAE J2954. Sumber: Rashid (2014); Erickson &amp; Maksimović (2020).</p>
  <h4>Keterkaitan</h4>
  <p>Alternatif kenyamanan masa depan bagi konektor Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan komponen konduktif baja tepat di jalur medan magnet koil penerima sehingga memicu pemanasan arus eddy.</p>
  </details>
  <details>
  <summary><h3>D. Arsitektur Baterai Solid-State dan Dampaknya terhadap OBC</h3></summary>
  <p><strong>Catatan:</strong> Meninjau bagaimana profil pengisian baterai generasi baru mempengaruhi spesifikasi pengisi daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan kebutuhan tegangan dan arus pengisi daya masa depan terhadap laju C-rate tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Potensi ketahanan suhu lebih baik dan laju pengisian 4 C–6 C; rentang tegangan sel yang mungkin berbeda dari litium-ion cair; kebutuhan akurasi pengawasan BMS dan komunikasi berkecepatan tinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SSB (<em>Solid-State Battery</em>): baterai yang mengganti elektrolit cair mudah terbakar dengan elektrolit padat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pengisian 4 C pada baterai 80 kWh menuntut daya sesaat 320 kW (memperkuat kebutuhan bus 800 V+ dan DCFC ultra-cepat).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Meski DCFC meningkat drastis, pengisian AC rumah 7,4–22 kW tetap relevan untuk kesehatan jaringan dan pengisian malam hari yang ekonomis. Latihan: Mengapa OBC berkapasitas 11–22 kW tetap ekonomis bagi mayoritas pemilik rumah?</p>
  <h4>Batas Cakupan</h4>
  <p>Proyeksi tingkat teknologi. Sumber: WattEcho (2024); Rashid (2014).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan teknis tren EV sebelum sintesis Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan pengisi daya AC dalam kendaraan akan hilang sepenuhnya begitu DCFC ultra-cepat tersedia luas.</p>
  </details>
  <details>
  <summary><h3>E. Daur Ulang, Perpanjangan Umur, dan Ekonomi Sirkular Komponen</h3></summary>
  <p><strong>Catatan:</strong> Mendorong perancangan elektronik daya yang mudah diperbaiki dan didaur ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mempertimbangkan keterbukaan desain mekanis dan pemilihan material ramah lingkungan.</p>
  <h4>Poin bahasan</h4>
  <p>Pemanfaatan kembali modul baterai <em>second-life</em> bersama OBC/inverter stasioner untuk penyimpanan energi surya; kemudahan pembongkaran <em>thermal potting</em>; pengurangan zat berbahaya sesuai RoHS/REACH.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Second-life battery</em>: pemanfaatan ulang baterai EV yang SoH-nya turun di bawah ~70–80% untuk aplikasi penyimpanan energi statis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh: Paket baterai 60 kWh dengan SoH 75% masih menyediakan 45 kWh energi bersih untuk sistem cadangan bangunan komersial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mendesain konektor dan baut standar untuk memisahkan papan kontrol dari papan daya mempercepat proses perbaikan dan pemulihan komponen mahal. Latihan: Sebutkan 2 manfaat memakai baterai EV bekas sebagai penyimpanan surya rumah.</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan praktik rekayasa berkelanjutan. Sumber: ISO 6469-3 (2021); dokumen kurikulum Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan penutup komprehensif di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatukan seluruh papan kontrol dan daya ke dalam satu blok epoksi permanen yang tidak dapat diservis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis, Panduan Keputusan, Glosarium, dan Daftar Pustaka</h2></summary>
<p><strong>Catatan:</strong> Menghimpun alat bantu keputusan, glosarium, batas cakupan, dan seluruh rujukan primer.</p>
  <details>
  <summary><h3>A. Panduan Keputusan Cepat Arsitektur OBC dan DC-DC</h3></summary>
  <p><strong>Catatan:</strong> Memberikan alur seleksi praktis dari target daya dan tegangan paket menuju topologi terbaik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kombinasi PFC, DC-DC terisolasi, APM, dan semikonduktor dalam satu lembar evaluasi.</p>
  <h4>Poin bahasan</h4>
  <p>1-fasa 3,7–7,4 kW / 400 V searah -> Boost/Totem-pole PFC + LLC/PSFB; 1-fasa 7,4 kW / 400 V dua arah -> Totem-pole PFC + CLLLC (GaN/SiC); 3-fasa 11–22 kW / 800 V dua arah -> 3-leg SiC PFC + DAB/CLLLC 1200 V; APM 12 V 3 kW -> PSFB/LLC <em>current doubler</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Design decision tree</em>: kerangka pemilihan topologi berbasis syarat tegangan, arah daya, efisiensi, dan biaya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan seleksi: (1) Tentukan $V_{\mathrm{bat}}$ &amp; daya -> (2) Pilih 1/3-fasa &amp; searah/dua arah -> (3) Pilih topologi PFC &amp; DC-DC -> (4) Kunci standar konektor wilayah -> (5) Hitung anggaran termal &amp; EMI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyek OBC komersial 11 kW untuk pasar Indonesia/Eropa dengan dukungan V2H memilih CCS2, 3-leg SiC PFC, CLLLC/DAB 1200 V, dan pendingin cair. Latihan: Topologi apa yang paling ekonomis untuk motor/sepeda listrik 48 V / 1 kW?</p>
  <h4>Batas Cakupan</h4>
  <p>Sintesis seluruh rekomendasi teknis Buku 23. Sumber: TI TIDUF18A (2023); TI TIDUE54B (2018); WattEcho (2024).</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh Bab 1 sampai Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan topologi resonansi kompleks untuk aplikasi searah berdaya rendah hanya karena mengikuti tren teknologi.</p>
  </details>
  <details>
  <summary><h3>B. Penegasan Batas Cakupan dengan Cabang Mesin Listrik EV</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada tumpang tindih dengan buku motor listrik dan inverter traksi EV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami dengan jelas pembagian ranah antar buku di bidang 04. KELISTRIKAN.</p>
  <h4>Poin bahasan</h4>
  <p>Buku ini membahas penuh: OBC (AC-DC), DC-DC terisolasi &amp; bantu (APM), antarmuka BMS (CAN/HVIL/IMD), dan pengisian CCS/CHAdeMO/ISO 15118. TIDAK membahas motor listrik EV (PMSM, induksi, desain rotor/stator, atau kontrol FOC traksi — seluruhnya dibahas di cabang Mesin Listrik, Motor, dan Transformator).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas terminal fisik: sistem pengisian dan APM bertemu dengan inverter traksi hanya pada rel distribusi DC paket baterai (PDU).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rujukan silang kurikulum: bila membutuhkan dasar PFC -> Buku 22; dasar konverter DC-DC -> Buku 20; dasar inverter SPWM -> Buku 21; motor traksi -> cabang Mesin Listrik, Motor, dan Transformator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah tim riset EV memakai Buku 23 untuk membangun OBC 7,4 kW dan port CCS2, lalu membuka cabang Mesin Listrik untuk merancang motor PMSM 100 kW. Latihan: Di cabang mana pembaca harus mencari pembahasan <em>field-oriented control</em> (FOC) motor EV?</p>
  <h4>Batas Cakupan</h4>
  <p>Sesuai Batas Cakupan resmi Buku 23. Sumber: dokumen kurikulum bidang 04. KELISTRIKAN (2026).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi peta keterkaitan subbab C dan D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan rancangan <em>gate drive</em> penggerak motor traksi 3-fasa berarus ratusan ampere ke dalam modul OBC.</p>
  </details>
  <details>
  <summary><h3>C. Glosarium Istilah Teknis dan Singkatan Elektronika Daya EV</h3></summary>
  <p><strong>Catatan:</strong> Menghimpun definisi ringkas singkatan teknis yang dipakai konsisten sepanjang 18 bab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memberikan rujukan cepat kosakata standar industri pengisian kendaraan listrik.</p>
  <h4>Poin bahasan</h4>
  <p>APM, ATS, BMS, CAN-FD, CC-CV, CCS1/CCS2, CHAdeMO, CLLLC, CMC, CMTI, CP, DAB, DCFC, DLM, DTC, EMI, EVSE, FHA, FOD, GaN, GDT, HPC, HRPWM, HVIL, ICCB, IMD, ISO 15118, LOTO, MCS, MOV, NACS, OBC, OCPP, OCP, OTP, OVP, PFC, PLC, PLL, PnC, PP, PSFB, RCD, SiC, SoC, SOGI, SoH, SPWM, SR, THDi, TIM, TIW, TVS, UDS, V2G, V2H, V2L, WBG, WPT, ZVS.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh definisi diselaraskan dengan terminologi resmi IEC 61851, ISO 15118, dan ISO 6469-3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Notasi utama: $V_{\mathrm{bat}}$ (tegangan paket), $I_{\mathrm{chg}}$ (arus pengisian), $P_{\mathrm{OBC}}$ (daya nominal OBC), $f_s$ (frekuensi switching), $f_r$ (frekuensi resonansi), $T_j$ (suhu sambungan), $R_{\mathrm{iso}}$ (resistansi isolasi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Perhatikan perbedaan DLM (<em>Dynamic Load Management</em> untuk pembagian daya banyak EV) dengan BMS (<em>Battery Management System</em> untuk pengamanan sel internal). Latihan: Sebutkan kepanjangan dan fungsi HVIL serta IMD.</p>
  <h4>Batas Cakupan</h4>
  <p>Glosarium konsisten untuk seluruh naskah Buku 23. Sumber: IEC 61851-1 (2017); ISO 6469-3 (2021); TI TIDUF18A (2023).</p>
  <h4>Keterkaitan</h4>
  <p>Membantu keterbacaan bagi insinyur baru maupun pembaca berpengalaman.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan singkatan EVSE dan OBC secara bertukar-tukar tanpa membedakan lokasi terpasang dan fungsinya.</p>
  </details>
  <details>
  <summary><h3>D. Peta Keterkaitan Materi dalam Rumpun Elektronika Daya</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan Buku 23 sebagai puncak integrasi terapan dari seri Buku 19–22.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memandu pembaca menelusuri prasyarat konsep elektronika daya secara berurutan.</p>
  <h4>Poin bahasan</h4>
  <p>Alur belajar: Buku 19 (Semikonduktor Daya &amp; Gate Drive) -> Buku 20 (Konverter DC-DC) -> Buku 21 (Inverter PWM) -> Buku 22 (PFC Aktif &amp; Pasif) -> Buku 23 (Integrasi EV &amp; Charger).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Integrasi sistem: EV OBC dua arah adalah penggabungan nyata konsep PFC (Buku 22), DC-DC resonansi (Buku 20), inverter sinus V2L/V2G (Buku 21), serta semikonduktor WBG (Buku 19).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peta baca balik: bila perlu memperdalam teori PLL/inverter 1-fasa -> kembali ke Buku 21; bila perlu batas harmonisa IEC 61000-3-2 -> kembali ke Buku 22.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Insinyur yang ingin mendesain OBC 7,4 kW GaN sangat terbantu dengan meninjau bab <em>interleaved totem-pole</em> di Buku 22 dan <em>driver</em> GaN di Buku 19. Latihan: Buku mana yang paling relevan sebagai prasyarat sebelum mempelajari tahap CLLLC pada Bab 5?</p>
  <h4>Batas Cakupan</h4>
  <p>Peta kurikulum bidang 04. KELISTRIKAN. Sumber: dokumen kurikulum bidang 04. KELISTRIKAN (2026).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambungkan seluruh seri buku Elektronika Daya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis ulang teori dasar Buck/Boost atau hukum Ohm magnetik secara penuh di dalam Buku 23.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Pustaka Primer, Standar Resmi, dan Dokumen Referensi</h3></summary>
  <p><strong>Catatan:</strong> Menghimpun seluruh rujukan resmi pabrikan, standar internasional, dan buku teks acuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan seluruh data teknis, angka efisiensi, dan syarat keselamatan dapat diverifikasi secara mandiri.</p>
  <h4>Poin bahasan</h4>
  <p>Daftar pustaka utama Buku 23: 1. Texas Instruments (2023). <em>Bidirectional, High-Density, 7.4-kW On-Board Charger Reference Design Using GaN (PMP22650 / TIDM-02013)</em> (User's Guide TIDUF18A). 2. Texas Instruments (2018). <em>98.6% Efficiency, 6.6-kW Totem-Pole PFC Reference Design for HEV/EV Onboard Charger (TIDA-01604)</em> (User's Guide TIDUE54B). 3. Erickson, R. W., &amp; Maksimović, D. (2020). <em>Fundamentals of Power Electronics</em> (3rd ed.). Springer. 4. Rashid, M. H. (2014). <em>Power Electronics: Devices, Circuits, and Applications</em> (4th ed.). Pearson. 5. Mohan, N., Undeland, T. M., &amp; Robbins, W. P. (2003). <em>Power Electronics: Converters, Applications, and Design</em> (3rd ed.). Wiley. 6. IEC 61851-1 (2017). <em>Electric vehicle conductive charging system - Part 1: General requirements</em>. 7. IEC 61851-23 (2014). <em>Part 23: DC electric vehicle charging station</em>. 8. ISO 15118 (2019). <em>Road vehicles - Vehicle to grid communication interface</em>. 9. ISO 6469-3 (2021). <em>Electrically propelled road vehicles - Safety specifications - Part 3: Electrical safety</em>. 10. IEC 61557-8 (2014). <em>Insulation monitoring devices for IT systems</em>. 11. WattEcho (2024). <em>CCS vs CHAdeMO: A Technical Comparison of EV Charging Standards</em>. 12. Ultrafastchargers (2024). <em>CCS2 vs CHAdeMO EV Charging Standards</em>. 13. LearnEVCharging (2024). <em>EV Charging Connectors Explained</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format sitasi konsisten: Penulis/Lembaga (Tahun). <em>Judul</em>. Penerbit/Nomor Dokumen. Revisi dokumen desain TI ditandai akhiran huruf (mis. A, B) pada nomor literatur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi silang rujukan: (1) cocokkan kode dokumen pabrikan (mis. <code>TIDUF18A</code>, <code>TIDUE54B</code>) dengan situs resmi TI untuk memastikan tidak ada revisi lebih baru yang mengubah angka efisiensi atau batas daya; (2) periksa edisi tahun standar IEC/ISO aktif (mis. IEC 61851-1:2017, ISO 6469-3:2021, IEC 61851-23:2014/2023) pada katalog resmi IEC/ISO; (3) catat halaman tabel spesifikasi sumber setiap kali menyalin nilai numerik ke dalam naskah atau BOM.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penelusuran angka efisiensi puncak 98,86% dan $THD_i &lt; 2\%$ pada desain referensi 6,6 kW totem-pole PFC mengarah ke <em>User's Guide</em> TI TIDUE54B (2018) untuk TIDA-01604 pada tegangan masukan 230 V AC, sehingga setiap angka memiliki jejak verifikasi tunggal. Latihan: Periksa situs katalog IEC dan TI untuk memastikan apakah terdapat revisi baru terhadap IEC 61851-23 dan TIDUF18A, lalu catat nomor edisi serta tanggal publikasi terbarunya.</p>
  <h4>Batas Cakupan</h4>
  <p>Seluruh rujukan fokus pada sumber primer resmi dan literatur terbuka terkait EV &amp; Charger. Sumber: daftar terverifikasi proyek Pustaka-Media.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian Blueprint Buku 23: Elektronika Daya untuk EV dan Charger.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengutip angka efisiensi prototipe atau standar tegangan tinggi tanpa menyebutkan dokumen sumber dan tahun edisi.</p>
  </details>
  <details>
  <summary><h3>F. Checklist Kesiapan Desain dan Verifikasi Akhir Sebelum Produksi</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan daftar periksa gerbang kualitas sebelum masuk tahap manufaktur massal dan uji sertifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan audit akhir mandiri terhadap kelengkapan elektrik, termal, keselamatan, dan komunikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Verifikasi <em>derating</em> tegangan/arus/suhu seluruh komponen; kepatuhan jarak <em>clearance</em> dan <em>creepage</em>; keberhasilan uji Hi-Pot, IMD, HVIL, dan <em>fault injection</em>; validasi EMI pra-kepatuhan CISPR 25/32; kelengkapan dokumentasi BOM <em>second-source</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>DVT (<em>Design Validation Test</em>): tahap pengujian prototipe mendekati produksi untuk memastikan kepatuhan penuh terhadap spesifikasi dan standar keselamatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambang lulus minimum internal: $\eta_{\mathrm{OBC}} \ge 95\%$ pada beban nominal, $\mathrm{PF} \ge 0{,}99$, $\mathrm{THDi} < 5\%$, margin $T_j \ge 20\text{ °C}$ di kondisi terburuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menjalankan uji <em>burn-in</em> termal 100 jam pada beban penuh sebelum pengiriman sampel OEM mengungkap potensi retak solder pada pad induktor berat. Latihan: Sebutkan 3 uji keselamatan wajib yang tidak boleh dilewati pada prototipe 400/800 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Rangkuman praktis penutup Buku 23. Sumber: IEC 61851-1 (2017); ISO 6469-3 (2021); TI TIDUF18A (2023).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh alur rekayasa dari Bab 1 sampai Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melanjutkan langsung dari simulasi ke produksi massal tanpa uji DVT lingkungan dan EMI pra-kepatuhan.</p>
  </details>
</details>


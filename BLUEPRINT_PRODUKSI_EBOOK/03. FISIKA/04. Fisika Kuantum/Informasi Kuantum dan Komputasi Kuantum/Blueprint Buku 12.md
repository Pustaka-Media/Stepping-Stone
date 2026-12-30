<h1>Kriptografi Kuantum: BB84 dan Protokol QKD</h1>

<h2>Daftar Bab Buku 12</h2>
<p><strong>Catatan:</strong> Buku ini menyajikan cetak biru terstruktur 22 bab (114 subbab) mengenai kriptografi kuantum dan distribusi kunci kuantum (QKD), mulai dari fondasi One-Time Pad, protokol BB84, B92, Six-State, SARG04, dan E91, hingga bukti keamanan Shor-Preskill, rekonsiliasi informasi, amplifikasi privasi, decoy-state, serangan saluran samping, analisis kunci berhingga, MDI-QKD, Twin-Field QKD, DI-QKD, CV-QKD, perangkat keras fotonik, QKD satelit, QRNG, jaringan trusted node, koeksistensi serat optik, integrasi hibrida PQC, dan standarisasi internasional. Cakupan buku ini terpisah jelas dari Buku 08 (qubit), Buku 09 (gerbang), Buku 10 (Shor/Grover), Buku 11 (koreksi kesalahan kuantum), Buku 13 (teleportasi kuantum dan entanglement swapping), Buku 14 (perangkat keras komputasi kuantum), dan Buku 15 (fisika dekoreherensi).</p>

<details>
<summary><h2>Bab 1: Krisis Kriptografi Klasik dan Landasan Distribusi Kunci Kuantum</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan perbedaan keamanan komputasional terhadap keamanan berbasis teori informasi dan merumuskan peran QKD dalam ekosistem kriptografi modern.</p>
  <details>
  <summary><h3>A. One-Time Pad dan Syarat Keamanan Sempurna Shannon</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan tiga syarat Shannon agar sandi simetris kebal terhadap penyerang dengan daya komputasi tak terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep <em>perfect secrecy</em> menggunakan entropi bersyarat dan menunjukkan hambatan distribusi kunci seukuran pesan.</p>
  <h4>Poin bahasan</h4><p>One-Time Pad (OTP); keamanan tanpa syarat (<em>information-theoretic security</em>); kebutuhan kunci acak murni satu kali pakai.</p>
  <h4>Definisi &amp; notasi</h4><p>Pesan $M$, kunci $K$, sandi $C = M \oplus K$; syarat Shannon $H(M \mid C) = H(M)$ dan $H(K) \ge H(M)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Enkripsi dilakukan melalui XOR bitwise; dekripsi memakai $M = C \oplus K$. Jika $K$ seragam acak dan tidak pernah dipakai ulang, setiap kemungkinan $M$ sama peluangnya untuk menghasilkan $C$ teramati.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pesan sepanjang $1\,\text{MB}$ ($8\times 10^6$ bit), OTP menuntut tepat $8\times 10^6$ bit kunci acak bersama. Jika satu bit kunci dipakai ulang untuk dua pesan $C_1, C_2$, maka $C_1 \oplus C_2 = M_1 \oplus M_2$ langsung membocorkan korelasi teks asli. Latihan: buktikan $H(M \mid C) = H(M)$ bila $P(K=k)=2^{-n}$.</p>
  <h4>Batas Cakupan</h4><p>Membatasi pembahasan pada OTP sebagai pemotivasi QKD; rincian algoritma simetris blok seperti AES tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan utama mengapa QKD berfokus pada <em>distribusi kunci</em> alih-alih menggantikan seluruh lapisan enkripsi. Rujukan: Bennett & Brassard (1984/2014), Theor. Comput. Sci. 560, 7–11, doi:10.1016/j.tcs.2014.05.025; Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Mengira QKD langsung mengenkripsi suara atau video tanpa kombinasi dengan OTP atau sandi simetris.</p>
  </details>
  <details>
  <summary><h3>B. Ancaman Komputasi Kuantum terhadap Kriptografi Kunci Publik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kelemahan RSA/ECC akibat algoritma Shor dari ketangguhan relatif sandi simetris terhadap algoritma Grover.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum implikasi keamanan jangka panjang (<em>harvest now, decrypt later</em>) dan membandingkan posisi QKD terhadap kriptografi pasca-kuantum (PQC).</p>
  <h4>Poin bahasan</h4><p>RSA/ECC vs AES; ancaman <em>store-now-decrypt-later</em>; perbedaan asumsi matematis PQC vs hukum fisika QKD.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemfaktoran bilangan $N$ memakan waktu sub-eksponensial klasik, namun polinomial $O((\log N)^3)$ dengan algoritma Shor; pencarian kunci simetris $2^b$ dipercepat kuadratik menjadi $O(2^{b/2})$ oleh Grover.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk keamanan setara 128-bit terhadap penyerang kuantum, gandakan panjang kunci simetris menjadi AES-256 dan gantikan pertukaran kunci asimetris dengan PQC atau QKD.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah kunci simetris 128-bit memiliki ruang $2^{128}$, pencarian Grover mereduksi kompleksitas asimptotiknya ke $2^{64}$ kueri orakel; AES-256 ($2^{256}$) masih menyisakan kompleksitas $2^{128}$. Latihan: sebutkan dua skenario ketika data sensitif berumur simpan $>20$ tahun rentan terhadap serangan perekaman saat ini.</p>
  <h4>Batas Cakupan</h4><p>Algoritma Shor dan Grover dibahas lengkap pada Buku 10; di sini hanya ditinjau dampak kriptografisnya.</p>
  <h4>Keterkaitan</h4><p>Menempatkan QKD dalam lanskap keamanan siber modern. Rujukan: Bennett & Brassard (1984/2014), Theor. Comput. Sci. 560, 7–11, doi:10.1016/j.tcs.2014.05.025; Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim bahwa komputer kuantum menghancurkan seluruh kriptografi klasik termasuk OTP dan AES-256.</p>
  </details>
  <details>
  <summary><h3>C. Dua Prinsip Fisika Pelindung QKD: Ketidakpastian dan Tidak-Mengklon</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan sifat dasar keadaan kuantum non-ortogonal ke mekanisme deteksi penyadapan aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan secara kuantitatif bahwa upaya membedakan dua keadaan non-ortogonal pasti meninggalkan gangguan terukur.</p>
  <h4>Poin bahasan</h4><p>Basis konjugat ($Z$ dan $X$); batas pembedaan Helstrom; larangan penyalinan Wootters-Zurek-Dieks.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua keadaan non-ortogonal $|0\rangle$ dan $|+\rangle$ memiliki tumpang tindih $|\langle 0|+\rangle| = 1/\sqrt{2}$; peluang salah maksimum pembedaan optimal (Helstrom) adalah $P_{\mathrm{err}} = \frac{1}{2}(1 - \sqrt{1 - |\langle\psi|\phi\rangle|^2})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena tidak ada uniter yang menggandakan $|0\rangle$ dan $|+\rangle$ serentak, penyadap (Eve) tidak dapat menyimpan salinan diam-diam lalu mengukur setelah basis diumumkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Substitusi $|\langle 0|+\rangle| = 1/\sqrt{2}$ ke batas Helstrom menghasilkan $P_{\mathrm{err}} = \frac{1}{2}(1 - 1/\sqrt{2}) \approx 0{,}1464$ (akurasi pembedaan optimal maksimal hanya $85{,}36\%$). Latihan: hitung batas Helstrom untuk dua keadaan berjarak sudut $\pi/6$ di ruang Hilbert.</p>
  <h4>Batas Cakupan</h4><p>Mekanisme formal ruang Hilbert dan blok Bloch dasar diulas di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Landasan fisika langsung bagi protokol BB84 di Bab 2. Rujukan: Bennett & Brassard (1984/2014), Theor. Comput. Sci. 560, 7–11, doi:10.1016/j.tcs.2014.05.025; Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penyadapan selalu terdeteksi bahkan jika Alice dan Bob hanya mengirim keadaan basis ortogonal $\{|0\rangle, |1\rangle\}$.</p>
  </details>
  <details>
  <summary><h3>D. Model Musuh (Alice, Bob, Eve) dan Kebutuhan Kanal Klasik Terautentikasi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan asumsi keamanan standar: kanal kuantum dikuasai penuh oleh Eve, sedangkan kanal klasik publik wajib terautentikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan ancaman <em>eavesdropping</em> pasif di kanal klasik dari serangan <em>man-in-the-middle</em> (MitM) jika autentikasi diabaikan.</p>
  <h4>Poin bahasan</h4><p>Kanal kuantum tak tepercaya; kanal klasik terautentikasi (<em>public authenticated channel</em>); MAC Wegman-Carter.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang kunci awal (PRA-berbagi) untuk autentikasi Wegman-Carter bertambah secara logaritmik terhadap ukuran pesan: $k_{\mathrm{auth}} = O(\log |M|)$ per blok.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena kunci rahasia baru yang dihasilkan QKD jauh lebih panjang daripada kunci autentikasi yang dihabiskan, QKD bekerja sebagai <em>key expansion</em> (ekspander kunci) yang berkelanjutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Apabila satu sesi QKD menghasilkan $10^5$ bit kunci aman dan mengkonsumsi $256$ bit kunci pra-berbagi untuk autentikasi pesan klasik, maka ekspansi kunci bersihnya adalah $99{,}744$ bit ($\approx 390\times$). Latihan: jelaskan mengapa tanpa autentikasi klasik, Eve dapat melakukan serangan <em>man-in-the-middle</em> penuh dan berbagi dua kunci berbeda dengan Alice serta Bob.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada model ancaman kriptografi; rincian protokol jaringan TCP/IP di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menegaskan mengapa QKD secara teknis adalah protokol ekspansi kunci, bukan distribusi dari ketiadaan rahasia awal. Rujukan: Bennett & Brassard (1984/2014), Theor. Comput. Sci. 560, 7–11, doi:10.1016/j.tcs.2014.05.025; Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim QKD tidak membutuhkan kunci rahasia awal sama sekali (<em>pre-shared secret</em>).</p>
  </details>
  <details>
  <summary><h3>E. Anatomi Umum Sistem QKD: Tahap Kuantum hingga Ekstraksi Kunci</h3></summary>
  <p><strong>Catatan:</strong> Memetakan alur lengkap lima tahap operasional dari pengiriman foton hingga pembentukan kunci akhir yang identik dan rahasia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurutkan peran <em>transmission</em>, <em>sifting</em>, <em>parameter estimation</em>, <em>error correction</em>, dan <em>privacy amplification</em>.</p>
  <h4>Poin bahasan</h4><p>Raw key $\to$ sifted key $\to$ reconciled key $\to$ secret key; parameter QBER ($Q$).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio penyaringan rata-rata pada BB84 simetris: $L_{\mathrm{sift}} \approx \frac{1}{2} L_{\mathrm{raw}}$ (sebelum kerugian kanal optik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi setiap tahap secara berurutan: hentikan protokol (<em>abort</em>) bila QBER melebihi ambang keamanan pada tahap estimasi parameter agar tak ada kunci terkompromi yang digunakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Alice mengirim $10^8$ pulsa, transmisi serat $50\,\text{km}$ ($\eta = 0{,}1$), efisiensi detektor $50\%$, dan <em>sifting</em> $50\%$, maka jumlah bit <em>sifted key</em> kira-kira $10^8 \times 0{,}1 \times 0{,}5 \times 0{,}5 = 2{,}5\times 10^6$ bit. Latihan: identifikasi tahap mana yang membutuhkan komunikasi dua arah klasik paling intensif.</p>
  <h4>Batas Cakupan</h4><p>Rincian algoritma rekonsiliasi informasi dan amplifikasi privasi dibahas mendalam di Bab 7 dan Bab 8.</p>
  <h4>Keterkaitan</h4><p>Memberikan peta jalan keseluruhan sebelum membedah BB84 secara rinci pada Bab 2. Rujukan: Bennett & Brassard (1984/2014), Theor. Comput. Sci. 560, 7–11, doi:10.1016/j.tcs.2014.05.025; Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Mengira bit <em>sifted key</em> hasil penyamaan basis sudah langsung aman dipakai sebagai kunci enkripsi OTP.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Protokol BB84: Enkoding, Pengukuran, dan Penyaringan Basis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan protokol distribusi kunci kuantum pertama dan paling banyak diimplementasikan (Bennett & Brassard, 1984) beserta variasi pengkodean fotonnya.</p>
  <details>
  <summary><h3>A. Empat Keadaan Polarisasi dan Dua Basis Konjugat BB84</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel pemetaan bit klasik ke empat keadaan polarisasi (rektilinier $Z$ dan diagonal $X$) serta aturan pembacaannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan sifat keortogonalan dalam satu basis dan ketidakpastian sempurna $50\%/50\%$ saat diukur di basis berbeda.</p>
  <h4>Poin bahasan</h4><p>Basis rektilinier $\mathcal{B}_Z = \{|H\rangle, |V\rangle\}$; basis diagonal $\mathcal{B}_X = \{|D\rangle, |A\rangle\}$; vektor $|D/A\rangle = \frac{|H\rangle \pm |V\rangle}{\sqrt{2}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang ukur silang: $|\langle H|D\rangle|^2 = |\langle H|A\rangle|^2 = |\langle V|D\rangle|^2 = |\langle V|A\rangle|^2 = \frac{1}{2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alice secara acak memilih bit $b_A \in \{0,1\}$ dan basis $a_A \in \{Z,X\}$ untuk tiap pulsa. Bob secara independen memilih basis ukur $a_B \in \{Z,X\}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi untuk $b_A=1, a_A=X$ (keadaan $|A\rangle$): jika Bob memilih $a_B=X$, ia memperoleh $|A\rangle$ ($b_B=1$) dengan peluang $100\%$; jika $a_B=Z$, ia memperoleh $|H\rangle$ ($0$) atau $|V\rangle$ ($1$) masing-masing $50\%$. Latihan: tulis tabel 4 baris pemetaan $(b_A, a_A)$ ke vektor Stokes di bola Poincaré.</p>
  <h4>Batas Cakupan</h4><p>Pengkodean non-polarisasi (<em>time-bin</em> dan fase) diulas pada Subbab 2E.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan prinsip ketidakpastian Subbab 1C ke protokol operasional. Rujukan: Bennett & Brassard (1984/2014), Theor. Comput. Sci. 560, 7–11, doi:10.1016/j.tcs.2014.05.025; Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Mengumumkan basis pilihan Alice dan Bob <em>sebelum</em> Bob selesai mengukur foton (memungkinkan Eve menyalin sempurna!).</p>
  </details>
  <details>
  <summary><h3>B. Prosedur Penyaringan Basis (Sifting) dan Bias Basis Efisien</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara Alice dan Bob membuang setengah bit mentah yang berbeda basis dan peningkatan efisiensi via bias basis Lo-Chau-Ardehali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan rasio sifting BB84 standar ($50\%$) terhadap BB84 bias basis ($p_Z \to 1$ secara asimptotik).</p>
  <h4>Poin bahasan</h4><p>Rasio sifting $p_Z^2 + p_X^2$; basis penghasil kunci ($Z$) vs basis penguji keamanan ($X$).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika basis $Z$ dipilih dengan probabilitas $p_Z$ dan basis $X$ dengan $1 - p_Z$, fraksi bit yang cocok basis adalah $p_Z^2 + (1-p_Z)^2$; mencapai $0{,}5$ saat $p_Z = 0{,}5$, dan mendekati $1$ saat $p_Z \to 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan basis $Z$ dengan probabilitas tinggi (mis. $p_Z = 0{,}9$) untuk memperbanyak kunci dan basis $X$ ($p_X = 0{,}1$) cukup untuk membatasi kesalahan fase secara statistik.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $p_Z = 0{,}9, p_X = 0{,}1$, fraksi basis cocok melonjak menjadi $0{,}9^2 + 0{,}1^2 = 0{,}82$ ($82\%$), yaitu $1{,}64\times$ lebih efisien daripada BB84 simetris $50\%$! Latihan: hitung fraksi pasangan $(X, X)$ yang masih tersedia untuk estimasi QBER fase ($0{,}01 = 1\%$).</p>
  <h4>Batas Cakupan</h4><p>Efek kunci berhingga (<em>finite-key</em>) membatasi seberapa ekstrem $p_Z$ boleh dipilih; dibahas di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Optimasi standar pada sistem QKD serat optik dan satelit berkecepatan tinggi. Rujukan: Bennett & Brassard (1984/2014), Theor. Comput. Sci. 560, 7–11, doi:10.1016/j.tcs.2014.05.025; Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Memakai bias $p_Z = 0{,}999$ pada sesi sinyal sangat pendek sehingga sampel uji basis $X$ terlalu kecil dan galat statistik meledak.</p>
  </details>
  <details>
  <summary><h3>C. Estimasi Parameter dan Kuantifikasi QBER (Quantum Bit Error Rate)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan definisi operasional QBER dan batas deteksi penyadapan aktif dari sampel uji publik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung QBER sampel, ketidakpastian binomial, serta aturan penghentian (<em>abort</em>) bila melampaui ambang batas.</p>
  <h4>Poin bahasan</h4><p>Quantum Bit Error Rate $Q = N_{\mathrm{err}} / N_{\mathrm{test}}$; galat standar $\sigma_Q = \sqrt{Q(1-Q)/N_{\mathrm{test}}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kanal tanpa Eve namun memiliki <em>dark count</em> detektor dan ketidaklurusan optik, terdapat lantai QBER intrinsik $Q_{\mathrm{opt}} + Q_{\mathrm{dc}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alice dan Bob mempublikasikan sebagian bit hasil sifting secara acak untuk mengukur $Q$ di kedua basis ($Q_Z, Q_X$); bit yang dipublikasikan wajib langsung dibuang dari kunci.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari $N_{\mathrm{test}} = 10{.}000$ bit uji ditemukan $N_{\mathrm{err}} = 300$ ketidakcocokan, sehingga $\hat{Q} = 3{,}00\%$ dengan galat standar $\sigma_Q = \sqrt{0{,}03 \times 0{,}97 / 10000} \approx 0{,}17\%$. Latihan: hitung selang kepercayaan $99\%$ ($2{,}58\sigma_Q$) dan bandingkan terhadap batas BB84 $11\%$.</p>
  <h4>Batas Cakupan</h4><p>Batas keamanan ketat berhingga (<em>Chernoff/Hoeffding</em>) dibahas di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menentukan apakah tahap rekonsiliasi dan amplifikasi privasi boleh dilanjutkan. Rujukan: Bennett & Brassard (1984/2014), Theor. Comput. Sci. 560, 7–11, doi:10.1016/j.tcs.2014.05.025; Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Tetap memasukkan bit yang sudah diumumkan selama estimasi QBER ke dalam kunci rahasia akhir.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Serangan Intercept-Resend Klasik pada BB84</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara analitis bahwa penyadapan langsung setiap foton oleh Eve tepat menghasilkan QBER $25\%$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung probabilitas kesalahan Bob bersyarat pada pilihan basis Eve yang cocok atau bertentangan dengan Alice dan Bob.</p>
  <h4>Poin bahasan</h4><p>Strategi intercept-resend (IR); fraksi pulsa disadap $\mu_{\mathrm{IR}}$; hubungan linier $Q = 0{,}25\,\mu_{\mathrm{IR}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk basis Alice dan Bob yang cocok: dengan peluang $1/2$ Eve memilih basis benar ($Q=0$); dengan peluang $1/2$ Eve memilih basis salah ($Q=1/2$). Rata-rata: $Q_{\mathrm{IR}} = \frac{1}{2}(0) + \frac{1}{2}(\frac{1}{2}) = 0{,}25 = 25\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika Eve hanya menyadap sebagian fraksi $\mu_{\mathrm{IR}}$ dari pulsa yang lewat, maka QBER yang teramati naik sebesar $\Delta Q = 0{,}25\,\mu_{\mathrm{IR}}$ dan informasi bersama Alice-Eve mencapai $I(A;E) = \frac{1}{2}\mu_{\mathrm{IR}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Agar tidak memicu QBER di atas $5\%$, strategi <em>intercept-resend</em> membatasi Eve hanya boleh menyadap maksimal $\mu_{\mathrm{IR}} = 0{,}05 / 0{,}25 = 20\%$ pulsa. Latihan: hitung QBER yang timbul bila Eve menggunakan basis antara (<em>Brezzi/Breidbart</em>) berputar $\pi/8$ terhadap basis $Z$ dan $X$.</p>
  <h4>Batas Cakupan</h4><p>Serangan koheren penuh dan kolektif yang lebih kuat dianalisis di Bab 5 dan Bab 6.</p>
  <h4>Keterkaitan</h4><p>Contoh paling intuitif tentang keterkaitan informasi Eve dan gangguan kanal Bob. Rujukan: Bennett & Brassard (1984/2014), Theor. Comput. Sci. 560, 7–11, doi:10.1016/j.tcs.2014.05.025; Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas keamanan BB84 adalah $25\%$ (sebenarnya batas asimptotik kunci rahasia positif jatuh di $\sim 11\%$, bukan $25\%$!).</p>
  </details>
  <details>
  <summary><h3>E. Realisasi Fisik BB84: Polarisasi, Time-Bin, dan Pengkodean Fase</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keunggulan operasional masing-masing derajat kebebasan foton pada serat optik komersial versus saluran udara bebas/satelit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan masalah birefrinjen serat optik terhadap polarisasi serta ketangguhan <em>time-bin</em> menggunakan interferometer tidak seimbang.</p>
  <h4>Poin bahasan</h4><p>Pengkodean polarisasi; pengkodean <em>time-bin</em> ($|e\rangle, |l\rangle, \frac{|e\rangle \pm |l\rangle}{\sqrt{2}}$); stabilisasi fase aktif.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada serat optik panjang, fluktuasi suhu dan getaran mekanis mengacak keadaan polarisasi secara terus-menerus, sehingga memerlukan kompensasi aktif atau beralih ke <em>time-bin</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih polarisasi untuk saluran <em>free-space</em>/satelit (atmosfer tidak bersifat birefrinjen kuat!) dan <em>time-bin</em> atau pengkodean fase untuk jaringan serat optik antar-kota.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan jarak tempuh pulsa dalam interferometer <em>time-bin</em> memiliki selisih waktu $\Delta t = 2\,\text{ns}$; pada indeks bias serat $n_g \approx 1{,}47$, selisih panjang serat tunda adalah $c\Delta t / n_g \approx 40{,}8\,\text{cm}$. Latihan: sebutkan kerugian dB tambahan akibat pembagi berkas pasif pada dekoder <em>time-bin</em>.</p>
  <h4>Batas Cakupan</h4><p>Komponen fotonik detektor SNSPD dan APD diulas lebih rinci di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan mengantar protokol alternatif B92, Six-State, dan E91 di Bab 3–4. Rujukan: Bennett & Brassard (1984/2014), Theor. Comput. Sci. 560, 7–11, doi:10.1016/j.tcs.2014.05.025; Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sistem polarisasi tanpa kompensasi aktif pada serat optik terkubur sepanjang puluhan kilometer.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Varian Prepare-and-Measure: B92, Six-State, dan SARG04</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah tiga modifikasi klasik atas BB84 yang bertujuan menyederhanakan perangkat keras, menaikkan ambang QBER, atau melawan serangan pemisahan jumlah foton.</p>
  <details>
  <summary><h3>A. Protokol B92 Dua Keadaan Non-Ortogonal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyederhanaan Bennett (1992) yang hanya memakai dua keadaan non-ortogonal $|0\rangle$ dan $|+\rangle$ beserta pengukuran USD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan tabel keputusan <em>unambiguous state discrimination</em> (USD) Bob dari hasil ukur di basis lawan.</p>
  <h4>Poin bahasan</h4><p>Dua keadaan $\{|\psi_0\rangle = |0\rangle, |\psi_1\rangle = |+\rangle\}$; hasil konklusif vs inkonklusif; kerentanan rugi kanal tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Bob mengukur di basis $Z$ atau $X$ secara acak: hasil $|1\rangle$ pasti berasal dari $|+\rangle$ (bit 1), hasil $|-\rangle$ pasti berasal dari $|0\rangle$ (bit 0), selain itu inkonklusif. Probabilitas konklusif optimal tanpa rugi: $P_{\mathrm{USD}} = 1 - |\langle 0|+\rangle| = 1 - 1/\sqrt{2} \approx 29{,}3\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Protokol B92 sangat sederhana secara optik (hanya 2 laser/keadaan), namun lemah terhadap kerugian kanal tinggi karena Eve bisa melakukan USD lalu hanya meneruskan foton saat ia berhasil mengetahui bitnya!</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kerugian kanal $\eta < 1 - 1/\sqrt{2} \approx 0{,}293$ (sekitar $5{,}3\,\text{dB}$ pada serat optik, atau $\sim 26{,}7\,\text{km}$), Eve dapat menyembunyikan hasil gagalnya ke dalam rugi kanal alami sehingga B92 tanpa pulsa acuan kuat menjadi tidak aman! Latihan: hitung efisiensi deteksi minimum untuk mencegah serangan USD.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup variasi B92 dengan pulsa referensi kuat (<em>strong reference pulse</em>).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kompromi kesederhanaan optik terhadap keamanan jarak jauh. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301; Bennett & Brassard (1984/2014), doi:10.1016/j.tcs.2014.05.025.</p>
  <h4>Kesalahan umum</h4><p>Mengira rasio sifting B92 adalah $50\%$ sama seperti BB84 (sebenarnya jauh lebih rendah, maksimal $25\%$ dengan pengukuran proyektif sederhana).</p>
  </details>
  <details>
  <summary><h3>B. Protokol Six-State (Enam Keadaan) dan Ketahanan QBER Lebih Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Memperluas BB84 dengan menambahkan basis sirkular $\mathcal{B}_Y = \{|R\rangle, |L\rangle\}$ untuk membatasi kebebasan penyadapan Eve.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan rasio sifting ($1/3$) terhadap kenaikan ambang QBER asimptotik ($\sim 12{,}6\%$ vs $11{,}0\%$ pada BB84).</p>
  <h4>Poin bahasan</h4><p>Tiga basis mutually unbiased $\{X, Y, Z\}$; rasio sifting $1/3$; simetri penuh terhadap semua sumbu Bloch.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang QBER asimptotik Six-State (Bruß, 1998; Scarani dkk., 2009): $Q_{\max}^{\mathrm{6-state}} \approx 12{,}6\%$ (dengan pemrosesan satu arah), lebih tinggi dari $11{,}0\%$ pada BB84.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan basis ketiga ($Y$) untuk mempersempit ruang parameter kanal Pauli $(p_X, p_Y, p_Z)$ sehingga Eve tak dapat menyembunyikan korelasi galat $Y$ di antara $X$ dan $Z$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $Q = 11{,}5\%$, laju kunci asimptotik BB84 telah jatuh ke $0$ (tidak aman!), sedangkan protokol Six-State masih menghasilkan fraksi kunci rahasia positif! Latihan: hitung kompromi laju bersih pada $Q = 2\%$ antara BB84 (sifting $1/2$) dan Six-State (sifting $1/3$).</p>
  <h4>Batas Cakupan</h4><p>Analisis berfokus pada protokol satu-arah; <em>two-way preprocessing</em> menaikkan ambang lebih tinggi lagi.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan peran <em>mutually unbiased bases</em> (MUB) dalam mengkarakterisasi kanal Eve. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301; Bennett & Brassard (1984/2014), doi:10.1016/j.tcs.2014.05.025.</p>
  <h4>Kesalahan umum</h4><p>Menganggap peningkatan ambang QBER Six-State otomatis membuatnya lebih cepat di setiap jarak serat optik (pada $Q$ rendah, sifting $1/3$ justru lebih lambat dari BB84).</p>
  </details>
  <details>
  <summary><h3>C. Protokol SARG04 terhadap Serangan Photon-Number Splitting (PNS)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan cara mengubah aturan pengumuman klasik BB84—tanpa mengubah perangkat keras optik—agar tetap tahan terhadap pulsa multi-foton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pengumuman pasangan dua keadaan non-ortogonal $\{|\psi_{\mathrm{sent}}\rangle, |\psi_{\mathrm{other}}\rangle\}$ sebagai pengganti pengumuman basis.</p>
  <h4>Poin bahasan</h4><p>Serangan PNS; ketidakmungkinan Eve membedakan dua keadaan non-ortogonal walau memegang 2 foton identik; rasio sifting $1/4$.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang Eve membedakan dua salinan keadaan non-ortogonal $\{|0\rangle^{\otimes 2}, |+\rangle^{\otimes 2}\}$ memiliki tumpang tindih $|\langle 0|+\rangle|^2 = 1/2$, sehingga ia tetap menyisakan galat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alat optik identik dengan BB84; pada tahap sifting, Alice mengumumkan sepasang keadaan tak ortogonal yang memuat keadaan asli, lalu Bob menerima bit hanya jika pengukurannya menyingkirkan salah satu pasangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung rasio sifting SARG04 ideal (tanpa rugi): dengan peluang $1/2$ basis Bob tidak cocok dengan keadaan terkirim dan $1/2$ dari itu menyingkirkan keadaan pengalih, sehingga rasio sifting menjadi $1/4$ ($25\%$). Latihan: bandingkan laju skala jarak SARG04 ($R \propto \eta^{3/2}$) terhadap BB84 tanpa decoy ($R \propto \eta^2$).</p>
  <h4>Batas Cakupan</h4><p>Dalam praktik modern, metode <em>decoy-state</em> (Bab 9) jauh mengungguli SARG04 dalam laju kunci dan jarak.</p>
  <h4>Keterkaitan</h4><p>Menjembatani kerentanan laser lemah (WCP) menuju teori <em>decoy state</em> Bab 9. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301; Bennett & Brassard (1984/2014), doi:10.1016/j.tcs.2014.05.025.</p>
  <h4>Kesalahan umum</h4><p>Mengira SARG04 sepenuhnya kebal terhadap serangan PNS pada 3 atau lebih foton dalam satu pulsa.</p>
  </details>
  <details>
  <summary><h3>D. Protokol Differential Phase Shift (DPS) dan Coherent One-Way (COW)</h3></summary>
  <p><strong>Catatan:</strong> Meninjau protokol <em>distributed-phase-reference</em> yang dirancang khusus untuk kesederhanaan implementasi serat optik berkecepatan GHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan enkoding selisih fase antar pulsa berurutan (DPS) terhadap enkoding blok pulsa kosong/terisi (COW).</p>
  <h4>Poin bahasan</h4><p>Pulsa koheren lemah beruntun; <em>monitoring line</em> interferometer; ketahanan terhadap PNS akibat keterkaitan fase antar pulsa.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada DPS, satu bit disandikan pada beda fase $\Delta\phi \in \{0, \pi\}$ antara dua pulsa berdekatan dalam kereta pulsa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan laju pengulangan tinggi ($\ge 1\,\text{GHz}$) dengan pemantauan interferometrik untuk mendeteksi gangguan koherensi dari penyadap.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada laju pengulangan $1\,\text{GHz}$ dan transmisi serat $50\,\text{km}$ ($\eta = 0{,}1$), daya terima pulsa masih berada di orde $10^7\text{--}10^8$ sinyal/detik (sebelum efisiensi detektor). Latihan: sebutkan perbedaan utama status bukti keamanan <em>composable</em> COW/DPS dibanding BB84 decoy-state.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pengantar arsitektural; bukti keamanan asimptotik ketat DPS/COW di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Memperluas wawasan ke protokol komersial jaringan metro. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301; Bennett & Brassard (1984/2014), doi:10.1016/j.tcs.2014.05.025.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua protokol komersial serat memiliki tingkat kematangan bukti keamanan <em>finite-key</em> yang identik dengan decoy-state BB84.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Perbandingan Protokol Prepare-and-Measure</h3></summary>
  <p><strong>Catatan:</strong> Merangkum efisiensi sifting, kebutuhan optik, ambang QBER, dan ketahanan terhadap multi-foton dari lima protokol utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun kriteria pemilihan protokol berdasarkan jenis kanal (serat vs satelit) dan ketersediaan modulator.</p>
  <h4>Poin bahasan</h4><p>Rasio sifting; kompleksitas sumber/detektor; ketahanan PNS; ambang QBER asimptotik.</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan sifting ideal: BB84 ($1/2$, bias $\to 1$), Six-State ($1/3$), B92 ($\approx 0{,}25$ proyektif), SARG04 ($1/4$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih BB84 + <em>decoy state</em> sebagai standar industri serbaguna; pertimbangkan Six-State bila derau kanal tinggi tetapi kebutuhan laju moderat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada skenario QBER kanal intrinsik $Q = 4\%$ dan laju pulsa $100\,\text{MHz}$, hitung perkiraan <em>sifted rate</em> BB84 simetris ($50\,\text{Mbps}$ ideal tanpa rugi) dibanding Six-State ($33{,}3\,\text{Mbps}$ ideal) dan SARG04 ($25\,\text{Mbps}$ ideal). Latihan: tambahkan efek efisiensi transmisi $\eta = 10^{-2}$ ($100\,\text{km}$).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini belum memasukkan protokol berbasis keterbelitan (Bab 4) atau MDI/TF-QKD (Bab 12–13).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dan mengantar revolusi keterbelitan Artur Ekert di Bab 4. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301; Bennett & Brassard (1984/2014), doi:10.1016/j.tcs.2014.05.025.</p>
  <h4>Kesalahan umum</h4><p>Memilih protokol hanya berdasarkan ambang QBER tertinggi tanpa memperhatikan laju kunci bersih dan kematangan bukti keamanan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Protokol E91 (Ekert) dan Pengujian Ketaksamaan Bell untuk Keamanan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan distribusi kunci berbasis keterbelitan (Ekert, 1991) yang mengubah pengujian non-lokalitas CHSH menjadi pendeteksi penyadapan fundamental.</p>
  <details>
  <summary><h3>A. Sumber Pasangan Singlet EPR dan Korelasi Antisimetris</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan keadaan singlet $|\Psi^-\rangle$ dan membuktikan sifat invariansi rotasinya di seluruh sumbu Bloch.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung fungsi korelasi $E(\hat{a}, \hat{b}) = -\hat{a}\cdot\hat{b}$ saat Alice dan Bob mengukur di arah sejajar maupun bersudut.</p>
  <h4>Poin bahasan</h4><p>Keadaan singlet $|\Psi^-\rangle = \frac{|01\rangle - |10\rangle}{\sqrt{2}}$; operator spin $\hat{a}\cdot\vec{\sigma}$; nilai harap korelasi $E(\hat{a},\hat{b})$.</p>
  <h4>Definisi &amp; notasi</h4><p>$E(\hat{a}, \hat{b}) = \langle\Psi^-|(\hat{a}\cdot\vec{\sigma}) \otimes (\hat{b}\cdot\vec{\sigma})|\Psi^-\rangle = -\hat{a}\cdot\hat{b} = -\cos\theta_{ab}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika Alice dan Bob memilih arah pengukur yang sama ($\theta_{ab} = 0$), hasil mereka selalu berlawanan sempurna ($E = -1$); Bob membalik bitnya untuk mendapatkan kunci identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sudut $\theta_{ab} = \pi/4$ ($45^\circ$), korelasinya bernilai $E = -\cos(\pi/4) = -1/\sqrt{2} \approx -0{,}7071$. Latihan: buktikan $|\Psi^-\rangle$ tetap berbentuk $|\Psi^-\rangle$ di bawah transformasi rotasi global $U \otimes U$ untuk setiap $U \in SU(2)$.</p>
  <h4>Batas Cakupan</h4><p>Sumber foton SPDC secara fisik dirujuk ke Buku 14 dan Buku 13.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan alat hitung eksak bagi uji CHSH pada Subbab 4B. Rujukan: Ekert (1991), Phys. Rev. Lett. 67, 661, doi:10.1103/PhysRevLett.67.661; Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Menganggap korelasi antisimetris ini dapat dipakai mengirim pesan lebih cepat dari cahaya (<em>no-signaling theorem</em>).</p>
  </details>
  <details>
  <summary><h3>B. Protokol E91 dan Pemantauan Pelanggaran CHSH ($S > 2$)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pemilihan tiga sudut ukur masing-masing di Alice dan Bob untuk sekaligus mengekstrak kunci dan menghitung parameter Bell $S$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan pasangan sudut kunci ($a_2=b_1$, $a_3=b_2$) dan kuartet sudut uji CHSH ($a_1, a_3$ terhadap $b_1, b_3$).</p>
  <h4>Poin bahasan</h4><p>Ketaksamaan CHSH $|S| \le 2$ (lokal realis); nilai maksimum Tsirelson $S_{\max} = 2\sqrt{2} \approx 2{,}8284$.</p>
  <h4>Definisi &amp; notasi</h4><p>$S = E(a_1, b_1) - E(a_1, b_3) + E(a_3, b_1) + E(a_3, b_3)$. Sudut optimal: $a_1=0, a_2=\pi/4, a_3=\pi/2$; $b_1=\pi/4, b_2=\pi/2, b_3=3\pi/4$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketika $|S| = 2\sqrt{2}$, monogami keterbelitan menjamin pasangan Alice-Bob berada dalam keadaan singlet murni sehingga tak mungkin berkorelasi dengan Eve.</p>
  <h4>Contoh &amp; latihan</h4><p>Substitusikan keempat korelasi pada sudut optimal: $E(a_1,b_1) = -1/\sqrt{2}$, $E(a_1,b_3) = +1/\sqrt{2}$, $E(a_3,b_1) = -1/\sqrt{2}$, $E(a_3,b_3) = -1/\sqrt{2}$, menghasilkan $|S| = |-4/\sqrt{2}| = 2\sqrt{2} \approx 2{,}8284$. Latihan: hitung nilai $S$ apabila kanal terkena derau depolarisasi visibilitas $V = 0{,}85$ ($S = 0{,}85 \times 2\sqrt{2} = 2{,}404 > 2$).</p>
  <h4>Batas Cakupan</h4><p>Penggunaan ketaksamaan Bell tanpa celah (<em>loophole-free</em>) untuk DI-QKD dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Koneksi monumental antara fondasi fisika kuantum dan keamanan kriptografi. Rujukan: Ekert (1991), Phys. Rev. Lett. 67, 661, doi:10.1103/PhysRevLett.67.661; Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap nilai $S > 2$ otomatis cukup untuk laju kunci positif tanpa memperhitungkan efisiensi deteksi dan QBER kunci.</p>
  </details>
  <details>
  <summary><h3>C. Ekuivalensi Kriptografis antara E91/BBM92 dan BB84</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa sumber entanglement tepercaya yang diukur di dua basis konjugat (BBM92) secara keamanan setara dengan BB84.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan argumen <em>purification</em>: pengukuran pertama Alice memproyeksikan foton Bob secara instan ke salah satu dari 4 keadaan BB84.</p>
  <h4>Poin bahasan</h4><p>Protokol BBM92 (Bennett-Brassard-Mermin, 1992); reduksi keamanan <em>entanglement-based</em> ke <em>prepare-and-measure</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika Alice mengukur pasangan $|\Phi^+\rangle = \frac{|00\rangle+|11\rangle}{\sqrt{2}}$ di basis $Z$, ia mendapatkan $0/1$ acak dan mempersiapkan $|0\rangle/|1\rangle$ di Bob; di basis $X$, ia mempersiapkan $|+\rangle/|-\rangle$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena Eve tidak bisa membedakan apakah Alice mengukur pasangan EPR lebih dulu atau mempersiapkan keadaan BB84 langsung, batas keamanan keduanya identik!</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sumber EPR sempurna, BBM92 tidak membutuhkan RNG terpisah untuk memilih bit Alice (diperoleh alami dari hasil ukur acak!), tetapi masih membutuhkan RNG untuk memilih basis. Latihan: jelaskan keunggulan praktis BBM92 saat sumber EPR diletakkan di tengah antara Alice dan Bob (tahan terhadap serangan <em>source power</em> tertentu).</p>
  <h4>Batas Cakupan</h4><p>Bukti formal Shor-Preskill yang memanfaatkan reduksi ini diselesaikan penuh pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Memungkinkan penerapan seluruh teorema bukti BB84 untuk menganalisis sistem satelit EPR. Rujukan: Ekert (1991), Phys. Rev. Lett. 67, 661, doi:10.1103/PhysRevLett.67.661; Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Mengira menempatkan sumber EPR di node tak tepercaya menghancurkan keamanan BBM92 (asalkan uji korelasi/Bell dilakukan secara benar).</p>
  </details>
  <details>
  <summary><h3>D. Monogami Keterbelitan dan Ketidakmampuan Eve Menyadap</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan prinsip bahwa korelasi kuantum maksimal bersifat eksklusif: jika Alice dan Bob terbelit maksimal, Eve pasti terfaktorisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan ketaksamaan Coffman-Kundu-Wootters atau batas entropi untuk menghubungkan pelanggaran Bell $S$ dengan batas informasi Eve.</p>
  <h4>Poin bahasan</h4><p>Monogami keterbelitan; keadaan produk $\rho_{ABE} = |\Psi^-\rangle\langle\Psi^-|_{AB} \otimes \rho_E$; batas informasi Holevo $\chi(B;E)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada protokol berbasis Bell, batas atas informasi Holevo Eve adalah $\chi(B;E) \le h_2\left(\frac{1 + \sqrt{(S/2)^2 - 1}}{2}\right)$, yang tepat bernilai $0$ saat $S = 2\sqrt{2}$!</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $\chi$ secara monoton turun terhadap $S$: begitu $S$ merosot mendekati batas klasik $2$, informasi potensial Eve membengkak ke $1$ bit penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung batas $\chi$ saat $S = 2{,}5$: $\sqrt{(1{,}25)^2 - 1} = \sqrt{0{,}5625} = 0{,}75$, argumen $(1+0{,}75)/2 = 0{,}875$, sehingga $\chi \le h_2(0{,}875) \approx 0{,}5436$ bit! Latihan: hitung nilai $\chi$ saat $S = 2{,}80$.</p>
  <h4>Batas Cakupan</h4><p>Formula batas Holevo tersebut berlaku dalam kerangka asimptotik serangan kolektif DI-QKD (Acín dkk., 2007).</p>
  <h4>Keterkaitan</h4><p>Memberikan bukti kuantitatif langsung mengapa pelanggaran Bell menjamin kerahasiaan. Rujukan: Ekert (1991), Phys. Rev. Lett. 67, 661, doi:10.1103/PhysRevLett.67.661; Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Menganggap monogami berarti korelasi klasik biasa juga tidak bisa dibagikan ke pihak ketiga.</p>
  </details>
  <details>
  <summary><h3>E. Keunggulan dan Kendala Eksperimental QKD Berbasis Keterbelitan</h3></summary>
  <p><strong>Catatan:</strong> Menimbang keuntungan bebas-RNG sumber dan ketahanan atas sumber tak tepercaya melawan laju pembangkitan pasangan EPR yang lebih rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kebutuhan efisiensi koinsidensi $\eta_A \eta_B$ pada sistem EPR terhadap $\eta$ pada BB84 satu arah.</p>
  <h4>Poin bahasan</h4><p>Probabilitas koinsidensi $\propto \eta_A \eta_B$; <em>visibility</em> interferensi $V$; laju pasangan foton SPDC.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika sumber EPR diletakkan di tengah (jarak $L/2$ ke masing-masing pihak), transmisi total adalah $10^{-\alpha(L/2)/10} \times 10^{-\alpha(L/2)/10} = 10^{-\alpha L/10} = \eta$ (sama seperti tautan langsung $L$!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Manfaatkan penempatan sumber di tengah untuk membagi jarak dan mengoptimalkan rasio <em>signal-to-noise</em> terhadap <em>dark count</em> detektor di kedua ujung.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada satelit Micius (2017–2020), distribusi pasangan terbelit ke dua stasiun bumi berjarak $1{.}200\,\text{km}$ di darat tetap berhasil melewati ambang pelanggaran Bell karena pelemahan utama hanya terjadi di lapisan atmosfer tipis ($10\text{--}15\,\text{km}$), bukan sepanjang $1{.}200\,\text{km}$ serat! Latihan: bandingkan redaman $1{.}200\,\text{km}$ serat optik ($240\,\text{dB}$) dengan tautan ruang bebas.</p>
  <h4>Batas Cakupan</h4><p>Detail implementasi satelit dibahas khusus di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dan mengantar analisis hierarki serangan Eve pada Bab 5. Rujukan: Ekert (1991), Phys. Rev. Lett. 67, 661, doi:10.1103/PhysRevLett.67.661; Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Mengira sumber EPR selalu melipatgandakan laju jarak efektif dua kali lipat dibanding serat langsung (sebenarnya masih berskala linear $O(\eta)$, berbeda dari TF-QKD!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Hierarki Serangan Penyadap: Individual, Kolektif, dan Koheren</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengklasifikasikan seluruh strategi penyadapan yang diizinkan oleh hukum mekanika kuantum dan batas keamanan informasi yang sesuai.</p>
  <details>
  <summary><h3>A. Serangan Individual dan Mesin Kloning Kuantum Optimal</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kasus ketika Eve memasang ancilla independen pada setiap pulsa foton lalu mengukurnya secara terpisah satu per satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung trade-off gangguan QBER vs perolehan informasi Shannon Eve $I(A;E)$ pada kloner optimal BB84.</p>
  <h4>Poin bahasan</h4><p>Serangan individual; kloner asimetris universal; informasi bersama Shannon $I(A;E)$ dan $I(A;B)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut teorema Csiszár-Körner (1978), kunci rahasia satu-arah ada jika $I(A;B) > I(A;E)$; pada serangan individual BB84 optimal, ambangnya jatuh di $Q_{\max}^{\mathrm{ind}} = \frac{1 - 1/\sqrt{2}}{2} \approx 14{,}64\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Eve berinteraksi satu per satu dengan tiap foton dan langsung melakukan pengukuran pada ancilla-nya sebelum tahap pemrosesan klasik lanjutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $Q = 10\%$, $I(A;B) = 1 - h_2(0{,}10) = 0{,}5310$, sedangkan batas optimal informasi Shannon Eve di serangan individual lebih rendah sehingga masih menghasilkan kunci aman. Latihan: bandingkan batas $14{,}64\%$ ini dengan batas serangan kolektif/koheren $11{,}0\%$!</p>
  <h4>Batas Cakupan</h4><p>Asumsi serangan individual tidak memadai untuk klaim keamanan tanpa syarat modern.</p>
  <h4>Keterkaitan</h4><p>Menjadi anak tangga pertama menuju analisis serangan kolektif dan koheren. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301; Tomamichel et al. (2012), Nature Commun. 3, 634, doi:10.1038/ncomms1631.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan batas ambang $14{,}64\%$ untuk menilai sistem QKD komersial tanpa menyadari serangan kolektif lebih kuat.</p>
  </details>
  <details>
  <summary><h3>B. Serangan Kolektif dan Batas Informasi Holevo</h3></summary>
  <p><strong>Catatan:</strong> Memperkuat Eve: ia berinteraksi i.i.d. pada tiap sinyal namun menyimpan semua ancilla dalam memori kuantum untuk diukur bersama sesudah komunikasi klasik selesai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus Devetak-Winter untuk menurunkan laju kunci rahasia asimptotik $r = I(A;B) - \chi(A;E)$.</p>
  <h4>Poin bahasan</h4><p>Memori kuantum Eve; kuantitas Holevo $\chi(A;E) = S(\rho_E) - \sum_a p_a S(\rho_E^a)$; batas Devetak-Winter.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk BB84 simetris dengan QBER $Q_Z = Q_X = Q$, batas Holevo tepat bernilai $\chi(A;E) = h_2(Q)$, sehingga laju kunci Devetak-Winter menjadi $r = 1 - h_2(Q) - h_2(Q) = 1 - 2h_2(Q)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan $1 - 2h_2(Q) = 0 \implies h_2(Q) = 0{,}5 \implies Q_{\max} \approx 11{,}003\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Evaluasi numerik Python: $Q=1\% \to r=0{,}8384$; $Q=3\% \to r=0{,}6112$; $Q=5\% \to r=0{,}4272$; $Q=8\% \to r=0{,}1956$; $Q=11\% \to r=0{,}0002$. Latihan: hitung QBER maksimum bila efisiensi koreksi kesalahan praktis memakai $f = 1{,}16$ sehingga $r = 1 - 2{,}16\,h_2(Q)$ (hasilnya jatuh di sekitar $Q \approx 9{,}8\%$).</p>
  <h4>Batas Cakupan</h4><p>Memakai asumsi <em>independent and identically distributed</em> (i.i.d.) untuk interaksi kanal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas Devetak-Winter ke bukti Shor-Preskill Bab 6. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301; Tomamichel et al. (2012), Nature Commun. 3, 634, doi:10.1038/ncomms1631.</p>
  <h4>Kesalahan umum</h4><p>Mengganti kuantitas Holevo $\chi(A;E)$ dengan informasi Shannon biasa $I(A;E)$ sehingga melebih-lebihkan laju kunci.</p>
  </details>
  <details>
  <summary><h3>C. Serangan Koheren (Umum) Tanpa Asumsi Independensi</h3></summary>
  <p><strong>Catatan:</strong> Menghapus seluruh batasan pada Eve: ia menerapkan satu uniter global raksasa pada seluruh $N$ pulsa foton sekaligus dan menyimpan memori kuantum raksasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana teorema de Finetti kuantum dan <em>entropic uncertainty relation</em> mereduksi keamanan serangan koheren ke kasus lebih sederhana.</p>
  <h4>Poin bahasan</h4><p>Uniter global $U_{SE}$; teorema <em>post-selection</em> (Christandl-König-Renner); <em>entropic uncertainty relations</em> (EUR).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk protokol permutasi-simetris seperti BB84, keamanan terhadap serangan kolektif dapat diangkat menjadi keamanan koheren penuh dengan biaya penalti kunci berhingga yang kecil ($O(\log N)$ dalam pendekatan EUR!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kerangka <em>composable security</em> untuk memastikan kunci QKD tetap aman meskipun digunakan langsung di dalam aplikasi kriptografi kompleks lainnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan pendekatan Tomamichel dkk. (<em>Nature Communications</em>, 2012), batas keamanan koheren diperoleh langsung dari entropi min-dan-maks berhalus $H_{\min}^\epsilon(Z \mid E) + H_{\max}^\epsilon(X \mid B) \ge n q$, tanpa memerlukan teorema de Finetti yang mahal secara sampel! Latihan: jelaskan arti fisik dari parameter kualitas persiapan $q = -\log_2 c$ ($q=1$ untuk basis $Z, X$ BB84).</p>
  <h4>Batas Cakupan</h4><p>Bukti formal EUR di luar lingkup bab ini; penerapan rumus berhingga diulas pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Puncak standar keamanan dalam teori informasi kuantum. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301; Tomamichel et al. (2012), Nature Commun. 3, 634, doi:10.1038/ncomms1631.</p>
  <h4>Kesalahan umum</h4><p>Menganggap serangan koheren dapat dikalahkan hanya dengan mengacak urutan bit secara manual tanpa kerangka keamanan terkomposisi.</p>
  </details>
  <details>
  <summary><h3>D. Koreksi Kesalahan Asimetris: Memisahkan $Q_Z$ dan $Q_X$</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran terpisah galat bit ($Q_Z$, kebocoran rekonsiliasi) dan galat fase ($Q_X$, informasi Eve) dalam rumus laju kunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan formula $r = 1 - f\,h_2(Q_Z) - h_2(Q_X)$ pada protokol BB84 bias basis.</p>
  <h4>Poin bahasan</h4><p>Galat bit $Q_Z$; galat fase $Q_X$; efisiensi rekonsiliasi $f \ge 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>$r_{\mathrm{BB84}} = \max\{0,\; 1 - f\,h_2(Q_Z) - h_2(Q_X)\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat memilih bias basis ($Z$ untuk kunci, $X$ untuk uji), tetap ukur keduanya terpisah agar tak terjadi bias estimasi pada saluran asimetris.</p>
  <h4>Contoh &amp; latihan</h4><p>Apabila $Q_Z = 2\%$ ($h_2=0{,}1414$), $Q_X = 6\%$ ($h_2=0{,}3274$), dan $f = 1{,}16$, maka $r = 1 - 1{,}16(0{,}1414) - 0{,}3274 \approx 0{,}5086$. Latihan: hitung nilai $r$ jika $Q_Z$ dan $Q_X$ ditukar ($Q_Z=6\%, Q_X=2\%$).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan seluruh pulsa adalah foton tunggal; adaptasi multi-foton (GLLP) ada di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan pemahaman terhadap koreksi dua lapis Shor-Preskill di Bab 6. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301; Tomamichel et al. (2012), Nature Commun. 3, 634, doi:10.1038/ncomms1631.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan faktor inefisiensi rekonsiliasi $f$ ke suku galat fase $Q_X$ padahal $f$ hanya memengaruhi biaya komunikasi publik koreksi $Q_Z$.</p>
  </details>
  <details>
  <summary><h3>E. Keamanan Terkomposisi (Composable Security) dan Parameter Kegagalan $\varepsilon$</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan makna metrik jarak jejak $\varepsilon$-aman agar kunci QKD dapat disusun aman bersama OTP atau sistem autentikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecah anggaran kegagalan total $\varepsilon_{\mathrm{tot}} = \varepsilon_{\mathrm{cor}} + \varepsilon_{\mathrm{sec}}$ menjadi syarat korektibilitas dan kerahasiaan.</p>
  <h4>Poin bahasan</h4><p>Jarak jejak (<em>trace distance</em>) $\frac{1}{2}\|\rho_{K_A E} - \tau_{K_A} \otimes \rho_E\|_1 \le \varepsilon_{\mathrm{sec}}$; korektibilitas $\Pr[K_A \neq K_B] \le \varepsilon_{\mathrm{cor}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat aditif keamanan terkomposisi: menggabungkan $m$ modul $\varepsilon_i$-aman menghasilkan sistem yang aman dengan parameter total $\le \sum_{i=1}^m \varepsilon_i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan target operasional tipikal (mis. $\varepsilon_{\mathrm{cor}} = 10^{-10}$, $\varepsilon_{\mathrm{sec}} = 10^{-10}$) jauh sebelum sesi QKD dimulai agar tak ada penyesuaian pasca-eksperimen.</p>
  <h4>Contoh &amp; latihan</h4><p>Arti operasional $\varepsilon = 10^{-10}$ adalah bahwa secara matematis tidak ada pengujian atau penyerang mana pun yang dapat membedakan kunci nyata dari kunci ideal acak sempurna dengan peluang lebih besar dari $10^{-10}$. Latihan: sebutkan bahaya definisi keamanan lama berbasis informasi bersama $I(A;E)$ saja (<em>key locking effect</em>).</p>
  <h4>Batas Cakupan</h4><p>Penerapan eksplisit ke kunci panjang terbatas dibahas pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan membuka pembuktian elegan Shor-Preskill pada Bab 6. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301; Tomamichel et al. (2012), Nature Commun. 3, 634, doi:10.1038/ncomms1631.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan $\varepsilon_{\mathrm{sec}} = 10^{-10}$ sebagai peluang bahwa seluruh kunci bocor dengan pasti (sebenarnya ini batas atas jarak pembedaan rata-rata).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Bukti Keamanan Shor-Preskill melalui Kode Koreksi CSS</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan salah satu jembatan terindah dalam fisika informasi: menurunkan keamanan BB84 murni dari distilasi keterbelitan Lo-Chau dan sifat kode CSS.</p>
  <details>
  <summary><h3>A. Protokol Distilasi Keterbelitan Lo-Chau (1999)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep mengonversi pasangan EPR bising menjadi pasangan Bell murni menggunakan komputer kuantum sebelum diukur menjadi kunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan mengapa fidelitas tinggi terhadap $|\Phi^+\rangle^{\otimes m}$ menjamin pemisahan tensor sempurna dari memori Eve.</p>
  <h4>Poin bahasan</h4><p>Pemurnian keterbelitan (<em>entanglement distillation</em>); pasangan $|\Phi^+\rangle$; kondisi aman ideal tanpa kebocoran.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $m$ pasangan akhir memiliki fidelitas $\langle\Phi^+^{\otimes m}|\rho_{AB}|\Phi^+^{\otimes m}\rangle \ge 1 - \delta$, maka Eve terdekorrelasi hingga galat jarak jejak $O(\sqrt{\delta})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Meskipun tidak praktis (menuntut komputer kuantum toleran galat di kedua sisi Alice-Bob), Lo-Chau menjadi batu loncatan teoretis menuju bukti BB84.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada laju galat bit dan fase $Q$, kapasitas distilasi satu arah ideal menuju batas $1 - 2h_2(Q)$ seiring $n \to \infty$. Latihan: identifikasi alasan mengapa Alice dan Bob tak perlu memiliki memori kuantum bila koreksi hanya dilakukan dengan kode CSS.</p>
  <h4>Batas Cakupan</h4><p>Detail teori kode kuantum CSS dirujuk penuh ke Buku 11.</p>
  <h4>Keterkaitan</h4><p>Langkah pertama dari tiga langkah reduksi Shor-Preskill (2000). Rujukan: Shor & Preskill (2000), Phys. Rev. Lett. 85, 441, doi:10.1103/PhysRevLett.85.441; Scarani et al. (2009), doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Mengira implementasi komersial BB84 memerlukan komputer kuantum untuk menjalankan protokol Lo-Chau.</p>
  </details>
  <details>
  <summary><h3>B. Pemanfaatan Kode CSS untuk Menghapus Kebutuhan Komputer Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika pemurnian memakai kode CSS $(C_1, C_2)$, pengukuran sindrom $Z$ dan $X$ dapat ditukar ke tahap pasca-pengukuran klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan pemisahan bersih antara koreksi galat bit ($C_1$, dijalankan nyata) dan koreksi galat fase ($C_2^\perp$, tidak perlu dijalankan!).</p>
  <h4>Poin bahasan</h4><p>Kode CSS $[[n, k_1-k_2, d]]$; laju $r = \frac{k_1 - k_2}{n} = 1 - h_2(Q_Z) - h_2(Q_X)$; ketidaktergantungan hasil akhir pada koreksi fase.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena hasil pengukuran akhir pada basis $Z$ tidak terpengaruh oleh penerapan gerbang $Z$ (galat fase hanya membalik fase relatif, bukan bit!), Alice dan Bob tidak perlu melakukan koreksi fase sama sekali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah reduksi: (1) mulai dari Lo-Chau berbasis CSS; (2) ukur bit lebih dulu di basis $Z$; (3) ganti koreksi bit kuantum dengan koreksi klasik $H_1 s$; (4) ganti proyeksi koset $C_2$ dengan <em>privacy amplification</em> klasik.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan kode klasik acak (batas Gilbert-Varshamov), dibutuhkan rasio cek $m_1/n \ge h_2(Q_Z)$ untuk koreksi bit dan $m_2/n \ge h_2(Q_X)$ untuk mengeliminasi galat fase, menyisakan laju bersih $1 - h_2(Q_Z) - h_2(Q_X)$! Latihan: substitusikan $Q_Z = Q_X = 0{,}05$ dan verifikasi $r = 0{,}4272$.</p>
  <h4>Batas Cakupan</h4><p>Penjabaran formal pembuktian Gilbert-Varshamov di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan erat Buku 11 (QEC) dengan Buku 12 (QKD). Rujukan: Shor & Preskill (2000), Phys. Rev. Lett. 85, 441, doi:10.1103/PhysRevLett.85.441; Scarani et al. (2009), doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Mengira <em>privacy amplification</em> benar-benar menghapus galat fase secara fisik (sebenarnya ia memperpendek kunci untuk menghapus informasi Eve tentang paritas fase!).</p>
  </details>
  <details>
  <summary><h3>C. Penurunan Batas Ambang Asimptotik BB84 ($\sim 11{,}0\%$)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan persamaan batas kunci positif dan memverifikasi makna fisik mengapa ambang jatuh tepat pada $h_2(Q) = 1/2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan kurva $r(Q)$ dari $Q=0$ hingga $Q=0{,}11003$ dan mengidentifikasi dampak praktis $f > 1$.</p>
  <h4>Poin bahasan</h4><p>Entropi biner $h_2(Q) = -Q\log_2 Q - (1-Q)\log_2(1-Q)$; titik nol $Q_{\max} \approx 0{,}110028$.</p>
  <h4>Definisi &amp; notasi</h4><p>$1 - 2h_2(Q) = 0 \iff h_2(Q) = 0{,}5 \iff Q \approx 0{,}1100278$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan batas ini sebagai uji kewarasan pertama pada setiap klaim eksperimen BB84: bila QBER mendekati $11\%$, laju kunci merosot tajam menuju nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $Q = 10{,}5\%$, $h_2(0{,}105) = 0{,}4847$, sehingga $r = 1 - 2(0{,}4847) = 0{,}0306$ (hanya $3\%$ dari <em>sifted key</em>!). Jika $Q$ naik sedikit menjadi $11{,}1\%$, $r = 0$. Latihan: hitung QBER maksimum bila $f = 1{,}20$ ($h_2(Q) = 1/2{,}20 \approx 0{,}4545 \implies Q \approx 9{,}56\%$).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada rezim sinyal foton tunggal murni dan panjang blok asimptotik ($N \to \infty$).</p>
  <h4>Keterkaitan</h4><p>Acuan wajib untuk memahami pemangkasan laju pada <em>decoy state</em> (Bab 9) dan <em>finite-key</em> (Bab 11). Rujukan: Shor & Preskill (2000), Phys. Rev. Lett. 85, 441, doi:10.1103/PhysRevLett.85.441; Scarani et al. (2009), doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Menganggap laju kunci turun secara linier dari $1$ di $Q=0$ ke $0$ di $Q=11\%$ (sebenarnya sangat cekung di dekat $Q=0$!).</p>
  </details>
  <details>
  <summary><h3>D. Perluasan ke Pemrosesan Klasik Dua Arah (Advantage Distillation)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana komunikasi klasik dua arah (seperti B-step / pengelompokan paritas) mampu meningkatkan ambang BB84 di atas $11\%$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan mekanisme menyaring pasangan bit yang memiliki kecocokan paritas agar korelasi Eve jatuh lebih cepat daripada korelasi Bob.</p>
  <h4>Poin bahasan</h4><p>Advantage distillation; <em>B-step</em> (Gottesman-Lo, 2003); kenaikan ambang BB84 hingga $\sim 20\%$ (dengan komunikasi dua arah penuh).</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam satu putaran penyaringan blok 2-bit, Alice dan Bob mengirim XOR $b_1 \oplus b_2$ lalu mempertahankan bit pertama hanya jika XOR mereka cocok; peluang kesalahan efektif turun menjadi $Q' = \frac{Q^2}{Q^2 + (1-Q)^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <em>advantage distillation</em> hanya di rezim QBER sangat tinggi ($10\% < Q < 20\%$); di rezim QBER rendah ($<5\%$), metode satu arah selalu menghasilkan laju kunci jauh lebih tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $Q = 0{,}15$, satu langkah B-step menurunkan galat bit menjadi $Q' = \frac{0{,}0225}{0{,}0225 + 0{,}7225} \approx 0{,}0302$ ($3{,}02\%$), sambil memangkas jumlah bit sedikit di atas separuhnya! Latihan: evaluasi kapan efek pengurangan bit mulai menguntungkan dibanding kehilangan akibat $f\,h_2(Q)$.</p>
  <h4>Batas Cakupan</h4><p>Analisis detail <em>noisy preprocessing</em> dan optimasi B-step lanjutan berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bahwa batas $11\%$ khusus untuk pemrosesan satu arah (<em>one-way post-processing</em>). Rujukan: Shor & Preskill (2000), Phys. Rev. Lett. 85, 441, doi:10.1103/PhysRevLett.85.441; Scarani et al. (2009), doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas $11\%$ adalah batas mutlak fisika untuk BB84 pada semua jenis pemrosesan klasik.</p>
  </details>
  <details>
  <summary><h3>E. Implikasi Desain dari Bukti Shor-Preskill terhadap Sistem Nyata</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan persyaratan teoretis Shor-Preskill (sumber acak murni, simetri basis, ketiadaan <em>side-channel</em>) menjadi daftar periksa rekayasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan setiap asumsi tersembunyi dalam pembuktian matematis ke potensi serangan perangkat keras di dunia nyata.</p>
  <h4>Poin bahasan</h4><p>Asumsi <em>squashing model</em> detektor; keacakan QRNG independen; isolasi ruang laboratorium; pencegahan kebocoran samping.</p>
  <h4>Definisi &amp; notasi</h4><p>Apabila satu asumsi pembuktian (mis. efisiensi kedua detektor $D_0, D_1$ sama persis) dilanggar oleh perangkat keras, bukti Shor-Preskill tidak otomatis melindungi sistem tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit setiap komponen fisik terhadap daftar asumsi bukti: sumber cahaya (Bab 9), detektor (Bab 10), RNG (Bab 16), dan panjang kunci (Bab 11).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebutkan tiga celah nyata yang pernah menembus implementasi QKD komersial akibat melanggar asumsi pembuktian: serangan PNS (multi-foton), <em>detector blinding</em> (detektor APD linear), dan <em>Trojan-horse</em> (cahaya balik). Latihan: petakan masing-masing ke solusi arsitekturalnya (Decoy-State, MDI-QKD, isolator optik).</p>
  <h4>Batas Cakupan</h4><p>Mitigasi perangkat keras penuh dibahas mendalam di Bab 9, 10, dan 12.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan membuka pemrosesan klasik (rekonsiliasi & amplifikasi privasi) di Bab 7–8. Rujukan: Shor & Preskill (2000), Phys. Rev. Lett. 85, 441, doi:10.1103/PhysRevLett.85.441; Scarani et al. (2009), doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Menganggap klaim 'keamanan tanpa syarat' berlaku untuk sembarang perangkat keras tanpa mengaudit asumsi pemodelan fisik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Rekonsiliasi Informasi (Error Correction) pada Kunci QKD</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah algoritma klasik yang menghilangkan ketidakcocokan bit antara <em>sifted key</em> Alice dan Bob sambil membocorkan sesedikit mungkin informasi ke Eve.</p>
  <details>
  <summary><h3>A. Batas Slepian-Wolf dan Faktor Inefisiensi Koreksi Kesalahan $f$</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan batas bawah jumlah bit sindrom klasik yang harus dipertukarkan untuk mengoreksi saluran biner simetris (BSC) dengan laju galat $Q$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kebocoran informasi $\mathrm{leak}_{\mathrm{EC}} = f \cdot n \cdot h_2(Q)$ dan efeknya terhadap laju kunci akhir.</p>
  <h4>Poin bahasan</h4><p>Batas Shannon/Slepian-Wolf $H(A \mid B) = n h_2(Q)$; efisiensi koreksi $f \ge 1$; tipikal praktis $f \approx 1{,}05\text{--}1{,}20$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathrm{leak}_{\mathrm{EC}} = f \cdot n \cdot h_2(Q)$ bit (ditambah bit hash verifikasi $s = \lceil \log_2(1/\varepsilon_{\mathrm{cor}}) \rceil$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Minimalkan nilai $f$ tanpa menimbulkan latensi CPU/GPU yang melumpuhkan throughput sistem QKD kecepatan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada blok $n = 10^6$ bit dengan $Q = 3\%$ ($h_2(0{,}03) = 0{,}1944$): batas ideal Shannon adalah $194{.}400$ bit; dengan LDPC $f = 1{,}12$, kebocorannya menjadi $217{.}728$ bit (ekstra $23{.}328$ bit terbuang). Latihan: hitung dampak selisih tersebut terhadap panjang kunci rahasia akhir.</p>
  <h4>Batas Cakupan</h4><p>Kode LDPC biner dibahas di Subbab 7C; <em>polar codes</em> disinggung singkat di 7D.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan suku $f\,h_2(Q_Z)$ yang muncul di Bab 5 dan Bab 6. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301; Tomamichel et al. (2012), doi:10.1038/ncomms1631.</p>
  <h4>Kesalahan umum</h4><p>Melupakan tambahan kebocoran dari pemeriksaan hash CRC/Toeplitz verifikasi korektibilitas di akhir tahap rekonsiliasi.</p>
  </details>
  <details>
  <summary><h3>B. Protokol Cascade Interaktif Berbasis Pencarian Biner</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan algoritma klasik Brassard-Salvail (1994) yang memakai beberapa putaran pengacakan dan paritas blok untuk menemukan bit keliru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melacak proses <em>binary search</em> saat paritas ganjil ditemukan dan mekanisme <em>backtracking</em> ke putaran sebelumnya.</p>
  <h4>Poin bahasan</h4><p>Putaran permutasi ($i = 1, 2, 3, 4$); ukuran blok awal $k_1 \approx 0{,}73 / Q$; komunikasi interaktif multi-bolak-balik.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan ukuran blok putaran pertama $k_1 \approx 0{,}73/Q$ dan penggandaan $k_i = 2 k_{i-1}$, protokol Cascade modern mampu mencapai $f \approx 1{,}05\text{--}1{,}08$ pada QBER rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan beberapa putaran permutasi; setiap kali satu galat diperbaiki di putaran $i$, periksa kembali paritas seluruh blok lama yang memuat bit tersebut karena kemungkinan mengungkap galat tersembunyi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $Q = 2\%$, ukuran blok awal Cascade sekitar $0{,}73 / 0{,}02 \approx 36\text{--}37$ bit. Setiap pencarian biner memakan $\lceil \log_2 37 \rceil = 6$ bit komunikasi per galat terdeteksi. Latihan: jelaskan mengapa latensi <em>round-trip time</em> (RTT) saluran klasik jarak jauh membuat Cascade melambat drastis.</p>
  <h4>Batas Cakupan</h4><p>Kurang cocok untuk sistem satelit atau link antar-kota ber-RTT besar dibanding LDPC satu arah.</p>
  <h4>Keterkaitan</h4><p>Perbandingan historis dan tolok ukur efisiensi $f$ terhadap LDPC. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301; Tomamichel et al. (2012), doi:10.1038/ncomms1631.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perhitungan <em>backtracking</em> sehingga banyak pasangan galat ganda dalam satu blok tidak terdeteksi hingga putaran akhir.</p>
  </details>
  <details>
  <summary><h3>C. Kode LDPC (Low-Density Parity-Check) Satu Arah dan Throughput Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan rekonsiliasi berbasis matriks paritas jarang yang hanya membutuhkan satu pesan sindrom dari Alice ke Bob.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan laju kode LDPC $R_c$ terhadap parameter $Q$ serta teknik <em>rate-adaptive</em> (<em>puncturing/shortening</em>).</p>
  <h4>Poin bahasan</h4><p>Pesan sindrom satu arah $s = H x_A \pmod 2$; dekoder <em>Belief Propagation</em>; efisiensi $f = \frac{1 - R_c}{h_2(Q)}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sebuah kode LDPC berlaju $R_c$, jumlah bit sindrom yang bocor adalah $n(1 - R_c)$, sehingga efisiensi efektifnya $f = \frac{1 - R_c}{h_2(Q)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan pustaka beberapa matriks LDPC diskret atau terapkan <em>puncturing</em> dan <em>shortening</em> agar satu matriks kode dapat beradaptasi halus mengikuti fluktuasi QBER waktu-nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila $Q = 4\%$ ($h_2 = 0{,}2423$) dan dipakai LDPC berlaju $R_c = 0{,}72$, maka efisiensi tercapai $f = \frac{1 - 0{,}72}{0{,}2423} \approx 1{,}156$ dengan hanya *<em>1 kali</em>* transmisi sindrom (tanpa RTT berulang!). Latihan: hitung nilai $R_c$ ideal jika menginginkan $f = 1{,}08$ pada $Q = 4\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan grafik derajat distribusi optimasi LDPC.</p>
  <h4>Keterkaitan</h4><p>Standar utama pada hampir semua implementasi QKD serat berkecepatan tinggi saat ini. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301; Tomamichel et al. (2012), doi:10.1038/ncomms1631.</p>
  <h4>Kesalahan umum</h4><p>Mengira jika $Q$ naik melewati ambang dekoder LDPC, sistem akan mengoreksi sebagian (sebenarnya laju kegagalan bingkai <em>FER</em> langsung melonjak!).</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Korektibilitas dengan Hash Universal (Toeplitz / PolyHash)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara menjamin bahwa kunci Alice dan Bob identik dengan peluang gagal $\le \varepsilon_{\mathrm{cor}}$ sesudah rekonsiliasi selesai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan panjang hash $s$ dan peluang tabrakan $2^{-s}$ untuk <em>universal hashing</em>.</p>
  <h4>Poin bahasan</h4><p>Keluarga fungsi hash universal-2; parameter $\varepsilon_{\mathrm{cor}}$; kebocoran tambahan $s$ bit.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan keluarga hash universal-2 berpanjang keluaran $s$ bit, peluang bahwa $K_A \neq K_B$ tetapi keduanya lolos verifikasi hash dibatasi oleh $\Pr[\text{fail}] \le 2^{-s}$ (sekitar $s = \lceil \log_2(1/\varepsilon_{\mathrm{cor}}) \rceil$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih panjang hash $s$ secara tetap sebelum protokol dijalankan; bila hash tidak cocok, buang blok kunci tersebut (<em>abort</em>) dan catat sebagai kegagalan bingkai (<em>frame error</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk target ketat $\varepsilon_{\mathrm{cor}} = 10^{-12}$, cukup kirimkan hash sepanjang $s = \lceil 12 \log_2 10 \rceil = \lceil 39{,}86 \rceil = 40$ bit (dibulatkan praktis ke $64$ bit)! Latihan: jelaskan mengapa 64 bit hash tetap sangat murah pada blok kunci $10^6$ bit.</p>
  <h4>Batas Cakupan</h4><p>Wajib menyertakan tambahan $s$ bit ini ke dalam pengurangan panjang kunci pada tahap amplifikasi privasi (Bab 8).</p>
  <h4>Keterkaitan</h4><p>Penjamin formal parameter $\varepsilon_{\mathrm{cor}}$ pada keamanan terkomposisi (Subbab 5E). Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301; Tomamichel et al. (2012), doi:10.1038/ncomms1631.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan CRC-32 non-kriptografis yang dapat dimanipulasi atau tak menjamin batas tabrakan terhadap musuh aktif.</p>
  </details>
  <details>
  <summary><h3>E. Pembandingan Kinerja: Cascade vs LDPC vs Polar Codes</h3></summary>
  <p><strong>Catatan:</strong> Menyusun panduan praktis memilih skema rekonsiliasi berdasarkan RTT kanal, kecepatan target, dan ketersediaan GPU/FPGA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi keempat kriteria: efisiensi $f$, latensi bolak-balik, laju kegagalan bingkai (FER), dan beban komputasi.</p>
  <h4>Poin bahasan</h4><p>Efisiensi $f$; jumlah putaran komunikasi; FER; implementasi paralel FPGA/GPU.</p>
  <h4>Definisi &amp; notasi</h4><p>Cascade: $f \approx 1{,}05\text{--}1{,}08$, banyak putaran. LDPC: $f \approx 1{,}10\text{--}1{,}20$, 1 putaran. Polar codes: mendekati $f \to 1$ pada blok sangat panjang ($N \ge 10^6$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih LDPC untuk sistem QKD berlatensi tinggi atau throughput $>1\,\text{Mbps}$; pilih Cascade untuk sistem jarak pendek berbasis perangkat lunak dengan target efisiensi $f$ ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jarak serat $100\,\text{km}$ ($\text{RTT} \approx 1\,\text{ms}$), Cascade dengan 100 putaran komunikasi kecil menambahkan jeda $\ge 100\,\text{ms}$ per blok; LDPC satu arah hanya memakan $0{,}5\,\text{ms}$ transmisi searah! Latihan: identifikasi alasan mengapa FER $5\%$ masih dapat diterima asal terdeteksi oleh hash verifikasi.</p>
  <h4>Batas Cakupan</h4><p>Pengembangan <em>polar code</em> untuk CV-QKD dibahas singkat di Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan mengantar tahap akhir pemrosesan klasik: Amplifikasi Privasi di Bab 8. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301; Tomamichel et al. (2012), doi:10.1038/ncomms1631.</p>
  <h4>Kesalahan umum</h4><p>Mengejar nilai $f = 1{,}02$ dengan mengorbankan FER menjadi $50\%$ sehingga laju kunci bersih rata-rata justru anjlok separuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Amplifikasi Privasi dan Pengacakan Ekstraktor Kunci</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan langkah pemadatan kunci menggunakan <em>Leftover Hash Lemma</em> untuk menghapus seluruh informasi parsial yang mungkin dimiliki Eve.</p>
  <details>
  <summary><h3>A. Prinsip Amplifikasi Privasi dan Leftover Hash Lemma Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara matematis mengapa menerapkan fungsi hash acak ke kunci rekonsiliasi menghasilkan kunci akhir yang hampir seragam dan lepas dari Eve.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus batas panjang kunci keluar $\ell$ berbasis entropi min bersyarat kuantum $H_{\min}^\epsilon(X \mid E)$.</p>
  <h4>Poin bahasan</h4><p>Leftover Hash Lemma (LHL, Renner 2005); entropi min bersyarat $H_{\min}^\epsilon(X \mid E)$; parameter keamanan amplifikasi $\varepsilon_{\mathrm{PA}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $K_{\mathrm{rec}} \in \{0,1\}^n$ dikompresi menjadi $\ell$ bit melalui hash universal-2 acak, jarak jejak terhadap kunci ideal dibatasi $\varepsilon_{\mathrm{sec}} \le 2\epsilon_s + \frac{1}{2}\sqrt{2^{\ell - H_{\min}^{\epsilon_s}(X \mid E)}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mencapai $\varepsilon_{\mathrm{PA}} = \frac{1}{2}\sqrt{2^{\ell - H_{\min}}}$, pilih panjang keluaran $\ell \le H_{\min}^{\epsilon_s}(X \mid E) - 2\log_2\frac{1}{2\varepsilon_{\mathrm{PA}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Apabila $\varepsilon_{\mathrm{PA}} = 10^{-10}$, suku penalti pemadatan LHL adalah $2\log_2(0{,}5\times 10^{10}) \approx 64{,}4$ bit (selalu dibulatkan aman ke $\sim 65$–$67$ bit!). Pada blok $n = 10^6$ bit, biaya ini $<0{,}01\%$, tetapi pada blok sangat pendek ia sangat signifikan. Latihan: hitung penalti untuk $\varepsilon_{\mathrm{PA}} = 10^{-15}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup bukti matematis <em>smooth min-entropy</em> secara penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi rantai pemrosesan klasik sesudah rekonsiliasi Bab 7. Rujukan: Tomamichel et al. (2012), Nature Commun. 3, 634, doi:10.1038/ncomms1631; Scarani et al. (2009), doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Mengira amplifikasi privasi cukup menggunakan fungsi hash kriptografis tetap tanpa memilih <em>seed</em> acak baru di setiap blok.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi Matriks Toeplitz dan Percepatan Berbasis FFT</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa keluarga matriks Toeplitz sangat diminati di sistem QKD karena hanya butuh $n + \ell - 1$ bit <em>seed</em> dan dapat dihitung dengan FFT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis perkalian $K_{\mathrm{final}} = T \cdot K_{\mathrm{rec}} \pmod 2$ dan menurunkan reduksi kompleksitas dari $O(n\ell)$ ke $O(n \log n)$.</p>
  <h4>Poin bahasan</h4><p>Matriks Toeplitz berukuran $\ell \times n$; <em>seed</em> acak $n + \ell - 1$ bit; konvolusi siklik FFT.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah bit <em>seed</em> yang dibutuhkan matriks biner umum adalah $n\ell$ (terlalu besar untuk blok $10^6$ bit!), sedangkan matriks Toeplitz cukup $n + \ell - 1$ bit saja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan <em>seed</em> Toeplitz secara publik pada kanal klasik terautentikasi (atau gunakan kembali bagian kecil kunci bila sesuai); jalankan perkalian via FFT di FPGA/GPU agar menembus kecepatan Gbps.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $n = 10^6$ dan $\ell = 5\times 10^5$, matriks umum butuh $5\times 10^{11}$ bit <em>seed</em> ($\sim 62\,\text{GB}$!), sedangkan matriks Toeplitz hanya butuh $1{,}499{,}999$ bit ($\sim 187\,\text{KB}$!). Latihan: buktikan bahwa perkalian matriks-vektor Toeplitz setara dengan potongan konvolusi dua deret biner.</p>
  <h4>Batas Cakupan</h4><p>Pengembangan <em>modified Toeplitz</em> menghemat <em>seed</em> lebih jauh lagi ($n-1$ bit).</p>
  <h4>Keterkaitan</h4><p>Standar implementasi perangkat lunak/FPGA di seluruh sistem QKD modern. Rujukan: Tomamichel et al. (2012), Nature Commun. 3, 634, doi:10.1038/ncomms1631; Scarani et al. (2009), doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan <em>seed</em> Toeplitz secara tetap antar sesi berbeda tanpa memperbarui keacakan.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung Anggaran Pengurangan Kunci Total</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan semua komponen pemangkasan panjang kunci dari <em>sifted key</em> menuju <em>secret key</em> akhir dalam satu persamaan pembukuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi entropi awal akibat galat fase, kebocoran rekonsiliasi, bit hash verifikasi, penalti LHL, dan konsumsi autentikasi klasik.</p>
  <h4>Poin bahasan</h4><p>Neraca bit kunci: $\ell = n_{\mathrm{key}} - n_{\mathrm{phase}} - \mathrm{leak}_{\mathrm{EC}} - s_{\mathrm{verif}} - \Delta_{\mathrm{LHL}} - k_{\mathrm{auth}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\ell = \lfloor n (1 - h_2(Q_X)) - f n h_2(Q_Z) - \log_2(1/\varepsilon_{\mathrm{cor}}) - 2\log_2(1/(2\varepsilon_{\mathrm{PA}})) - k_{\mathrm{auth}} \rfloor$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan fungsi pembukuan bit ini pada akhir setiap blok; bila $\ell \le 0$, buang blok dan jangan mengeluarkan kunci apa pun.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk blok $n = 10^5$ bit dengan $Q_Z = Q_X = 3\%$ ($h_2 = 0{,}1944$), $f = 1{,}16$, $s = 64$, $\Delta_{\mathrm{LHL}} = 67$, $k_{\mathrm{auth}} = 256$: $\ell = 100{.}000 - 19{.}440 - 22{.}550 - 64 - 67 - 256 \approx 57{.}623$ bit kunci rahasia bersih! Latihan: periksa perubahan $\ell$ jika $n$ diperkecil menjadi $n = 10^3$ bit.</p>
  <h4>Batas Cakupan</h4><p>Bentuk kunci berhingga dengan koreksi statistik ketat atas $Q_X$ disempurnakan di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menyajikan persamaan neraca yang menjadi acuan desain setiap sistem QKD. Rujukan: Tomamichel et al. (2012), Nature Commun. 3, 634, doi:10.1038/ncomms1631; Scarani et al. (2009), doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Lupa memotong biaya kebocoran <em>seed</em>/autentikasi klasik atau parameter verifikasi saat menghitung <em>secret key rate</em> bersih.</p>
  </details>
  <details>
  <summary><h3>D. Peran Seed Acak Publik dan Sumber Entropi Amplifikasi Privasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan syarat keamanan bahwa <em>seed</em> fungsi hash harus independen terhadap informasi Eve sebelum hash diterapkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan <em>seeded extractor</em> (publik, aman karena Eve belum tahu <em>seed</em> saat berinteraksi dengan foton) dari <em>two-source extractor</em>.</p>
  <h4>Poin bahasan</h4><p>Independensi <em>seed</em> $S \perp (X, E)$; distribusi <em>seed</em> oleh Alice via kanal terautentikasi sesudah rekonsiliasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi hash universal tidak perlu dirahasiakan; cukup dijamin Eve tidak dapat memprediksi <em>seed</em> tersebut sebelum tahap kuantum berakhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan QRNG lokal yang teruji di sisi Alice untuk membangkitkan <em>seed</em> baru setiap blok dan kirimkan secara terbuka melalui kanal klasik terautentikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Eve berhasil memengaruhi QRNG Alice sehingga dapat menebak <em>seed</em> Toeplitz sebelumnya, ia bisa merancang strategi penyadapan untuk menyamakan paritas hash tertentu. Latihan: sebutkan manfaat <em>seed recycling</em> menggunakan sifat <em>strong extractor</em> pada kunci rahasia.</p>
  <h4>Batas Cakupan</h4><p>Karakteristik fisika pembangkit bilangan acak kuantum (QRNG) dibahas khusus di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menutup celah serangan terhadap parameter pemrosesan klasik. Rujukan: Tomamichel et al. (2012), Nature Commun. 3, 634, doi:10.1038/ncomms1631; Scarani et al. (2009), doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pengumuman <em>seed</em> Toeplitz di kanal publik membuat keluaran amplifikasi privasi dapat dibalik oleh Eve.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Ukuran Blok $n$ terhadap Kecepatan dan Latensi Ekstraksi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kompromi rekayasa antara memperbesar ukuran blok ($10^6\text{--}10^8$) demi efisiensi kunci versus risiko tunda memori dan kegagalan bingkai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung memori RAM dan waktu tunggu pengumpulan foton untuk blok berukuran $n$ di berbagai jarak serat optik.</p>
  <h4>Poin bahasan</h4><p>Ukuran blok $n$; waktu akumulasi $t_{\mathrm{acc}} = n / R_{\mathrm{sift}}$; kompromi latensi vs efisiensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada jarak $100\,\text{km}$ dengan laju sifting $10\,\text{kbps}$, mengumpulkan blok $n = 10^6$ bit memakan waktu $100$ detik, sedangkan $n = 10^8$ bit memakan hampir $3$ jam!</p>
  <h4>Rumus &amp; prosedur</h4><p>Seimbangkan ukuran blok agar cukup besar menekan penalti <em>finite-key</em> namun cukup kecil sehingga kunci baru tersedia tepat waktu bagi aplikasi pengguna.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung penalti LHL relatif ($\Delta_{\mathrm{LHL}}/n$) untuk $\Delta_{\mathrm{LHL}} = 67$: pada $n=10^4$, rasionya $0{,}67\%$; pada $n=10^6$, hanya $0{,}0067\%$. Latihan: tentukan ukuran blok minimum agar penalti relatif tetap $<0{,}1\%$.</p>
  <h4>Batas Cakupan</h4><p>Aspek <em>finite-key</em> statistik pengamatan QBER jauh lebih mendominasi di blok kecil (Bab 11).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan membuka masalah perangkat keras terbesar QKD praktis: pulsa multi-foton (Bab 9). Rujukan: Tomamichel et al. (2012), Nature Commun. 3, 634, doi:10.1038/ncomms1631; Scarani et al. (2009), doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Memilih ukuran blok raksasa $n=10^9$ tanpa menghitung lamanya waktu akumulasi saat link serat mengalami redaman tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Laser Lemah, Serangan PNS, dan Protokol Decoy-State QKD</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan bagaimana protokol <em>decoy-state</em> (Hwang 2003; Lo-Ma-Chen 2005) menyelamatkan QKD praktis berbasis laser koheren lemah dari serangan pemisahan jumlah foton.</p>
  <details>
  <summary><h3>A. Distribusi Poisson Laser Koheren Lemah (WCP)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang terjadinya pulsa vakum ($n=0$), foton tunggal ($n=1$), dan multi-foton ($n \ge 2$) pada sumber laser teredam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rasio pulsa multi-foton terhadap seluruh pulsa berisi foton sebagai fungsi intensitas rata-rata $\mu$.</p>
  <h4>Poin bahasan</h4><p>Keadaan koheren teracak-fase $\rho_\mu = \sum_{n=0}^\infty e^{-\mu}\frac{\mu^n}{n!}|n\rangle\langle n|$; rerata foton $\mu$.</p>
  <h4>Definisi &amp; notasi</h4><p>$P(n) = e^{-\mu}\frac{\mu^n}{n!}$; untuk $\mu \ll 1$, $P(1) \approx \mu$ dan $P(n \ge 2) \approx \mu^2 / 2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan <em>phase randomization</em> acak $[0, 2\pi)$ pada setiap pulsa agar sumber benar-benar setara dengan campuran statistik Fock (mencegah serangan koherensi fase antar pulsa!).</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil Python: pada $\mu = 0{,}1$, $P_0=0{,}9048$, $P_1=0{,}0905$, $P_{\ge 2}=0{,}0047$ ($4{,}92\%$ pulsa berisi foton adalah multi-foton!). Pada $\mu = 0{,}5$, $P_0=0{,}6065$, $P_1=0{,}3033$, $P_{\ge 2}=0{,}0902$ ($22{,}93\%$ multi-foton!). Latihan: cari nilai $\mu$ agar rasio multi-foton di bawah $1\%$.</p>
  <h4>Batas Cakupan</h4><p>Sumber foton tunggal ideal berbasis <em>quantum dot</em> disinggung singkat di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan sumber kerentanan serangan PNS pada Subbab 9B. Rujukan: Lo, Ma & Chen (2005), Phys. Rev. Lett. 94, 230504, doi:10.1103/PhysRevLett.94.230504; Scarani et al. (2009), doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Menganggap melemahkan laser hingga $\mu = 0{,}1$ sudah sepenuhnya menghilangkan pulsa multi-foton.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme Serangan Photon-Number Splitting (PNS)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana Eve dapat mencuri satu foton dari setiap pulsa multi-foton tanpa memicu QBER sedikit pun!</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jarak maksimum aman BB84 WCP tanpa <em>decoy state</em> menggunakan batas GLLP ($R \propto \eta^2$).</p>
  <h4>Poin bahasan</h4><p>Pengukuran QND jumlah foton Eve; pemblokiran pulsa foton tunggal; penurunan skala laju $O(\eta^2)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika peluang rugi kanal lebih besar dari fraksi multi-foton ($\eta \le P_{\ge 2}/P_{\ge 1}$), Eve dapat memblokir *<em>100%</em>* pulsa foton tunggal dan hanya meneruskan pulsa yang telah ia salin!</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan batas GLLP (Gottesman-Lo-Lütkenhaus-Preskill, 2004): tanpa <em>decoy</em>, Alice terpaksa menurunkan intensitas menjadi $\mu_{\mathrm{opt}} \sim \eta$, sehingga laju kunci merosot kuadratik sebagai $R \propto \eta^2$!</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\mu = 0{,}1$ (fraksi multi-foton $4{,}92\%$) dan serat $0{,}2\,\text{dB/km}$, kondisi $\eta = 0{,}0492$ terjadi di jarak $L = \frac{10\log_{10}(1/0{,}0492)}{0{,}2} \approx 65{,}4\,\text{km}$! Lebih jauh dari itu, sistem tanpa <em>decoy</em> pada $\mu=0{,}1$ menjadi tidak aman mutlak. Latihan: hitung ulang untuk $\mu = 0{,}5$ ($L \approx 32\,\text{km}$).</p>
  <h4>Batas Cakupan</h4><p>Penerapan GLLP yang dipadukan dengan <em>decoy</em> diulas pada Subbab 9C dan 9D.</p>
  <h4>Keterkaitan</h4><p>Salah satu ancaman paling terkenal dalam sejarah keamanan QKD praktis. Rujukan: Lo, Ma & Chen (2005), Phys. Rev. Lett. 94, 230504, doi:10.1103/PhysRevLett.94.230504; Scarani et al. (2009), doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Mengira Eve harus selalu menaikkan QBER untuk menyadap laser koheren lemah pada jarak jauh.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip Metode Decoy-State (Hwang 2003; Lo-Ma-Chen 2005)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ide brilian menyisipkan pulsa pengumpan berintensitas lebih rendah ($\nu < \mu$ dan vakum $\omega = 0$) secara acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa karena Eve tak dapat membedakan apakah foton $n$ berasal dari pulsa <em>signal</em> atau <em>decoy</em>, maka <em>yield</em> $Y_n$ dan galat $e_n$ wajib sama!</p>
  <h4>Poin bahasan</h4><p>Sinyal ($\mu$), decoy lemah ($\nu$), decoy vakum ($\omega = 0$); <em>gain</em> $Q_\mu = \sum_n e^{-\mu}\frac{\mu^n}{n!} Y_n$; <em>yield</em> foton tunggal $Y_1$ dan galat $e_1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas kunci: $Y_n^{\mathrm{signal}} = Y_n^{\mathrm{decoy}} = Y_n$ dan $e_n^{\mathrm{signal}} = e_n^{\mathrm{decoy}} = e_n$ untuk setiap $n \ge 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur <em>gain</em> ($Q_\mu, Q_\nu, Q_0$) dan QBER ($E_\mu, E_\nu$) secara terpisah untuk masing-masing intensitas. Jika Eve memblokir foton tunggal sambil meloloskan multi-foton, rasio $Q_\nu / Q_\mu$ langsung menyimpang drastis dari kanal alami!</p>
  <h4>Contoh &amp; latihan</h4><p>Tanpa Eve, $Q_\mu \approx Y_0 + 1 - e^{-\eta\mu} \approx \eta\mu$, sehingga $Q_\nu / Q_\mu \approx \nu / \mu$. Bila Eve memblokir semua $n=1$ dan meneruskan $n=2$, maka $Q_\nu / Q_\mu$ merosot menjadi $(\nu / \mu)^2$, langsung tertangkap! Latihan: hitung rasio $Q_\nu / Q_\mu$ alami vs saat serangan PNS bila $\mu=0{,}5, \nu=0{,}1$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi <em>phase randomization</em> dan ketiadaan korelasi intensitas antar pulsa harus dipenuhi secara ketat.</p>
  <h4>Keterkaitan</h4><p>Terobosan yang mengembalikan penskalaan laju kunci BB84 WCP ke $O(\eta)$! Rujukan: Lo, Ma & Chen (2005), Phys. Rev. Lett. 94, 230504, doi:10.1103/PhysRevLett.94.230504; Scarani et al. (2009), doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan panjang gelombang, durasi, atau pola waktu berbeda untuk pulsa <em>decoy</em> sehingga Eve dapat membedakannya.</p>
  </details>
  <details>
  <summary><h3>D. Rumus Laju Kunci GLLP-Decoy dan Optimalisasi Vacuum+Weak</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus standar praktis industri untuk mengekstrak kunci rahasia hanya dari kontribusi pulsa foton tunggal ($Q_1, e_1$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan protokol tiga-intensitas <em>Vacuum+Weak Decoy</em> ($\mu, \nu, 0$) dan mengestimasi batas bawah $Y_1^L$ serta batas atas $e_1^U$.</p>
  <h4>Poin bahasan</h4><p>Kontribusi foton tunggal $Q_1 = Y_1 \mu e^{-\mu}$; batas bawah $Y_1^L$; batas atas $e_1^U$; laju kunci $R \ge q\{-Q_\mu f h_2(E_\mu) + Q_1[1 - h_2(e_1)]\}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$R \ge q \left\{ -Q_\mu f h_2(E_\mu) + Q_1 \left[1 - h_2(e_1)\right] \right\}$ (dengan $q=1/2$ untuk BB84 standar, atau $q \approx p_Z^2$ pada bias basis).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan hanya 3 tingkat intensitas ($\mu \approx 0{,}5$, $\nu \approx 0{,}1$, $\omega = 0$), Alice dan Bob sudah dapat membatasi $Y_1$ dan $e_1$ sangat ketat dan menembus jarak $>140\text{--}400\,\text{km}$!</p>
  <h4>Contoh &amp; latihan</h4><p>Perhatikan perbedaan mendasar dengan BB84 ideal: biaya rekonsiliasi $Q_\mu f h_2(E_\mu)$ dibayar untuk <em>seluruh</em> deteksi $Q_\mu$, sedangkan faktor kerahasiaan $[1 - h_2(e_1)]$ hanya diklaim dari porsi foton tunggal $Q_1$! Latihan: identifikasi alasan mengapa galat pulsa vakum ($Y_0$ <em>dark count</em>) tetap dapat dimanfaatkan Eve atau mengurangi $Q_1$.</p>
  <h4>Batas Cakupan</h4><p>Estimasi analitis berhingga (<em>finite-key decoy</em>, Lim dkk. 2014) dibahas di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Standar emas hampir seluruh produk QKD serat optik dan satelit Micius. Rujukan: Lo, Ma & Chen (2005), Phys. Rev. Lett. 94, 230504, doi:10.1103/PhysRevLett.94.230504; Scarani et al. (2009), doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh pulsa terdeteksi $Q_\mu$ adalah foton tunggal ketika menghitung suku $[1 - h_2(e_1)]$.</p>
  </details>
  <details>
  <summary><h3>E. Keunggulan Jarak dan Efisiensi: Perbandingan WCP vs Decoy vs Foton Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kurva laju kunci terhadap jarak (dB rugi kanal) untuk ketiga arsitektur sumber cahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan mengapa <em>decoy-state</em> menaikkan intensitas optimal dari $\mu \sim \eta$ menjadi $\mu \sim 0{,}5$ konstan di seluruh jarak.</p>
  <h4>Poin bahasan</h4><p>Batas linear $R \propto \eta$; intensitas optimal konstan $\mu_{\mathrm{opt}} \approx 0{,}5$; jarak maksimum praktis serat ($>400\,\text{km}$ dengan SNSPD).</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan <em>decoy</em>, pada $L = 100\,\text{km}$ ($\eta = 0{,}01$), intensitas tetap $\mu = 0{,}5$ sehingga $Q_1 \approx 0{,}5 e^{-0{,}5}(0{,}01) \approx 3{,}03\times 10^{-3}$; tanpa <em>decoy</em>, $\mu \sim 0{,}01$ sehingga laju anjlok $100\times$ lebih rendah!</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada jarak di bawah $150\,\text{km}$, sistem <em>decoy-state</em> WCP hampir menyamai laju sumber foton tunggal ideal hanya dengan selisih faktor $e^{-\mu}\mu \approx 0{,}30\text{--}0{,}37$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan laju skala jarak pada $L = 100\,\text{km}$ ($\eta = 10^{-2}$): <em>decoy</em> $R \propto \eta = 10^{-2}$ versus tanpa-<em>decoy</em> $R \propto \eta^2 = 10^{-4}$ (selisih dua orde besaran!). Latihan: hitung selisih tersebut pada $L = 200\,\text{km}$ ($\eta = 10^{-4}$).</p>
  <h4>Batas Cakupan</h4><p>Mengatasi batas linear $O(\eta)$ (PLOB bound) membutuhkan <em>Twin-Field QKD</em> (Bab 13).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan mengarahkan audit keamanan ke sisi penerima/detektor di Bab 10. Rujukan: Lo, Ma & Chen (2005), Phys. Rev. Lett. 94, 230504, doi:10.1103/PhysRevLett.94.230504; Scarani et al. (2009), doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Menganggap laser <em>decoy</em> mahal karena membutuhkan tiga laser berbeda (sebenarnya cukup satu laser + modulator intensitas cepat!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Serangan Saluran Samping (Side-Channel) dan Quantum Hacking</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji kerentanan nyata perangkat keras QKD di dunia fisik—terutama di sisi detektor foton tunggal—yang memotivasi lahirnya MDI-QKD dan DI-QKD.</p>
  <details>
  <summary><h3>A. Celah Kesenjangan antara Model Teoretis dan Perangkat Keras Fisik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep <em>quantum hacking</em>: Eve tidak memecahkan teori kuantum, melainkan mengeksploitasi perilaku non-ideal komponen optik dan elektronik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan saluran samping di sisi pemancar (<em>source</em>) dari sisi penerima (<em>detector</em>).</p>
  <h4>Poin bahasan</h4><p>Implementation security; <em>side-channel leakage</em>; pemodelan ketidaksempurnaan perangkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Selama satu sifat fisik (waktu, panjang gelombang, sudut datang, arus bias) berkorelasi dengan bit rahasia atau pilihan basis, Eve berpotensi membaca informasi tanpa menaikkan QBER.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pengujian penetrasi optik berkala terhadap setiap komponen: laser, modulator, isolator, serat penghubung, dan sirkuit <em>gating</em> detektor APD/SNSPD.</p>
  <h4>Contoh &amp; latihan</h4><p>Urutkan bagian paling rentan dalam sistem QKD standar: detektor foton tunggal (menerima sinyal langsung dari luar tanpa bisa disaring penuh!) jauh lebih rentan daripada sumber pemancar Alice yang tertutup. Latihan: sebutkan perbedaan filosofi pertahanan <em>patch-and-pray</em> versus <em>device-independent</em>.</p>
  <h4>Batas Cakupan</h4><p>Solusi arsitektural bebas-serangan-detektor dibahas khusus di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori keamanan murni (Bab 5–6) ke tantangan rekayasa nyata. Rujukan: Lo, Curty & Qi (2012), Phys. Rev. Lett. 108, 130503, doi:10.1103/PhysRevLett.108.130503; Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim sistem QKD '100% tak dapat diretas' hanya karena protokol matematisnya terbukti aman.</p>
  </details>
  <details>
  <summary><h3>B. Serangan Detector Blinding dan Fake-State (Lydersen dkk., 2010)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan serangan paling terkenal dalam sejarah QKD: membutakan detektor mode-Geiger APD dengan cahaya terang menjadi mode linear klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana Eve mengendalikan sepenuhnya apakah detektor $D_0$ atau $D_1$ Bob berbunyi tanpa memicu QBER.</p>
  <h4>Poin bahasan</h4><p>Mode Geiger (sensitif foton tunggal) vs mode linear (buta); pulsa kontrol <em>faked-state</em>; ambang daya klasik $P_{\mathrm{th}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Saat dibutakan oleh laser kontinu terang ($\sim\text{mW}$), detektor hanya berbunyi bila pulsa terang Eve memiliki intensitas melampaui $P_{\mathrm{th}}$ di basis yang <em>sama</em> dengan pilihan Bob (jika basis beda, daya terbagi $P/2 < P_{\mathrm{th}}$ sehingga diam!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan mekanisme tersebut, Eve menyadap setiap foton dengan strategi <em>intercept-resend</em> biasa, lalu mengirim pulsa <em>faked-state</em> klasik sesuai hasil ukurnya: hasilnya $QBER = 0\%$ dan Eve mengetahui *<em>100%</em>* kunci!</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi syarat daya: jika daya pulsa <em>faked-state</em> dipilih $P = 1{,}4\,P_{\mathrm{th}}$, saat basis cocok Bob menerima $1{,}4\,P_{\mathrm{th}} > P_{\mathrm{th}}$ (klik!), sedangkan saat basis silang Bob menerima $0{,}7\,P_{\mathrm{th}} < P_{\mathrm{th}}$ (tidak klik!). Latihan: sebutkan keterbatasan pemantauan arus balik fotokurrent terhadap serangan pulsa berdurasi sangat pendek.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip fisika <em>blinding</em>; rincian rangkaian elektronik pembias APD di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Bukti langsung yang memicu revolusi <em>Measurement-Device-Independent QKD</em> (Lo-Curty-Qi, 2012) di Bab 12. Rujukan: Lo, Curty & Qi (2012), Phys. Rev. Lett. 108, 130503, doi:10.1103/PhysRevLett.108.130503; Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan ambang penolakan QBER sedikit lebih ketat mampu menghentikan serangan <em>detector blinding</em>.</p>
  </details>
  <details>
  <summary><h3>C. Serangan Time-Shift dan Ketidakcocokan Efisiensi Detektor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan eksploitasi ketidaksimetrisan waktu respons antara detektor bit '0' dan bit '1' untuk menebak bit kunci tanpa meningkatkan QBER.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perolehan informasi Eve ketika efisiensi relatif $\eta_0(t) \neq \eta_1(t)$ pada tepian jendela waktu <em>gating</em>.</p>
  <h4>Poin bahasan</h4><p>Efficiency mismatch $\eta_0(t) / \eta_1(t)$; pergeseran waktu datang foton $\Delta t$; pengurangan efisiensi bersih.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika pada waktu tiba $t_1$, $\eta_0(t_1) \gg \eta_1(t_1)$, maka hampir semua klik Bob pada waktu $t_1$ pasti berasal dari bit '0'.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan penyesuaian <em>dead-time</em> acak, pemantauan waktu kedatangan ketat, atau <em>passive/active basis switching</em> cepat; solusi tuntas tetap beralih ke MDI-QKD.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan pada ujung jendela gerbang waktu $\Delta t$, $\eta_0 = 0{,}20$ dan $\eta_1 = 0{,}02$ (rasio $10:1$). Tanpa mengganggu polarisasi foton, Eve yang menggeser waktu datang foton ke tepian tersebut sudah tahu dengan peluang $90{,}9\%$ bahwa setiap klik Bob adalah bit '0'! Latihan: hitung rasio efisiensi minimum jika ingin mengamankan tanpa mengganti detektor.</p>
  <h4>Batas Cakupan</h4><p>Analisis kuantitatif <em>finite-mismatch</em> lanjutan di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menguatkan alasan bahwa karakterisasi detektor secara penuh sangat sulit dilakukan. Rujukan: Lo, Curty & Qi (2012), Phys. Rev. Lett. 108, 130503, doi:10.1103/PhysRevLett.108.130503; Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kurva efisiensi respons waktu dua detektor dari pabrik yang sama pasti identik.</p>
  </details>
  <details>
  <summary><h3>D. Serangan Trojan-Horse dan Cahaya Balik ke Pemancar Alice</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana Eve menembakkan pulsa laser probe melalui serat optik ke laboratorium Alice untuk membaca pengaturan modulator dari pantulannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kebutuhan redaman isolator optik dalam satuan dB agar energi pantulan yang keluar jauh di bawah 1 foton per sesi.</p>
  <h4>Poin bahasan</h4><p>Optical isolator; <em>wavelength filter</em>; batas foton bocor $\mu_{\mathrm{out}} = \mu_{\mathrm{in}} \cdot R_{\mathrm{back}} \cdot \eta_{\mathrm{iso}}^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Agar kebocoran <em>Trojan-horse</em> tertekan ke tingkat tak berarti, total redaman pulang-pergi (<em>round-trip</em>) isolator wajib memenuhi $\text{Iso}_{\mathrm{total}} \text{ (dB)} \ge 10\log_{10}(\mu_{\mathrm{in}} R_{\mathrm{back}} / \mu_{\mathrm{safe}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang minimal dua isolator optik seri ditambah filter <em>bandpass</em> panjang gelombang ketat di keluaran laboratorium Alice dan masukan Bob agar pulsa <em>probe</em> luar terhenti sebelum menyentuh modulator.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Eve menyuntikkan pulsa $1\,\text{mW}$ durasi $1\,\text{ns}$ ($\approx 7{,}8\times 10^6$ foton pada $1550\,\text{nm}$), pantulan internal $R = 10^{-3}$, dan target aman $\mu_{\mathrm{safe}} = 10^{-6}$ foton, maka dibutuhkan redaman total $10\log_{10}(7{,}8\times 10^9) \approx 99\,\text{dB}$! Latihan: hitung berapa dB redaman yang harus diberikan oleh tiap isolator jika dipakai 2 isolator seri.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan redaman isolator pada panjang gelombang di luar pita (mis. $1310\,\text{nm}$ vs $1550\,\text{nm}$) sangat krusial.</p>
  <h4>Keterkaitan</h4><p>Menekankan bahwa bahkan MDI-QKD tetap harus melindungi <em>sisi pemancar</em> dari <em>Trojan-horse</em>! Rujukan: Lo, Curty & Qi (2012), Phys. Rev. Lett. 108, 130503, doi:10.1103/PhysRevLett.108.130503; Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Hanya memasang isolator satu lapis ($\sim 30\,\text{dB}$) yang masih meloloskan ribuan foton pantulan balik.</p>
  </details>
  <details>
  <summary><h3>E. Prinsip Mitigasi Berlapis dan Paradigma Keamanan Bebas-Perangkat</h3></summary>
  <p><strong>Catatan:</strong> Merangkum hierarki pertahanan dari penambalan perangkat keras (<em>countermeasures</em>) menuju protokol <em>device-independent</em> (MDI & DI-QKD).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan jenis serangan yang ditutup oleh <em>decoy-state</em>, MDI-QKD, dan DI-QKD penuh.</p>
  <h4>Poin bahasan</h4><p>Penambalan ad-hoc vs MDI-QKD (bebas celah detektor) vs DI-QKD (bebas celah sumber dan detektor).</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat asumsi kepercayaan: BB84 WCP (sumber+detektor) $\to$ Decoy (bebas PNS) $\to$ MDI (bebas semua celah detektor) $\to$ DI (hanya RNG lokal & isolasi lab!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kerangka evaluasi risiko: pada jaringan serat komersial jarak menengah/jauh, MDI-QKD / TF-QKD memberi keseimbangan terbaik antara keamanan tinggi dan laju kunci praktis.</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan bahwa MDI-QKD menutup tuntas <em>detector blinding</em>, <em>time-shift</em>, dan serangan <em>backflash</em> detektor dalam satu langkah arsitektural tanpa perlu menebak serangan baru detektor di masa depan. Latihan: sebutkan satu asumsi perangkat keras yang tetap wajib dipercaya pada MDI-QKD.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan teknis mendalam tentang MDI, TF, dan DI-QKD tersaji pada Bab 12–14.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan mengantar analisis statistik kunci berhingga (Bab 11). Rujukan: Lo, Curty & Qi (2012), Phys. Rev. Lett. 108, 130503, doi:10.1103/PhysRevLett.108.130503; Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Menganggap MDI-QKD juga kebal terhadap serangan <em>Trojan-horse</em> pada pemancar Alice dan Bob.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Analisis Keamanan Kunci Berhingga (Finite-Key Analysis)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani rumus asimptotik ideal ($N \to \infty$) dengan realitas eksperimen berdurasi terbatas di mana fluktuasi statistik memangkas laju kunci rahasia.</p>
  <details>
  <summary><h3>A. Kegagalan Rumus Asimptotik pada Jumlah Pulsa Terbatas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dua penyebab merosotnya laju kunci berhingga: ketidakpastian sampling QBER ($Q_X$) dan penalti pemadatan LHL ($\Delta$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kurva laju kunci terhadap total sinyal $N$ untuk $N = 10^4, 10^6, 10^8, 10^{10}$, dan $\infty$.</p>
  <h4>Poin bahasan</h4><p>Ukuran blok $N$; margin fluktuasi statistik $\mu_{\mathrm{stat}} \propto \sqrt{\frac{\ln(1/\epsilon)}{n_{\mathrm{test}}}}$; ambang minimum sinyal.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kunci berhingga, galat fase atas harus diestimasi secara pesimistis: $Q_X^{\mathrm{U}} = \hat{Q}_X + \mu_{\mathrm{stat}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Semakin kecil ukuran blok uji $n_{\mathrm{test}}$, semakin lebar margin $\mu_{\mathrm{stat}}$, sehingga pada blok terlalu kecil $Q_X^{\mathrm{U}}$ melewati $11\%$ dan laju kunci jatuh ke nol meski $\hat{Q}_X$ tampak rendah!</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan pendekatan batas Hoeffding sederhana pada $\epsilon_{\mathrm{pe}} = 10^{-10}$, $\mu = \sqrt{\frac{\ln(1/\epsilon)}{2 n_{\mathrm{test}}}} \approx \sqrt{\frac{11{,}51}{n_{\mathrm{test}}}}$. Untuk $n_{\mathrm{test}} = 10^4$, $\mu \approx 3{,}39\%$; untuk $n_{\mathrm{test}} = 10^6$, $\mu \approx 0{,}34\%$! Latihan: hitung $n_{\mathrm{test}}$ minimum agar margin $\mu < 1\%$.</p>
  <h4>Batas Cakupan</h4><p>Batas <em>Serfling</em> tanpa pengembalian (<em>sampling without replacement</em>) lebih ketat daripada Hoeffding dan diulas di Subbab 11B.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep keamanan terkomposisi Bab 5E secara kuantitatif. Rujukan: Tomamichel et al. (2012), Nature Commun. 3, 634, doi:10.1038/ncomms1631; Lo, Ma & Chen (2005), doi:10.1103/PhysRevLett.94.230504.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan klaim laju kunci sistem satelit berdurasi lintasan singkat hanya memakai rumus asimptotik $1 - 2h_2(Q)$.</p>
  </details>
  <details>
  <summary><h3>B. Kerangka Entropic Uncertainty Relations (Tomamichel dkk., 2012)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan terobosan yang menghasilkan batas kunci berhingga paling ketat dan langsung berlaku terhadap serangan koheren umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan persamaan batas panjang kunci aman berhingga berbasis ketaksamaan Serfling tanpa mengasumsikan simetri de Finetti.</p>
  <h4>Poin bahasan</h4><p>Entropi min dan maks berhalus; parameter <em>smoothing</em> $\epsilon_s$; margin Serfling $\mu(n, k, \epsilon_s)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\ell = \lfloor n [1 - h_2(Q_X^{\mathrm{obs}} + \mu)] - \mathrm{leak}_{\mathrm{EC}} - \log_2\frac{2}{\varepsilon_{\mathrm{sec}}^2 \varepsilon_{\mathrm{cor}}} \rfloor$ (skema ringkas Tomamichel dkk., 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagilah anggaran keamanan $\varepsilon_{\mathrm{sec}}$ ke <em>smoothing</em> dan <em>privacy amplification</em> secara optimal; dengan $k$ sampel uji basis $X$ dan $n$ bit kunci basis $Z$, batas Serfling berlaku untuk musuh koheren penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada simulasi dengan $n = 10^6$ bit kunci, $Q_Z = Q_X = 2\%$, dan $\varepsilon_{\mathrm{sec}} = 10^{-10}$, laju kunci berhingga sudah mencapai $>75\%$ dari batas asimptotiknya; tetapi pada $n = 10^4$, ia jatuh di bawah $15\%$! Latihan: sebutkan keunggulan praktis EUR atas teorema <em>quantum de Finetti</em> lama.</p>
  <h4>Batas Cakupan</h4><p>Penurunan matematis ketaksamaan entropi <em>smooth</em> tidak dijabarkan baris per baris.</p>
  <h4>Keterkaitan</h4><p>Salah satu makalah terpenting dalam teori QKD modern (2012–sekarang). Rujukan: Tomamichel et al. (2012), Nature Commun. 3, 634, doi:10.1038/ncomms1631; Lo, Ma & Chen (2005), doi:10.1103/PhysRevLett.94.230504.</p>
  <h4>Kesalahan umum</h4><p>Memilih nilai $\mu$ tanpa memperhitungkan ketergantungan pada ukuran sampel $k$ dan $n$ sekaligus.</p>
  </details>
  <details>
  <summary><h3>C. Analisis Kunci Berhingga untuk Protokol Decoy-State (Lim dkk., 2014)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan ketidakpastian statistik ke ketiga tingkat intensitas ($\mu, \nu, \omega$) untuk membatasi $s_{Z,1}^L$ dan $\phi_Z^U$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan penggunaan batas <em>Hoeffding</em> atau <em>Chernoff</em> pada cacah deteksi masing-masing intensitas sebelum menghitung laju kunci.</p>
  <h4>Poin bahasan</h4><p>Cacah deteksi $n_{Z,\mu}, n_{Z,\nu}, n_{Z,0}$; batas bawah foton tunggal $s_{Z,1}^L$; batas atas galat fase $\phi_Z^U$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\ell = \lfloor s_{Z,0}^L + s_{Z,1}^L (1 - h_2(\phi_Z^U)) - \mathrm{leak}_{\mathrm{EC}} - 6\log_2\frac{21}{\varepsilon_{\mathrm{sec}}} - \log_2\frac{2}{\varepsilon_{\mathrm{cor}}} \rfloor$ (pola Lim dkk., 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat jumlah total klik dan galat di tiap kombinasi (basis, intensitas), hitung selang batas bawah/atasnya dengan $\epsilon$, lalu masukkan nilai terburuk ke dalam rumus panjang kunci aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem <em>decoy-state</em> berkecepatan $10\,\text{MHz}$ dan transmisi jarak $100\,\text{km}$, pengumpulan blok $N = 10^9$ pulsa terkirim memakan waktu $100$ detik, cukup untuk menekan penalti <em>finite-key</em> hingga di bawah $20\%$ dari batas asimptotik. Latihan: jelaskan mengapa suku $s_{Z,0}^L$ (kontribusi vakum) tetap aman ditambahkan di depan karena Eve tak tahu bit yang dibangkitkan oleh <em>dark count</em> lokal Bob!</p>
  <h4>Batas Cakupan</h4><p>Optimasi numerik parameter $(\mu, \nu, p_\mu, p_\nu, p_Z)$ diselesaikan secara komputasi.</p>
  <h4>Keterkaitan</h4><p>Landasan resmi bagi standar pengujian keamanan QKD satelit dan serat modern. Rujukan: Tomamichel et al. (2012), Nature Commun. 3, 634, doi:10.1038/ncomms1631; Lo, Ma & Chen (2005), doi:10.1103/PhysRevLett.94.230504.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan estimasi titik rata-rata $Q_\mu$ dan $Q_\nu$ langsung ke rumus <em>decoy</em> tanpa memperhitungkan batang galat <em>finite-key</em>.</p>
  </details>
  <details>
  <summary><h3>D. Optimasi Bias Basis dan Rasio Sampel Uji ($p_Z, p_X$)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa rasio optimal $p_Z : p_X$ bergantung kuat pada ukuran blok $N$: blok kecil menuntut proporsi uji $p_X$ lebih besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kurva kompromi antara kehilangan kunci akibat pengorbanan basis uji versus penyempitan margin statistik $\mu$.</p>
  <h4>Poin bahasan</h4><p>Probabilitas pilih basis $p_Z, p_X = 1 - p_Z$; intensitas sinyal $p_\mu, p_\nu, p_0$; optimasi numerik global.</p>
  <h4>Definisi &amp; notasi</h4><p>Saat $N \to \infty$, $p_X^{\mathrm{opt}} \propto N^{-1/4}$ menuju $0$ dan $p_Z^{\mathrm{opt}} \to 1$; pada $N$ terbatas ($\sim 10^6$), biasanya $p_X \approx 0{,}15\text{--}0{,}30$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pencarian parameter optimal <em>offline</em> untuk tiap titik jarak (dB rugi kanal) yang diharapkan pada jaringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jarak dekat (rugi kecil, $n$ besar), $p_Z = 0{,}90$ optimal; pada batas jarak jauh atau lintasan satelit pendek (cacah klik sedikit!), menurunkan $p_Z$ ke $0{,}65$ dapat menaikkan laju kunci aman karena margin galat fase $\mu$ menyempit tajam. Latihan: jelaskan mengapa parameter $(\mu, \nu, p_Z)$ tidak boleh diubah secara <em>ad-hoc</em> sesudah melihat data klik.</p>
  <h4>Batas Cakupan</h4><p>Optimasi dibahas sebatas metodologi konseptual.</p>
  <h4>Keterkaitan</h4><p>Sangat krusial untuk tautan QKD ruang bebas/satelit (Bab 17). Rujukan: Tomamichel et al. (2012), Nature Commun. 3, 634, doi:10.1038/ncomms1631; Lo, Ma & Chen (2005), doi:10.1103/PhysRevLett.94.230504.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rasio tetap $p_Z = 0{,}99$ di semua jarak sehingga statistik basis $X$ kolaps pada link jarak jauh.</p>
  </details>
  <details>
  <summary><h3>E. Konsep Abort Rate dan Keamanan pada Transmisi Satelit Pendek</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kondisi operasional unik saat jendela komunikasi hanya berlangsung beberapa menit (mis. lintasan orbit LEO 300–500 detik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung anggaran blok yang dapat dikumpulkan dalam satu lintasan satelit dan dampaknya terhadap desain teleskop.</p>
  <h4>Poin bahasan</h4><p>Durasi lintasan LEO ($\sim 300\text{--}500\,\text{s}$); <em>pass-by-pass finite-key</em>; efisiensi pengumpulan foton.</p>
  <h4>Definisi &amp; notasi</h4><p>Total kunci aman per lintasan satelit ditentukan oleh $\ell_{\mathrm{pass}} = \max(0, \ell(N_{\mathrm{pass}}, Q_{\mathrm{pass}}, \varepsilon_{\mathrm{tot}}))$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbesar bukaan teleskop penerima dan laju pengulangan sumber foton ($\ge 100\,\text{MHz}\text{--}1\,\text{GHz}$) agar satu lintasan pendek sudah menembus ambang <em>finite-key</em> tanpa perlu menunggu hari berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika satu lintasan satelit hanya mencatat $5\times 10^4$ klik sifted pada $Q = 3\%$, penalti <em>finite-key</em> dapat memangkas lebih dari separuh kunci bersih dibandingkan bila terkumpul $10^6$ klik! Latihan: identifikasi alasan mengapa menggabungkan data lintas beberapa lintasan berbeda memerlukan kehati-hatian terhadap perubahan kondisi atmosfer/QBER.</p>
  <h4>Batas Cakupan</h4><p>Arsitektur dan anggaran tautan satelit penuh diulas di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dan mengantar lompatan bebas-celah-detektor: MDI-QKD di Bab 12. Rujukan: Tomamichel et al. (2012), Nature Commun. 3, 634, doi:10.1038/ncomms1631; Lo, Ma & Chen (2005), doi:10.1103/PhysRevLett.94.230504.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim laju kunci asimptotik satelit sebagai total kunci yang benar-benar bisa dihasilkan dalam satu lintasan 5 menit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Measurement-Device-Independent QKD (MDI-QKD)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penghapusan seluruh celah keamanan pada sisi detektor melalui pengukuran keadaan Bell bersama di stasiun perantara tak tepercaya.</p>
  <details>
  <summary><h3>A. Motivasi Bebas-Detektor dan Arsitektur Charles Tak Tepercaya</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa penghapusan asumsi detektor ideal mengeliminasi seluruh kelas serangan blinding dan time-shift.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan arsitektur MDI-QKD dengan Alice dan Bob sama-sama bertindak sebagai pengirim serta Charles sebagai pelaksana BSM tak tepercaya.</p>
  <h4>Poin bahasan</h4><p>Perbandingan BB84 terhadap MDI-QKD; peran relai Charles; ketahanan penuh terhadap <em>detector side-channel attacks</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Keadaan sinyal $|\psi_A\rangle, |\psi_B\rangle$; empat keadaan Bell $|\Phi^\pm\rangle, |\Psi^\pm\rangle$; transmisi saluran $\eta_A, \eta_B$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alice dan Bob masing-masing menyiapkan pulsa polarisasi atau <em>time-bin</em> acak, mengirimnya ke Charles yang melakukan interferensi Hong-Ou-Mandel (HOM) dan mengumumkan klik detektor. Pengumuman Charles hanya mengkorelasikan bit tanpa mengungkap nilainya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Charles jujur dan menggunakan BSM optik linier, laju sukses proyeksi ke $|\Psi^-\rangle$ dan $|\Psi^+\rangle$ dibatasi oleh $50\%$ dari insiden dua foton yang tiba bersama. Pada jarak simetris $L = 100\,\text{km}$ ($\eta_A = \eta_B = 10^{-1}$ untuk $50\,\text{km}$ masing-masing), probabilitas koinsidensi berskala $\eta_A \eta_B = 10^{-2}$. Latihan: hitung ulang probabilitas koinsidensi $\eta_A\eta_B$ jika jarak Alice–Charles $30\,\text{km}$ dan Bob–Charles $70\,\text{km}$ pada serat $0{,}2\,\text{dB/km}$.</p>
  <h4>Batas Cakupan</h4><p>MDI-QKD hanya menutup celah sisi detektor; keamanan sumber laser Alice dan Bob tetap harus dijamin melalui karakterisasi pulsa dan decoy state.</p>
  <h4>Keterkaitan</h4><p>Menjawab seluruh serangan detektor pada Bab 10 dan menjadi fondasi untuk Twin-Field QKD di Bab 13. Rujukan: Lo, Curty & Qi (2012), Phys. Rev. Lett. 108, 130503, doi:10.1103/PhysRevLett.108.130503.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa Charles mampu membaca kunci rahasia karena ia menerima kedua pulsa kuantum dari Alice dan Bob.</p>
  </details>
  <details>
  <summary><h3>B. Proyeksi Bell Optik Linier dan Interferensi Hong-Ou-Mandel</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan respons <em>beam splitter</em> 50:50 terhadap pasangan foton tak terbedakan pada masukan stasiun perantara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bagaimana efek <em>photon bunching</em> HOM membedakan $|\Psi^-\rangle$ dan $|\Psi^+\rangle$ tanpa gerbang dua-qubit.</p>
  <h4>Poin bahasan</h4><p>Transformasi <em>beam splitter</em> seimbang; simetri ruang-spin dua foton; keterbatasan $50\%$ diskriminasi Bell linier.</p>
  <h4>Definisi &amp; notasi</h4><p>Operator kreasi $a_H^\dagger, a_V^\dagger, b_H^\dagger, b_V^\dagger$; pemetaan $\hat{a}^\dagger \to (\hat{c}^\dagger + \hat{d}^\dagger)/\sqrt{2}$, $\hat{b}^\dagger \to (\hat{c}^\dagger - \hat{d}^\dagger)/\sqrt{2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keadaan antisimetris $|\Psi^-\rangle$ menghasilkan klik koinsidensi di dua port keluaran berbeda ($c_H^\dagger d_V^\dagger - c_V^\dagger d_H^\dagger$), sedangkan $|\Psi^+\rangle$ keluar di port sama dengan polarisasi ortogonal ($c_H^\dagger c_V^\dagger - d_H^\dagger d_V^\dagger$).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan visibilitas interferensi HOM $V = 0{,}98$, probabilitas galat fase basis $X$ akibat ketidaksempurnaan tumpang-tindih mode adalah $e_X \approx (1 - V)/2 = 1\%$, cukup jauh di bawah ambang kunci positif. Latihan: berapa visibilitas interferensi HOM minimum yang dibutuhkan agar galat fase $e_X$ tetap di bawah $2{,}5\%$?</p>
  <h4>Batas Cakupan</h4><p>Pengukuran penuh empat keadaan Bell tidak mungkin dicapai hanya dengan optik linier dan deteksi pasif tanpa foton tambahan.</p>
  <h4>Keterkaitan</h4><p>Mendukung perhitungan QBER basis $X$ pada Subbab 12C. Rujukan: Lo, Curty & Qi (2012), Phys. Rev. Lett. 108, 130503, doi:10.1103/PhysRevLett.108.130503.</p>
  <h4>Kesalahan umum</h4><p>Menganggap interferensi HOM tetap terjadi meskipun dua laser pengirim memiliki selisih frekuensi di luar lebar pita koherensi pulsa.</p>
  </details>
  <details>
  <summary><h3>C. Integrasi Decoy-State pada MDI-QKD Ganda</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan metode <em>decoy-state</em> dua pengirim untuk mengestimasi hasil (<em>yield</em>) dan galat komponen foton tunggal $(1,1)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan rumus laju kunci rahasia MDI-QKD berbasis pasangan foton tunggal dari Alice dan Bob.</p>
  <h4>Poin bahasan</h4><p>Intensitas $(\mu, \nu, \omega)$ independen; batas bawah $Y_{11}^Z$; batas atas galat fase $e_{11}^X$.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju kunci $R \ge P_{11}^Z Y_{11}^Z [1 - h_2(e_{11}^X)] - Q_{\mu\mu}^Z f_{\text{EC}} h_2(E_{\mu\mu}^Z)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Basis $Z$ digunakan untuk ekstraksi kunci sedangkan basis $X$ dipakai untuk memantau galat fase $e_{11}^X$ melalui koinsidensi pasangan pulsa sinyal dan <em>decoy</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $P_{11}^Z = \mu^2 e^{-2\mu}$ pada $\mu = 0{,}5$, diperoleh $P_{11}^Z = 0{,}25 \times e^{-1} \approx 0{,}0920$. Jika $Y_{11}^Z = 10^{-2}$, $e_{11}^X = 0{,}03$ ($h_2 \approx 0{,}1944$), $E_{\mu\mu}^Z = 0{,}02$ ($h_2 \approx 0{,}1414$), dan $f_{\text{EC}} = 1{,}16$, suku kerahasiaan tunggal $P_{11}^Z Y_{11}^Z(1-h_2(e_{11}^X)) \approx 7{,}41\times 10^{-4}$. Latihan: hitung nilai $P_{11}^Z$ pada $\mu = 0{,}3$ dan bandingkan terhadap $\mu = 0{,}5$.</p>
  <h4>Batas Cakupan</h4><p>Model ini mengasumsikan modulasi intensitas Alice dan Bob bebas korelasi kebocoran fase maupun <em>Trojan-horse</em>.</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi decoy-state satu pengirim pada Bab 9. Rujukan: Lo, Curty & Qi (2012), Phys. Rev. Lett. 108, 130503, doi:10.1103/PhysRevLett.108.130503.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan efisiensi deteksi total $Q_{\mu\mu}$ seolah seluruhnya berasal dari pasangan $(1,1)$ tanpa memisahkan kontribusi multifoton.</p>
  </details>
  <details>
  <summary><h3>D. Penyelarasan Mode Spektral, Temporal, dan Polarisasi</h3></summary>
  <p><strong>Catatan:</strong> Membedah kendala rekayasa praktis untuk menyamakan dua sumber laser independen di stasiun Charles.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis kendala rekayasa praktis untuk menyamakan dua sumber laser independen di stasiun Charles.</p>
  <h4>Poin bahasan</h4><p>Menghitung toleransi waktu tiba, selisih frekuensi, dan drift polarisasi agar visibilitas HOM tetap tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Tumpang-tindih mode gelombang; <em>polarization feedback</em>; <em>laser frequency locking</em> dan sinkronisasi jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Visibilitas HOM $V(\Delta t, \Delta \omega) = \exp[-\Delta t^2/(4\sigma_t^2) - \Delta\omega^2 \sigma_t^2]$ untuk pulsa Gaussian murni.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila lebar pulsa Gaussian $\sigma_t = 100\,\text{ps}$, toleransi agar $\Delta t^2/(4\sigma_t^2) \le 0{,}02$ adalah $|\Delta t| \le 28{,}3\,\text{ps}$, sedangkan stabilitas frekuensi harus memenuhi $|\Delta\nu| = |\Delta\omega|/(2\pi) \le 225\,\text{MHz}$. Latihan: jika lebar pulsa dipersempit menjadi $\sigma_t = 50\,\text{ps}$, berapa batas maksimum $|\Delta t|$ dan $|\Delta \nu|$ untuk toleransi eksponen $0{,}02$?</p>
  <h4>Batas Cakupan</h4><p>Stabilitas serat lapangan pada rentang ratusan kilometer membutuhkan kompensasi aktif polarisasi dan <em>delay</em> kontinu.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perancangan eksperimen lapangan pada Subbab 12F dan stabilisasi fase TF-QKD di Bab 13. Rujukan: Lo, Curty & Qi (2012), Phys. Rev. Lett. 108, 130503, doi:10.1103/PhysRevLett.108.130503.</p>
  <h4>Kesalahan umum</h4><p>Menghitung anggaran rugi serat saja tanpa menyertakan penalti ketidaksamaan waktu tiba dan drift polarisasi.</p>
  </details>
  <details>
  <summary><h3>E. Asimetri Saluran dan Optimasi Intensitas Asimetris</h3></summary>
  <p><strong>Catatan:</strong> Membahas kinerja MDI-QKD ketika jarak Alice–Charles berbeda jauh dari jarak Bob–Charles.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membahas kinerja MDI-QKD ketika jarak Alice–Charles berbeda jauh dari jarak Bob–Charles.</p>
  <h4>Poin bahasan</h4><p>Merancang pemilihan intensitas $(\mu_A, \mu_B)$ berbeda untuk memaksimalkan laju kunci jaringan bintang.</p>
  <h4>Definisi &amp; notasi</h4><p>Rugi asimetris $\eta_A \ne \eta_B$; optimasi <em>joint decoy</em> 4-intensitas; topologi <em>star-network</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio optimal mendekati $\mu_A / \mu_B \approx \eta_B / \eta_A$ guna menyeimbangkan fluks foton tiba di <em>beam splitter</em> Charles.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $L_A = 20\,\text{km}$ ($4\,\text{dB}$, $\eta_A = 0{,}398$) dan $L_B = 80\,\text{km}$ ($16\,\text{dB}$, $\eta_B = 0{,}025$), rasio $\eta_A/\eta_B \approx 15{,}8$. Menyetel $\mu_A$ lebih rendah daripada $\mu_B$ mencegah pasangan $(2,0)$ mendominasi koinsidensi di Charles. Latihan: tentukan rasio $\eta_A/\eta_B$ bila $L_A = 10\,\text{km}$ dan $L_B = 90\,\text{km}$ pada redaman $0{,}2\,\text{dB/km}$.</p>
  <h4>Batas Cakupan</h4><p>Optimasi asimetris penuh memerlukan analisis kunci berhingga dengan jumlah parameter korelasi yang lebih besar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan MDI-QKD dengan arsitektur jaringan banyak-ke-satu di Bab 19. Rujukan: Lo, Curty & Qi (2012), Phys. Rev. Lett. 108, 130503, doi:10.1103/PhysRevLett.108.130503.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan $\mu_A = \mu_B$ pada tautan asimetris sehingga QBER melonjak akibat banjir pulsa multifoton dari simpul terdekat.</p>
  </details>
  <details>
  <summary><h3>F. Kelebihan Relai dan Batas Jarak Maksimum MDI-QKD</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi kurva laju-jarak MDI-QKD terhadap batas SKC tanpa <em>repeater</em> dan pencapaian serat 400+ km.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kurva laju-jarak MDI-QKD terhadap batas SKC tanpa <em>repeater</em> dan pencapaian serat 400+ km.</p>
  <h4>Poin bahasan</h4><p>Membandingkan kebutuhan daya komputasi pasca-pemrosesan serta skalabilitas jaringan MDI-QKD.</p>
  <h4>Definisi &amp; notasi</h4><p>Penskalaan $R \propto \eta = \eta_A \eta_B$; perbandingan terhadap <em>repeaterless bound</em> Pirandola-Laurenza-Ottaviani-Banchi (PLOB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kapasitas saluran <em>lossy</em> murni PLOB: $C_{\text{PLOB}}(\eta) = -\log_2(1 - \eta) \approx 1{,}443\,\eta$ untuk $\eta \ll 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada serat $L = 200\,\text{km}$ ($\alpha = 0{,}2\,\text{dB/km}$, rugi total $40\,\text{dB}$, $\eta = 10^{-4}$), batas PLOB adalah $1{,}443\times 10^{-4}\,\text{bit/pulsa}$. MDI-QKD tetap berskala linier terhadap $\eta$, bukan $\sqrt{\eta}$. Latihan: hitung batas PLOB untuk serat $L = 150\,\text{km}$ ($\alpha = 0{,}2\,\text{dB/km}$) dalam bit per pulsa.</p>
  <h4>Batas Cakupan</h4><p>MDI-QKD tidak melampaui batas PLOB secara asimptotik; lompatan ke penskalaan $\sqrt{\eta}$ dicapai melalui Twin-Field QKD.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan mengantar langsung ke Twin-Field QKD di Bab 13. Rujukan: Lo, Curty & Qi (2012), Phys. Rev. Lett. 108, 130503, doi:10.1103/PhysRevLett.108.130503.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim MDI-QKD sebagai <em>quantum repeater</em> yang mampu melipatgandakan jarak eksponensial.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Twin-Field QKD (TF-QKD) dan Pelampauan Batas PLOB</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas protokol interferensi medan tunggal yang mencapai penskalaan laju kunci sebanding dengan akar kuadrat transmitansi serat.</p>
  <details>
  <summary><h3>A. Prinsip Interferensi Foton Tunggal pada Stasiun Tengah</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mengapa interferensi orde-pertama menggantikan koinsidensi dua-foton sehingga laju kunci berskala $\sqrt{\eta}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa interferensi orde-pertama menggantikan koinsidensi dua-foton sehingga laju kunci berskala $\sqrt{\eta}$.</p>
  <h4>Poin bahasan</h4><p>Merumuskan mekanisme penyandian fase kembar Alice dan Bob pada pulsa koheren redup di stasiun Charlie.</p>
  <h4>Definisi &amp; notasi</h4><p>Interferensi foton tunggal (<em>single-photon interference</em>); <em>twin fields</em>; pelampauan batas PLOB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Amplitudo tiba di Charlie $\sqrt{\eta_A}\alpha_A$ dan $\sqrt{\eta_B}\alpha_B$; laju klik tunggal berskala $\sqrt{\eta} = 10^{-\alpha L/20}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada serat $L = 400\,\text{km}$ ($\alpha = 0{,}2\,\text{dB/km}$, rugi total $80\,\text{dB}$), transmitansi ujung-ke-ujung adalah $\eta = 10^{-8}$, tetapi dari tiap ujung ke Charlie hanya $40\,\text{dB}$ sehingga $\sqrt{\eta} = 10^{-4}$—empat orde besaran lebih tinggi. Latihan: bandingkan $\eta$ dan $\sqrt{\eta}$ pada serat $L = 300\,\text{km}$ dengan redaman $0{,}2\,\text{dB/km}$.</p>
  <h4>Batas Cakupan</h4><p>TF-QKD tetap membutuhkan stabilitas fase optik antara dua jalur serat panjang, bukan sekadar visibilitas intensitas.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan arsitektur stasiun tengah tak tepercaya dari Bab 12. Rujukan: Lucamarini et al. (2018), Nature 557, 400–403, doi:10.1038/s41586-018-0066-6.</p>
  <h4>Kesalahan umum</h4><p>Menyangka bahwa TF-QKD mengkloning atau memperkuat sinyal kuantum di tengah saluran serat.</p>
  </details>
  <details>
  <summary><h3>B. Varian Sending-or-Not-Sending (SNS) dan Phase-Matching (PM)</h3></summary>
  <p><strong>Catatan:</strong> Menimbang dua keluarga bukti keamanan TF-QKD paling mapan pasca makalah Lucamarini et al. (2018).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan dua keluarga bukti keamanan TF-QKD paling mapan pasca makalah Lucamarini et al. (2018).</p>
  <h4>Poin bahasan</h4><p>Menyajikan aturan penyandian bit dan pemeriksaan galat fase pada SNS-TF-QKD dan PM-QKD.</p>
  <h4>Definisi &amp; notasi</h4><p>SNS-TF-QKD (bit 1 = kirim pulsa, bit 0 = vakum); PM-QKD (penyandian fase $0/\pi$ dengan pencocokan irisan fase).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada PM-QKD, Alice dan Bob mengacak fase $\rho_A, \rho_B \in [0, 2\pi)$ lalu memilih irisan $M$ sehingga $|\rho_A - \rho_B| \le 2\pi/M$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $M = 16$ irisan fase dipakai, peluang pencocokan kasar adalah $1/16$ tetapi penalti <em>phase misalignment</em> intrinsik akibat ketidakcocokan fase terbatas pada $\sin^2(\pi/M) = \sin^2(\pi/16) \approx 3{,}8\%$. Latihan: hitung penalti <em>phase misalignment</em> intrinsik $\sin^2(\pi/M)$ jika jumlah irisan fase dinaikkan menjadi $M = 32$.</p>
  <h4>Batas Cakupan</h4><p>SNS-TF-QKD lebih toleran terhadap <em>phase misalignment</em> besar dibanding PM-QKD, namun membutuhkan karakterisasi rasio vakum yang ketat.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar analisis keamanan formal pada Subbab 13C. Rujukan: Lucamarini et al. (2018), Nature 557, 400–403, doi:10.1038/s41586-018-0066-6.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan rumus decoy-state BB84 langsung ke protokol TF-QKD tanpa memodifikasi keterikatan fase global.</p>
  </details>
  <details>
  <summary><h3>C. Bukti Keamanan dan Ketahanan terhadap Serangan Stasiun Tengah</h3></summary>
  <p><strong>Catatan:</strong> Membahas reduksi keamanan TF-QKD menjadi protokol berbasis keterbelitan ekuivalen terhadap seluruh serangan koheren.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membahas reduksi keamanan TF-QKD menjadi protokol berbasis keterbelitan ekuivalen terhadap seluruh serangan koheren.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan peran pulsa referensi/decoy untuk membatasi galat fase akibat Eve yang mengendalikan Charlie.</p>
  <h4>Definisi &amp; notasi</h4><p>Keadaan koheren terkunci fase (<em>phase-locked coherent states</em>); batas atas kebocoran informasi; <em>universal composability</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Komponen sinyal diekspansi dalam basis Fock: $|\sqrt{\mu}e^{i\phi}\rangle = e^{-\mu/2}\sum_n \frac{\mu^{n/2}e^{in\phi}}{\sqrt{n!}}|n\rangle$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $\mu = 0{,}05$ pada TF-QKD, probabilitas vakum adalah $e^{-0{,}05} = 0{,}9512$, satu foton $0{,}0476$, dan dua foton ke atas hanya $0{,}0012$, membatasi ketat potensi serangan pemisahan foton. Latihan: hitung peluang vakum, 1-foton, dan $\ge 2$-foton untuk pulsa koheren berintensitas $\mu = 0{,}02$.</p>
  <h4>Batas Cakupan</h4><p>Keamanan mengasumsikan sumber laser Alice dan Bob bebas kebocoran informasi korelasi fase ke saluran publik.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan perangkat analitis Shor-Preskill (Bab 6) dan decoy state (Bab 9). Rujukan: Lucamarini et al. (2018), Nature 557, 400–403, doi:10.1038/s41586-018-0066-6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pengumuman indeks irisan fase tidak membocorkan informasi kepada Charlie bila jumlah irisan terlalu besar.</p>
  </details>
  <details>
  <summary><h3>D. Penguncian Frekuensi Laser dan Kompensasi Drift Fase Serat</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan tantangan teknis menjaga beda fase kedua lengan serat di bawah puluhan miliradian per milidetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan tantangan teknis menjaga beda fase kedua lengan serat di bawah puluhan miliradian per milidetik.</p>
  <h4>Poin bahasan</h4><p>Merancang sistem <em>optical frequency locking</em>, <em>dual-band stabilization</em>, dan estimasi laju <em>phase drift</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Stabilitas laser $< 1\,\text{Hz}$; drift fase serat $\sigma_{\dot\phi}$; teknik <em>optical phase-locked loop</em> (OPLL).</p>
  <h4>Rumus &amp; prosedur</h4><p>Menurut pengukuran lapangan Lucamarini et al. (2018), standar deviasi laju drift fase pada gulungan serat $550\,\text{km}$ sekitar $6{,}0\,\text{rad\,ms}^{-1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Agar pergeseran fase antar-pulsa referensi tetap di bawah $0{,}1\,\text{rad}$, jeda pengiriman pulsa koreksi fase tidak boleh melampaui $\Delta t \le 0{,}1 / 6{,}0 \approx 16{,}7\,\mu\text{s}$ (frekuensi koreksi $\ge 60\,\text{kHz}$). Latihan: jika laju drift fase lapangan mencapai $12\,\text{rad\,ms}^{-1}$, berapa frekuensi koreksi fase minimum agar pergeseran $< 0{,}1\,\text{rad}$?</p>
  <h4>Batas Cakupan</h4><p>Pada serat bawah tanah atau udara yang bergetar akibat lalu lintas dan cuaca, drift fase dapat jauh lebih cepat dibandingkan gulungan laboratorium.</p>
  <h4>Keterkaitan</h4><p>Berinteraksi langsung dengan desain perangkat keras laser dan detektor Bab 16. Rujukan: Lucamarini et al. (2018), Nature 557, 400–403, doi:10.1038/s41586-018-0066-6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan fluktuasi akustik dan termal serat sehingga visibilitas interferensi runtuh dalam hitungan detik.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Eksperimen Jarak Jauh dan Perbandingan Kurva PLOB</h3></summary>
  <p><strong>Catatan:</strong> Memetakan metodologi membandingkan laju kunci TF-QKD aktual terhadap batas teoritis PLOB pada $L = 300\text{--}550\,\text{km}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan metodologi membandingkan laju kunci TF-QKD aktual terhadap batas teoritis PLOB pada $L = 300\text{--}550\,\text{km}$.</p>
  <h4>Poin bahasan</h4><p>Menghitung rasio pelampauan batas PLOB dan mengidentifikasi rugi dominan pada sistem eksperimen.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio $R_{\text{TF}} / C_{\text{PLOB}}$; <em>dark count rate</em> (DCR) SNSPD; <em>effective attenuation</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada $L = 500\,\text{km}$ ($\alpha = 0{,}2\,\text{dB/km}$, rugi $100\,\text{dB}$), batas PLOB hanya $1{,}443\times 10^{-10}\,\text{bit/pulsa}$, sedangkan skala $\sqrt{\eta} = 10^{-5}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika laju pengulangan laser $1\,\text{GHz}$, batas PLOB pada $500\,\text{km}$ hanya menghasilkan sekitar $0{,}14\,\text{bps}$, sementara TF-QKD yang melampaui batas satu orde besaran dapat mencapai $> 1\,\text{bps}$ dengan DCR SNSPD di bawah $10\,\text{Hz}$. Latihan: hitung batas PLOB dalam bps pada $L = 400\,\text{km}$ ($\alpha = 0{,}2\,\text{dB/km}$) untuk laju laser $500\,\text{MHz}$.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi harus memakai efisiensi detektor dan rugi kopling aktual, bukan mengasumsikan detektor ideal.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan membandingkannya dengan arsitektur <em>quantum repeater</em> sesungguhnya di Buku 13. Rujukan: Lucamarini et al. (2018), Nature 557, 400–403, doi:10.1038/s41586-018-0066-6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pelampauan PLOB di laboratorium dengan serat ultra-low-loss ($0{,}16\,\text{dB/km}$) otomatis berlaku pada serat telekomunikasi tua ($0{,}25\,\text{dB/km}$).</p>
  </details>
  <details>
  <summary><h3>F. Keterbatasan Operasional dan Trade-Off TF-QKD</h3></summary>
  <p><strong>Catatan:</strong> Menimbang kompleksitas stabilisasi fase terhadap kebutuhan jaringan metropolitan vs tulang punggung antarkota.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menimbang kompleksitas stabilisasi fase terhadap kebutuhan jaringan metropolitan vs tulang punggung antarkota.</p>
  <h4>Poin bahasan</h4><p>Menyusun kriteria pemilihan antara BB84 decoy, MDI-QKD, dan TF-QKD berdasarkan jarak serta lingkungan fisik.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks keputusan arsitektur QKD; biaya laser <em>ultra-narrow linewidth</em>; waktu <em>uptime</em> stabilisasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi multi-kriteria: jarak tautan $L$, tingkat getaran serat, anggaran sumber daya, dan syarat model kepercayaan detektor.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tautan metro $L < 50\,\text{km}$ (rugi $< 10\,\text{dB}$), BB84 decoy menawarkan laju kunci ratusan kbps hingga Mbps dengan kompleksitas jauh lebih rendah daripada TF-QKD. Latihan: susun satu alasan kuantitatif mengapa BB84 decoy lebih tepat daripada TF-QKD untuk tautan kampus sepanjang $8\,\text{km}$.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan protokol harus berbasis total biaya kepemilikan dan ketersediaan tautan, bukan semata rekor jarak puncak.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori TF-QKD dengan perencanaan jaringan QKD di Bab 19. Rujukan: Lucamarini et al. (2018), Nature 557, 400–403, doi:10.1038/s41586-018-0066-6.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan implementasi TF-QKD untuk tautan antar-gedung pendek padahal stabilisasi fase hanya menambah titik kegagalan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Device-Independent QKD (DI-QKD) dan Uji Bell Bebas-Celah</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas paradigma keamanan tertinggi di mana keabsahan kunci diverifikasi murni dari pelanggaran ketaksamaan Bell tanpa mempercayai spesifikasi internal perangkat.</p>
  <details>
  <summary><h3>A. Konsep Keamanan Bebas-Perangkat dan Asumsi Minimum</h3></summary>
  <p><strong>Catatan:</strong> Memetakan asumsi yang tetap diperlukan dalam DI-QKD meski perangkat diperlakukan sebagai kotak hitam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan asumsi yang tetap diperlukan dalam DI-QKD meski perangkat diperlakukan sebagai kotak hitam.</p>
  <h4>Poin bahasan</h4><p>Membedakan <em>measurement independence</em>, isolasi laboratorium, dan keabsahan teori kuantum dalam model keamanan.</p>
  <h4>Definisi &amp; notasi</h4><p>DI-QKD; <em>black-box model</em>; <em>no-signaling</em>; penutupan celah lokalitas dan celah deteksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Korelasi teramati $P(a,b \mid x,y)$; nilai CHSH $S = E(0,0) + E(0,1) + E(1,0) - E(1,1)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila $S = 2{,}8284$ (nilai maksimum Tsirelson $2\sqrt{2}$) dan QBER $Q = 0$, informasi Eve terbatas penuh sehingga laju kunci asimptotik mencapai $1\,\text{bit/pasangan}$. Latihan: jelaskan mengapa nilai $S = 2{,}5$ saja tidak otomatis menjamin keamanan jika laboratorium Alice tidak terisolasi secara fisik.</p>
  <h4>Batas Cakupan</h4><p>Asumsi laboratorium terisolasi (tidak ada pemancar tersembunyi di dalam kotak Alice/Bob) tetap mutlak diperlukan dan tidak dapat digantikan oleh uji Bell.</p>
  <h4>Keterkaitan</h4><p>Memperluas protokol E91 (Bab 4) dengan bukti keamanan kuantitatif modern. Rujukan: Acín et al. (2007), Phys. Rev. Lett. 98, 230501, doi:10.1103/PhysRevLett.98.230501; Scarani et al. (2009), doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Mengira DI-QKD tidak membutuhkan asumsi apa pun termasuk kebebasan pemilihan basis acak (QRNG) atau keamanan fisik ruangan.</p>
  </details>
  <details>
  <summary><h3>B. Batas Keamanan Acín et al. (2007) untuk Serangan Kolektif</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kaitan eksplisit antara pelanggaran CHSH $S$, QBER $Q$, dan kapasitas informasi Eve.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan kaitan eksplisit antara pelanggaran CHSH $S$, QBER $Q$, dan kapasitas informasi Eve.</p>
  <h4>Poin bahasan</h4><p>Menghitung ambang nilai $S$ dan $Q$ minimum agar laju kunci DI-QKD tetap positif.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas entropi Holevo $\chi(B:E)$ sebagai fungsi $S$; teorema Acín et al. (2007).</p>
  <h4>Rumus &amp; prosedur</h4><p>Laju kunci DI-QKD: $r \ge 1 - h_2(Q) - h_2\!\left(\frac{1 + \sqrt{(S/2)^2 - 1}}{2}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $S = 2{,}4$ dan $Q = 2\%$ ($h_2(0{,}02) \approx 0{,}1414$), diperoleh $\sqrt{1{,}2^2 - 1} = \sqrt{0{,}44} \approx 0{,}6633$, sehingga $h_2((1+0{,}6633)/2) = h_2(0{,}8317) \approx 0{,}6539$, menyisakan laju kunci positif $r \approx 0{,}2047\,\text{bit/pasangan}$. Latihan: hitung laju kunci DI-QKD asimptotik pada $S = 2{,}6$ dan $Q = 1\%$ menggunakan batas Acín et al. (2007).</p>
  <h4>Batas Cakupan</h4><p>Rumus ini berlaku pada batas asimptotik terhadap serangan kolektif dengan perangkat i.i.d.; versi <em>entropy accumulation theorem</em> (EAT) diperlukan untuk serangan koheren berhingga.</p>
  <h4>Keterkaitan</h4><p>Membandingkan efisiensi kunci DI-QKD terhadap BB84 (Bab 6). Rujukan: Acín et al. (2007), Phys. Rev. Lett. 98, 230501, doi:10.1103/PhysRevLett.98.230501; Scarani et al. (2009), doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $S > 2$ saja sebagai syarat cukup tanpa memeriksa apakah suku $h_2(Q) + \chi(S)$ sudah melampaui $1$.</p>
  </details>
  <details>
  <summary><h3>C. Ambang Efisiensi Deteksi dan Celah Fair-Sampling</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mengapa celah deteksi (<em>detection loophole</em>) jauh lebih mematikan pada DI-QKD dibandingkan QKD standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa celah deteksi (<em>detection loophole</em>) jauh lebih mematikan pada DI-QKD dibandingkan QKD standar.</p>
  <h4>Poin bahasan</h4><p>Menghitung efisiensi deteksi total minimum agar uji Bell CHSH bebas-celah dapat dicapai.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi ujung-ke-ujung $\eta_{\text{tot}}$; strategi <em>local deterministic assignment</em> untuk peristiwa tak terdeteksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk keadaan terbelit maksimal CHSH, ambang bebas-celah adalah $\eta_{\text{tot}} > 2/(\sqrt{2}+1) \approx 82{,}8\%$; untuk keadaan terbelit parsial Eberhard dapat turun menuju $\approx 66{,}7\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika efisiensi saluran serat $\eta_{\text{ch}} = 0{,}5$ ($L \approx 15\,\text{km}$ pada $0{,}2\,\text{dB/km}$) dan efisiensi detektor $\eta_d = 0{,}95$, efisiensi total hanya $0{,}475 < 0{,}667$ sehingga DI-QKD murni langsung tanpa <em>heralding</em> gagal menutup celah deteksi. Latihan: berapa jarak serat maksimum ($0{,}2\,\text{dB/km}$) agar efisiensi total $\eta_{\text{ch}}\eta_d$ tetap melampaui $0{,}667$ bila $\eta_d = 0{,}98$?</p>
  <h4>Batas Cakupan</h4><p>Penerapan DI-QKD jarak jauh mensyaratkan <em>event-ready</em> (<em>heralded</em>) entanglement untuk memisahkan kerugian saluran dari efisiensi baca detektor.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keterbatasan saluran dengan protokol <em>entanglement swapping</em> pada Buku 13. Rujukan: Acín et al. (2007), Phys. Rev. Lett. 98, 230501, doi:10.1103/PhysRevLett.98.230501; Scarani et al. (2009), doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan pascaseleksi (<em>post-selection</em>) pada klik detektor sambil tetap mengklaim keamanan bebas-perangkat.</p>
  </details>
  <details>
  <summary><h3>D. Serangan Memori dan Komposabilitas dalam DI-QKD</h3></summary>
  <p><strong>Catatan:</strong> Membahas bahaya perangkat yang menyimpan riwayat bit kunci lama lalu membocorkannya pada sesi uji publik berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membahas bahaya perangkat yang menyimpan riwayat bit kunci lama lalu membocorkannya pada sesi uji publik berikutnya.</p>
  <h4>Poin bahasan</h4><p>Merumuskan pembatasan ketat penggunaan ulang perangkat keras dalam standar komposabilitas universal.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Memory attack</em> Barrett-Colbeck-Kent; isolasi perangkat; <em>fresh-device assumption</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika perangkat dipakai ulang tanpa sanitasi total, kebocoran 1 bit pada pengumuman publik sesi ke-2 dapat mengungkap informasi kunci sesi ke-1.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam protokol dengan $N$ ronde berturut-turut, kegagalan mengisolasi memori perangkat mereduksi <em>universally composable security</em> menjadi tidak berlaku meskipun statistik CHSH setiap blok terlihat ideal. Latihan: usulkan satu prosedur sanitasi fisik atau penghentian sesi untuk memitigasi serangan memori pada perangkat DI-QKD.</p>
  <h4>Batas Cakupan</h4><p>Masalah memori bukan celah teori Bell, melainkan konsekuensi tidak adanya pengawasan atas saluran samping fisik saat perangkat digunakan ulang.</p>
  <h4>Keterkaitan</h4><p>Beririsan dengan kajian keamanan saluran samping pada Bab 10. Rujukan: Acín et al. (2007), Phys. Rev. Lett. 98, 230501, doi:10.1103/PhysRevLett.98.230501; Scarani et al. (2009), doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sebuah kotak DI-QKD yang sudah lulus uji sekali aman digunakan selamanya tanpa isolasi elektromagnetik.</p>
  </details>
  <details>
  <summary><h3>E. Demonstrasi Eksperimen Modern dan Kesiapan Komersial</h3></summary>
  <p><strong>Catatan:</strong> Meninjau posisi DI-QKD terkini menggunakan atom/ion terjebak dan pasangan foton <em>heralded</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meninjau posisi DI-QKD terkini menggunakan atom/ion terjebak dan pasangan foton <em>heralded</em>.</p>
  <h4>Poin bahasan</h4><p>Menilai celah antara laju kunci eksperimen DI-QKD (bps) terhadap kebutuhan industri (kbps–Mbps).</p>
  <h4>Definisi &amp; notasi</h4><p>Platform atom netral, ion terjebak, pusat NV intan; laju kunci berhingga; batas jarak demonstrasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan kuantitatif orde besaran: laju kunci eksperimen DI-QKD berada pada kisaran beberapa bit per detik dengan jarak puluhan hingga ratusan meter (serat/ruang bebas pendek).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mengenkripsi aliran data $1\,\text{Mbps}$ dengan OTP, dibutuhkan laju kunci $10^6$ kali lebih tinggi dari eksperimen DI-QKD saat ini; karena itu DI-QKD terutama ditujukan untuk distribusi kunci benih (<em>seed</em>) berkeamanan ekstrem. Latihan: jika laju kunci DI-QKD eksperimen $10\,\text{bps}$, berapa lama waktu yang dibutuhkan untuk mengumpulkan satu kunci benih AES-256?</p>
  <h4>Batas Cakupan</h4><p>Kemajuan detektor SNSPD dan <em>heralding</em> efisiensi tinggi dapat mempercepat adopsi DI-QKD di lingkungan kampus/laboratorium sebelum jaringan kota.</p>
  <h4>Keterkaitan</h4><p>Menutup blok protokol variabel-diskret (DV-QKD) dan mengantar ke variabel-kontinu (CV-QKD) di Bab 15. Rujukan: Acín et al. (2007), Phys. Rev. Lett. 98, 230501, doi:10.1103/PhysRevLett.98.230501; Scarani et al. (2009), doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Merekomendasikan DI-QKD sebagai pengganti langsung BB84 komersial saat ini untuk tautan antarkota.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Continuous-Variable QKD (CV-QKD) dan Deteksi Homodin</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pengkodean kunci pada kuadratur amplitudo dan fase cahaya menggunakan detektor homodin/heterodin yang kompatibel dengan infrastruktur telekomunikasi klasik.</p>
  <details>
  <summary><h3>A. Kuadratur Medan Optik dan Prinsip Ketidakpastian Heisenberg</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan representasi ruang fase keadaan koheren dalam kuadratur $(\hat{q}, \hat{p})$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan representasi ruang fase keadaan koheren dalam kuadratur $(\hat{q}, \hat{p})$.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan bagaimana batas <em>shot-noise</em> mencegah penyadap mengukur kedua kuadratur sekaligus secara sempurna.</p>
  <h4>Definisi &amp; notasi</h4><p>Operator anihilasi $\hat{a}$; kuadratur $\hat{q}, \hat{p}$; satuan <em>shot-noise unit</em> (SNU).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\hat{q} = \hat{a} + \hat{a}^\dagger$, $\hat{p} = -i(\hat{a} - \hat{a}^\dagger)$, dengan $[\hat{q}, \hat{p}] = 2i$ dan $\Delta q^2 \Delta p^2 \ge 1$ (variansi vakum $V_0 = 1\,\text{SNU}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Keadaan koheren $|x_A + ip_A\rangle$ memiliki sebaran Gaussian isotropik bervariansi $1\,\text{SNU}$ di setiap arah kuadratur; penyadap tidak dapat membedakan dua keadaan yang berjarak $\Delta\alpha \le 1$ tanpa menimbulkan gangguan terukur. Latihan: periksa apakah sepasang keadaan koheren dengan selisih amplitudo $\Delta\alpha = 0{,}5$ memenuhi batas ketidakpastian $\Delta q^2\Delta p^2 \ge 1$.</p>
  <h4>Batas Cakupan</h4><p>Konvensi faktor $2$ pada definisi kuadratur dapat berbeda antar-literatur ($V_0 = 1/4, 1/2$, atau $1$); konsistensi satuan SNU wajib dijaga.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi kontras antara DV-QKD (Bab 2–14) dan CV-QKD. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan variansi vakum $V_0$ dengan <em>dark count rate</em> pada detektor foton tunggal.</p>
  </details>
  <details>
  <summary><h3>B. Protokol GG02 dengan Modulasi Gaussian</h3></summary>
  <p><strong>Catatan:</strong> Merinci alur pengiriman, pengukuran, dan penyandian kunci protokol Grosshans-Grangier (GG02).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merinci alur pengiriman, pengukuran, dan penyandian kunci protokol Grosshans-Grangier (GG02).</p>
  <h4>Poin bahasan</h4><p>Menghitung variansi modulasi $V_A$, daya rata-rata sinyal, dan parameter saluran $(T, \varepsilon)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Modulasi Gaussian kontinyu; <em>homodyne detection</em> (ukur 1 kuadratur) vs <em>heterodyne detection</em> (ukur 2 kuadratur sekaligus).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah foton rata-rata per pulsa $\bar{n} = V_A/4$ (konvensi $V_0=1$); variansi total keluaran Bob $V_B = T(V_A + 1 + \varepsilon) + \text{noise detektor}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $V_A = 4\,\text{SNU}$, maka rata-rata hanya $\bar{n} = 1\,\text{foton/pulsa}$. Pada transmisi $T = 0{,}1$ ($10\,\text{dB}$) dan <em>excess noise</em> $\varepsilon = 0{,}01\,\text{SNU}$, kontribusi sinyal di Bob adalah $TV_A = 0{,}4\,\text{SNU}$ di atas noise vakum $1\,\text{SNU}$. Latihan: hitung kontribusi sinyal $TV_A$ di keluaran Bob bila $V_A = 6\,\text{SNU}$ dan rugi saluran $15\,\text{dB}$ ($T \approx 0{,}0316$).</p>
  <h4>Batas Cakupan</h4><p>CV-QKD sangat sensitif terhadap <em>excess noise</em> $\varepsilon$; peningkatan beberapa persen SNU dapat memangkas jarak aman secara drastis.</p>
  <h4>Keterkaitan</h4><p>Mendukung derivasi laju kunci dengan <em>reverse reconciliation</em> pada Subbab 15D. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan $V_A$ setinggi mungkin tanpa batas dengan mengira laju kunci selalu naik monoton; nyatanya <em>phase noise</em> laser turut membesar sebanding dengan $V_A$.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi Homodin Seimbang dan Local Oscillator (LO)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan prinsip penguatan optik sinyal lemah melalui pencampuran dengan <em>local oscillator</em> kuat pada fotodioda PIN standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip penguatan optik sinyal lemah melalui pencampuran dengan <em>local oscillator</em> kuat pada fotodioda PIN standar.</p>
  <h4>Poin bahasan</h4><p>Membandingkan arsitektur <em>transmitted LO</em> (TLO) terhadap <em>local LO</em> (LLO) dalam perspektif keamanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Detektor homodin seimbang (<em>balanced homodyne detector</em>); CMRR; <em>wavelength/polarization multiplexing</em>; kerentanan serangan LO.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arus selisih $i_-(t) \propto |\alpha_{\text{LO}}| (\hat{q}\cos\theta + \hat{p}\sin\theta)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan daya LO $1\,\text{mW}$ dan efisiensi kuantum fotodioda $\eta_d = 0{,}8$, <em>shot-noise</em> LO mendominasi <em>electronic noise</em> amplifier sehingga sinyal sub-foton tetap terbaca pada suhu ruang tanpa kriogenik. Latihan: jelaskan secara singkat mengapa arsitektur <em>local LO</em> menghilangkan celah serangan kalibrasi intensitas LO.</p>
  <h4>Batas Cakupan</h4><p>Pada arsitektur TLO, Eve dapat memanipulasi intensitas LO (serangan kalibrasi) untuk menyembunyikan <em>excess noise</em>; LLO menghilangkan celah tersebut namun membutuhkan estimasi fase yang cermat.</p>
  <h4>Keterkaitan</h4><p>Berinteraksi dengan diskusi keamanan saluran samping pada Bab 10. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Menganggap deteksi homodin kebal terhadap seluruh serangan fisik karena tidak menggunakan detektor APD/SNSPD.</p>
  </details>
  <details>
  <summary><h3>D. Reverse Reconciliation dan Pelampauan Batas 3 dB</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa <em>reverse reconciliation</em> (RR) memungkinkan CV-QKD melampaui batas rugi $3\,\text{dB}$ milik <em>direct reconciliation</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan mengapa <em>reverse reconciliation</em> (RR) memungkinkan CV-QKD melampaui batas rugi $3\,\text{dB}$ milik <em>direct reconciliation</em>.</p>
  <h4>Poin bahasan</h4><p>Menghitung laju kunci rahasia asimptotik $K = \beta I_{AB} - \chi_{BE}$ untuk serangan kolektif.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi rekonsiliasi $\beta$; informasi mutual Shannon $I_{AB}$; batas Holevo $\chi_{BE}$ antara Bob dan Eve.</p>
  <h4>Rumus &amp; prosedur</h4><p>$I_{AB} = \frac{1}{2}\log_2\frac{V_B}{V_{B \mid A}}$ (homodin); laju kunci $K = \beta I_{AB} - \chi_{BE}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rugi saluran $10\,\text{dB}$ ($T = 0{,}1$), <em>direct reconciliation</em> selalu menghasilkan $I_{AB} < \chi_{AE}$ (kunci nol). Dengan <em>reverse reconciliation</em>, Alice mengoreksi datanya agar cocok dengan Bob, sehingga $K > 0$ tetap bertahan melewati $50\text{--}100\,\text{km}$ asalkan $\beta \ge 0{,}95$ dan $\varepsilon$ kecil. Latihan: hitung $I_{AB}$ homodin jika $V_B = 1{,}4\,\text{SNU}$ dan variansi bersyarat $V_{B\mid A} = 1{,}01\,\text{SNU}$.</p>
  <h4>Batas Cakupan</h4><p>Mendekati efisiensi $\beta \ge 0{,}95$ pada rasio sinyal-terhadap-derau (SNR) sangat rendah membutuhkan kode LDPC multi-edge-type berpanjang blok besar.</p>
  <h4>Keterkaitan</h4><p>Membandingkan peran rekonsiliasi CV-QKD dengan LDPC/Cascade DV-QKD di Bab 7. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor $\beta < 1$ dalam simulasi sehingga jarak maksimum CV-QKD tampak dua kali lebih jauh dari realitas.</p>
  </details>
  <details>
  <summary><h3>E. Modulasi Diskret (DM-CV-QKD) dan Kompatibilitas DSP</h3></summary>
  <p><strong>Catatan:</strong> Meninjau pergeseran dari modulasi Gaussian ideal ke konstelasi QPSK/QAM yang ramah perangkat telekomunikasi komersial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meninjau pergeseran dari modulasi Gaussian ideal ke konstelasi QPSK/QAM yang ramah perangkat telekomunikasi komersial.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan tantangan pembuktian keamanan ketat untuk jumlah titik konstelasi terbatas.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstelasi 4-state (QPSK), 16-QAM, 64-QAM; <em>semidefinite programming</em> (SDP) untuk batas Holevo numerik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemetaan simbol diskret $k \in \{0,\dots,M-1\}$ ke keadaan koheren $|\alpha_k\rangle$ berprobabilitas $p_k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan menggunakan $16$-QAM berbentuk Gaussian probabilistik, laju kunci mendekati lebih dari $90\%$ kinerja modulasi Gaussian kontinyu dengan kompleksitas DAC/DSP yang jauh lebih rendah. Latihan: sebutkan satu risiko keamanan utama jika batas Holevo Gaussian diterapkan langsung pada konstelasi QPSK diskret.</p>
  <h4>Batas Cakupan</h4><p>Klaim keamanan DM-CV-QKD membutuhkan pembuktian numerik SDP yang akurat dan analisis kunci berhingga khusus.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan CV-QKD dengan koeksistensi jaringan serat DWDM pada Bab 20. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus analitis $\chi_{BE}$ Gaussian murni langsung pada konstelasi QPSK 4-keadaan.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan Strategis DV-QKD dan CV-QKD</h3></summary>
  <p><strong>Catatan:</strong> Menyusun perbandingan kuantitatif kedua keluarga protokol berdasarkan detektor, jarak, koeksistensi WDM, dan kematangan standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun perbandingan kuantitatif kedua keluarga protokol berdasarkan detektor, jarak, koeksistensi WDM, dan kematangan standar.</p>
  <h4>Poin bahasan</h4><p>Menentukan skenario optimal penggunaan CV-QKD dibanding DV-QKD di lingkungan operator telekomunikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu operasi (suhu ruang vs kriogenik); ketahanan terhadap Raman <em>background noise</em>; kecepatan simbol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks kriteria: jarak target, biaya detektor, toleransi cahaya liar klasik, dan ketersediaan ASIC/FPGA telekomunikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tautan metro $L = 10\text{--}40\,\text{km}$ yang padat lalu lintas klasik DWDM, deteksi homodin CV-QKD bekerja seperti filter spektral sangat sempit yang menekan noise Raman secara alami tanpa memerlukan detektor SNSPD kriogenik. Latihan: pilih antara DV-QKD dan CV-QKD untuk tautan metro $25\,\text{km}$ di serat padat DWDM tanpa ruang kriogenik, disertai alasannya.</p>
  <h4>Batas Cakupan</h4><p>Untuk jarak ekstrem $> 100\,\text{km}$, DV-QKD (decoy BB84/MDI/TF-QKD) masih unggul dalam jangkauan maksimum.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dan menjadi dasar pemilihan komponen fisik Bab 16 serta integrasi serat Bab 20. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Menganggap CV-QKD selalu lebih murah dan lebih baik dari DV-QKD di semua panjang tautan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Sumber Foton Tunggal, Detektor SNSPD, dan SPAD</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perangkat keras inti pembangkitan dan pendeteksian foton tunggal beserta metrik kinerjanya yang menentukan laju kunci dan jarak aman QKD.</p>
  <details>
  <summary><h3>A. Metrik Kinerja Detektor Foton Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan parameter teknis utama yang masuk langsung ke persamaan simulasi QBER dan laju kunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan parameter teknis utama yang masuk langsung ke persamaan simulasi QBER dan laju kunci.</p>
  <h4>Poin bahasan</h4><p>Menghitung kontribusi <em>dark count</em> dan efisiensi deteksi terhadap QBER efektif pada jarak jauh.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi deteksi ($\eta_d$); <em>dark count rate</em> (DCR); <em>dead time</em> ($\tau_d$); <em>timing jitter</em>; <em>afterpulsing probability</em> ($p_a$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\text{QBER}_{\text{dark}} \approx \frac{Y_0 / 2}{\eta_{\text{ch}}\eta_d \mu + Y_0}$, dengan $Y_0 = \text{DCR} \cdot \Delta t_{\text{gate}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $\Delta t_{\text{gate}} = 1\,\text{ns}$ dan $\text{DCR} = 100\,\text{Hz}$, maka $Y_0 = 10^{-7}\,\text{klik/pulsa}$. Pada $\mu = 0{,}5$, $\eta_d = 0{,}8$, dan jarak di mana $\eta_{\text{ch}} = 10^{-6}$, laju sinyal hanya $4\times 10^{-7}$, sehingga $\text{QBER}_{\text{dark}} \approx 0{,}5\times 10^{-7}/(5\times 10^{-7}) = 10\%$—mendekati batas mati BB84. Latihan: hitung ulang $\text{QBER}_{\text{dark}}$ pada $\eta_{\text{ch}} = 10^{-6}$ jika jendela waktu gerbang dipersempit menjadi $\Delta t_{\text{gate}} = 200\,\text{ps}$.</p>
  <h4>Batas Cakupan</h4><p>Pengurangan <em>timing jitter</em> memungkinkan penyempitan jendela waktu gerbang sehingga $Y_0$ turun drastis tanpa menurunkan $\eta_d$.</p>
  <h4>Keterkaitan</h4><p>Menyediakan parameter perangkat keras bagi seluruh simulasi Bab 9, 12, dan 13. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan dua detektor hanya dari efisiensi puncak $\eta_d$ sambil mengabaikan perbedaan DCR empat orde besaran.</p>
  </details>
  <details>
  <summary><h3>B. Detektor InGaAs/InP SPAD untuk Panjang Gelombang Telekomunikasi</h3></summary>
  <p><strong>Catatan:</strong> Membahas prinsip kerja <em>avalanche photodiode</em> mode Geiger pada $1550\,\text{nm}$ serta teknik <em>gating</em> kecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membahas prinsip kerja <em>avalanche photodiode</em> mode Geiger pada $1550\,\text{nm}$ serta teknik <em>gating</em> kecepatan tinggi.</p>
  <h4>Poin bahasan</h4><p>Menganalisis trade-off antara <em>dead time</em>, <em>afterpulsing</em>, dan laju pencacahan maksimum SPAD.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan <em>excess bias</em>; <em>sine-wave gating</em> GHz; pendinginan termoelektrik (TEC) $-30$ s.d. $-90^\circ\text{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Laju klik teramati akibat saturasi <em>dead time</em> tak dapat diperpanjang: $R_{\text{obs}} = R_{\text{true}} / (1 + R_{\text{true}} \tau_d)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika <em>dead time</em> diatur $\tau_d = 10\,\mu\text{s}$ guna menekan <em>afterpulsing</em>, maka laju deteksi maksimum tidak dapat melampaui $1/\tau_d = 100\,\text{kHz}$, bahkan bila pulsa datang jauh lebih cepat. Latihan: hitung laju klik teramati $R_{\text{obs}}$ SPAD jika laju foton datang sejati $R_{\text{true}} = 50\,\text{kHz}$ dan <em>dead time</em> $\tau_d = 10\,\mu\text{s}$.</p>
  <h4>Batas Cakupan</h4><p>SPAD kompak dan murah dibanding kriostat SNSPD, menjadikannya pilihan utama untuk sistem QKD komersial jarak pendek-menengah.</p>
  <h4>Keterkaitan</h4><p>Dipersandingkan langsung dengan SNSPD pada Subbab 16C. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan suhu SPAD terlalu rendah secara membabi buta tanpa menyadari <em>afterpulsing</em> bisa meningkat akibat masa hidup jebakan muatan yang memanjang.</p>
  </details>
  <details>
  <summary><h3>C. SNSPD: Mekanisme Superkonduktor dan Kinerja Ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan deteksi foton berbasis pembentukan <em>hotspot</em> resistif pada kawat nano superkonduktor (NbN, WSi, MoSi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan deteksi foton berbasis pembentukan <em>hotspot</em> resistif pada kawat nano superkonduktor (NbN, WSi, MoSi).</p>
  <h4>Poin bahasan</h4><p>Menilai keunggulan $\eta_d > 90\%$, DCR $< 10\,\text{Hz}$, dan <em>jitter</em> puluhan pikodetik terhadap kebutuhan pendinginan kriogenik.</p>
  <h4>Definisi &amp; notasi</h4><p>Kawat nano NbN/WSi; suhu kerja $0{,}8\text{--}2{,}5\,\text{K}$; <em>closed-cycle cryocooler</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi foton $1550\,\text{nm}$ adalah $E = hc/\lambda \approx 0{,}80\,\text{eV}$, cukup untuk memecahkan ratusan pasangan Cooper pada lebar pita energi superkonduktor $\Delta \sim 1\,\text{meV}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem dengan <em>jitter</em> $30\,\text{ps}$ dan DCR $1\,\text{Hz}$, penggunaan jendela $100\,\text{ps}$ menekan probabilitas <em>dark count</em> menjadi $Y_0 = 10^{-10}$ per pulsa—tiga orde besaran lebih rendah daripada SPAD biasa. Latihan: berapa banyak pasangan Cooper yang secara teoretis dapat dipecahkan satu foton $1550\,\text{nm}$ ($0{,}80\,\text{eV}$) pada superkonduktor berlebar pita $\Delta = 1\,\text{meV}$?</p>
  <h4>Batas Cakupan</h4><p>Biaya awal, ukuran rak, dan konsumsi daya kriostat ($\sim 1\text{--}5\,\text{kW}$) membatasi penyebaran SNSPD di perangkat ujung kompak.</p>
  <h4>Keterkaitan</h4><p>Kunci keberhasilan demonstrasi MDI-QKD, TF-QKD (Bab 13), dan DI-QKD (Bab 14). Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan efisiensi sistem SNSPD identik dengan efisiensi penyerapan kawat nano tanpa memperhitungkan rugi kopling serat-ke-chip.</p>
  </details>
  <details>
  <summary><h3>D. Sumber Foton Tunggal Deterministik vs SPDC dan WCP</h3></summary>
  <p><strong>Catatan:</strong> Menimbang sumber pulsa koheren lemah (WCP), pasangan foton SPDC, dan titik kuantum (<em>quantum dot</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan sumber pulsa koheren lemah (WCP), pasangan foton SPDC, dan titik kuantum (<em>quantum dot</em>).</p>
  <h4>Poin bahasan</h4><p>Menghitung nilai korelasi orde kedua $g^{(2)}(0)$ dan konsekuensinya pada laju kunci jarak jauh.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi korelasi $g^{(2)}(0)$; kemurnian foton tunggal; efisiensi ekstraksi; <em>indistinguishability</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sumber WCP Poisson $g^{(2)}(0) = 1$; untuk sumber foton tunggal ideal $g^{(2)}(0) = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sumber <em>quantum dot</em> dengan $g^{(2)}(0) = 0{,}01$ dapat dioperasikan pada probabilitas emisi jauh lebih tinggi daripada WCP ($\mu \le 0{,}5$) tanpa memperbesar kerentanan terhadap serangan PNS, karena fraksi multifoton tertekan dua orde besaran. Latihan: bandingkan keunggulan $g^{(2)}(0) = 0{,}01$ terhadap $g^{(2)}(0) = 1$ ketika probabilitas emisi ditingkatkan pada tautan jarak jauh.</p>
  <h4>Batas Cakupan</h4><p>Tantangan utama <em>quantum dot</em> saat ini adalah operasi suhu kriogenik dan kesesuaian panjang gelombang emisi ke pita C telekomunikasi ($1550\,\text{nm}$).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan keterbatasan sumber laser lemah pada Bab 9. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Mengira SPDC adalah sumber foton tunggal deterministik padahal statistik pasangan fotonnya bersifat termal/Poisson.</p>
  </details>
  <details>
  <summary><h3>E. Modulator Fasa, Intensitas, dan Ketidakstabilan Termal</h3></summary>
  <p><strong>Catatan:</strong> Membedah perangkat penyiapan keadaan (<em>state preparation</em>) berkecepatan GHz beserta distorsi praktisnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis perangkat penyiapan keadaan (<em>state preparation</em>) berkecepatan GHz beserta distorsi praktisnya.</p>
  <h4>Poin bahasan</h4><p>Merumuskan protokol kalibrasi tegangan $V_\pi$ dan mitigasi <em>drift</em> interferometer chip terintegrasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Modulator elektro-optik $\text{LiNbO}_3$; <em>quantum photonics integrated circuits</em> (PIC); rasio ekstingsi (ER).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio ekstingsi terbatas $\text{ER} = 20\,\text{dB}$ menghasilkan galat dasar minimum $e_{\text{opt}} = 10^{-\text{ER}/10} = 1\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika modulator intensitas mengalami <em>drift</em> termal sehingga ER turun dari $30\,\text{dB}$ ($0{,}1\%$) ke $15\,\text{dB}$ ($3{,}16\%$), estimasi intensitas pulsa vakum decoy berubah signifikan dan dapat menggugurkan batas bawah $Y_1^L$. Latihan: hitung galat dasar optik minimum $e_{\text{opt}}$ apabila rasio ekstingsi modulator turun menjadi $\text{ER} = 18\,\text{dB}$.</p>
  <h4>Batas Cakupan</h4><p>Pengujian karakterisasi perangkat wajib diulang berkala selama operasi lapangan agar parameter masukan analisis kunci berhingga tetap valid.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan stabilitas modulator dengan pencegahan serangan saluran samping Bab 10. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan spesifikasi datasheet <em>room temperature</em> modulator tanpa kompensasi bias otomatis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: QKD Satelit dan Komunikasi Kuantum Ruang Bebas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penghapusan batas rugi eksponensial serat optik melalui tautan satelit-ke-darat serta teknik akuisisi, pengarahan, dan pelacakan optik presisi.</p>
  <details>
  <summary><h3>A. Mengapa Rugi Ruang Bebas Mengungguli Serat pada Jarak > 1000 km</h3></summary>
  <p><strong>Catatan:</strong> Menimbang penskalaan rugi difraksi kuadrat terbalik ($1/L^2$) terhadap redaman serat eksponensial ($10^{-\alpha L/10}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan penskalaan rugi difraksi kuadrat terbalik ($1/L^2$) terhadap redaman serat eksponensial ($10^{-\alpha L/10}$).</p>
  <h4>Poin bahasan</h4><p>Menentukan jarak <em>crossover</em> ketika komunikasi kuantum via satelit LEO jauh lebih efisien daripada serat optik.</p>
  <h4>Definisi &amp; notasi</h4><p>Rugi difraksi geometri; ketebalan efektif atmosfer ($\sim 10\,\text{km}$); orbit LEO ($500\text{--}1200\,\text{km}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Transmitansi difraksi aproksimasi medan jauh: $\eta_{\text{diff}} \approx \left(\frac{\pi D_t D_r}{4 \lambda L}\right)^2$ (atau dibatasi faktor <em>pointing</em> dan turbulensi).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada eksperimen Micius ($L = 1200\,\text{km}$), diameter berkas mengembang hingga $\sim 10\,\text{m}$ sehingga teleskop penerima $1\,\text{m}$ mencatat rugi difraksi sekitar $22\,\text{dB}$, jauh lebih rendah dibanding $240\,\text{dB}$ pada $1200\,\text{km}$ serat ($0{,}2\,\text{dB/km}$). Latihan: hitung rugi redaman serat total untuk jarak $1000\,\text{km}$ pada $\alpha = 0{,}2\,\text{dB/km}$ dan bandingkan dengan rugi difraksi satelit $22\,\text{dB}$.</p>
  <h4>Batas Cakupan</h4><p>Tautan satelit tidak menggantikan serat metro lokal, melainkan bertindak sebagai jembatan <em>backbone</em> lintas benua.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan hambatan jarak serat Bab 12–13 dengan dimensi fisika ruang bebas. Rujukan: Liao et al. (2017), Nature 549, 43–47, doi:10.1038/nature23655.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rugi atmosfer berlaku merata di seluruh $1200\,\text{km}$ lintasan padahal sebagian besar ruang lintasannya adalah vakum.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur Misi Micius (Liao et al., 2017)</h3></summary>
  <p><strong>Catatan:</strong> Membedah desain eksperimen QKD satelit-ke-darat pertama yang menggunakan <em>decoy-state</em> BB84 pada jarak hingga $1200\,\text{km}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedah desain eksperimen QKD satelit-ke-darat pertama yang menggunakan <em>decoy-state</em> BB84 pada jarak hingga $1200\,\text{km}$.</p>
  <h4>Poin bahasan</h4><p>Mengidentifikasi parameter operasional penting seperti kecepatan orbit, bukaan teleskop, dan panjang gelombang.</p>
  <h4>Definisi &amp; notasi</h4><p>Satelit LEO <em>Micius</em> (QUESS); kecepatan $\sim 7{,}6\,\text{km/s}$; teleskop darat Ritchey-Chrétien $1\,\text{m}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pergeseran Doppler, durasi jendela lintasan malam ($\sim 300\,\text{s}$), dan anggaran rugi total tautan <em>downlink</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jarak miring $645\text{--}1200\,\text{km}$, satelit Micius menghasilkan laju kunci terukur orde kilobit per detik menggunakan <em>decoy-state</em> BB84 berkecepatan $100\,\text{MHz}$, melampaui laju tautan serat setara lebih dari $20$ orde besaran. Latihan: berapa total pulsa laser yang dipancarkan satelit Micius pada $100\,\text{MHz}$ selama satu lintasan efektif $300\,\text{s}$?</p>
  <h4>Batas Cakupan</h4><p>Kinerja sangat bergantung pada cuaca cerah dan operasi malam hari untuk menekan latar belakang cahaya matahari.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan langsung protokol decoy-state BB84 (Bab 9) dan analisis kunci berhingga (Bab 11). Rujukan: Liao et al. (2017), Nature 549, 43–47, doi:10.1038/nature23655.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan laju kunci puncak saat elevasi zenit dengan laju kunci rata-rata satu hari penuh termasuk lintasan terhalang awan.</p>
  </details>
  <details>
  <summary><h3>C. Sistem Acquisition, Pointing, and Tracking (APT)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan rantai kendali opto-mekanis bertingkat untuk mengunci berkas foton selebar beberapa mikroradian dari satelit bergerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan rantai kendali opto-mekanis bertingkat untuk mengunci berkas foton selebar beberapa mikroradian dari satelit bergerak.</p>
  <h4>Poin bahasan</h4><p>Menghitung toleransi galat pengarahan sudut terhadap penurunan daya terima teleskop.</p>
  <h4>Definisi &amp; notasi</h4><p>Gimbal kasar (<em>coarse pointing</em>); cermin <em>fast-steering</em> (FSM); <em>beacon laser</em>; presisi mikroradian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Galat lateral pada jarak $L$: $\Delta x = L \cdot \Delta\theta$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $L = 1200\,\text{km}$, ketidakpastian orbit awal $200\,\text{m}$ dan kontrol sikap satelit $\sim 0{,}5^\circ$ harus diperhalus lewat APT bertingkat hingga orde beberapa mikroradian ($\Delta\theta = 5\,\mu\text{rad} \Rightarrow \Delta x = 6\,\text{m}$) agar berkas tetap mengenai teleskop $1\,\text{m}$. Latihan: hitung deviasi lateral berkas $\Delta x$ pada jarak $L = 800\,\text{km}$ apabila galat pengarahan sudut $\Delta\theta = 3\,\mu\text{rad}$.</p>
  <h4>Batas Cakupan</h4><p>Getaran mikro satelit (<em>micro-vibration</em>) dan <em>point-ahead angle</em> akibat gerak relatif bumi-satelit wajib dikompensasi.</p>
  <h4>Keterkaitan</h4><p>Menentukan besarnya fluktuasi rugi saluran (<em>fading</em>) yang memengaruhi QBER. Rujukan: Liao et al. (2017), Nature 549, 43–47, doi:10.1038/nature23655.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan sudut <em>point-ahead</em> akibat keterbatasan kecepatan cahaya ketika mengirim foton balik ke satelit.</p>
  </details>
  <details>
  <summary><h3>D. Turbulensi Atmosfer, Fading, dan QKD Siang Hari</h3></summary>
  <p><strong>Catatan:</strong> Membedah efek <em>beam wandering</em>, sintilasi, serta strategi penekanan derau latar belakang matahari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis efek <em>beam wandering</em>, sintilasi, serta strategi penekanan derau latar belakang matahari.</p>
  <h4>Poin bahasan</h4><p>Merancang filter spektral, spasial, dan temporal untuk mendukung operasi QKD di luar malam gelap.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter Fried $r_0$; <em>downlink</em> vs <em>uplink</em>; filter Fabry-Pérot pita sempit; panjang gelombang $1550\,\text{nm}$ vs $850\,\text{nm}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pola fluktuasi transmitansi <em>fading</em> menyebabkan <em>yield</em> rata-rata mengikuti distribusi <em>log-normal</em> atau <em>Rice-Nakagami</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Tautan <em>downlink</em> jauh lebih tahan turbulensi daripada <em>uplink</em>, sebab turbulensi hanya ditemui di $10\,\text{km}$ terakhir sebelum teleskop sehingga pelebaran sudut oleh <em>beam wandering</em> jauh lebih kecil. Latihan: jelaskan mengapa <em>downlink</em> satelit-ke-darat memiliki rugi <em>beam wandering</em> jauh lebih kecil dibandingkan <em>uplink</em>.</p>
  <h4>Batas Cakupan</h4><p>Awan tebal tetap memblokir total tautan optik; jaringan satelit praktis memerlukan diversitas beberapa stasiun bumi.</p>
  <h4>Keterkaitan</h4><p>Membandingkan efek <em>background noise</em> ruang bebas dengan noise Raman serat pada Bab 20. Rujukan: Liao et al. (2017), Nature 549, 43–47, doi:10.1038/nature23655.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rata-rata aritmetika transmitansi untuk mengestimasi QBER tanpa menghitung lonjakan galat pada saat <em>deep fading</em>.</p>
  </details>
  <details>
  <summary><h3>E. Trusted Satellite Relay dan Jaringan Global Antarbenua</h3></summary>
  <p><strong>Catatan:</strong> Membahas arsitektur satelit sebagai simpul kunci tepercaya (<em>trusted relay</em>) versus distribusi keterbelitan langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membahas arsitektur satelit sebagai simpul kunci tepercaya (<em>trusted relay</em>) versus distribusi keterbelitan langsung.</p>
  <h4>Poin bahasan</h4><p>Menilai batas keamanan kriptografis pada skenario pertukaran kunci antar-stasiun darat melalui satelit.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Trusted node</em> di orbit; XOR kunci $K_{AG} = K_{AS} \oplus K_{SB}$; distribusi <em>entanglement-based</em> tanpa kepercayaan satelit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika satelit memiliki kunci $K_{AS}$ dengan Alice dan $K_{BS}$ dengan Bob, pengumuman publik $K_{AS} \oplus K_{BS}$ memungkinkan keduanya berbagi kunci, tetapi satelit mengetahui isi kunci tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Model ini telah mendemonstrasikan konferensi video terenkripsi lintas benua (Tiongkok–Austria, jarak $> 7600\,\text{km}$) dengan syarat integritas fisik dan keamanan siber satelit sepenuhnya terjamin. Latihan: tuliskan ekspresi XOR yang harus diumumkan satelit tepercaya agar stasiun bumi A dan B memperoleh kunci bersama dari $K_{AS}$ dan $K_{BS}$.</p>
  <h4>Batas Cakupan</h4><p>Penggantian <em>trusted satellite</em> dengan distribusi pasangan terbelit langsung atau memori kuantum orbit tetap menjadi target jangka panjang.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan arsitektur satelit dengan konsep <em>trusted node</em> terestrial di Bab 19. Rujukan: Liao et al. (2017), Nature 549, 43–47, doi:10.1038/nature23655.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim tautan <em>trusted satellite</em> bebas asumsi kepercayaan sama seperti distribusi keterbelitan E91.</p>
  </details>
  <details>
  <summary><h3>F. Anggaran Tautan (Link Budget) QKD Satelit</h3></summary>
  <p><strong>Catatan:</strong> Menyusun lembar kerja rekayasa lengkap menghitung total rugi dalam dB dari pemancar orbit hingga detektor darat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun lembar kerja rekayasa lengkap menghitung total rugi dalam dB dari pemancar orbit hingga detektor darat.</p>
  <h4>Poin bahasan</h4><p>Mengevaluasi sensitivitas jumlah kunci per lintasan terhadap panjang gelombang, ukuran teleskop, dan elevasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Komponen <em>link budget</em>: difraksi, optik internal, pointing, atmosfer, efisiensi detektor, dan margin cuaca.</p>
  <h4>Rumus &amp; prosedur</h4><p>$L_{\text{tot}}\,(\text{dB}) = L_{\text{diff}} + L_{\text{atm}} + L_{\text{point}} + L_{\text{opt}} + L_{\text{det}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh tautan <em>downlink</em> $1200\,\text{km}$: $L_{\text{diff}} = 22\,\text{dB}$, $L_{\text{atm}} = 4\,\text{dB}$, $L_{\text{point}} = 3\,\text{dB}$, $L_{\text{opt}} = 5\,\text{dB}$, $L_{\text{det}} = 3\,\text{dB}$ ($\eta_d=50\%$), sehingga total rugi $37\,\text{dB}$ ($\eta \approx 2{,}0\times 10^{-4}$). Latihan: hitung total rugi <em>link budget</em> bila $L_{\text{diff}} = 20\,\text{dB}$, $L_{\text{atm}} = 3\,\text{dB}$, $L_{\text{point}} = 2\,\text{dB}$, $L_{\text{opt}} = 4\,\text{dB}$, dan $\eta_d = 80\%$ ($L_{\text{det}} \approx 1\,\text{dB}$).</p>
  <h4>Batas Cakupan</h4><p>Ukuran blok berhingga per lintasan sangat terbatas; strategi penggabungan data lintas hari harus diuji secara ketat terhadap variasi QBER.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan analisis kunci berhingga dari Bab 11 pada perhitungan <em>link budget</em> akhir. Rujukan: Liao et al. (2017), Nature 549, 43–47, doi:10.1038/nature23655.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan rugi kopling optik internal dan efisiensi detektor saat merangkum anggaran tautan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pembangkit Bilangan Acak Kuantum (QRNG)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas sumber keacakan sejati berbasis fisika kuantum yang menjadi prasyarat mutlak keamanan pemilihan basis, bit, dan intensitas decoy pada seluruh protokol QKD.</p>
  <details>
  <summary><h3>A. Peran Keacakan Sejati terhadap Keamanan QKD</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana kelemahan pembangkit bilangan acak semu (PRNG) dapat meruntuhkan bukti keamanan QKD meskipun fisika salurannya sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana kelemahan pembangkit bilangan acak semu (PRNG) dapat meruntuhkan bukti keamanan QKD meskipun fisika salurannya sempurna.</p>
  <h4>Poin bahasan</h4><p>Membedakan PRNG deterministik, TRNG termal klasik, dan QRNG berbasis ketidakpastian intrinsik kuantum.</p>
  <h4>Definisi &amp; notasi</h4><p>Entropi Shannon vs entropi min ($H_{\min}$); <em>predictability</em>; <em>forward/backward secrecy</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Entropi min: $H_{\min}(X) = -\log_2 \max_x P(X=x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah PRNG memiliki <em>seed</em> hanya $64\,\text{bit}$ atau membiarkan bias pemilihan basis $P(Z) = 0{,}6$ diketahui Eve tanpa dikompensasi, laju ekstraksi kunci sejati menyusut dan berpotensi dieksploitasi. Latihan: hitung entropi min $H_{\min}(X)$ untuk sumber bit bias dengan $P(0) = 0{,}75$ dan $P(1) = 0{,}25$.</p>
  <h4>Batas Cakupan</h4><p>QRNG harus diperlakukan sebagai subsistem keamanan kritis yang bebas akses eksternal dan terisolasi dari gangguan elektromagnetik.</p>
  <h4>Keterkaitan</h4><p>Menutup asumsi keacakan tersembunyi pada Bab 2, 4, 9, dan 14. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Mengira distribusi output yang tampak seragam pada uji statistik NIST SP 800-22 membuktikan suatu sumber benar-benar acak kuantum.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur QRNG Optik: Path-Splitting dan Vacuum Shot-Noise</h3></summary>
  <p><strong>Catatan:</strong> Menimbang sumber entropi diskret (foton tunggal pada <em>beam splitter</em>) dengan sumber kontinu (fluktuasi vakum homodin).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan sumber entropi diskret (foton tunggal pada <em>beam splitter</em>) dengan sumber kontinu (fluktuasi vakum homodin).</p>
  <h4>Poin bahasan</h4><p>Menghitung laju generasi bit mentah dan batas saturasi masing-masing arsitektur.</p>
  <h4>Definisi &amp; notasi</h4><p>QRNG <em>path-splitting</em>; QRNG <em>vacuum fluctuation</em>; QRNG <em>phase noise</em> laser.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada QRNG vakum, sinyal keluaran homodin dimodelkan sebagai $V = V_{\text{q}} + V_{\text{cl}}$, sehingga entropi kondisional dihitung hanya dari komponen kuantum $V_{\text{q}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila rasio <em>quantum-to-classical noise</em> (QCNR) adalah $10\,\text{dB}$ ($V_{\text{q}} = 10 V_{\text{cl}}$), maka lebih dari $90\%$ variansi berasal dari vakum kuantum; dengan laju pencuplikan ADC $1\,\text{GS/s}$ dan ekstraksi $4\,\text{bit/sampel}$, laju bit acak terjamin mencapai $4\,\text{Gbps}$. Latihan: hitung laju bit acak mentah QRNG vakum bila ADC beroperasi pada $500\,\text{MS/s}$ dengan ekstraksi $3\,\text{bit/sampel}$.</p>
  <h4>Batas Cakupan</h4><p>Perangkat keras QRNG tetap rentan terhadap serangan manipulasi suhu, tegangan catu, atau injeksi cahaya eksternal bila tidak dimonitor.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep deteksi homodin yang sama dengan Bab 15. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Menghitung laju bit QRNG langsung dari lebar bit ADC (misal 12 bit) tanpa memisahkan <em>classical electronic noise</em>.</p>
  </details>
  <details>
  <summary><h3>C. Ekstraksi Keacakan dengan Toeplitz Hashing</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi bit mentah yang mungkin bias atau berkorelasi menjadi untaian bit hampir seragam dengan jaminan matematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi bit mentah yang mungkin bias atau berkorelasi menjadi untaian bit hampir seragam dengan jaminan matematis.</p>
  <h4>Poin bahasan</h4><p>Menghitung panjang output aman berdasarkan estimasi entropi min dan parameter kegagalan $\varepsilon_{\text{ext}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ekstraktor <em>2-universal hash</em>; matriks Toeplitz $m \times n$; <em>Leftover Hash Lemma</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>$m \le H_{\min}(X \mid E) - 2\log_2(1/(2\varepsilon_{\text{ext}}))$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk blok mentah $n = 4096\,\text{bit}$ dengan $H_{\min} = 0{,}6 \cdot 4096 = 2457\,\text{bit}$ dan $\varepsilon_{\text{ext}} = 10^{-10}$ ($2\log_2(5\times 10^9) \approx 64{,}4\,\text{bit}$), ekstraktor Toeplitz menghasilkan maksimal $m \approx 2392\,\text{bit}$ acak murni. Latihan: hitung panjang output aman Toeplitz untuk $n = 8192\,\text{bit}$, $H_{\min} = 0{,}5\,n$, dan $\varepsilon_{\text{ext}} = 10^{-10}$.</p>
  <h4>Batas Cakupan</h4><p>Operasi matriks Toeplitz dapat dipercepat hingga $O(n\log n)$ menggunakan transformasi Fourier cepat (FFT) atau implementasi FPGA pipelined.</p>
  <h4>Keterkaitan</h4><p>Berbagi kerangka matematis yang persis sama dengan amplifikasi privasi QKD pada Bab 8. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan hash kriptografis tanpa mengkuantifikasi entropi min masukan fisik sebelumnya.</p>
  </details>
  <details>
  <summary><h3>D. Self-Testing dan Semi-Device-Independent QRNG</h3></summary>
  <p><strong>Catatan:</strong> Mengulas desain QRNG yang mendeteksi otomatis apabila sumber entropi gagal atau mengalami bias di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengulas desain QRNG yang mendeteksi otomatis apabila sumber entropi gagal atau mengalami bias di lapangan.</p>
  <h4>Poin bahasan</h4><p>Menilai trade-off antara kompleksitas uji mandiri real-time dan kecepatan generasi bit.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Source-device-independent</em> QRNG; <em>health tests</em> kontinu; alarm kegagalan otomatis (<em>fail-stop</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kesehatan waktu-nyata mencakup <em>Repetition Count Test</em> (RCT) dan <em>Adaptive Proportion Test</em> (APT) sesuai kerangka NIST SP 800-90B.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika rata-rata entropi min jatuh di bawah ambang $H_{\min} = 4\,\text{bit/sampel}$ karena laser padam, uji APT langsung memicu penghentian QKD sebelum bit basis terprediksi sempat dipakai. Latihan: rancang satu tindakan otomatis sistem QKD ketika uji <em>Adaptive Proportion Test</em> QRNG mendeteksi kegagalan entropi.</p>
  <h4>Batas Cakupan</h4><p>QRNG bebas-perangkat penuh berbasis uji Bell memiliki kecepatan jauh lebih rendah sehingga umumnya dipakai sebagai <em>seed</em> bagi QRNG kecepatan tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjembatani konsep verifikasi bebas-perangkat Bab 14 dengan kebutuhan operasional perangkat keras. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan sistem QKD terus mengirim kunci ketika modul QRNG gagal tanpa mekanisme <em>fail-stop</em>.</p>
  </details>
  <details>
  <summary><h3>E. Standarisasi dan Pengujian Sumber Entropi</h3></summary>
  <p><strong>Catatan:</strong> Memetakan dokumen rujukan untuk audit keamanan QRNG pada sistem kriptografi produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan dokumen rujukan untuk audit keamanan QRNG pada sistem kriptografi produksi.</p>
  <h4>Poin bahasan</h4><p>Menyusun daftar periksa verifikasi fisik, model noise, dan uji ketahanan lingkungan.</p>
  <h4>Definisi &amp; notasi</h4><p>NIST SP 800-90B (<em>Entropy Sources</em>); AIS 20/31 (BSI); ISO/IEC 20543.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur evaluasi: pemodelan stokastik fisik $\to$ batas bawah $H_{\min}$ $\to$ validasi ekstraktor $\to$ uji statistik pendukung.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengujian hanya memakai <em>Dieharder</em> atau NIST SP 800-22 tidak mencukupi untuk sertifikasi BSI AIS 31 karena uji statistik murni dapat diloloskan oleh AES-CTR deterministik. Latihan: sebutkan dua alasan mengapa uji statistik NIST SP 800-22 saja tidak cukup untuk mensertifikasi sumber acak kuantum.</p>
  <h4>Batas Cakupan</h4><p>Sertifikasi resmi memfokuskan pemeriksaan pada model fisik dan desain mekanisme pemantauan kesehatan perangkat.</p>
  <h4>Keterkaitan</h4><p>Mendukung pembahasan sertifikasi sistem QKD lengkap pada Bab 22. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Mengutip kelulusan uji statistik sebagai bukti tunggal ketahanan terhadap serangan kriptanalisis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Jaringan QKD, Trusted Node, dan Arsitektur Kunci</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengangkat QKD dari tautan titik-ke-titik tunggal menjadi arsitektur jaringan banyak simpul yang mampu melayani aplikasi enterprise dan infrastruktur kritis.</p>
  <details>
  <summary><h3>A. Topologi Jaringan QKD: Titik-ke-Titik, Bintang, dan Mesh</h3></summary>
  <p><strong>Catatan:</strong> Menimbang keunggulan dan batas skalabilitas setiap topologi fisik untuk skala kampus maupun antarkota.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keunggulan dan batas skalabilitas setiap topologi fisik untuk skala kampus maupun antarkota.</p>
  <h4>Poin bahasan</h4><p>Menghitung kebutuhan jumlah pasangan perangkat QKD pada jaringan penuh $N$ simpul.</p>
  <h4>Definisi &amp; notasi</h4><p>Topologi <em>point-to-point</em>; <em>optical switch</em>; <em>star network</em> (MDI); <em>mesh trusted node</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaringan <em>mesh</em> penuh membutuhkan $N(N-1)/2$ tautan, sedangkan topologi bintang hanya memerlukan $N$ tautan ke simpul pusat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kota dengan $N = 10$ gedung penting, <em>mesh</em> penuh menuntut $45$ pasang QKD terpisah; penggunaan arsitektur bintang/cincin dengan <em>optical switch</em> memangkas kebutuhan menjadi $10$ tautan ujung dengan penjadwalan bagi-waktu. Latihan: hitung jumlah tautan QKD yang dibutuhkan jaringan <em>mesh</em> penuh untuk $N = 15$ simpul dibandingkan topologi bintang.</p>
  <h4>Batas Cakupan</h4><p>Sakelar optik pasif menambah rugi penyisipan ($1\text{--}3\,\text{dB}$) yang mengurangi jangkauan efektif tautan.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan konsep MDI-QKD asimetris (Bab 12) pada simpul konsentrator. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Memasang <em>optical repeater</em> klasik EDFA di tengah jaringan QKD dengan mengira sinyal foton tunggal dapat diperkuat.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme Trusted Node dan Key Relay</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana dua simpul yang tak terhubung serat langsung tetap berbagi kunci menggunakan rantai XOR melalui simpul tepercaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana dua simpul yang tak terhubung serat langsung tetap berbagi kunci menggunakan rantai XOR melalui simpul tepercaya.</p>
  <h4>Poin bahasan</h4><p>Menganalisis risiko titik kompromi tunggal (<em>single point of failure</em>) pada arsitektur <em>trusted node</em>.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Key relay</em>; <em>one-time pad forwarding</em>; keamanan fisik ruangan server simpul perantara.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk rute $A \to T_1 \to T_2 \to B$, simpul $T_1$ mengumumkan $K_{AT_1} \oplus K_{T_1T_2}$ dan $T_2$ mengumumkan $K_{T_1T_2} \oplus K_{T_2B}$, sehingga diperoleh kunci ujung-ke-ujung $K_{AB}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika satu saja dari dua simpul perantara ($T_1$ atau $T_2$) disusupi penyerang, seluruh kunci $K_{AB}$ yang melewatinya terungkap seketika meskipun tautan optik QKD sendiri tetap utuh. Latihan: identifikasi satu risiko utama rute <em>trusted node</em> tunggal dan cara mitigasi menggunakan dua rute fisik terpisah.</p>
  <h4>Batas Cakupan</h4><p>Strategi <em>multi-path key relay</em> (membagi kunci pada dua rute fisik berbeda) dapat mengurangi ketergantungan pada satu <em>trusted node</em> tunggal.</p>
  <h4>Keterkaitan</h4><p>Menjadi perbandingan penting terhadap <em>quantum internet</em> berbasis <em>entanglement swapping</em> (Buku 13). Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim jaringan <em>trusted node</em> metro memiliki keamanan tanpa syarat ujung-ke-ujung setara satu tautan langsung.</p>
  </details>
  <details>
  <summary><h3>C. Key Management System (KMS) dan Antarmuka ETSI GS QKD 014</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan pemisahan lapisan fisik kuantum dari lapisan aplikasi kriptografi melalui API manajemen kunci standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan pemisahan lapisan fisik kuantum dari lapisan aplikasi kriptografi melalui API manajemen kunci standar.</p>
  <h4>Poin bahasan</h4><p>Merancang alur permintaan kunci, <em>buffering</em>, rotasi kunci, dan audit pemakaian.</p>
  <h4>Definisi &amp; notasi</h4><p>KMS (<em>Key Management Layer</em>); ETSI GS QKD 014 (RESTful API); <em>Key ID</em>; <em>key pool</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Operasi standar ETSI 014 mencakup `get_status`, `get_key` (peminta utama), dan `get_key_with_key_IDs` (pihak pasangan).</p>
  <h4>Contoh &amp; latihan</h4><p>Aplikasi VPN IPsec meminta kunci AES-256 setiap $60\,\text{s}$ ($\approx 4{,}3\,\text{bps}$), sehingga <em>key pool</em> berkapasitas $1\,\text{MB}$ sanggup menopang operasi selama lebih dari $20$ hari bila tautan optik QKD sempat terputus untuk pemeliharaan. Latihan: berapa hari <em>key pool</em> $512\,\text{kB}$ mampu menopang VPN yang meminta kunci AES-256 setiap $30\,\text{s}$?</p>
  <h4>Batas Cakupan</h4><p>Keamanan kanal komunikasi API lokal antara modul KMS dan perangkat enkripsi (SAE) wajib diamankan secara fisik maupun otentikasi kuat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem QKD dengan integrasi kriptografi hibrida pada Bab 21. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan kunci QKD mentah dalam <em>log</em> aplikasi tanpa kebijakan penghapusan setelah dipakai (<em>zeroization</em>).</p>
  </details>
  <details>
  <summary><h3>D. Penjadwalan Kunci, Ketersediaan Layanan, dan Redundansi</h3></summary>
  <p><strong>Catatan:</strong> Membahas rekayasa keandalan untuk menjaga aliran kunci stabil di tengah gangguan serat dan fluktuasi cuaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membahas rekayasa keandalan untuk menjaga aliran kunci stabil di tengah gangguan serat dan fluktuasi cuaca.</p>
  <h4>Poin bahasan</h4><p>Merumuskan kebijakan <em>Quality of Service</em> (QoS) ketika beberapa aplikasi berbagi satu tautan QKD.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Key budget</em>; <em>key starvation</em>; <em>failover</em> rute cadangan; pemantauan QBER dan laju kunci waktu-nyata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Margin ketersediaan: laju produksi rata-rata $\bar{R}_{\text{QKD}} \ge \gamma \sum_i R_{\text{app},i}$ dengan faktor aman $\gamma \ge 2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tiga jalur data terenkripsi masing-masing mengganti kunci $256\,\text{bit}$ setiap detik (total $768\,\text{bps}$), tautan QKD perlu dirancang minimal $1{,}54\,\text{kbps}$ agar <em>buffer</em> tetap terisi penuh. Latihan: hitung laju produksi QKD minimum ($\gamma = 2$) untuk lima jalur enkripsi yang masing-masing mengganti kunci $256\,\text{bit}$ tiap $0{,}5\,\text{s}$.</p>
  <h4>Batas Cakupan</h4><p>Untuk enkripsi <em>One-Time Pad</em> penuh pada kecepatan $1\,\text{Gbps}$, <em>key buffering</em> tidak ekonomis sehingga QKD dipadukan dengan sandi simetris AES-256 berrotasi cepat.</p>
  <h4>Keterkaitan</h4><p>Menerapkan disiplin rekayasa sistem jaringan nyata. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan QKD langsung ke sakelar beban produksi tanpa mekanisme antrean dan prioritas kunci.</p>
  </details>
  <details>
  <summary><h3>E. Jaringan QKD Nasional dan Visi Internet Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan jaringan QKD saat ini dalam peta jalan tahapan <em>Quantum Internet</em> menurut Wehner, Elkouss, dan Hanson (2018).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan jaringan QKD saat ini dalam peta jalan tahapan <em>Quantum Internet</em> menurut Wehner, Elkouss, dan Hanson (2018).</p>
  <h4>Poin bahasan</h4><p>Membedakan jaringan <em>trusted repeater</em> (Tahap 1) dari jaringan <em>prepare-and-measure</em> ujung-ke-ujung hingga <em>entanglement</em> penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Tahapan <em>Quantum Internet</em> Wehner et al. (2018); contoh jaringan uji coba (Beijing–Shanghai, EuroQCI, Tokyo QKD Network).</p>
  <h4>Rumus &amp; prosedur</h4><p>Enam tahap fungsional: <em>trusted repeater</em> $\to$ <em>prepare-and-measure</em> $\to$ <em>entanglement distribution</em> $\to$ <em>quantum memory</em> $\to$ <em>few-qubit fault-tolerant</em> $\to$ <em>quantum computing network</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Mayoritas jaringan QKD metropolitan dan nasional yang beroperasi hingga kini masih berada di Tahap 1 (<em>trusted repeater</em>), karena distribusi keterbelitan jarak jauh lintas kota belum mencapai laju operasional tinggi. Latihan: klasifikasikan jaringan QKD metropolitan berbasis <em>trusted relay</em> ke dalam enam tahap <em>Quantum Internet</em> Wehner et al. (2018).</p>
  <h4>Batas Cakupan</h4><p>Perpindahan ke tahap berikutnya sangat bergantung pada kematangan <em>quantum repeater</em> dan memori kuantum yang dibahas mendalam pada Buku 13.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan konseptual menuju Buku 13 (<em>Teleportasi Kuantum dan Entanglement Swapping</em>). Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan jaringan QKD <em>trusted node</em> dengan internet kuantum penuh yang mampu menjalankan komputasi kuantum terdistribusi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Koeksistensi Serat Optik dan Noise Raman</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik penggabungan sinyal QKD bersama lalu lintas data klasik DWDM dalam satu serat optik tunggal untuk menekan biaya sewa <em>dark fiber</em>.</p>
  <details>
  <summary><h3>A. Skenario Dark Fiber vs Koeksistensi WDM</h3></summary>
  <p><strong>Catatan:</strong> Menimbang penghematan biaya infrastruktur serat tunggal terhadap penalti kenaikan QBER akibat cahaya liar klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menimbang penghematan biaya infrastruktur serat tunggal terhadap penalti kenaikan QBER akibat cahaya liar klasik.</p>
  <h4>Poin bahasan</h4><p>Mengidentifikasi sumber gangguan utama: <em>Spontaneous Raman Scattering</em> (SpRS) dan <em>four-wave mixing</em> (FWM).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Dark fiber</em>; <em>wavelength-division multiplexing</em> (WDM); <em>Raman scattering</em> Stokes dan anti-Stokes.</p>
  <h4>Rumus &amp; prosedur</h4><p>Intensitas derau SpRS berbanding lurus dengan daya peluncuran klasik $P_{\text{cl}}$ dan efisiensi kopling serat.</p>
  <h4>Contoh &amp; latihan</h4><p>Sewa <em>dark fiber</em> khusus di pusat kota berbiaya tinggi; koeksistensi pada satu serat DWDM memangkas biaya operasional namun menuntut penekanan daya klasik dari beberapa dBm ke sekitar $-15$ hingga $-25\,\text{dBm}$ pada skenario tertentu. Latihan: sebutkan dua mekanisme gangguan optik utama ketika kanal kuantum berbagi serat dengan lalu lintas DWDM klasik.</p>
  <h4>Batas Cakupan</h4><p>Pada jarak pendek dengan daya klasik sangat terkendali, QKD dapat berbagi serat bersama tautan $10\text{--}100\,\text{Gbps}$ tanpa merusak layanan.</p>
  <h4>Keterkaitan</h4><p>Menentukan apakah sistem DV-QKD atau CV-QKD (Bab 15) lebih cocok untuk serat operator. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Meluncurkan sinyal klasik $10\,\text{dBm}$ pada saluran DWDM bersebelahan langsung dengan sinyal kuantum $1550\,\text{nm}$ tanpa attenuator atau filter.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan Pita Panjang Gelombang: O-Band vs C-Band</h3></summary>
  <p><strong>Catatan:</strong> Membedah pertukaran antara rugi serat lebih tinggi di O-band ($1310\,\text{nm}$) dan noise Raman anti-Stokes yang jauh lebih rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis pertukaran antara rugi serat lebih tinggi di O-band ($1310\,\text{nm}$) dan noise Raman anti-Stokes yang jauh lebih rendah.</p>
  <h4>Poin bahasan</h4><p>Menghitung anggaran daya optimum untuk menentukan pita kerja QKD pada tautan koeksistensi.</p>
  <h4>Definisi &amp; notasi</h4><p>O-band ($1260\text{--}1360\,\text{nm}$, $\alpha \approx 0{,}35\,\text{dB/km}$); C-band ($1530\text{--}1565\,\text{nm}$, $\alpha \approx 0{,}20\,\text{dB/km}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pergeseran spektral $> 200\,\text{nm}$ menjauhkan sinyal kuantum O-band dari puncak Raman Stokes/anti-Stokes sinyal klasik C-band.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jarak $L = 20\,\text{km}$, selisih rugi serat O-band terhadap C-band hanya $(0{,}35 - 0{,}20)\times 20 = 3\,\text{dB}$, namun penurunan derau Raman mencapai lebih dari $15\text{--}20\,\text{dB}$ sehingga menguntungkan tautan metro berdaya klasik tinggi. Latihan: hitung selisih rugi serat antara O-band ($0{,}35\,\text{dB/km}$) dan C-band ($0{,}20\,\text{dB/km}$) pada tautan $L = 30\,\text{km}$.</p>
  <h4>Batas Cakupan</h4><p>Untuk tautan panjang $> 60\text{--}80\,\text{km}$, penalti rugi serat O-band ($> 9\,\text{dB}$ ekstra) mulai mengalahkan manfaat isolasi spektralnya.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat optik serat dengan pemilihan panjang gelombang detektor Bab 16. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Menganggap C-band selalu menjadi pilihan terbaik untuk semua tautan QKD koeksistensi.</p>
  </details>
  <details>
  <summary><h3>C. Filter Spektral, Temporal, dan Polarisasi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun sistem penyaringan bertingkat untuk mengisolasi foton kuantum tunggal dari puluhan kanal klasik berdaya jutaan kali lebih kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang sistem penyaringan bertingkat untuk mengisolasi foton kuantum tunggal dari puluhan kanal klasik berdaya jutaan kali lebih kuat.</p>
  <h4>Poin bahasan</h4><p>Menghitung total isolasi yang dibutuhkan (umumnya $> 100\,\text{dB}$) pada kanal penerima.</p>
  <h4>Definisi &amp; notasi</h4><p>Filter DWDM pita sempit; Fiber Bragg Grating (FBG); gerbang temporal sub-nanodetik; <em>out-of-band isolation</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio daya klasik terhadap satu foton/pulsa: $P_{\text{cl}} / P_{\text{q}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sinyal klasik $0\,\text{dBm}$ ($1\,\text{mW}$) dibandingkan pulsa kuantum $0{,}5\,\text{foton}$ pada $1\,\text{GHz}$ ($\approx 6{,}4\times 10^{-11}\,\text{W}$, $-72\,\text{dBm}$) memerlukan isolasi <em>crosstalk</em> minimal $> 90\text{--}110\,\text{dB}$ agar kebocoran klasik berada jauh di bawah laju foton kuantum yang tiba. Latihan: hitung rasio daya $P_{\text{cl}}/P_{\text{q}}$ dalam dB jika daya klasik adalah $-10\,\text{dBm}$ dan sinyal kuantum tiba pada $-72\,\text{dBm}$.</p>
  <h4>Batas Cakupan</h4><p>Setiap filter tambahan menyisipkan rugi $0{,}5\text{--}2\,\text{dB}$ yang harus dimasukkan dalam perhitungan anggaran tautan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi teknik penekanan derau latar ruang bebas di Bab 17. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu filter DWDM standar ($25\text{--}30\,\text{dB}$) saja untuk memisahkan kanal kuantum dan klasik.</p>
  </details>
  <details>
  <summary><h3>D. Manajemen Daya Kanal Klasik dan Arah Propagasi</h3></summary>
  <p><strong>Catatan:</strong> Menimbang efek <em>co-propagation</em> (searah) terhadap <em>counter-propagation</em> (berlawanan arah) terhadap puncak derau Raman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efek <em>co-propagation</em> (searah) terhadap <em>counter-propagation</em> (berlawanan arah) terhadap puncak derau Raman.</p>
  <h4>Poin bahasan</h4><p>Menghitung profil daya sepanjang serat untuk meminimalkan hamburan balik ke detektor Bob.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Co-propagation</em>; <em>counter-propagation</em>; <em>Rayleigh backscattering</em>; persamaan pertumbuhan SpRS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada <em>counter-propagation</em>, cahaya klasik paling kuat justru masuk di dekat ujung Bob sehingga hamburan Raman langsung membanjiri detektor tanpa teredam serat.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena itu, pada jarak menengah-panjang ($> 30\,\text{km}$), penempatan kanal kuantum searah (<em>co-propagation</em>) dengan daya klasik teratur umumnya menghasilkan QBER jauh lebih rendah dibanding berlawanan arah. Latihan: jelaskan mengapa konfigurasi <em>co-propagation</em> biasanya mengungguli <em>counter-propagation</em> terhadap derau SpRS pada jarak $40\,\text{km}$.</p>
  <h4>Batas Cakupan</h4><p>Tautan <em>classical service channel</em> QKD sendiri tetap wajib dioptimalkan dayanya agar tidak meracuni kanal kuantumnya sendiri.</p>
  <h4>Keterkaitan</h4><p>Berinteraksi langsung dengan desain komunikasi klasik autentikasi Bab 2. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan pemancar layanan klasik berdaya maksimum tepat di sebelah input detektor foton tunggal penerima.</p>
  </details>
  <details>
  <summary><h3>E. Uji Penerimaan Lapangan dan Pemantauan Serat Aktif</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur komisioning tautan serat koeksistensi sebelum produksi kunci aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun prosedur komisioning tautan serat koeksistensi sebelum produksi kunci aktif.</p>
  <h4>Poin bahasan</h4><p>Mengidentifikasi artefak reflektansi konektor (ORL) dan sambungan fusi buruk yang menaikkan noise.</p>
  <h4>Definisi &amp; notasi</h4><p>OTDR; <em>Optical Return Loss</em> (ORL); pembersihan konektor APC; verifikasi spektrum SpRS <em>baseline</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji: ukur rugi total dB $\to$ aktifkan kanal klasik bertahap $\to$ ukur laju klik latar pada Bob $\to$ verifikasi QBER stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Konektor <em>PC/UPC</em> kotor dengan pantulan $-35\,\text{dB}$ pada kanal <em>counter-propagation</em> mampu melipatgandakan derau balik dibanding konektor <em>APC</em> ($-60\,\text{dB}$). Latihan: bandingkan pantulan balik konektor <em>APC</em> ($-60\,\text{dB}$) terhadap <em>UPC</em> ($-35\,\text{dB}$) dalam kelipatan daya linier.</p>
  <h4>Batas Cakupan</h4><p>Perubahan konfigurasi jaringan operator di masa depan (misal penambahan panjang gelombang klasik baru) dapat merusak kinerja QKD tanpa pemberitahuan.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek lapisan fisik dan mengantar ke integrasi kriptografi Bab 21. Rujukan: Scarani et al. (2009), Rev. Mod. Phys. 81, 1301, doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Melakukan uji kelayakan QKD hanya pada serat kosong sebelum lalu lintas klasik sesungguhnya dihidupkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 21: Integrasi Hibrida QKD dengan Kriptografi Pasca-Kuantum (PQC)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas arsitektur pertahanan berlapis yang memadukan distribusi kunci fisik QKD dengan algoritma matematika tahan-kuantum hasil standardisasi NIST.</p>
  <details>
  <summary><h3>A. Mengapa QKD dan PQC Bersifat Saling Melengkapi</h3></summary>
  <p><strong>Catatan:</strong> Membantah narasi biner 'QKD vs PQC' dengan membandingkan asumsi keamanan, ketergantungan infrastruktur, dan cakupan layanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membantah narasi biner 'QKD vs PQC' dengan membandingkan asumsi keamanan, ketergantungan infrastruktur, dan cakupan layanan.</p>
  <h4>Poin bahasan</h4><p>Memetakan posisi masing-masing teknologi dalam perlindungan <em>harvest-now, decrypt-later</em> (HNDL).</p>
  <h4>Definisi &amp; notasi</h4><p>FIPS 203 (ML-KEM/Kyber); FIPS 204 (ML-DSA/Dilithium); HNDL; keamanan berbasis fisika vs komputasional.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keamanan total skema hibrida bergantung pada prinsip <em>AND-hardening</em>: penyerang harus mematahkan kedua lapisan (QKD dan PQC) secara bersamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>QKD tidak dapat menyediakan tanda tangan digital atau otentikasi awal tanpa kunci <em>pre-shared</em>, sehingga PQC seperti ML-DSA (FIPS 204) sangat cocok mengamankan kanal autentikasi klasik QKD pada jangka panjang. Latihan: sebutkan satu fungsi kriptografis penting yang dapat dipenuhi ML-DSA (FIPS 204) tetapi tidak dapat disediakan QKD murni.</p>
  <h4>Batas Cakupan</h4><p>PQC lebih mudah disebarkan di internet publik dan perangkat seluler tanpa serat optik khusus, sedangkan QKD unggul untuk tautan backbone tetap bernilai kerahasiaan puluhan tahun.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan autentikasi kanal klasik yang dirintis pada Bab 2 dan Bab 8. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan bahwa PQC membuat QKD usang atau sebaliknya bahwa QKD menggantikan seluruh kebutuhan tanda tangan digital.</p>
  </details>
  <details>
  <summary><h3>B. Pola Penggabungan Kunci Hibrida (Key Combiners)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun metode penggabungan kunci sesi $K_{\text{QKD}}$ dan $K_{\text{PQC}}$ agar tidak melemahkan entropi masing-masing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang metode penggabungan kunci sesi $K_{\text{QKD}}$ dan $K_{\text{PQC}}$ agar tidak melemahkan entropi masing-masing.</p>
  <h4>Poin bahasan</h4><p>Menuliskan skema KDF aman sesuai rekomendasi IETF/ETSI untuk protokol VPN dan TLS hibrida.</p>
  <h4>Definisi &amp; notasi</h4><p>HKDF (HMAC-based KDF); penggabungan XOR vs KDF; <em>domain separation</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>$K_{\text{hybrid}} = \text{HKDF-Expand}(\text{HKDF-Extract}(\text{salt}, K_{\text{QKD}} \,\|\, K_{\text{PQC}}), \text{info})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $K_{\text{PQC}}$ di kemudian hari terpecahkan oleh terobosan kriptanalisis matematika tetapi $K_{\text{QKD}}$ tetap rahasia, keluaran $K_{\text{hybrid}}$ tetap memiliki kerahasiaan penuh setara entropi $K_{\text{QKD}}$ (dan sebaliknya). Latihan: jelaskan mengapa HKDF atas konkatenasi $K_{\text{QKD}} \,\|\, K_{\text{PQC}}$ mempertahankan sifat <em>AND-hardening</em> jika salah satu kunci bocor.</p>
  <h4>Batas Cakupan</h4><p>Implementasi hibrida wajib melindungi manajemen memori agar kedua bahan kunci asli segera dihapus setelah $K_{\text{hybrid}}$ terbentuk.</p>
  <h4>Keterkaitan</h4><p>Terintegrasi langsung dengan antarmuka KMS ETSI GS QKD 014 pada Bab 19. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kunci hibrida hanya dari hasil satu sumber saat sumber lainnya gagal tanpa mencatat penurunan tingkat jaminan (<em>downgrade</em>).</p>
  </details>
  <details>
  <summary><h3>C. Autentikasi Kanal Klasik QKD Berbasis PQC</h3></summary>
  <p><strong>Catatan:</strong> Mengganti atau melapisi <em>pre-shared key</em> (PSK) manual dengan tanda tangan digital pasca-kuantum pada saat inisialisasi sesi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengganti atau melapisi <em>pre-shared key</em> (PSK) manual dengan tanda tangan digital pasca-kuantum pada saat inisialisasi sesi.</p>
  <h4>Poin bahasan</h4><p>Menganalisis jaminan keamanan jangka panjang ketika tanda tangan PQC hanya perlu bertahan selama sesi pertukaran berlangsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Autentikasi Wegman-Carter; <em>forward security</em> tanda tangan PQC; <em>everlasting security</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika penyerang tidak mampu memalsukan tanda tangan ML-DSA saat sesi QKD berlangsung (aktif), maka setelah sesi berakhir, pemecahan ML-DSA di masa depan tidak dapat mendekripsi kunci QKD yang sudah disepakati (<em>everlasting security</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Prinsip ini secara drastis menurunkan beban logistik distribusi PSK fisik pada jaringan QKD dengan puluhan simpul baru. Latihan: uraikan mengapa pemecahan tanda tangan PQC sepuluh tahun setelah sesi berakhir tidak membuka kunci sesi QKD yang sudah disepakati.</p>
  <h4>Batas Cakupan</h4><p>Keamanan <em>everlasting</em> hanya bertahan jika otoritas sertifikat PQC tidak disusupi sebelum maupun selama fase autentikasi berlangsung.</p>
  <h4>Keterkaitan</h4><p>Memperkuat fondasi protokol otentikasi klasik Bab 2. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa jika PQC jebol sepuluh tahun mendatang, seluruh kunci QKD yang pernah diautentikasi PQC ikut terbongkar mundur.</p>
  </details>
  <details>
  <summary><h3>D. Crypto-Agility dan Transisi Bertahap Enterprise</h3></summary>
  <p><strong>Catatan:</strong> Menyusun arsitektur perangkat lunak yang memungkinkan penggantian algoritma maupun modul QKD tanpa merombak aplikasi utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun arsitektur perangkat lunak yang memungkinkan penggantian algoritma maupun modul QKD tanpa merombak aplikasi utama.</p>
  <h4>Poin bahasan</h4><p>Memetakan inventaris aset kriptografis berdasarkan umur kerahasiaan data (<em>shelf life</em>).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Crypto-agility</em>; teori $X + Y > Z$ Mosca (masa simpan data + waktu migrasi vs waktu datangnya komputer kuantum toleran galat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika data kesehatan atau rahasia negara harus aman selama $X = 25\,\text{tahun}$ dan migrasi sistem butuh $Y = 5\,\text{tahun}$, risiko HNDL sudah mendesak jika $Z < 30\,\text{tahun}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Organisasi dapat segera menerapkan PQC di seluruh titik akhir (<em>endpoints</em>) sambil menempatkan QKD hibrida pada tautan tulang punggung antar-pusat data yang menyimpan aset paling sensitif. Latihan: gunakan kriteria Mosca $X + Y > Z$ untuk menilai urgensi migrasi jika data harus rahasia $15\,\text{tahun}$ dan migrasi butuh $4\,\text{tahun}$.</p>
  <h4>Batas Cakupan</h4><p>Riset ini harus dipasangkan dengan tata kelola manajemen kunci dan rotasi sertifikat otomatis.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan implikasi komputasi kuantum Buku 10 (Algoritma Shor) dengan mitigasi nyata. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Menunda perencanaan transisi kriptografi sampai komputer kuantum toleran galat pertama diumumkan ke publik.</p>
  </details>
  <details>
  <summary><h3>E. Keamanan Tingkat Sistem dan Ancaman Implementasi</h3></summary>
  <p><strong>Catatan:</strong> Mengukur risiko nyata bahwa kebocoran terjadi pada perangkat lunak aplikasi, <em>endpoint</em>, atau <em>supply chain</em>, bukan di serat optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai risiko nyata bahwa kebocoran terjadi pada perangkat lunak aplikasi, <em>endpoint</em>, atau <em>supply chain</em>, bukan di serat optik.</p>
  <h4>Poin bahasan</h4><p>Menempatkan investasi QKD/PQC secara proporsional terhadap kontrol keamanan siber konvensional.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Defense-in-depth</em>; <em>endpoint compromise</em>; <em>side-channel</em> implementasi perangkat lunak PQC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi permukaan serangan: saluran optik, modul KMS, <em>hardware security module</em> (HSM), dan aplikasi pengguna akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Menghabiskan anggaran besar pada tautan QKD sambil membiarkan server aplikasi rentan eksploitasi perangkat lunak memberikan penguatan keamanan total yang minim. Latihan: beri satu contoh risiko keamanan <em>endpoint</em> yang tetap harus dimitigasi meski tautan jaringan sudah memakai QKD hibrida.</p>
  <h4>Batas Cakupan</h4><p>Arsitektur hibrida ideal menggabungkan HSM terakreditasi, rotasi kunci KMS, enkripsi PQC-QKD, dan kontrol akses nol-kepercayaan (<em>zero-trust</em>).</p>
  <h4>Keterkaitan</h4><p>Menutup aspek integrasi teknis sebelum masuk ke tata kelola dan standar Bab 22. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Menjadikan label 'aman kuantum' sebagai pengganti audit keamanan aplikasi, <em>patching</em>, dan segmentasi jaringan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 22: Standarisasi, Sertifikasi, dan Peta Jalan Komersialisasi QKD</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum ekosistem standar internasional, persyaratan evaluasi keamanan, posisi resmi lembaga siber pemerintah, dan analisis keekonomian penyebaran QKD.</p>
  <details>
  <summary><h3>A. Lanskap Standar Internasional: ETSI, ITU-T, dan ISO/IEC</h3></summary>
  <p><strong>Catatan:</strong> Memetakan dokumen standar kunci yang mengatur arsitektur, antarmuka KMS, terminologi, dan persyaratan keamanan QKD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan dokumen standar kunci yang mengatur arsitektur, antarmuka KMS, terminologi, dan persyaratan keamanan QKD.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan peran masing-masing badan standar dalam menjamin interoperabilitas antar-vendor.</p>
  <h4>Definisi &amp; notasi</h4><p>ETSI ISG QKD (004, 014, 016); ITU-T Y.3800 series; ISO/IEC 23837 (Evaluasi Keamanan QKD).</p>
  <h4>Rumus &amp; prosedur</h4><p>ISO/IEC 23837 terdiri atas dua bagian: spesifikasi persyaratan keamanan (Part 1) dan metode pengujian/evaluasi (Part 2).</p>
  <h4>Contoh &amp; latihan</h4><p>Antarmuka ETSI GS QKD 014 memungkinkan perangkat enkripsi vendor A mengambil kunci secara mulus dari perangkat QKD vendor B tanpa <em>vendor lock-in</em>. Latihan: pasangkan ETSI GS QKD 014 dan ISO/IEC 23837 masing-masing dengan fungsi utamanya (interoperabilitas API vs evaluasi keamanan).</p>
  <h4>Batas Cakupan</h4><p>Standarisasi QKD masih berevolusi cepat; spesifikasi baru untuk MDI-QKD dan TF-QKD belum sematang BB84 decoy.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan standar antarmuka ETSI 014 yang digunakan pada Bab 19. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288; Scarani et al. (2009), doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kepatuhan terhadap API interoperabilitas (ETSI 014) otomatis berarti perangkat telah tersertifikasi aman secara kriptografis.</p>
  </details>
  <details>
  <summary><h3>B. Kerangka Sertifikasi dan Pengujian Keamanan Implementasi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan tahapan evaluasi <em>Common Criteria</em> (<em>Protection Profile</em> PP-QKD) terhadap perangkat keras QKD komersial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan tahapan evaluasi <em>Common Criteria</em> (<em>Protection Profile</em> PP-QKD) terhadap perangkat keras QKD komersial.</p>
  <h4>Poin bahasan</h4><p>Menyusun checklist bukti pengujian yang wajib disiapkan produsen terhadap serangan saluran samping.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Common Criteria</em> (ISO/IEC 15408); <em>Protection Profile</em>; pengujian penetrasi kuantum (<em>quantum hacking lab</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Fokus uji meliputi: kebocoran cahaya <em>Trojan-horse</em>, kestabilan intensitas <em>decoy</em>, resistansi <em>detector blinding</em>, dan keutuhan entropi QRNG.</p>
  <h4>Contoh &amp; latihan</h4><p>Evaluasi formal memastikan tidak ada selisih berbahaya antara model matematis di bukti keamanan (misal asumsi fase acak sempurna) dengan perilaku nyata komponen elektro-optik. Latihan: sebutkan tiga jenis uji saluran samping fisik yang wajib masuk dalam evaluasi <em>Protection Profile</em> perangkat QKD.</p>
  <h4>Batas Cakupan</h4><p>Biaya dan lamanya proses sertifikasi <em>Common Criteria</em> untuk sistem QKD masih menjadi hambatan masuk bagi <em>startup</em> kecil.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan uji serangan Bab 10 dan evaluasi QRNG Bab 18 ke jalur sertifikasi formal. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288; Scarani et al. (2009), doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Membeli sistem QKD komersial hanya berdasarkan brosur laju kunci tanpa laporan evaluasi keamanan pihak ketiga.</p>
  </details>
  <details>
  <summary><h3>C. Posisi Kritis Lembaga Keamanan Siber (NSA, BSI, ANSSI, NCSC)</h3></summary>
  <p><strong>Catatan:</strong> Membedah secara objektif mengapa beberapa badan siber Barat mengutamakan PQC dibanding QKD untuk perlindungan luas saat ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis secara objektif mengapa beberapa badan siber Barat mengutamakan PQC dibanding QKD untuk perlindungan luas saat ini.</p>
  <h4>Poin bahasan</h4><p>Memilah kritik teknis yang valid (biaya, <em>trusted node</em>, autentikasi, <em>denial of service</em>) dari keputusan kebijakan penyebaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Keberatan operasional: ketiadaan otentikasi bawaan, kerentanan DoS pada serat optik, biaya infrastruktur khusus, risiko implementasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Posisi kebijakan bersifat kontekstual: beberapa lembaga menunda dukungan QKD murni untuk sistem pertahanan umum sambil tetap membiayai riset dan pilot proyek seperti EuroQCI.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu serangan fisik berupa pemotongan serat optik atau penyuntikan noise terang dapat memutus layanan QKD (<em>denial of service</em>) secara lokal—sesuatu yang tidak meruntuhkan komunikasi PQC yang mudah dialihkan lewat rute internet mana pun. Latihan: rangkum dua keberatan operasional utama yang sering diajukan otoritas keamanan siber terhadap penyebaran QKD murni.</p>
  <h4>Batas Cakupan</h4><p>Membahas sudut pandang skeptis secara berimbang meningkatkan kredibilitas teknis rancangan arsitektur hibrida.</p>
  <h4>Keterkaitan</h4><p>Menyeimbangkan narasi teknis Bab 21 dengan realitas regulasi dan kebijakan siber. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288; Scarani et al. (2009), doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan QKD secara sepihak sebagai solusi mutlak tanpa menanggapi kritik resmi otoritas keamanan siber.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Biaya-Manfaat dan Kasus Penggunaan Utama</h3></summary>
  <p><strong>Catatan:</strong> Membangun kerangka evaluasi <em>Total Cost of Ownership</em> (TCO) untuk membandingkan proyek QKD terhadap alternatif PQC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun kerangka evaluasi <em>Total Cost of Ownership</em> (TCO) untuk membandingkan proyek QKD terhadap alternatif PQC.</p>
  <h4>Poin bahasan</h4><p>Mengidentifikasi sektor industri dengan profil nilai aset tinggi yang paling masuk akal mengadopsi QKD lebih dulu.</p>
  <h4>Definisi &amp; notasi</h4><p>CapEx perangkat QKD/SNSPD; OpEx sewa serat dan perawatan; profil sektor perbankan, pusat data, pemerintahan, dan utilitas energi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas kelayakan ekonomi: nilai risiko kehilangan kerahasiaan data dikalikan probabilitas ancaman HNDL dibandingkan TCO jaringan QKD selama $5\text{--}10\,\text{tahun}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Institusi keuangan yang sudah menyewa <em>dark fiber</em> pendek ($< 40\,\text{km}$) antar-dua <em>data center</em> inti memiliki biaya inkremental jauh lebih rendah untuk memasang QKD hibrida dibanding operator telekomunikasi nasional. Latihan: buat satu perbandingan TCO kualitatif antara menyewa <em>dark fiber</em> baru untuk QKD vs memasang PQC pada tautan internet eksisting.</p>
  <h4>Batas Cakupan</h4><p>Penurunan harga melalui integrasi fotonika chip (PIC) dan detektor suhu ruang akan memperluas kurva adopsi secara bertahap.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan bisnis dengan pilihan arsitektur fisik di Bab 15, 16, dan 20. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288; Scarani et al. (2009), doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Memproyeksikan biaya QKD per tautan tunggal secara linier tanpa memperhitungkan biaya operasional KMS, pemeliharaan, dan pelatihan tim.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Peta Jalan dan Jembatan ke Babak Berikutnya</h3></summary>
  <p><strong>Catatan:</strong> Menyintesis evolusi QKD dari BB84 (1984) hingga TF-QKD, DI-QKD, satelit, dan integrasi PQC-QKD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyintesis evolusi QKD dari BB84 (1984) hingga TF-QKD, DI-QKD, satelit, dan integrasi PQC-QKD.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan pertanyaan terbuka besar yang membuka jalan ke teknologi <em>entanglement swapping</em> dan <em>quantum repeater</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Garis waktu 40 tahun QKD; masalah terbuka (<em>repeaterless limit</em>, integrasi chip, sertifikasi); prasyarat Buku 13.</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta integrasi: DV-QKD (Bab 2–14) $\cup$ CV-QKD (Bab 15) $+$ perangkat keras/satelit (Bab 16–18) $+$ jaringan/hibrida (Bab 19–22).</p>
  <h4>Contoh &amp; latihan</h4><p>Tantangan terbesar komunikasi kuantum pasca-QKD adalah mengganti <em>trusted node</em> terestrial dan satelit dengan <em>quantum repeater</em> bebas-kepercayaan menggunakan teleportasi kuantum dan <em>entanglement swapping</em>. Latihan: rumuskan satu kendala teknis terbesar yang menjelaskan mengapa <em>entanglement swapping</em> (Buku 13) dibutuhkan setelah jaringan QKD <em>trusted node</em>.</p>
  <h4>Batas Cakupan</h4><p>Kemajuan QKD komersial maupun riset fundamental terus bergerak; pembaca disarankan memantau revisi standar ETSI/ISO/ITU-T terbaru.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 22 bab Buku 12 dan mengantar langsung ke Buku 13 (<em>Teleportasi Kuantum dan Entanglement Swapping</em>). Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288; Scarani et al. (2009), doi:10.1103/RevModPhys.81.1301.</p>
  <h4>Kesalahan umum</h4><p>Menutup kajian kriptografi kuantum dengan kesimpulan bahwa masalah keamanan siber masa depan telah selesai sepenuhnya.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Acín, A., Brunner, N., Gisin, N., Massar, S., Pironio, S., &amp; Scarani, V. (2007). Device-Independent Security of Quantum Cryptography against Collective Attacks. <em>Physical Review Letters</em>, 98(23), 230501. https://doi.org/10.1103/PhysRevLett.98.230501</li>
  <li>Bennett, C. H., &amp; Brassard, G. (1984/2014). Quantum cryptography: Public key distribution and coin tossing. <em>Theoretical Computer Science</em>, 560, 7–11. https://doi.org/10.1016/j.tcs.2014.05.025</li>
  <li>Ekert, A. K. (1991). Quantum cryptography based on Bell&#39;s theorem. <em>Physical Review Letters</em>, 67(6), 661–663. https://doi.org/10.1103/PhysRevLett.67.661</li>
  <li>Liao, S.-K., Cai, W.-Q., Liu, W.-Y., et al. (2017). Satellite-to-ground quantum key distribution. <em>Nature</em>, 549(7670), 43–47. https://doi.org/10.1038/nature23655</li>
  <li>Lo, H.-K., Curty, M., &amp; Qi, B. (2012). Measurement-Device-Independent Quantum Key Distribution. <em>Physical Review Letters</em>, 108(13), 130503. https://doi.org/10.1103/PhysRevLett.108.130503</li>
  <li>Lo, H.-K., Ma, X., &amp; Chen, K. (2005). Decoy State Quantum Key Distribution. <em>Physical Review Letters</em>, 94(23), 230504. https://doi.org/10.1103/PhysRevLett.94.230504</li>
  <li>Lucamarini, M., Yuan, Z. L., Dynes, J. F., &amp; Shields, A. J. (2018). Overcoming the rate–distance limit of quantum key distribution without quantum repeaters. <em>Nature</em>, 557(7705), 400–403. https://doi.org/10.1038/s41586-018-0066-6</li>
  <li>Scarani, V., Bechmann-Pasquinucci, H., Cerf, N. J., Dušek, M., Lütkenhaus, N., &amp; Peev, M. (2009). The security of practical quantum key distribution. <em>Reviews of Modern Physics</em>, 81(3), 1301–1350. https://doi.org/10.1103/RevModPhys.81.1301</li>
  <li>Shor, P. W., &amp; Preskill, J. (2000). Simple Proof of Security of the BB84 Quantum Key Distribution Protocol. <em>Physical Review Letters</em>, 85(2), 441–444. https://doi.org/10.1103/PhysRevLett.85.441</li>
  <li>Tomamichel, M., Lim, C. C. W., Gisin, N., &amp; Renner, R. (2012). Tight finite-key analysis for quantum cryptography. <em>Nature Communications</em>, 3, 634. https://doi.org/10.1038/ncomms1631</li>
  <li>Wehner, S., Elkouss, D., &amp; Hanson, R. (2018). Quantum internet: A vision for the road ahead. <em>Science</em>, 362(6412), eaam9288. https://doi.org/10.1126/science.aam9288</li>
</ul>

<h1>Prinsip Superposisi dan Ruang Hilbert</h1>

<p><strong>Bidang:</strong> 03. FISIKA &nbsp;|&nbsp; <strong>Cabang:</strong> 04. Fisika Kuantum &nbsp;|&nbsp; <strong>Rumpun:</strong> Prinsip dan Postulat Mekanika Kuantum &nbsp;|&nbsp; <strong>Identitas:</strong> Blueprint Buku 25.md</p>

<p><strong>Batas Cakupan:</strong> Superposisi state kuantum; notasi Dirac bra-ket; ruang Hilbert dimensi tak hingga; orthogonalitas eigenstate; completeness relation. TIDAK membahas fondasi matematis fungsional analysis secara penuh (di luar 12 bidang: bidang 01 MATEMATIKA). Pembahasan operator Hermitean penuh, komutator kanonik, dan evolusi waktu persamaan Schrödinger diserahkan ke Buku 26; penyelesaian PDB potensial spesifik dan atom hidrogen ke Buku 27 dan Buku 28; momentum sudut kuantum ke Buku 29; penurunan formal ketaksetaraan Heisenberg-Robertson ke Buku 30; serta spin-1/2 dan statistika partikel identik ke Buku 31.</p>

<h2>Daftar Bab Buku 25</h2>

<details>
<summary><h2>Bab 1: Dari Dualitas Gelombang-Partikel ke Prinsip Superposisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani fenomena gelombang materi yang sudah dibahas di Buku 24 menuju struktur linear ruang keadaan kuantum melalui eksperimen Stern-Gerlach berurutan, analogi polarisasi cahaya, dan perbedaan fundamental antara penjumlahan amplitudo dengan penjumlahan probabilitas klasik.</p>
  <details>
  <summary><h3>A. Keterbatasan superposisi klasik dan fase relatif gelombang materi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan superposisi gelombang mekanik atau elektromagnetik klasik dari superposisi keadaan kuantum yang menentukan kepadatan probabilitas deteksi partikel tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan makna fase relatif pada interferensi gelombang klasik dan pada fungsi keadaan kuantum serta menghitung rasio intensitas konstruktif terhadap destruktif dari beda fase tertentu.</p>
  <h4>Poin bahasan</h4><p>Prinsip superposisi gelombang klasik (elektromagnetik dan akustik) vs superposisi keadaan kuantum; perbedaan fisis antara intensitas energi klasik dan amplitudo probabilitas partikel tunggal; peran fase global yang tidak teramati dibandingkan fase relatif yang menghasilkan pola interferensi; transisi konseptual dari gelombang de Broglie di Buku 24 menuju vektor keadaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Amplitudo kompleks $\psi_1 = A_1 e^{i\phi_1}$ dan $\psi_2 = A_2 e^{i\phi_2}$; beda fase relatif $\Delta\phi = \phi_2 - \phi_1$ (rad); kepadatan probabilitas gabungan $|\psi|^2$ (m$^{-1}$ untuk kasus 1D atau tak berdimensi untuk keadaan diskrit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $\psi = \psi_1 + \psi_2$, maka $|\psi|^2 = |\psi_1|^2 + |\psi_2|^2 + 2|\psi_1||\psi_2|\cos(\Delta\phi)$. Langkah kerja: (1) nyatakan masing-masing komponen dalam bentuk polar; (2) isolasi beda fase relatif $\Delta\phi$; (3) evaluasi suku interferensi $2|\psi_1||\psi_2|\cos(\Delta\phi)$; (4) bandingkan terhadap penjumlahan inkoheren $|\psi_1|^2 + |\psi_2|^2$ (Griffiths &amp; Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua amplitudo sama besar $A_1 = A_2 = 1/\sqrt{2}$ memiliki beda fase $\Delta\phi = \pi/3$ rad. Suku interferensi bernilai $2(1/2)\cos(\pi/3) = 0{,}5$, sehingga $|\psi|^2 = 0{,}5 + 0{,}5 + 0{,}5 = 1{,}5$ (sebelum normalisasi ulang), sedangkan jumlah inkoherennya $1{,}0$. Latihan: Tentukan nilai $\Delta\phi$ pada interval $[0, 2\pi)$ agar $|\psi|^2 = 0{,}25$ untuk $A_1 = A_2 = 1/\sqrt{2}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus hanya pada perbandingan superposisi klasik dengan kuantum pada satu dimensi atau dua jalur diskrit. Tidak membahas penurunan rumus de Broglie atau difraksi elektron Davisson-Germer yang sudah dituntaskan di Buku 24.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan prasyarat dualitas partikel-gelombang dari Buku 24 dan menyiapkan dasar konseptual bagi pengamatan Stern-Gerlach pada Subbab 1.B.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan penjumlahan amplitudo dengan penjumlahan probabilitas secara langsung sehingga suku interferensi $2|\psi_1||\psi_2|\cos(\Delta\phi)$ terabaikan.</p>
  </details>
  <details>
  <summary><h3>B. Pengamatan Stern-Gerlach berurutan sebagai bukti keadaan dua tingkat</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis urutan alat penyaring Stern-Gerlach sepanjang sumbu $z$ dan $x$ untuk menunjukkan bahwa pemilihan sumbu pengukuran menghancurkan informasi pengukuran sebelumnya sekaligus membuktikan sifat superposisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi fraksi berkas keluaran pada rangkaian dua hingga tiga alat Stern-Gerlach berurutan serta menjelaskan mengapa keluaran sumbu $z$ muncul kembali setelah melewati sumbu $x$.</p>
  <h4>Poin bahasan</h4><p>Skema dasar pemisahan berkas atom perak dalam medan magnet tak homogen; tiga konfigurasi berurutan menurut Sakurai dan Napolitano (2021): SG$z$ ke SG$z$, SG$z$ ke SG$x$, dan SG$z$ ke SG$x$ ke SG$z$; peran penghalang (blocking) berkas bawah untuk menyiapkan keadaan murni; bukti bahwa keadaan $|x;+\rangle$ merupakan superposisi koheren $|z;+\rangle$ dan $|z;-\rangle$.</p>
  <h4>Definisi &amp; notasi</h4><p>Keadaan basis keluaran SG$z$ dilambangkan $|z;+\rangle$ dan $|z;-\rangle$; keluaran SG$x$ dilambangkan $|x;+\rangle$ dan $|x;-\rangle$; probabilitas lolos penyaring kedua $P$ (tak berdimensi, $0 \le P \le 1$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Representasi superposisi: $|x;\pm\rangle = \frac{1}{\sqrt{2}}(|z;+\rangle \pm |z;-\rangle)$. Untuk rangkaian SG$z(+)$ ke SG$x(+)$ ke SG$z(-)$, hitung probabilitas berurutan: $P(x+|z+) = |\langle x+|z+\rangle|^2 = 1/2$, lalu $P(z-|x+) = |\langle z-|x+\rangle|^2 = 1/2$, sehingga fraksi total $P_{\text{total}} = (1/2)(1/2) = 1/4$ (Sakurai &amp; Napolitano, 2021).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari $N_0 = 1000$ atom keluar dari SG$z(+)$, berkas dilewatkan ke SG$x(+)$ lalu ke SG$z(-)$. Jumlah rata-rata atom yang lolos SG$x(+)$ adalah $500$ atom, dan yang akhirnya keluar dari SG$z(-)$ adalah $250$ atom ($25\%$). Latihan: Hitung jumlah rata-rata atom keluaran SG$z(+)$ bila penghalang pada SG$x$ dibuka seluruhnya dan interferensi antar jalur diabaikan (detektor klasik) dibandingkan bila kedua jalur digabung kembali secara koheren.</p>
  <h4>Batas Cakupan</h4><p>Atom perak dan aparatus Stern-Gerlach dipakai murni sebagai model fenomenologis keadaan dua tingkat; aljabar spin-1/2, matriks Pauli, dan konstanta giromagnetik penuh diserahkan ke Buku 31.</p>
  <h4>Keterkaitan</h4><p>Menggunakan gagasan amplitudo dari Subbab 1.A dan membangun motivasi langsung bagi analogi polarisasi cahaya pada Subbab 1.C.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahwa pengukuran SG$x$ hanya menyaring atribut klasik yang sudah ada tanpa mengganggu status $z$ sebelumnya, sehingga memprediksi keluaran $0$ pada cabang SG$z(-)$.</p>
  </details>
  <details>
  <summary><h3>C. Analogi polarisasi cahaya klasik dengan amplitudo probabilitas</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan hukum Malus pada polarisator optik sebagai analogi geometris paling intuitif untuk proyeksi vektor keadaan kuantum dan penyusunan superposisi linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan sudut polarisator optik ke fraksi intensitas tertransmisi menggunakan hukum Malus dan menafsirkan koefisien $\cos\theta$ serta $\sin\theta$ sebagai amplitudo probabilitas.</p>
  <h4>Poin bahasan</h4><p>Polarisasi linear horizontal $|H\rangle$ dan vertikal $|V\rangle$; polarisator bersudut $\theta$ terhadap sumbu horizontal; analogi tiga polarisator berurutan ($0^\circ, 45^\circ, 90^\circ$) terhadap rangkaian SG$z$-SG$x$-SG$z$; pengingat batas analogi: medan cahaya klasik berupa vektor riil 2D sedangkan keadaan kuantum hidup di ruang kompleks.</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor basis polarisasi $|H\rangle$ dan $|V\rangle$; sudut orientasi polarisator $\theta$ (rad atau derajat); intensitas masuk $I_0$ dan keluar $I$ (W m$^{-2}$); keadaan terpolarisasi sudut $|\theta\rangle = \cos\theta|H\rangle + \sin\theta|V\rangle$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hukum Malus menyatakan $I = I_0 \cos^2(\theta - \theta_0)$. Langkah analisis untuk rangkaian tiga polarisator: (1) tetapkan keadaan awal setelah polarisator pertama; (2) kalikan faktor transmisi $\cos^2(\Delta\theta_1)$ pada polarisator kedua; (3) kalikan faktor transmisi $\cos^2(\Delta\theta_2)$ pada polarisator ketiga (Sakurai &amp; Napolitano, 2021).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Cahaya terpolarisasi horizontal ($I_0 = 80$ W m$^{-2}$) melewati polarisator $30^\circ$ lalu $90^\circ$. Intensitas setelah polarisator $30^\circ$ adalah $I_1 = 80\cos^2 30^\circ = 60$ W m$^{-2}$, lalu setelah $90^\circ$ adalah $I_2 = 60\cos^2 60^\circ = 15$ W m$^{-2}$. Latihan: Cari sudut polarisator tengah $\theta_m$ yang memaksimalkan intensitas keluaran di antara polarisator $0^\circ$ dan $90^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada analogi proyeksi linear untuk ruang dua dimensi riil. Fenomena polarisasi eliptis/sirkuler dalam optik klasik serta kuantisasi medan elektromagnetik tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Memperkuat intuisi geometris dari Subbab 1.B dan mempersiapkan formalisme umum superposisi linear pada Subbab 1.D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh koefisien superposisi kuantum cukup berupa bilangan riil seperti polarisasi linear biasa, padahal mekanika kuantum memerlukan koefisien kompleks.</p>
  </details>
  <details>
  <summary><h3>D. Perumusan prinsip superposisi linear pada keadaan kuantum</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan prinsip superposisi secara formal sebagai kombinasi linear kompleks dari keadaan-keadaan fisis yang sah beserta sifat tidak sensitifnya terhadap faktor skala kompleks tak nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis kombinasi linear kompleks dari dua atau lebih keadaan basis, memverifikasi syarat normalisasi, dan membedakan fase global dari fase relatif.</p>
  <h4>Poin bahasan</h4><p>Bunyi formal prinsip superposisi menurut Shankar (1994) dan Sakurai &amp; Napolitano (2021); kemiripan dan perbedaan terhadap superposisi pada persamaan diferensial linear klasik; ekuivalensi fisis $|\psi\rangle$ dengan $e^{i\alpha}|\psi\rangle$ (hukum sinar/ray dalam ruang Hilbert); pengaruh perubahan tanda relatif terhadap hasil pengukuran di basis komplementer.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien ekspansi kompleks $c_1, c_2, \ldots, c_n \in \mathbb{C}$; keadaan gabungan $|\psi\rangle = \sum_k c_k |\phi_k\rangle$; fase global $\alpha \in \mathbb{R}$; fase relatif $\delta = \arg(c_2) - \arg(c_1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi superposisi ternormalisasi: (1) pastikan basis $\{|\phi_k\rangle\}$ saling ortonormal; (2) hitung jumlah kuadrat modulus $\sum_k |c_k|^2$; (3) jika tidak sama dengan $1$, bagi semua koefisien dengan $N = \sqrt{\sum_k |c_k|^2}$ sehingga $|\psi_{\text{norm}}\rangle = \frac{1}{N}\sum_k c_k |\phi_k\rangle$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan $|\psi\rangle = (1+i)|0\rangle + 2|1\rangle$. Jumlah kuadrat modulus adalah $|1+i|^2 + |2|^2 = 2 + 4 = 6$, sehingga konstanta normalisasi $N = \sqrt{6}$ dan probabilitas mengukur $|0\rangle$ adalah $2/6 = 1/3$ sementara $|1\rangle$ adalah $4/6 = 2/3$. Latihan: Tunjukkan bahwa mengalikan $|\psi\rangle$ dengan $e^{i\pi/4}$ tidak mengubah kedua probabilitas tersebut.</p>
  <h4>Batas Cakupan</h4><p>Belum membahas evolusi waktu dari koefisien $c_k(t)$ melalui persamaan Schrödinger (ranah Buku 26). Pembahasan difokuskan pada struktur keadaan pada satu saat tetap.</p>
  <h4>Keterkaitan</h4><p>Menyatukan temuan fenomenologis Subbab 1.A–1.C menjadi aksioma dasar yang akan diformalkan dalam aksioma ruang vektor pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menghapus fase relatif ketika menormalisasi vektor, atau memperlakukan $|0\rangle + |1\rangle$ sebagai keadaan yang identik secara fisis dengan $|0\rangle - |1\rangle$.</p>
  </details>
  <details>
  <summary><h3>E. Interferensi amplitudo dan hilangnya sifat probabilitas klasik</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan melalui skenario interferometer Mach-Zehnder kuantum bagaimana dua jalur alternatif saling meniadakan atau menguatkan secara bergantung pada beda fase optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung probabilitas deteksi di kedua keluaran interferometer Mach-Zehnder untuk beda fase $\phi$ sembarang dan menjelaskan perbedaan kasus tanpa versus dengan informasi jalur.</p>
  <h4>Poin bahasan</h4><p>Komponen interferometer Mach-Zehnder: pemecah berkas (beam splitter) 50:50, dua cermin, penggeser fase $\phi$, dan dua detektor $D_1, D_2$; representasi fase $i$ pada pemantulan pemecah berkas simetris; pelestarian total probabilitas $P(D_1) + P(D_2) = 1$; perbandingan antara jumlah amplitudo (koheren) dan jumlah probabilitas (klasik/teramati).</p>
  <h4>Definisi &amp; notasi</h4><p>Keadaan jalur atas $|U\rangle$ dan jalur bawah $|L\rangle$; beda fase $\phi$ (rad); probabilitas deteksi $P(D_1)$ dan $P(D_2)$ (tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan transformasi pemecah berkas simetris: $|U\rangle \to \frac{1}{\sqrt{2}}(|U\rangle + i|L\rangle)$ dan $|L\rangle \to \frac{1}{\sqrt{2}}(i|U\rangle + |L\rangle)$. Jika jalur atas diberi fase $e^{i\phi}$, maka keadaan sebelum detektor adalah $\frac{1}{2}[(e^{i\phi}-1)|U\rangle + i(e^{i\phi}+1)|L\rangle]$, menghasilkan $P(D_1) = \sin^2(\phi/2)$ dan $P(D_2) = \cos^2(\phi/2)$ (Cohen-Tannoudji dkk., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\phi = \pi/2$ rad, $P(D_1) = \sin^2(\pi/4) = 0{,}50$ dan $P(D_2) = \cos^2(\pi/4) = 0{,}50$. Pada $\phi = 0$ rad, $P(D_1) = 0$ dan $P(D_2) = 1{,}00$ (seluruh partikel menuju $D_2$). Latihan: Hitung $P(D_1)$ dan $P(D_2)$ untuk $\phi = \pi/3$ rad dan periksa apakah jumlah keduanya tepat $1$.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan pemecah berkas dilakukan dengan matriks $2 \times 2$ sederhana tanpa membahas teori optik kuantum medan terkuantisasi atau dekoherensi lingkungan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip superposisi dari Subbab 1.D dalam skenario interferensi konkret dan memberi alasan mengapa analisis ruang vektor kompleks (Bab 2) mutlak diperlukan.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor fase $i$ pada pemantulan di pemecah berkas sehingga melanggar konservasi probabilitas atau gagal memprediksi pemadaman total pada salah satu detektor.</p>
  </details>
  <details>
  <summary><h3>F. Peta buku, prasyarat, dan batas terhadap operator serta analisis fungsional</h3></summary>
  <p><strong>Catatan:</strong> Memetakan posisi Buku 25 di antara buku-buku tetangga rumpun Prinsip dan Postulat Mekanika Kuantum serta merinci batas disiplin terhadap bidang Matematika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi topik yang menjadi fokus utama Buku 25 beserta batas cakupan terhadap Buku 24, Buku 26–31, dan mata kuliah Analisis Fungsional.</p>
  <h4>Poin bahasan</h4><p>Arsitektur tiga tahap buku: (1) aljabar ruang vektor kompleks dan notasi Dirac berdimensi hingga (Bab 2–10); (2) perluasan ke ruang berdimensi tak hingga $\ell^2$, $L^2(\mathbb{R})$, delta Dirac, Fourier, dan ketuntasan (Bab 11–16); (3) produk tensor dan jembatan ke dinamika kuantum (Bab 17–18). Pembedaan tegas terhadap operator Hermitean/komutator/Schrödinger (Buku 26) dan ketaksetaraan Heisenberg (Buku 30).</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol himpunan $\ell^2$ (ruang barisan kuadrat-terjumlahkan) dan $L^2(\mathbb{R})$ (ruang fungsi kuadrat-terintegralkan); relasi ketuntasan $\sum_n |n\rangle\langle n| = \hat{I}$ dan $\int |x\rangle\langle x|\,dx = \hat{I}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist pemetaan cakupan: (1) apabila masalah menyangkut representasi keadaan, basis, ortogonalitas, proyeksi, atau ketuntasan, selesaikan dengan alat Buku 25; (2) apabila masalah menuntut evolusi waktu, komutator, atau penyelesaian PDB Schrödinger, rujuk Buku 26–28; (3) apabila menuntut bukti teorema spektral ketat atau distribusi Schwartz formal, rujuk Bidang 01 Matematika (Sakurai &amp; Napolitano, 2021).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh klasifikasi kasus: menentukan apakah $\psi(x) = e^{-x^2/2}$ dapat dinormalisasi termasuk Buku 25 ($L^2$); menurunkan energi tingkat dasar atom hidrogen termasuk Buku 28; membuktikan teorema representasi Riesz secara aksiomatik termasuk Bidang 01 Matematika. Latihan: Klasifikasikan tiga kasus (menghitung $\langle\phi|\psi\rangle$, menghitung $[\hat{x},\hat{p}]$, menghitung spektrum spin-1/2) ke dalam buku yang sesuai.</p>
  <h4>Batas Cakupan</h4><p>Subbab pengarah peta buku; tidak menyajikan teorema baru atau perhitungan fisika lanjutan di luar ilustrasi klasifikasi cakupan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 sekaligus mengarahkan transisi ke konstruksi aksioma ruang vektor linear kompleks di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan materi operator diferensial dan evolusi waktu secara berlebihan di dalam studi ruang keadaan, sehingga melanggar batas cakupan Buku 25 terhadap Buku 26.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Ruang Vektor Linear Kompleks sebagai Rumah Keadaan Kuantum</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan struktur aljabar ruang vektor atas medan bilangan kompleks $\mathbb{C}$ secara terarah untuk kebutuhan fisika kuantum, mencakup aksioma dasar, kebebasan linear, dimensi, subruang, dan contoh ruang polinomial serta ruang matriks.</p>
  <details>
  <summary><h3>A. Aksioma ruang vektor atas medan kompleks</h3></summary>
  <p><strong>Catatan:</strong> Menyusun delapan aksioma ruang vektor kompleks menggunakan contoh vektor kolom $\mathbb{C}^n$ dan fungsi bernilai kompleks agar setiap sifat superposisi kuantum memiliki pijakan formal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi apakah suatu himpunan objek bersama operasi penjumlahan dan perkalian skalar kompleks membentuk ruang vektor yang sah.</p>
  <h4>Poin bahasan</h4><p>Delapan aksioma ruang vektor: komutatif, asosiatif, keberadaan vektor nol, invers aditif, serta sifat distributif dan asosiatif perkalian skalar kompleks; alasan fisis mengapa medan $\mathbb{C}$ menggantikan $\mathbb{R}$ (mendukung fase relatif dan relasi de Broglie/Fourier); kegagalan ruang vektor jika himpunan hanya dibatasi pada vektor ternormalisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor keadaan $u, v, w \in V$; skalar $a, b \in \mathbb{C}$; vektor nol $0_V$ (berbeda fisis dari keadaan hampa $|0\rangle$ yang tetap memiliki norma $1$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji ruang vektor: (1) periksa ketertutupan penjumlahan $u + v \in V$; (2) periksa ketertutupan perkalian skalar $au \in V$ untuk setiap $a \in \mathbb{C}$; (3) pastikan $0_V \in V$; (4) uji delapan aksioma aljabar. Himpunan semua vektor satuan $\{\|v\|=1\}$ gagal karena jumlah dua vektor satuan umumnya tidak bernorma $1$ (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji himpunan $H = \{(z_1, z_2) \in \mathbb{C}^2 : z_1 + 2z_2 = 0\}$. Untuk dua unsur $u, v \in H$ dan $a, b \in \mathbb{C}$, kombinasi $(au_1 + bv_1) + 2(au_2 + bv_2) = a(u_1+2u_2) + b(v_1+2v_2) = 0$, sehingga $H$ merupakan ruang vektor. Latihan: Tunjukkan bahwa himpunan $\{(z_1, z_2) \in \mathbb{C}^2 : |z_1|^2 + |z_2|^2 = 1\}$ bukan ruang vektor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas topologi atau sifat kelengkapan Cauchy (ditangguhkan ke Bab 11–12). Fokus pada sifat aljabar murni.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari prinsip superposisi linear di Bab 1 dan menjadi dasar untuk pembahasan kebebasan linear pada Subbab 2.B.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan vektor nol matematis $0_V$ (tidak dapat dinormalisasi dan tidak mewakili keadaan fisis) dengan keadaan dasar $|0\rangle$ yang memiliki norma $1$.</p>
  </details>
  <details>
  <summary><h3>B. Kombinasi linear, rentang (span), dan kebebasan linear</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan syarat kapan sekumpulan vektor keadaan saling bebas linear serta bagaimana ruang rentang mendefinisikan semua superposisi yang dapat dibangun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji kebebasan linear dari tiga vektor di $\mathbb{C}^3$ menggunakan determinan atau eliminasi Gauss dan menentukan apakah suatu vektor target berada di dalam rentang himpunan tersebut.</p>
  <h4>Poin bahasan</h4><p>Definisi kombinasi linear kompleks; rentang $\text{span}\{v_1,\dots,v_k\}$; uji kebebasan linear $\sum_i c_i v_i = 0_V \implies c_i = 0$; keterkaitan kebebasan linear dengan keunikan representasi amplitudo; contoh himpunan berlebih (overcomplete) yang tetap merentang ruang tetapi tidak unik.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien $c_i \in \mathbb{C}$; matriks kolom $M = [v_1\; v_2\; \cdots\; v_n]$; determinan $\det(M) \in \mathbb{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $n$ vektor di $\mathbb{C}^n$, susun sebagai kolom matriks $M$. Vektor-vektor tersebut bebas linear jika dan hanya jika $\det(M) \neq 0$ (atau peringkat matriks sama dengan $n$). Untuk fungsi, gunakan kombinasi linear atau Wronskian hanya pada fungsi cukup halus (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji $v_1 = (1, 0, i)^T$, $v_2 = (0, 1, 1)^T$, $v_3 = (1, 1, 1+i)^T$ di $\mathbb{C}^3$. Karena $v_3 = v_1 + v_2$, diperoleh $v_1 + v_2 - v_3 = 0_V$ dengan koefisien tak nol, sehingga ketiganya bergantung linear ($\det M = 0$). Latihan: Ganti komponen ketiga $v_3$ menjadi $2+i$ dan hitung $\det(M)$ untuk membuktikan kebebasan linearnya.</p>
  <h4>Batas Cakupan</h4><p>Uji kebebasan linear dilakukan pada jumlah vektor berhingga. Kebebasan linear tak hingga (basis Schauder) bukan cakupan aljabar dasar ini.</p>
  <h4>Keterkaitan</h4><p>Memakai definisi ruang vektor dari Subbab 2.A dan menyiapkan pengertian basis serta dimensi di Subbab 2.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa dua vektor yang tidak sejajar pasti ortogonal; kebebasan linear jauh lebih lemah daripada ortogonalitas.</p>
  </details>
  <details>
  <summary><h3>C. Basis, dimensi ruang vektor, dan keunikan koordinat</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan basis sebagai himpunan merentang yang bebas linear sekaligus menunjukkan mengapa setiap vektor keadaan memiliki koordinat unik pada basis tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan keunikan ekspansi suatu vektor pada basis yang dipilih dan mengekstrak vektor koordinat untuk sistem berdimensi dua dan tiga.</p>
  <h4>Poin bahasan</h4><p>Definisi basis terurut $\mathcal{B} = \{e_1, \dots, e_n\}$; teorema keunikan dimensi untuk ruang berdimensi hingga; perbandingan dimensi ruang keadaan dua tingkat ($n=2$), tiga tingkat ($n=3$), dan sistem osilator harmonik terpotong ($n=N$); keunikan tupel koordinat $(c_1, \dots, c_n)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Basis $\mathcal{B} = \{e_1,\dots,e_n\}$; dimensi $\dim(V) = n$; representasi koordinat $[v]_{\mathcal{B}} = (c_1,\dots,c_n)^T \in \mathbb{C}^n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan keunikan, andaikan $v = \sum_i c_i e_i = \sum_i d_i e_i$. Pengurangan menghasilkan $\sum_i (c_i - d_i)e_i = 0_V$. Karena $\{e_i\}$ bebas linear, $c_i - d_i = 0$ sehingga $c_i = d_i$ untuk setiap $i$ (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada basis $e_1 = (1, 1)^T$ dan $e_2 = (1, -1)^T$ di $\mathbb{C}^2$, nyatakan $v = (3, -1)^T$. Sistem $c_1 + c_2 = 3$ dan $c_1 - c_2 = -1$ memberi $c_1 = 1$ dan $c_2 = 2$, sehingga $[v]_{\mathcal{B}} = (1, 2)^T$. Latihan: Tentukan koordinat $w = (i, 3i)^T$ terhadap basis yang sama.</p>
  <h4>Batas Cakupan</h4><p>Basis belum disyaratkan ortonormal di subbab ini; konstruksi basis ortonormal khusus akan dikembangkan di Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan konsep rentang dan kebebasan linear dari Subbab 2.B serta mengantar ke struktur subruang pada Subbab 2.D.</p>
  <h4>Kesalahan umum</h4><p>Menulis komponen koordinat tanpa menyebutkan basis acuannya, padahal nilai angka komponen berubah sepenuhnya saat basis diganti.</p>
  </details>
  <details>
  <summary><h3>D. Subruang vektor, jumlah langsung, dan degenerasi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana ruang keadaan besar dapat dipecah menjadi subruang-subruang independen yang relevan untuk mengelompokkan keadaan berenergi sama (degenerasi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji apakah suatu himpunan bagian adalah subruang vektor dan menghitung dimensi jumlah langsung dua subruang.</p>
  <h4>Poin bahasan</h4><p>Syarat subruang vektor (tidak kosong, tertutup terhadap kombinasi linear kompleks); irisan dua subruang selalu subruang, sedangkan gabungan umumnya bukan; jumlah langsung $V = U \oplus W$ dengan $U \cap W = \{0_V\}$; relevansi fisis: ruang eigen terdegenerasi membentuk subruang berdimensi $\ge 2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Subruang $U, W \subseteq V$; irisan $U \cap W$; jumlah langsung $U \oplus W$; rumus dimensi $\dim(U+W) = \dim U + \dim W - \dim(U \cap W)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji jumlah langsung: (1) pastikan $U$ dan $W$ masing-masing subruang; (2) selesaikan $u = w$ untuk memeriksa apakah hanya $0_V$ yang memenuhi $U \cap W = \{0_V\}$; (3) pastikan $\dim U + \dim W = \dim V$ (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di $\mathbb{C}^3$, $U = \text{span}\{e_1, e_2\}$ ($\dim U = 2$) dan $W = \text{span}\{e_3\}$ ($\dim W = 1$). Irisan $U \cap W = \{0_V\}$ dan $\dim U + \dim W = 3$, sehingga $\mathbb{C}^3 = U \oplus W$. Latihan: Periksa apakah $U_1 = \text{span}\{(1,1,0)^T\}$ dan $U_2 = \text{span}\{(0,1,1)^T, (1,0,-1)^T\}$ membentuk jumlah langsung di $\mathbb{C}^3$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada jumlah langsung internal berhingga; produk tensor $\otimes$ untuk menggabungkan sistem multi-partikel disimpan hingga Bab 17.</p>
  <h4>Keterkaitan</h4><p>Memakai konsep dimensi dari Subbab 2.C dan menjadi jembatan penting menuju pemahaman proyektor subruang di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengacaukan jumlah langsung $U \oplus W$ (dimensi dijumlahkan) dengan produk tensor $U \otimes W$ (dimensi dikalikan).</p>
  </details>
  <details>
  <summary><h3>E. Contoh ruang vektor fisika: fungsi polinomial dan ruang matriks</h3></summary>
  <p><strong>Catatan:</strong> Memperluas intuisi pembaca dari panah vektor biasa menuju objek abstrak seperti polinomial Hermite terpotong dan matriks kompleks yang memenuhi aksioma ruang vektor yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dimensi ruang polinomial berderajat paling tinggi $N$ dan ruang matriks $2 \times 2$ kompleks serta menyatakan fungsi konkret dalam basis baku.</p>
  <h4>Poin bahasan</h4><p>Ruang polinomial kompleks $\mathcal{P}_N(\mathbb{C})$ dengan dimensi $N+1$; ruang matriks $M_{m \times n}(\mathbb{C})$ dengan dimensi $mn$; isomorfisme antara semua ruang vektor kompleks berdimensi $n$ dengan $\mathbb{C}^n$; relevansi bagi fungsi gelombang terikat yang dapat didekati deret polinomial berhingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Polinomial $p(x) = \sum_{k=0}^N a_k x^k$; dimensi $\dim(\mathcal{P}_N) = N+1$; basis matriks standar $E_{ij}$; dimensi $\dim(M_{m\times n}) = mn$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur identifikasi koordinat abstrak: (1) tetapkan basis terurut $\{1, x, x^2, \dots, x^N\}$; (2) sejajarkan koefisien polinomial dengan vektor kolom $(a_0, a_1, \dots, a_N)^T$; (3) lakukan penjumlahan atau perkalian skalar langsung di $\mathbb{C}^{N+1}$ (Cohen-Tannoudji dkk., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Polinomial $p(x) = 3 - 2ix + 5x^2$ pada $\mathcal{P}_2(\mathbb{C})$ berdimensi $3$ dipetakan ke $(3, -2i, 5)^T \in \mathbb{C}^3$. Latihan: Tentukan dimensi ruang vektor matriks $2 \times 2$ kompleks berjejak nol ($\text{Tr}(A) = 0$) dan tuliskan satu basisnya.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan polinomial masih terbatas pada derajat berhingga; deret tak hingga dan konvergensi fungsi dibahas pada Bab 12 dan Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dengan memperlihatkan keumuman abstrak ruang vektor sebelum memperkenalkan notasi Dirac yang sangat efisien di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dimensi $\mathcal{P}_N(\mathbb{C})$ sama dengan $N$, padahal suku konstan $x^0 = 1$ menambah jumlah basis menjadi $N+1$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Notasi Dirac: Vektor Ket dan Aljabar Ruang Keadaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan notasi ket $|\psi\rangle$ ciptaan P. A. M. Dirac, menjelaskan pemisahan antara objek abstrak keadaan dengan representasi komponennya, serta melatih manipulasi aljabar ket.</p>
  <details>
  <summary><h3>A. Motivasi notasi ket dan pemisahan objek dari representasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa fisikawan kuantum menggunakan ket $|\psi\rangle$ yang bebas-koordinat sebelum memilih basis posisi, momentum, atau energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan vektor ket abstrak $|\alpha\rangle$ dari daftar komponen kolom atau fungsi gelombang $\psi(x)$ dalam suatu basis tertentu.</p>
  <h4>Poin bahasan</h4><p>Sejarah singkat pengenalan notasi Dirac pada dekade 1930-an; analogi panah vektor $\vec{v}$ bebas-sumbu terhadap ket $|\psi\rangle$ bebas-basis; efisiensi penulisan label sifat fisis di dalam tanda $|\cdot\rangle$ seperti $|n\rangle$, $|E_k\rangle$, $|z;+\rangle$; prinsip independensi basis (Sakurai &amp; Napolitano, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor ket $|\psi\rangle, |\alpha\rangle, |\beta\rangle \in \mathcal{H}$; label bilangan kuantum diskrit $n, k$ atau kontinu $x, p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembacaan notasi: (1) baca simbol di dalam $|\cdot\rangle$ sebagai label identitas fisik keadaan; (2) perlakukan $|\alpha\rangle$ sebagai elemen tunggal ruang vektor kompleks; (3) hanya tuliskan sebagai vektor kolom atau fungsi $\psi(x)$ setelah basis referensi ditetapkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ket $|\psi\rangle = \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)$ dapat direpresentasikan sebagai $\frac{1}{\sqrt{2}}(1, 1)^T$ dalam basis $\{|0\rangle, |1\rangle\}$, atau sebagai $\frac{1}{\sqrt{2}}(\phi_0(x) + \phi_1(x))$ dalam basis posisi. Latihan: Jelaskan mengapa ungkapan $|\psi\rangle = \begin{pmatrix} 1 \\ 0 \end{pmatrix}$ seharusnya ditulis disertai tanda korespondensi $\doteq$ beserta basis acuannya.</p>
  <h4>Batas Cakupan</h4><p>Belum membahas objek dual bra $\langle\psi|$ (Bab 4) maupun operasi diferensial operator (Buku 26).</p>
  <h4>Keterkaitan</h4><p>Menerjemahkan struktur vektor abstrak Bab 2 ke dalam bahasa baku fisika kuantum yang akan dipakai hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menulis simbol sama dengan langsung antara ket abstrak dan vektor kolom tanpa menyatakan basis yang dipilih.</p>
  </details>
  <details>
  <summary><h3>B. Penjumlahan ket, perkalian skalar, dan sifat linearitas</h3></summary>
  <p><strong>Catatan:</strong> Melatih aturan aljabar dasar vektor ket dan menyoroti sifat komutatifitas perkalian skalar kompleks dengan ket.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyederhanakan kombinasi linear kompleks bertingkat dari beberapa ket dan memverifikasi keberadaan ket nol $0$ versus ket $|0\rangle$.</p>
  <h4>Poin bahasan</h4><p>Sifat $|\alpha\rangle + |\beta\rangle = |\beta\rangle + |\alpha\rangle$; asosiatifitas; perkalian skalar $c|\alpha\rangle = |\alpha\rangle c$ untuk $c \in \mathbb{C}$; aturan distributifitas; larangan penulisan $|c\alpha\rangle$ untuk menggantikan $c|\alpha\rangle$ karena tanda di dalam ket adalah label, bukan aljabar skalar.</p>
  <h4>Definisi &amp; notasi</h4><p>Skalar kompleks $a, b, c \in \mathbb{C}$; ket nol $\mathbf{0}$ (memenuhi $|\alpha\rangle + \mathbf{0} = |\alpha\rangle$ dan $0|\alpha\rangle = \mathbf{0}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyederhanaan: (1) distribusikan seluruh koefisien kompleks; (2) kelompokkan koefisien dari label ket yang identik; (3) sederhanakan bilangan kompleks $a + bi$ untuk tiap koefisien (Sakurai &amp; Napolitano, 2021).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sederhanakan $(2+i)(|\alpha\rangle - i|\beta\rangle) + (1-i)|\beta\rangle$. Hasilnya $(2+i)|\alpha\rangle + [(-2i+1) + (1-i)]|\beta\rangle = (2+i)|\alpha\rangle + (2-3i)|\beta\rangle$. Latihan: Tentukan nilai $a, b \in \mathbb{C}$ agar $a(|0\rangle + i|1\rangle) + b(|0\rangle - i|1\rangle) = |1\rangle$.</p>
  <h4>Batas Cakupan</h4><p>Skalar dibatasi pada bilangan kompleks konstan. Aksi operator linear $\hat{A}|\alpha\rangle$ baru dibahas mendalam untuk proyektor di Bab 10 dan operator umum di Buku 26.</p>
  <h4>Keterkaitan</h4><p>Memakai definisi ket dari Subbab 3.A dan langsung mempersiapkan konsep penguraian ket terhadap basis pada Subbab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Menulis $c|\alpha\rangle$ sebagai $|c\alpha\rangle$, yang mengacaukan faktor pengali linear dengan label identitas keadaan yang berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Ekspansi ket dalam basis keadaan eigen</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana ket sembarang diuraikan secara tunggal sebagai penjumlahan berbobot dari ket-ket basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis ekspansi ket terhadap basis diskrit berhingga dan menghitung bobot relatif antar komponen keadaan.</p>
  <h4>Poin bahasan</h4><p>Notasi indeks basis $\{|a'\rangle\}$ atau $\{|e_k\rangle\}$; ekspansi $|\alpha\rangle = \sum_k c_k |e_k\rangle$; arti fisis koefisien kompleks $c_k$ sebagai bobot superposisi; konvensi urutan indeks.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan basis $\{|e_1\rangle, \dots, |e_n\rangle\}$; koefisien ekspansi $c_k \in \mathbb{C}$; jumlah berhingga $\sum_{k=1}^n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah ekspansi: (1) pastikan basis merentang ruang keadaan target; (2) nyatakan $|\alpha\rangle = c_1|e_1\rangle + \dots + c_n|e_n\rangle$; (3) selesaikan sistem persamaan linear untuk memperoleh setiap $c_k$ apabila dinyatakan dari basis lain (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan basis baru $|+\rangle = \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)$ dan $|-\rangle = \frac{1}{\sqrt{2}}(|0\rangle - |1\rangle)$. Dengan menjumlahkan keduanya diperoleh $|0\rangle = \frac{1}{\sqrt{2}}(|+\rangle + |-\rangle)$ dan $|1\rangle = \frac{1}{\sqrt{2}}(|+\rangle - |-\rangle)$. Latihan: Ekspansikan $|\psi\rangle = \frac{1}{\sqrt{5}}(|0\rangle + 2i|1\rangle)$ dalam basis $\{|+\rangle, |-\rangle\}$.</p>
  <h4>Batas Cakupan</h4><p>Ekstraksi cepat koefisien via hasil kali dalam $c_k = \langle e_k|\alpha\rangle$ baru diperkenalkan setelah ruang dual bra selesai dibangun di Bab 4 dan Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menerapkan aljabar ket Subbab 3.B dan memperluas bahasan basis abstrak Subbab 2.C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor fase $i$ saat menukar ekspansi antar basis yang mengandung komponen imajiner.</p>
  </details>
  <details>
  <summary><h3>D. Konvensi pelabelan bilangan kuantum majemuk</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaca menuliskan dan membaca ket yang memiliki lebih dari satu label sifat fisis seperti energi, momentum sudut, atau posisi spasial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis label ket majemuk secara konsisten dan membedakan satu sistem berlabel ganda dari produk dua sistem terpisah.</p>
  <h4>Poin bahasan</h4><p>Konvensi penulisan $|n, l, m\rangle$ untuk atom hidrogen atau $|j, m\rangle$ untuk momentum sudut; penggunaan tanda koma atau titik koma sebagai pemisah label; pembedaan terhadap $|\alpha\rangle|\beta\rangle$ atau $|\alpha\rangle \otimes |\beta\rangle$ (dua partikel berbeda); konsistensi indeks prim $|a'\rangle$ (Sakurai &amp; Napolitano, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Ket multi-label $|n, l, m\rangle$; notasi keadaan terpisah $|\alpha, \beta\rangle \equiv |\alpha\rangle \otimes |\beta\rangle$; indeks nilai eigen $a', a''$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pelabelan: (1) urutkan label dari bilangan kuantum utama ke sekunder; (2) pakai titik koma bila perlu membedakan sumbu pengukuran seperti $|z;+\rangle$; (3) jangan menjumlahkan ket yang memiliki jumlah partikel atau ruang Hilbert berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ket $|2, 1, 0\rangle$ menyatakan satu elektron dengan bilangan kuantum utama $n=2$, orbital $l=1$, dan magnetik $m=0$, bukan tiga partikel berbeda. Sebaliknya, $|0, 1\rangle$ pada komputasi kuantum menyatakan sistem dua qubit dengan qubit pertama di $|0\rangle$ dan kedua di $|1\rangle$. Latihan: Tulis notasi yang benar untuk superposisi setara antara keadaan $|n=1,l=0,m=0\rangle$ dan $|n=2,l=0,m=0\rangle$.</p>
  <h4>Batas Cakupan</h4><p>Struktur matematis atom hidrogen (Buku 28) dan momentum sudut (Buku 29) tidak dibahas; hanya konvensi pelabelannya yang dikenalkan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kaidah ekspansi ket Subbab 3.C agar pembaca siap membaca seluruh notasi di bab-bab berikutnya maupun di Buku 28–31.</p>
  <h4>Kesalahan umum</h4><p>Menulis penjumlahan dua keadaan dari ruang berdimensi berbeda, misalnya $|n=1\rangle + |1, 0\rangle$ tanpa definisi ruang yang seragam.</p>
  </details>
  <details>
  <summary><h3>E. Aksioma asosiatif dan representasi awal operator linear pada ket</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan secara minimal aksi operator linear pada vektor ket hanya untuk memaparkan hukum asosiatif perkalian dan memelihara kesiapan menuju proyektor di Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan sifat linearitas operator pada kombinasi linear ket dan menyederhanakan aksi berturut-turut dua operator secara asosiatif.</p>
  <h4>Poin bahasan</h4><p>Pengertian awal operator linear $\hat{A}: \mathcal{H} \to \mathcal{H}$ yang memenuhi $\hat{A}(c_1|\alpha\rangle + c_2|\beta\rangle) = c_1\hat{A}|\alpha\rangle + c_2\hat{A}|\beta\rangle$; sifat asosiatif $\hat{A}(\hat{B}|\alpha\rangle) = (\hat{A}\hat{B})|\alpha\rangle$; penegasan bahwa urutan $\hat{A}\hat{B}$ tidak boleh ditukar sembarangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Operator linear $\hat{A}, \hat{B}$; vektor hasil $\hat{A}|\alpha\rangle \in \mathcal{H}$; tanda topi $\hat{\cdot}$ untuk membedakan operator dari skalar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi linear: (1) operasikan $\hat{B}$ terlebih dahulu pada setiap ket basis; (2) substitusikan hasil ke kombinasi linear; (3) terapkan $\hat{A}$ pada masing-masing ket hasil secara berurutan (Sakurai &amp; Napolitano, 2021).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Andaikan $\hat{X}|0\rangle = |1\rangle$, $\hat{X}|1\rangle = |0\rangle$ dan $\hat{Z}|0\rangle = |0\rangle$, $\hat{Z}|1\rangle = -|1\rangle$. Pada $|\psi\rangle = \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)$, diperoleh $\hat{X}\hat{Z}|\psi\rangle = \frac{1}{\sqrt{2}}(\hat{X}|0\rangle - \hat{X}|1\rangle) = \frac{1}{\sqrt{2}}(|1\rangle - |0\rangle)$. Latihan: Hitung $\hat{Z}\hat{X}|\psi\rangle$ dan bandingkan tanda hasilnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas operator Hermitean, nilai harapan, atau aljabar komutator secara penuh karena seluruh topik tersebut merupakan inti Buku 26.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dengan memperlihatkan bagaimana ket berinteraksi dengan pemetaan linear sebelum membangun ruang dual bra di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan dua operator ($\hat{A}\hat{B} = \hat{B}\hat{A}$) tanpa memeriksa apakah keduanya saling komut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Ruang Dual, Vektor Bra, dan Korespondensi Antilinear</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun ruang vektor dual dari fungsional linear pada ket, memperkenalkan vektor bra $\langle\phi|$, dan menjelaskan korespondensi antilinear (konjugasi Hermitean) yang memungkinkan perhitungan probabilitas kuantum.</p>
  <details>
  <summary><h3>A. Fungsional linear dan definisi ruang dual $\mathcal{H}^*$</h3></summary>
  <p><strong>Catatan:</strong> Memahami vektor bra bukan sekadar simbol cermin, melainkan fungsional linear yang memetakan setiap vektor ket ke suatu bilangan kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi apakah suatu pemetaan dari $\mathbb{C}^n$ ke $\mathbb{C}$ merupakan fungsional linear yang sah di ruang dual.</p>
  <h4>Poin bahasan</h4><p>Definisi fungsional linear $f: V \to \mathbb{C}$ yang memenuhi $f(a|\alpha\rangle + b|\beta\rangle) = af(|\alpha\rangle) + bf(|\beta\rangle)$; himpunan semua fungsional linear membentuk ruang vektor dual $V^*$ dengan $\dim(V^*) = \dim(V)$ pada kasus berdimensi hingga; penulisan aksi bra pada ket sebagai kurung $\langle\phi|\alpha\rangle \in \mathbb{C}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsional bra $\langle\phi| \in \mathcal{H}^*$; bilangan kompleks hasil pemetaan $\langle\phi|\alpha\rangle \in \mathbb{C}$; sifat linear di argumen ket $\langle\phi|(a|\alpha\rangle + b|\beta\rangle) = a\langle\phi|\alpha\rangle + b\langle\phi|\beta\rangle$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji fungsional linear: (1) terapkan $f$ pada kombinasi $a u + b v$; (2) periksa apakah hasilnya tepat $a f(u) + b f(v)$ tanpa tanda konjugasi kompleks pada $a, b$; (3) pada $\mathbb{C}^n$, setiap fungsional linear berbentuk perkalian vektor baris $(w_1, \dots, w_n)$ dengan vektor kolom (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\mathbb{C}^2$, pemetaan $f(z_1, z_2) = 3z_1 - iz_2$ adalah fungsional linear karena $f(au+bv) = a(3u_1-iu_2)+b(3v_1-iv_2)$. Sebaliknya, $g(z_1, z_2) = |z_1|^2$ bukan fungsional linear karena $g(2u) = 4g(u) \neq 2g(u)$. Latihan: Periksa apakah $h(z_1, z_2) = z_1^* + z_2$ merupakan fungsional linear atas $\mathbb{C}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fungsional linear berdimensi hingga; kontinuitas fungsional linear dan teorema Riesz formal di ruang tak hingga merupakan ranah Analisis Fungsional (Bidang 01).</p>
  <h4>Keterkaitan</h4><p>Memakai konsep ruang vektor ket dari Bab 3 dan mempersiapkan aturan konjugasi bra-ket pada Subbab 4.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pemetaan dengan konjugasi kompleks atau norma kuadrat sebagai fungsional linear.</p>
  </details>
  <details>
  <summary><h3>B. Korespondensi dual (DC) dan sifat antilinear</h3></summary>
  <p><strong>Catatan:</strong> Menerangkan aturan korespondensi satu-ke-satu antara ket $|\alpha\rangle$ dengan bra $\langle\alpha|$ yang bersifat antilinear terhadap skalar kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah sembarang kombinasi linear kompleks ket menjadi bra dualnya secara tepat dengan mengonjugasikan seluruh koefisien skalar.</p>
  <h4>Poin bahasan</h4><p>Aturan korespondensi dual (dual correspondence): $|\alpha\rangle \leftrightarrow \langle\alpha|$; sifat antilinear $c|\alpha\rangle \leftrightarrow c^*\langle\alpha|$; aturan penuh $a|\alpha\rangle + b|\beta\rangle \leftrightarrow a^*\langle\alpha| + b^*\langle\beta|$; alasan fisis mengapa konjugasi kompleks mutlak diperlukan agar norma $\langle\alpha|\alpha\rangle$ bernilai riil tak negatif (Sakurai &amp; Napolitano, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Operasi dagger (konjugasi Hermitean) $\dagger$; koefisien konjugat kompleks $a^* = \text{Re}(a) - i\,\text{Im}(a)$; korespondensi $(|\alpha\rangle)^\dagger = \langle\alpha|$ dan $(\langle\alpha|)^\dagger = |\alpha\rangle$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konversi ket ke bra: (1) balik setiap simbol ket menjadi bra berlabel sama; (2) ubah setiap skalar kompleks $c_k$ di depan ket menjadi konjugat kompleksnya $c_k^*$; (3) periksa konsistensi tanda pada komponen imajiner.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan $|\psi\rangle = (2 - 3i)|0\rangle + 4i|1\rangle$. Vektor bra dualnya adalah $\langle\psi| = (2 + 3i)\langle 0| - 4i\langle 1|$. Perhatikan bahwa $2-3i$ berubah menjadi $2+3i$, dan $+4i$ menjadi $-4i$. Latihan: Tentukan bra dual dari $|\chi\rangle = e^{i\pi/4}|+\rangle + (1-i)e^{-i\pi/3}|-\rangle$.</p>
  <h4>Batas Cakupan</h4><p>Aturan konjugasi hanya diterapkan pada vektor dan skalar; aturan $(\hat{A}|\alpha\rangle)^\dagger = \langle\alpha|\hat{A}^\dagger$ untuk operator umum dijelaskan lengkap di Buku 26.</p>
  <h4>Keterkaitan</h4><p>Melengkapi konsep ruang dual Subbab 4.A dan langsung digunakan untuk menyatakan bra sebagai vektor baris pada Subbab 4.C.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengonjugasikan koefisien kompleks saat membalik ket ke bra, sehingga menghasilkan nilai $\langle\psi|\psi\rangle$ yang kompleks atau negatif.</p>
  </details>
  <details>
  <summary><h3>C. Representasi vektor baris dan aturan perkalian bra-ket</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kesepadanan antara korespondensi antilinear dengan operasi transpose-konjugat (Hermitean conjugate) pada matriks vektor kolom dan baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung representasi baris suatu bra dari vektor kolomnya dan mengevaluasi hasil perkalian matriks $\langle\phi|\psi\rangle$.</p>
  <h4>Poin bahasan</h4><p>Representasi ket sebagai vektor kolom $n \times 1$ dan bra sebagai vektor baris $1 \times n$; operasi transpose-konjugat $(v^T)^* = v^\dagger$; perkalian bra-ket menghasilkan matriks $1 \times 1$ (skalar kompleks); peringatan bahwa $\langle\phi|\psi\rangle$ tidak sama dengan $\langle\psi|\phi\rangle$ melainkan saling konjugat kompleks.</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor kolom $[\psi] = (c_1, \dots, c_n)^T$; vektor baris $[\phi^\dagger] = (d_1^*, \dots, d_n^*)$; hasil kali skalar $\sum_{k=1}^n d_k^* c_k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur matriks: (1) tulis $[\phi]$ dan $[\psi]$ dalam basis ortonormal yang sama; (2) lakukan transpose pada $[\phi]$ dan konjugasikan setiap entrinya untuk memperoleh $[\phi^\dagger]$; (3) kalikan baris dengan kolom: $\langle\phi|\psi\rangle = \sum_{k=1}^n d_k^* c_k$ (Griffiths &amp; Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam basis ortonormal $\mathbb{C}^3$, $|\phi\rangle \doteq (1, i, 2)^T$ dan $|\psi\rangle \doteq (i, 1, -1)^T$. Maka $\langle\phi| \doteq (1, -i, 2)$, sehingga $\langle\phi|\psi\rangle = (1)(i) + (-i)(1) + (2)(-1) = i - i - 2 = -2$. Latihan: Hitung $\langle\psi|\phi\rangle$ dan periksa apakah hasilnya sama dengan $\langle\phi|\psi\rangle^*$.</p>
  <h4>Batas Cakupan</h4><p>Rumus $\sum d_k^* c_k$ hanya berlaku jika basis acuan bersifat ortonormal. Bentuk metrik umum untuk basis miring tidak menjadi fokus standar mekanika kuantum.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep aljabar Bab 2 dan Subbab 4.B dengan perhitungan praktis hasil kali dalam di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan komponen secara langsung $\sum d_k c_k$ tanpa konjugasi kompleks pada komponen bra.</p>
  </details>
  <details>
  <summary><h3>D. Aljabar kombinasi bra dan hukum linearitas ganda</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan sifat seskuilinear (linear pada argumen ket, antilinear pada argumen bra) dari kurung Dirac.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjabarkan kurung $\langle\phi_1 + a\phi_2 | \psi_1 + b\psi_2\rangle$ secara tepat dalam empat suku dan mengevaluasi hasilnya.</p>
  <h4>Poin bahasan</h4><p>Konvensi fisika kuantum: linear di sebelah kanan (ket) dan antilinear di sebelah kiri (bra): berbeda dari konvensi sebagian buku matematika; sifat $\langle a\phi|\psi\rangle = a^*\langle\phi|\psi\rangle$ dan $\langle\phi|b\psi\rangle = b\langle\phi|\psi\rangle$; perluasan menjadi $M \times N$ suku untuk kombinasi banyak basis.</p>
  <h4>Definisi &amp; notasi</h4><p>Skalar kompleks $a, b \in \mathbb{C}$; kurung gabungan $\langle a\phi_1 + b\phi_2 | c\psi_1 + d\psi_2 \rangle$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah ekspansi seskuilinear: (1) tarik skalar dari sisi kiri ke luar dengan tanda konjugat kompleks; (2) tarik skalar dari sisi kanan ke luar tanpa konjugasi; (3) distribusikan seluruh pasangan bra-ket; (4) evaluasi setiap suku kurung dasar (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hitung $\langle i\alpha + 2\beta | 3\alpha - i\beta \rangle$ jika $\langle\alpha|\alpha\rangle = \langle\beta|\beta\rangle = 1$ dan $\langle\alpha|\beta\rangle = 0$. Ekspansi: $(-i)(3)\langle\alpha|\alpha\rangle + (-i)(-i)\langle\alpha|\beta\rangle + (2)(3)\langle\beta|\alpha\rangle + (2)(-i)\langle\beta|\beta\rangle = -3i + 0 + 0 - 2i = -5i$. Latihan: Periksa kesetaraan dengan mengonjugasikan $\langle 3\alpha - i\beta | i\alpha + 2\beta \rangle$.</p>
  <h4>Batas Cakupan</h4><p>Sifat seskuilinear dibahas untuk vektor biasa; perluasan ke elemen matriks operator $\langle\phi|\hat{A}|\psi\rangle$ dipelajari lanjut di Buku 26.</p>
  <h4>Keterkaitan</h4><p>Memantapkan penguasaan aturan antilinear Subbab 4.B sebelum membangun seluruh aksioma hasil kali dalam di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Terkecoh konvensi buku matematika yang mengambil antilinear di sisi kanan, sehingga mencampur konjugasi kiri dan kanan.</p>
  </details>
  <details>
  <summary><h3>E. Perkalian luar $|\psi\rangle\langle\phi|$ sebagai pengantar operator</h3></summary>
  <p><strong>Catatan:</strong> Membedakan secara visual dan struktural antara perkalian dalam $\langle\phi|\psi\rangle$ (skalar) dengan perkalian luar $|\psi\rangle\langle\phi|$ (operator/matriks).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung matriks perkalian luar $|\psi\rangle\langle\phi|$ di $\mathbb{C}^2$ atau $\mathbb{C}^3$ dan menerapkannya pada sebuah ket uji.</p>
  <h4>Poin bahasan</h4><p>Perbedaan urutan: bra di kiri $\langle\phi|\psi\rangle \in \mathbb{C}$ menghasilkan skalar, sedangkan ket di kiri $|\psi\rangle\langle\phi|$ menghasilkan operator linear berperingkat $1$; aturan asosiatif $(|\psi\rangle\langle\phi|)|\chi\rangle = |\psi\rangle\langle\phi|\chi\rangle$; contoh matriks $2 \times 2$ dari perkalian kolom ($2\times 1$) dengan baris ($1\times 2$).</p>
  <h4>Definisi &amp; notasi</h4><p>Operator perkalian luar $\hat{M} = |\psi\rangle\langle\phi|$; matriks komponen $M_{ij} = \psi_i \phi_j^*$; jejak $\text{Tr}(|\psi\rangle\langle\phi|) = \langle\phi|\psi\rangle$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembentukan matriks perkalian luar: (1) tulis $|\psi\rangle$ sebagai vektor kolom $n \times 1$; (2) tulis $\langle\phi|$ sebagai vektor baris $1 \times n$ yang sudah dikonjugasikan; (3) kalikan kedua vektor sehingga membentuk matriks $n \times n$ (Sakurai &amp; Napolitano, 2021).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan $|\psi\rangle \doteq (1, i)^T$ dan $|\phi\rangle \doteq (2, -i)^T$. Maka $\langle\phi| \doteq (2, i)$, sehingga $|\psi\rangle\langle\phi| \doteq \begin{pmatrix} 2 & i \\ 2i & -1 \end{pmatrix}$. Jejaknya $2 + (-1) = 1$, sama dengan $\langle\phi|\psi\rangle = 2(1) + i(i) = 2 - 1 = 1$. Latihan: Terapkan operator ini pada ket $|\chi\rangle \doteq (1, 0)^T$ menggunakan dua cara (perkalian matriks dan aturan asosiatif Dirac).</p>
  <h4>Batas Cakupan</h4><p>Sifat spektral dan Hermitean penuh dari matriks umum disimpan di Buku 26; hanya perkalian luar yang relevan bagi proyektor (Bab 10) dan relasi ketuntasan (Bab 16) yang diulas di sini.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dengan melengkapi pasangan perkalian dalam-luar Dirac, membuka jalan ke Bab 5 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membuat kekeliruan dimensi matriks dengan menukar kolom di kiri dan baris di kanan atau lupa mengonjugasikan bra pada entri matriks.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Hasil Kali Dalam, Norma, dan Pertidaksamaan Cauchy-Schwarz</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan tiga aksioma hasil kali dalam kompleks, mendefinisikan norma/panjang vektor keadaan, dan membuktikan pertidaksamaan Cauchy-Schwarz serta segitiga yang menjadi fondasi banyak batas fisika kuantum.</p>
  <details>
  <summary><h3>A. Tiga aksioma hasil kali dalam kompleks</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan syarat matematis yang harus dipenuhi kurung Dirac agar dapat menjadi alat ukur kemiripan fisis dan panjang vektor keadaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji apakah suatu ekspresi bilinear atau seskuilinear memenuhi seluruh aksioma hasil kali dalam kompleks.</p>
  <h4>Poin bahasan</h4><p>Tiga aksioma baku: (1) simetri konjugat $\langle\alpha|\beta\rangle = \langle\beta|\alpha\rangle^*$; (2) linearitas pada argumen ket $\langle\alpha|c_1\beta_1 + c_2\beta_2\rangle = c_1\langle\alpha|\beta_1\rangle + c_2\langle\alpha|\beta_2\rangle$; (3) definit positif $\langle\alpha|\alpha\rangle \ge 0$ dengan kesamaan hanya jika $|\alpha\rangle = \mathbf{0}$ (Sakurai &amp; Napolitano, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Hasil kali dalam $\langle\alpha|\beta\rangle \in \mathbb{C}$; sifat akibat $\langle\alpha|\alpha\rangle \in \mathbb{R}_{\ge 0}$; antisimetri tak berlaku karena yang berlaku adalah simetri Hermitean.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi: (1) periksa apakah $\langle\alpha|\alpha\rangle$ selalu riil tak negatif untuk setiap $|\alpha\rangle \neq \mathbf{0}$; (2) buktikan $\langle\alpha|\beta\rangle^* = \langle\beta|\alpha\rangle$; (3) periksa linearitas argumen kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji $\langle u|v\rangle_W = 2u_1^* v_1 + 3u_2^* v_2$ di $\mathbb{C}^2$. Positivitas terpenuhi karena $2|u_1|^2 + 3|u_2|^2 \ge 0$ dan nol hanya bila $u_1=u_2=0$. Simetri konjugat dan linearitas kanan juga terpenuhi, sehingga ini hasil kali dalam yang sah. Latihan: Tunjukkan bahwa $B(u,v) = u_1^* v_1 - u_2^* v_2$ gagal menjadi hasil kali dalam.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan untuk ruang fungsi kontinu (integral $\int \phi^*(x)\psi(x)\,dx$) dikaji mendalam mulai Bab 12.</p>
  <h4>Keterkaitan</h4><p>Merangkum aljabar bra-ket Bab 4 ke dalam kerangka aksiomatik ruang hasil kali dalam (pre-Hilbert space).</p>
  <h4>Kesalahan umum</h4><p>Menulis $\langle\alpha|\beta\rangle = \langle\beta|\alpha\rangle$ (melupakan konjugasi kompleks) yang hanya sah pada ruang vektor riil.</p>
  </details>
  <details>
  <summary><h3>B. Norma, normalisasi, dan jarak antar keadaan kuantum</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan panjang vektor keadaan (norma) dan jarak geometris antar dua ket sebagai ukuran pembeda dua konfigurasi kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung norma suatu vektor, menormalisasinya menjadi vektor satuan, dan menghitung jarak maupun tumpang tindih (overlap) antar dua ket.</p>
  <h4>Poin bahasan</h4><p>Definisi norma $\||\alpha\rangle\| = \sqrt{\langle\alpha|\alpha\rangle}$; ket ternormalisasi jika $\langle\alpha|\alpha\rangle = 1$; jarak terinduksi $d(|\alpha\rangle, |\beta\rangle) = \||\alpha\rangle - |\beta\rangle\|$; hubungan jarak dua ket satuan dengan tumpang tindih riil $\text{Re}\langle\alpha|\beta\rangle$; catatan fisis bahwa kemiripan fisis diukur oleh $|\langle\alpha|\beta\rangle|$ agar kebal terhadap fase global.</p>
  <h4>Definisi &amp; notasi</h4><p>Norma $\||\alpha\rangle\|$ (tak berdimensi pada ruang diskrit); jarak $d(|\alpha\rangle, |\beta\rangle) \ge 0$; fidelity/overlap kuadrat $|\langle\alpha|\beta\rangle|^2 \in [0,1]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur normalisasi dan jarak: (1) hitung $S = \langle\alpha|\alpha\rangle$; (2) bentuk $|\hat{\alpha}\rangle = |\alpha\rangle / \sqrt{S}$; (3) untuk dua ket satuan, evaluasi $\||\alpha\rangle - |\beta\rangle\|^2 = 2 - 2\,\text{Re}\langle\alpha|\beta\rangle$ (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan $|\alpha\rangle \doteq (1, 0)^T$ dan $|\beta\rangle \doteq \frac{1}{\sqrt{2}}(1, i)^T$. Tumpang tindih $\langle\alpha|\beta\rangle = 1/\sqrt{2}$ sehingga $\text{Re}\langle\alpha|\beta\rangle = 1/\sqrt{2}$. Jaraknya $d = \sqrt{2 - \sqrt{2}} \approx 0{,}765$. Latihan: Hitung jarak antara $|\alpha\rangle$ dan $i|\alpha\rangle$ lalu jelaskan mengapa secara fisis kedua ket tersebut mewakili keadaan yang sama meskipun $d = \sqrt{2}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metrik jarak Bures atau fidelity keadaan campuran (density matrix), karena fokus Buku 25 adalah keadaan murni.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan aksioma definit positif Subbab 5.A dan menyiapkan pertidaksamaan Cauchy-Schwarz pada Subbab 5.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua ket dengan jarak Euclidean besar pasti berbeda keadaan fisisnya tanpa mengecek apakah keduanya hanya berbeda faktor fase global $e^{i\gamma}$.</p>
  </details>
  <details>
  <summary><h3>C. Pembuktian pertidaksamaan Cauchy-Schwarz di ruang kompleks</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan batas atas fundamental modulus hasil kali dalam terhadap hasil kali kedua norma vektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan pertidaksamaan Cauchy-Schwarz secara mandiri untuk ket kompleks dan menentukan syarat kapan tanda kesamaan berlaku.</p>
  <h4>Poin bahasan</h4><p>Pernyataan $|\langle\alpha|\beta\rangle|^2 \le \langle\alpha|\alpha\rangle \langle\beta|\beta\rangle$; bukti baku dengan vektor bantu $|\gamma\rangle = |\alpha\rangle + \lambda|\beta\rangle$ dan pemilihan $\lambda = -\langle\beta|\alpha\rangle / \langle\beta|\beta\rangle$; syarat kesamaan hanya jika $|\alpha\rangle = c|\beta\rangle$ (bergantung linear) (Sakurai &amp; Napolitano, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Modulus kuadrat tumpang tindih $|\langle\alpha|\beta\rangle|^2$; parameter kompleks optimal $\lambda \in \mathbb{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur bukti: (1) jika $|\beta\rangle = \mathbf{0}$, ketaksamaan jelas terpenuhi ($0 \le 0$); (2) untuk $|\beta\rangle \neq \mathbf{0}$, terapkan $\langle\gamma|\gamma\rangle \ge 0$ dengan $|\gamma\rangle = |\alpha\rangle + \lambda|\beta\rangle$; (3) pilih $\lambda = -\langle\beta|\alpha\rangle / \langle\beta|\beta\rangle$; (4) sederhanakan hingga diperoleh $|\langle\alpha|\beta\rangle|^2 \le \langle\alpha|\alpha\rangle\langle\beta|\beta\rangle$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh numerik: Untuk $|\alpha\rangle \doteq (1, i, 2)^T$ dan $|\beta\rangle \doteq (2, 1, -i)^T$, diperoleh $\langle\alpha|\alpha\rangle = 6$, $\langle\beta|\beta\rangle = 6$, dan $\langle\alpha|\beta\rangle = 2 - i - 2i = 2 - 3i$, sehingga $|\langle\alpha|\beta\rangle|^2 = 13 \le 36$. Latihan: Tentukan nilai $|\langle\alpha|\beta\rangle|^2$ ketika $|\alpha\rangle = 3e^{i\pi/6}|\beta\rangle$ dan tunjukkan tanda kesamaannya terpenuhi.</p>
  <h4>Batas Cakupan</h4><p>Bukti di sini difokuskan pada geometri vektor ruang hasil kali dalam. Penerapan Cauchy-Schwarz untuk membuktikan prinsip ketidakpastian Heisenberg/Robertson dibahas secara penuh di Buku 30.</p>
  <h4>Keterkaitan</h4><p>Mengandalkan ketiga aksioma Subbab 5.A dan langsung menjadi fondasi pembuktian pertidaksamaan segitiga di Subbab 5.D.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa kasus $|\beta\rangle = \mathbf{0}$ sebelum membagi dengan $\langle\beta|\beta\rangle$ dalam pembuktian.</p>
  </details>
  <details>
  <summary><h3>D. Pertidaksamaan segitiga dan hukum jajargenjang</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dua identitas geometri penting yang menghubungkan norma penjumlahan vektor dengan masing-masing komponennya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan pertidaksamaan segitiga untuk menaksir batas atas/bawah norma superposisi dan memeriksa hukum jajargenjang.</p>
  <h4>Poin bahasan</h4><p>Pertidaksamaan segitiga $\||\alpha\rangle + |\beta\rangle\| \le \||\alpha\rangle\| + \||\beta\rangle\|$ beserta akibat sebaliknya $\big|\||\alpha\rangle\| - \||\beta\rangle\|\big| \le \||\alpha\rangle + |\beta\rangle\|$; hukum jajargenjang $\||\alpha\rangle + |\beta\rangle\|^2 + \||\alpha\rangle - |\beta\rangle\|^2 = 2\||\alpha\rangle\|^2 + 2\||\beta\rangle\|^2$; makna hukum jajargenjang sebagai ciri khas norma yang lahir dari hasil kali dalam.</p>
  <h4>Definisi &amp; notasi</h4><p>Norma jumlah $\||\alpha\rangle + |\beta\rangle\|$ dan selisih $\||\alpha\rangle - |\beta\rangle\|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembuktian segitiga: (1) ekspansi $\||\alpha\rangle+|\beta\rangle\|^2 = \||\alpha\rangle\|^2 + \||\beta\rangle\|^2 + 2\,\text{Re}\langle\alpha|\beta\rangle$; (2) gunakan $\text{Re}\langle\alpha|\beta\rangle \le |\langle\alpha|\beta\rangle| \le \||\alpha\rangle\|\||\beta\rangle\|$ dari Cauchy-Schwarz; (3) faktorkan sebagai $(\||\alpha\rangle\| + \||\beta\rangle\|)^2$ lalu akarkan (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan $|\alpha\rangle \doteq (1, 2)^T$ ($\|\alpha\|=\sqrt{5}$) dan $|\beta\rangle \doteq (2, -1)^T$ ($\|\beta\|=\sqrt{5}$). Didapat $|\alpha\rangle+|\beta\rangle=(3,1)^T$ (norma $\sqrt{10} \approx 3{,}162 \le 2\sqrt{5} \approx 4{,}472$) dan $|\alpha\rangle-|\beta\rangle=(-1,3)^T$ (norma $\sqrt{10}$). Hukum jajargenjang: $10 + 10 = 2(5) + 2(5) = 20$. Latihan: Verifikasi batas bawah segitiga $\big|\|\alpha\|-\|\beta\|\big| \le \|\alpha+\beta\|$ untuk $|\alpha\rangle \doteq (3, 0)^T$ dan $|\beta\rangle \doteq (-1, 0)^T$.</p>
  <h4>Batas Cakupan</h4><p>Identitas polarisasi untuk merekonstruksi hasil kali dalam dari norma cukup disebutkan sebagai pengayaan, tidak didalami hingga teori ruang Banach.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis geometri ruang hasil kali dalam sebelum memasuki kondisi tegak lurus (ortogonalitas) di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tanda kesamaan pada pertidaksamaan segitiga terjadi saat kedua vektor ortogonal, padahal saat ortogonal yang berlaku adalah teorema Pythagoras.</p>
  </details>
  <details>
  <summary><h3>E. Sudut kompleks, interferensi fase, dan aplikasi tumpang tindih</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan makna geometris dan fisis dari besar serta argumen bilangan kompleks $\langle\phi|\psi\rangle$ pada ruang keadaan kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan hasil kali dalam kompleks ke dalam bentuk polar $r e^{i\theta}$ dan menjelaskan implikasi fisis masing-masing parameter terhadap interferensi.</p>
  <h4>Poin bahasan</h4><p>Sudut antara dua ket sebagai $\cos\gamma = |\langle\hat{\phi}|\hat{\psi}\rangle|$; peran argumen fase $\arg\langle\phi|\psi\rangle$; invariansi $|\langle\phi|\psi\rangle|^2$ terhadap rotasi fase global masing-masing ket; perbandingan langsung dengan sudut Euclidean riil.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk polar $\langle\hat{\phi}|\hat{\psi}\rangle = r e^{i\theta}$ dengan $0 \le r \le 1$ dan $\theta \in (-\pi, \pi]$; probabilitas transisi $P = r^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur interpretasi: (1) normalisasi kedua ket menjadi $|\hat{\phi}\rangle$ dan $|\hat{\psi}\rangle$; (2) hitung $z = \langle\hat{\phi}|\hat{\psi}\rangle$; (3) baca $r = |z|$ sebagai amplitudo transisi dan $r^2$ sebagai probabilitas deteksi; (4) catat $\theta = \arg(z)$ sebagai fase relatif (Cohen-Tannoudji dkk., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ket $|\hat{\phi}\rangle = \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)$ dan $|\hat{\psi}\rangle = \frac{1}{\sqrt{2}}(|0\rangle + i|1\rangle)$. Hasil kali dalam $\langle\hat{\phi}|\hat{\psi}\rangle = \frac{1+i}{2} = \frac{1}{\sqrt{2}}e^{i\pi/4}$. Jadi $r = 1/\sqrt{2}$, probabilitas transisi $r^2 = 0{,}5$, dan fase relatif $\theta = \pi/4$ rad. Latihan: Cari fase relatif $\theta$ dan probabilitas transisi antara $|\hat{\phi}\rangle$ dan $|\hat{\chi}\rangle = \frac{1}{\sqrt{2}}(|0\rangle - i|1\rangle)$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada tumpang tindih dua ket murni; interpretasi fase geometris Berry pada evolusi adiabatik berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyatukan pemahaman norma (Subbab 5.B) dan Cauchy-Schwarz (Subbab 5.C) untuk mengantar ke konsep basis ortonormal di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\langle\hat{\phi}|\hat{\psi}\rangle$ selalu bernilai riil seperti dot product tiga dimensi klasik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Ortogonalitas, Normalisasi, dan Prosedur Gram-Schmidt</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konsep tegak lurus dalam ruang keadaan kompleks, sifat istimewa himpunan ortonormal, teorema Pythagoras umum, serta algoritma Gram-Schmidt untuk membentuk basis ortonormal.</p>
  <details>
  <summary><h3>A. Ortogonalitas dan kebebasan linear otomatis</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan ortogonalitas dua ket dan membuktikan bahwa sekumpulan ket tak nol yang saling ortogonal pasti bebas linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji ortogonalitas pasangan ket dan membuktikan kebebasan linear himpunan vektor ortogonal tanpa menghitung determinan.</p>
  <h4>Poin bahasan</h4><p>Definisi $\langle\alpha|\beta\rangle = 0$; bukti singkat bahwa vektor-vektor tak nol yang saling ortogonal pasti bebas linear; arti fisis ortogonalitas sebagai dua hasil pengukuran yang saling eksklusif (peluang mendeteksi $|\beta\rangle$ bila sistem berada di $|\alpha\rangle$ tepat nol); perbedaan himpunan ortogonal dan ortonormal.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta Kronecker $\delta_{ij} = 1$ untuk $i = j$ dan $0$ untuk $i \neq j$; syarat ortonormalitas $\langle e_i | e_j \rangle = \delta_{ij}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti kebebasan linear: misalkan $\sum_j c_j |v_j\rangle = \mathbf{0}$ dengan $\langle v_i|v_j\rangle = 0$ ($i \neq j$) dan $|v_i\rangle \neq \mathbf{0}$. Kalikan dari kiri dengan $\langle v_k|$, sehingga $c_k \langle v_k|v_k\rangle = 0$. Karena $\langle v_k|v_k\rangle > 0$, wajib $c_k = 0$ untuk setiap $k$ (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\mathbb{C}^2$, ket $|u_1\rangle \doteq (1, i)^T$ dan $|u_2\rangle \doteq (1, -i)^T$ memberi $\langle u_1|u_2\rangle = 1(1) + (-i)(-i) = 1 - 1 = 0$, sehingga keduanya saling ortogonal dan otomatis bebas linear. Normalisasinya membagi masing-masing dengan $\sqrt{2}$. Latihan: Cari satu ket tak nol di $\mathbb{C}^3$ yang sekaligus ortogonal terhadap $(1, i, 0)^T$ dan $(0, 1, 1)^T$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada himpunan ortogonal berhingga; himpunan ortonormal tak hingga di $L^2$ dikaji mulai Bab 12 dan Bab 15.</p>
  <h4>Keterkaitan</h4><p>Memakai definisi hasil kali dalam Bab 5 dan menyiapkan perluasan sifat ortonormal ke teorema Pythagoras di Subbab 6.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa $(1, i)^T$ ortogonal terhadap $(1, i)^T$ atau melupakan konjugasi kompleks saat menguji $\langle u_1|u_2\rangle = 0$.</p>
  </details>
  <details>
  <summary><h3>B. Teorema Pythagoras umum dan sifat basis ortonormal</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan penyederhanaan luar biasa pada ekspansi koefisien dan perhitungan norma ketika basis yang digunakan bersifat ortonormal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak koefisien ekspansi langsung melalui $c_k = \langle e_k|\psi\rangle$ dan menghitung norma kuadrat dengan menjumlahkan $|c_k|^2$.</p>
  <h4>Poin bahasan</h4><p>Rumus proyeksi $c_k = \langle e_k|\psi\rangle$ sebagai ganti penyelesaian sistem persamaan linear; teorema Pythagoras umum $\||\psi\rangle\|^2 = \sum_{k=1}^n |\langle e_k|\psi\rangle|^2$; rumus hasil kali dalam $\langle\phi|\psi\rangle = \sum_k \langle\phi|e_k\rangle\langle e_k|\psi\rangle$.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien Fourier berhingga $c_k = \langle e_k|\psi\rangle$; norma kuadrat $\sum_{k=1}^n |c_k|^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah ekstraksi cepat: (1) pastikan $\langle e_i|e_j\rangle = \delta_{ij}$; (2) untuk $|\psi\rangle = \sum_j c_j |e_j\rangle$, ambil hasil kali dalam dengan $\langle e_k|$ untuk mengisolasi $c_k = \langle e_k|\psi\rangle$; (3) periksa normalisasi lewat $\sum_k |c_k|^2 = 1$ (Griffiths &amp; Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan basis ortonormal $|e_1\rangle = \frac{1}{\sqrt{2}}(1, i)^T$, $|e_2\rangle = \frac{1}{\sqrt{2}}(1, -i)^T$ dan $|\psi\rangle = (1, 0)^T$. Maka $c_1 = \langle e_1|\psi\rangle = 1/\sqrt{2}$ dan $c_2 = \langle e_2|\psi\rangle = 1/\sqrt{2}$. Jumlah $|c_1|^2 + |c_2|^2 = 0{,}5 + 0{,}5 = 1 = \||\psi\rangle\|^2$. Latihan: Tentukan koefisien $c_1, c_2$ untuk $|\phi\rangle = (0, 2)^T$ dan verifikasi teorema Pythagoras.</p>
  <h4>Batas Cakupan</h4><p>Belum membahas kasus ketika himpunan ortonormal tidak lengkap (ketidaksamaan Bessel); hal itu dibahas formal di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Mengambil langsung manfaat sifat $\langle e_i|e_j\rangle = \delta_{ij}$ dari Subbab 6.A.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus $c_k = \langle e_k|\psi\rangle$ pada basis yang tidak ortogonal atau belum dinormalisasi, sehingga menghasilkan ekspansi yang keliru.</p>
  </details>
  <details>
  <summary><h3>C. Algoritma ortogonalisasi Gram-Schmidt</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan metode konstruktif sistematis untuk mengubah sembarang basis bebas linear menjadi basis ortonormal yang merentang ruang yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan prosedur Gram-Schmidt langkah demi langkah untuk himpunan tiga vektor kompleks di $\mathbb{C}^3$.</p>
  <h4>Poin bahasan</h4><p>Makna geometris pengurangan komponen proyeksi; rumus rekursif Gram-Schmidt untuk vektor ke-$k$; ketergantungan hasil basis ortonormal terhadap urutan awal vektor masukan; pemeliharaan rentang subruang $\text{span}\{e_1,\dots,e_k\} = \text{span}\{v_1,\dots,v_k\}$ di setiap langkah (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor awal bebas linear $\{|v_1\rangle, \dots, |v_n\rangle\}$; vektor ortogonal antara $|u_k\rangle$; vektor ortonormal hasil $|e_k\rangle = |u_k\rangle / \||u_k\rangle\|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Algoritma: (1) $|e_1\rangle = |v_1\rangle / \||v_1\rangle\|$; (2) untuk $k = 2, \dots, n$, hitung $|u_k\rangle = |v_k\rangle - \sum_{j=1}^{k-1} \langle e_j|v_k\rangle |e_j\rangle$; (3) normalisasi $|e_k\rangle = |u_k\rangle / \||u_k\rangle\|$; (4) verifikasi seluruh $\langle e_i|e_j\rangle = \delta_{ij}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan $|v_1\rangle = (1, 0)^T$ dan $|v_2\rangle = (1, i)^T$. Maka $|e_1\rangle = (1, 0)^T$, $\langle e_1|v_2\rangle = 1$, sehingga $|u_2\rangle = (1, i)^T - 1(1, 0)^T = (0, i)^T$. Normalisasinya memberi $|e_2\rangle = (0, i)^T$ yang ortonormal terhadap $|e_1\rangle$. Latihan: Jalankan Gram-Schmidt pada $|v_1\rangle = (1, 1, 0)^T$, $|v_2\rangle = (1, 0, 1)^T$, dan $|v_3\rangle = (0, 1, 1)^T$.</p>
  <h4>Batas Cakupan</h4><p>Aspek stabilitas numerik floating-point (Modified Gram-Schmidt vs dekomposisi QR/Householder) berada di ranah Komputasi Ilmiah (Bidang 08), bukan fokus utama buku ini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus proyeksi $\langle e_j|v_k\rangle$ dari Subbab 6.B dan membangun kesiapan untuk ortogonalisasi ruang fungsi polinomial (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Lupa menggunakan urutan $\langle e_j|v_k\rangle$ (bukan $\langle v_k|e_j\rangle$) pada ruang kompleks, atau lupa menormalisasi $|u_j\rangle$ bila membagi tanpa faktor $\langle u_j|u_j\rangle$.</p>
  </details>
  <details>
  <summary><h3>D. Komplemen ortogonal dan dekomposisi subruang</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa setiap vektor keadaan dalam ruang berdimensi hingga dapat dipecah secara tunggal menjadi komponen di dalam subruang $U$ dan komponen tegak lurus di $U^\perp$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan basis komplemen ortogonal $U^\perp$ dan menguraikan ket sembarang menjadi $|\psi\rangle = |\psi_U\rangle + |\psi_{U^\perp}\rangle$.</p>
  <h4>Poin bahasan</h4><p>Definisi $U^\perp = \{|w\rangle \in V : \langle u|w\rangle = 0\; \forall |u\rangle \in U\}$; sifat $U \cap U^\perp = \{0_V\}$ dan $V = U \oplus U^\perp$; teorema pendekatan terbaik (vektor di $U$ terdekat ke $|\psi\rangle$ adalah proyeksi ortogonalnya $|\psi_U\rangle$); rumus $\dim(U) + \dim(U^\perp) = \dim(V)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Subruang $U \subseteq V$; komplemen ortogonal $U^\perp$; dekomposisi tunggal $|\psi\rangle = |\psi_U\rangle + |\psi_{U^\perp}\rangle$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur dekomposisi: (1) bangun basis ortonormal $\{|e_1\rangle, \dots, |e_m\rangle\}$ bagi $U$; (2) hitung $|\psi_U\rangle = \sum_{j=1}^m \langle e_j|\psi\rangle |e_j\rangle$; (3) peroleh $|\psi_{U^\perp}\rangle = |\psi\rangle - |\psi_U\rangle$; (4) pastikan $\langle e_j|\psi_{U^\perp}\rangle = 0$ untuk semua $j$ (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\mathbb{C}^3$, biarkan $U = \text{span}\{|e_1\rangle, |e_2\rangle\}$ dengan basis standar dan $|\psi\rangle = (3, -2, 4)^T$. Maka $|\psi_U\rangle = (3, -2, 0)^T$ dan $|\psi_{U^\perp}\rangle = (0, 0, 4)^T$. Jarak terdekat $|\psi\rangle$ ke $U$ adalah $\||\psi_{U^\perp}\rangle\| = 4$. Latihan: Cari komplemen ortogonal dari $U = \text{span}\{(1, i, 1)^T\}$ di $\mathbb{C}^3$ dan sebutkan dimensinya.</p>
  <h4>Batas Cakupan</h4><p>Untuk ruang berdimensi tak hingga, persamaan $(U^\perp)^\perp = U$ hanya berlaku jika $U$ tertutup (closed subspace); bukti topologis penuh berada di Bidang 01 Matematika.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan jumlah langsung Subbab 2.D dengan ortogonalitas Subbab 6.A dan menjadi pijakan langsung operator proyektor di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap komplemen ortogonal hanya berisi vektor yang tidak berada di $U$ (seperti komplemen himpunan biasa), padahal vektor diagonal pun bukan di $U^\perp$.</p>
  </details>
  <details>
  <summary><h3>E. Ortogonalitas eigenstate berbeda dan relevansi pengukuran</h3></summary>
  <p><strong>Catatan:</strong> Menerangkan alasan fisis mengapa keadaan-keadaan dengan nilai terukur berbeda (seperti tingkat energi berbeda) dimodelkan sebagai ket yang saling ortogonal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan hubungan antara keterpisahan hasil ukur, ortogonalitas eigenstate, dan kemungkinan tidak adanya tumpang tindih antar hasil.</p>
  <h4>Poin bahasan</h4><p>Prinsip bahwa dua keadaan eigen yang memiliki nilai eigen berbeda dari suatu besaran fisis yang terukur secara ideal selalu ortogonal; peran ortogonalitas dalam mendiagnosis keadaan terdegenerasi (di mana Gram-Schmidt diperlukan di dalam subruang eigen); ilustrasi pada basis $\{|z;+\rangle, |z;-\rangle\}$ dan basis energi terdiskretisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Ket eigen $|a'\rangle, |a''\rangle$ untuk nilai eigen berbeda $a' \neq a''$; syarat $\langle a'|a''\rangle = \delta_{a'a''}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur verifikasi fisis: (1) identifikasi dua keadaan hasil pengukuran berlabel $a'$ dan $a''$; (2) jika $a' \neq a''$, terapkan ortogonalitas $\langle a'|a''\rangle = 0$; (3) jika $a' = a''$ namun ruangnya berdimensi $>1$, gunakan Gram-Schmidt (Subbab 6.C) untuk memilih basis ortonormal di subruang degenerasi (Cohen-Tannoudji dkk., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada keadaan $|z;+\rangle$ dan $|z;-\rangle$, peluang mengukur $z=-$ jika sistem telah disiapkan tepat pada $z=+$ adalah $|\langle z;-|z;+\rangle|^2 = 0$, sehingga $\langle z;-|z;+\rangle = 0$. Latihan: Jelaskan mengapa pada subruang terdegenerasi berenergi sama $E_2$ (misalnya dua keadaan bebas linear $|\phi_1\rangle, |\phi_2\rangle$), ortogonalitas tidak otomatis terjamin dan bagaimana mengatasinya.</p>
  <h4>Batas Cakupan</h4><p>Bukti formal bahwa operator Hermitean memiliki nilai eigen riil dan eigenket ortogonal disimpan penuh untuk Buku 26.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dengan motivasi fisis langsung yang akan dieksploitasi dalam sistem dua tingkat (Bab 7) dan aturan Born (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh kombinasi linear dua keadaan terdegenerasi tetap ortogonal secara otomatis tanpa dilakukan ortogonalisasi terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Sistem Dua Tingkat dan Geometri Bola Bloch</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjadikan ruang Hilbert dua dimensi $\mathbb{C}^2$ sebagai laboratorium paling jelas untuk memvisualisasikan superposisi, fase relatif, basis komplementer, dan geometri bola Bloch tanpa beban komputasi berat.</p>
  <details>
  <summary><h3>A. Parametrisasi sudut keadaan murni pada $\mathbb{C}^2$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bentuk umum ket satuan dua tingkat menggunakan dua sudut riil $(\theta, \phi)$ setelah menghilangkan fase global yang tidak teramati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi sembarang vektor kompleks ternormalisasi di $\mathbb{C}^2$ ke dalam bentuk kanonik sudut $(\theta, \phi)$.</p>
  <h4>Poin bahasan</h4><p>Dua bilangan kompleks $(c_0, c_1)$ memiliki 4 parameter riil; syarat normalisasi $|c_0|^2 + |c_1|^2 = 1$ menghapus 1 parameter; pengabaian fase global $e^{i\gamma}$ menghapus 1 parameter lagi; tersisa 2 sudut riil: sudut polar $\theta \in [0, \pi]$ dan sudut azimut $\phi \in [0, 2\pi)$ (Sakurai &amp; Napolitano, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk kanonik $|\psi(\theta, \phi)\rangle = \cos(\theta/2)|0\rangle + e^{i\phi}\sin(\theta/2)|1\rangle$; sudut polar $\theta \in [0, \pi]$ dan azimut $\phi \in [0, 2\pi)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur konversi dari $c_0|0\rangle + c_1|1\rangle$: (1) normalisasi agar $|c_0|^2+|c_1|^2=1$; (2) jika $c_0 \neq 0$, kalikan seluruh ket dengan $e^{-i\arg(c_0)}$ agar koefisien $|0\rangle$ menjadi riil tak negatif; (3) tetapkan $\theta = 2\arccos(|c_0|)$; (4) tetapkan $\phi = \arg(c_1') \pmod{2\pi}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan $|\psi\rangle = \frac{1}{\sqrt{2}}(i|0\rangle + |1\rangle)$. Kalikan dengan fase global $-i$ sehingga menjadi $\frac{1}{\sqrt{2}}(|0\rangle - i|1\rangle) = \frac{1}{\sqrt{2}}(|0\rangle + e^{i3\pi/2}|1\rangle)$. Diperoleh $\theta = \pi/2$ dan $\phi = 3\pi/2$. Latihan: Tentukan sudut $(\theta, \phi)$ untuk $|\chi\rangle = \frac{1}{2}|0\rangle + \frac{\sqrt{3}}{2}i|1\rangle$.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan $|0\rangle, |1\rangle$ bersifat umum untuk sistem dua tingkat (qubit, atom dua aras, polarisasi). Dinamika presesi spin oleh medan magnet luar dibahas di Buku 31.</p>
  <h4>Keterkaitan</h4><p>Menerapkan syarat normalisasi Bab 5 dan penghapusan fase global Bab 1 pada ruang berdimensi paling kecil.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor setengah sudut $\theta/2$ pada fungsi kosinus dan sinus, sehingga memetakan keadaan ortogonal ke sudut $90^\circ$ bukan $180^\circ$.</p>
  </details>
  <details>
  <summary><h3>B. Pemetaan ke permukaan bola Bloch</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan setiap keadaan murni dua tingkat sebagai titik pada permukaan bola satuan tiga dimensi melalui vektor Bloch.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koordinat Kartesian vektor Bloch $(r_x, r_y, r_z)$ dari sudut $(\theta, \phi)$ dan menentukan lokasi ket basis utama di permukaan bola.</p>
  <h4>Poin bahasan</h4><p>Koordinat bola Bloch $(r_x, r_y, r_z) = (\sin\theta\cos\phi, \sin\theta\sin\phi, \cos\theta)$; kutub utara $|0\rangle$ ($\theta=0$) dan kutub selatan $|1\rangle$ ($\theta=\pi$); ekuator berisi seluruh superposisi seimbang ($50\%:50\%$); sifat fundamental bahwa dua ket ortogonal selalu menempati titik antipodal (berseberangan tepat $180^\circ$) di permukaan bola.</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor Bloch $\vec{r} = (r_x, r_y, r_z) \in \mathbb{R}^3$ dengan $\|\vec{r}\| = 1$; hubungan probabilitas $P(0) = (1+r_z)/2$ dan $P(1) = (1-r_z)/2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemetaan: (1) peroleh sudut $(\theta, \phi)$ dari Subbab 7.A; (2) evaluasi $r_x = \sin\theta\cos\phi$, $r_y = \sin\theta\sin\phi$, $r_z = \cos\theta$; (3) verifikasi $r_x^2 + r_y^2 + r_z^2 = 1$ (Cohen-Tannoudji dkk., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $|+i\rangle = \frac{1}{\sqrt{2}}(|0\rangle + i|1\rangle)$, sudutnya $\theta = \pi/2, \phi = \pi/2$. Vektor Blochnya $(1\cdot 0, 1\cdot 1, 0) = (0, 1, 0)$ (sumbu $+y$). Latihan: Tentukan koordinat Bloch dari $|-\rangle = \frac{1}{\sqrt{2}}(|0\rangle - |1\rangle)$ dan buktikan bahwa ia antipodal terhadap $|+\rangle$.</p>
  <h4>Batas Cakupan</h4><p>Hanya permukaan bola (keadaan murni $\|\vec{r}\|=1$) yang menjadi cakupan Buku 25; interior bola ($\|\vec{r}\| < 1$, keadaan campuran/operator densitas) tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Memberi interpretasi visual langsung atas parametrisasi Subbab 7.A dan memudahkan pemahaman tiga basis ortonormal komplementer di Subbab 7.C.</p>
  <h4>Kesalahan umum</h4><p>Membayangkan $|0\rangle$ dan $|1\rangle$ saling tegak lurus $90^\circ$ di bola Bloch seperti sumbu $x$ dan $y$, padahal di bola Bloch keduanya berjarak $180^\circ$.</p>
  </details>
  <details>
  <summary><h3>C. Tiga basis ortonormal standar: Z, X, dan Y</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan pasangan basis $\{|0\rangle,|1\rangle\}$, $\{|+\rangle,|-\rangle\}$, dan $\{|+i\rangle,|-i\rangle\}$ beserta sifat tumpang tindih antar pasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung seluruh sembilan amplitudo dan probabilitas transisi di antara ketiga basis ortonormal standar pada $\mathbb{C}^2$.</p>
  <h4>Poin bahasan</h4><p>Definisi eksplisit basis $Z$, $X$, dan $Y$; sifat saling tak bias (mutually unbiased bases): modulus kuadrat hasil kali dalam antara anggota dua basis berbeda selalu bernilai tepat $1/2$; korespondensi geometris dengan tiga pasang titik antipodal di sepanjang sumbu $z, x, y$ bola Bloch.</p>
  <h4>Definisi &amp; notasi</h4><p>Basis $Z$: $\{|0\rangle, |1\rangle\}$; basis $X$: $|\pm\rangle = \frac{1}{\sqrt{2}}(|0\rangle \pm |1\rangle)$; basis $Y$: $|\pm i\rangle = \frac{1}{\sqrt{2}}(|0\rangle \pm i|1\rangle)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi sifat saling tak bias: hitung $|\langle u|v\rangle|^2$ untuk setiap $u$ dari satu basis dan $v$ dari basis berbeda. Pada dua basis yang saling tak bias di $\mathbb{C}^2$, seluruh kombinasi menghasilkan $|\langle u|v\rangle|^2 = 1/2$ (Sakurai &amp; Napolitano, 2021).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Evaluasi $\langle + | +i \rangle = \frac{1}{2}(\langle 0| + \langle 1|)(|0\rangle + i|1\rangle) = \frac{1+i}{2}$. Probabilitas transisinya $|\frac{1+i}{2}|^2 = \frac{2}{4} = \frac{1}{2}$. Latihan: Hitung keempat hasil kali dalam antara basis $X$ dan basis $Y$ lalu tampilkan dalam tabel $2 \times 2$.</p>
  <h4>Batas Cakupan</h4><p>Matriks Pauli $\sigma_x, \sigma_y, \sigma_z$ sebagai operator yang memiliki ketiga basis ini sebagai eigenket akan dikaji tuntas di Buku 31.</p>
  <h4>Keterkaitan</h4><p>Menjembatani gambaran geometris bola Bloch (Subbab 7.B) dengan teknik formal perubahan basis di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyangka bahwa mengukur di basis $Y$ setelah menyiapkan keadaan di basis $X$ memberi hasil deterministik, padahal peluangnya tepat $50\%:50\%$.</p>
  </details>
  <details>
  <summary><h3>D. Rumus probabilitas transisi lewat sudut Bloch</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan hasil kali dalam dua ket sembarang di $\mathbb{C}^2$ dengan sudut antara kedua vektor Blochnya di $\mathbb{R}^3$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung probabilitas transisi $|\langle\psi_1|\psi_2\rangle|^2$ langsung dari produk titik dua vektor Bloch tanpa melakukan perkalian kompleks panjang.</p>
  <h4>Poin bahasan</h4><p>Penurunan identitas $|\langle\psi_1|\psi_2\rangle|^2 = \frac{1 + \vec{r}_1 \cdot \vec{r}_2}{2} = \cos^2(\gamma/2)$, dengan $\gamma$ adalah sudut antara vektor Bloch $\vec{r}_1$ dan $\vec{r}_2$; verifikasi batas $\gamma = 0$ (identik, $P=1$), $\gamma = \pi/2$ (tak bias, $P=1/2$), dan $\gamma = \pi$ (ortogonal, $P=0$).</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor Bloch satuan $\vec{r}_1, \vec{r}_2$; sudut spasial $\gamma \in [0, \pi]$ dengan $\cos\gamma = \vec{r}_1 \cdot \vec{r}_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah cepat: (1) hitung koordinat $\vec{r}_1$ dan $\vec{r}_2$ dari masing-masing keadaan; (2) evaluasi produk titik $\vec{r}_1 \cdot \vec{r}_2$; (3) substitusikan ke $P = (1 + \vec{r}_1 \cdot \vec{r}_2)/2$ (Cohen-Tannoudji dkk., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tentukan peluang mendeteksi $|\psi_1\rangle$ ($\theta=0$, $\vec{r}_1=(0,0,1)$) pada keadaan $|\psi_2\rangle$ ($\theta=\pi/3, \phi=0$, $\vec{r}_2=(\sqrt{3}/2, 0, 1/2)$). Diperoleh $\vec{r}_1 \cdot \vec{r}_2 = 1/2$, sehingga $P = (1 + 1/2)/2 = 3/4 = 0{,}75$. Cek aljabar: $|\cos(\pi/6)|^2 = (\sqrt{3}/2)^2 = 3/4$. Latihan: Hitung probabilitas transisi antara dua titik di ekuator dengan beda azimut $\Delta\phi = 2\pi/3$.</p>
  <h4>Batas Cakupan</h4><p>Rumus $(1 + \vec{r}_1 \cdot \vec{r}_2)/2$ berlaku khusus untuk ruang dua dimensi $\mathbb{C}^2$ (sistem dua tingkat).</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan kesatuan antara struktur aljabar Bab 5 dan geometri bola Bloch Subbab 7.B–7.C.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi $\gamma$ dengan $2$ ketika memakai rumus $\cos^2(\gamma/2)$, sehingga memprediksi $P=0$ pada sudut ekuator $90^\circ$.</p>
  </details>
  <details>
  <summary><h3>E. Sistem fisis dua tingkat: osilasi amonia dan polarisasi foton</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa satu kerangka matematis $\mathbb{C}^2$ berlaku universal bagi berbagai sistem fisis yang sangat berlainan skala energinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan keadaan basis molekul amonia dan polarisasi foton ke dalam notasi ket serta menjelaskan arti superposisi pada keduanya.</p>
  <h4>Poin bahasan</h4><p>Dua keadaan konfigurasi molekul amonia $\text{NH}_3$ (kiri $|L\rangle$ dan kanan $|R\rangle$) beserta keadaan simetris/antisimetris $|\pm\rangle = \frac{1}{\sqrt{2}}(|L\rangle \pm |R\rangle)$; pemetaan polarisasi linear ($|H\rangle,|V\rangle$), diagonal ($|\pm 45^\circ\rangle$), dan sirkuler ($|R\rangle, |L\rangle$) ke sumbu bola Bloch (bola Poincaré).</p>
  <h4>Definisi &amp; notasi</h4><p>Ket terlokalisasi $|L\rangle, |R\rangle$; ket simetris $|S\rangle$ dan antisimetris $|A\rangle$; polarisasi sirkuler kanan/kiri $|\sigma_\pm\rangle = \frac{1}{\sqrt{2}}(|H\rangle \pm i|V\rangle)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemetaan sistem baru: (1) identifikasi dua keadaan eksklusif sebagai basis $Z$; (2) periksa superposisi riil sebagai basis $X$; (3) periksa superposisi berfase $\pm i$ sebagai basis $Y$; (4) terapkan rumus Subbab 7.D untuk semua probabilitas transisi (Cohen-Tannoudji dkk., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Foton terpolarisasi sirkuler kanan $|\sigma_+\rangle = \frac{1}{\sqrt{2}}(|H\rangle + i|V\rangle)$ diarahkan ke polarisator diagonal $+45^\circ$ ($|+\rangle$). Peluang lolosnya $|\langle +|\sigma_+\rangle|^2 = \frac{1}{2}$. Latihan: Tuliskan keadaan molekul amonia $|L\rangle$ dalam basis keadaan simetris $|S\rangle$ dan antisimetris $|A\rangle$, lalu hitung peluang menemukan konfigurasi $|R\rangle$ dari keadaan $|S\rangle$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan molekul amonia dibatasi pada pemetaan basis statis; dinamika tunneling dan pemecahan energi maser $\text{NH}_3$ ($24\text{ GHz}$) dipelajari pada cabang Fisika Atom, Molekul, dan Optik serta Buku 26–27.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dengan demonstrasi keserbagunaan ruang $\mathbb{C}^2$ sebelum melangkah ke transformasi basis umum di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap polarisasi sirkuler sama dengan cahaya tak terpolarisasi; polarisasi sirkuler tetap merupakan keadaan murni di kutub bola Bloch.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Basis Diskrit, Representasi Kolom, dan Perubahan Basis</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengsistematiskan cara berpindah dari satu basis ortonormal ke basis ortonormal lain menggunakan matriks transformasi uniter agar fisikawan bebas memilih representasi paling sederhana.</p>
  <details>
  <summary><h3>A. Pemetaan isomorfis ke $\mathbb{C}^n$ melalui basis ortonormal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara tepat bagaimana pemilihan satu basis ortonormal memetakan ket abstrak ke vektor kolom koordinat tanpa kehilangan informasi geometris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan persamaan vektor ket, penjumlahan, dan hasil kali dalam ke dalam operasi matriks kolom di $\mathbb{C}^n$.</p>
  <h4>Poin bahasan</h4><p>Korespondensi $\doteq$ antara ket $|\psi\rangle$ dan vektor kolom $[\psi]_B$ pada basis $B = \{|b_1\rangle, \dots, |b_n\rangle\}$; pelestarian hasil kali dalam (isometri) $\langle\phi|\psi\rangle = [\phi]_B^\dagger [\psi]_B$; mengapa simbol $\doteq$ dipakai untuk menghindari penyamaan ket dengan satu representasi saja (Sakurai &amp; Napolitano, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Peta representasi $\Phi_B: \mathcal{H} \to \mathbb{C}^n$; komponen ke-$k$: $\psi_k = \langle b_k|\psi\rangle$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur representasi: (1) tetapkan basis ortonormal terurut $B$; (2) hitung setiap komponen $c_k = \langle b_k|\psi\rangle$; (3) susun $c_1$ hingga $c_n$ secara vertikal menjadi matriks kolom $n \times 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada ruang $3$-dimensi dengan basis $B = \{|b_1\rangle, |b_2\rangle, |b_3\rangle\}$, ket $|\psi\rangle = i|b_1\rangle + 2|b_3\rangle$ memiliki representasi kolom $[\psi]_B = (i, 0, 2)^T$. Latihan: Hitung representasi bra $\langle\psi|$ pada basis yang sama dan buktikan $\langle\psi|\psi\rangle = 5$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada dimensi berhingga $n$; analogi fungsi gelombang kontinu $\psi(x) = \langle x|\psi\rangle$ dikaji di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Memperluas representasi baris/kolom Bab 4 secara sistematis untuk sembarang basis ortonormal.</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan elemen di dalam vektor kolom sehingga tidak sesuai lagi dengan urutan basis yang dideklarasikan.</p>
  </details>
  <details>
  <summary><h3>B. Matriks transformasi uniter antar dua basis ortonormal</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bentuk eksplisit matriks perubahan basis $S_{jk} = \langle c_j | b_k \rangle$ dan membuktikan sifat uniternya $S^\dagger S = S S^\dagger = I$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun matriks perubahan basis $S$ dari dua basis ortonormal yang diketahui dan memverifikasi bahwa $S$ bersifat uniter.</p>
  <h4>Poin bahasan</h4><p>Dua basis ortonormal $B = \{|b_k\rangle\}$ dan $C = \{|c_j\rangle\}$; penyisipan operator identitas $I = \sum_k |b_k\rangle\langle b_k|$; definisi entri matriks $S_{jk} = \langle c_j|b_k\rangle$; bukti $S^\dagger S = I$ bahwa kolom-kolom $S$ saling ortonormal.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks transformasi $S$ berukuran $n \times n$; elemen matriks $S_{jk} = \langle c_j|b_k\rangle$; hubungan invers $S^{-1} = S^\dagger$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyusunan: (1) hitung seluruh $n^2$ hasil kali dalam $\langle c_j|b_k\rangle$ dengan indeks baris $j$ (basis baru) dan indeks kolom $k$ (basis lama); (2) bentuk matriks $S$; (3) periksa $S^\dagger S = I$ (Sakurai &amp; Napolitano, 2021).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari basis lama $Z = \{|0\rangle, |1\rangle\}$ ke basis baru $X = \{|+\rangle, |-\rangle\}$, didapat $S = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$ (matriks Hadamard). Cek uniter: $S^\dagger S = \frac{1}{2}\begin{pmatrix} 2 & 0 \\ 0 & 2 \end{pmatrix} = I$. Latihan: Susun matriks perubahan basis dari $Z$ ke basis $Y = \{|+i\rangle, |-i\rangle\}$ dan buktikan sifat uniternya.</p>
  <h4>Batas Cakupan</h4><p>Sifat spektral matriks uniter secara abstrak dipelajari lebih mendalam pada transformasi operator di Buku 26.</p>
  <h4>Keterkaitan</h4><p>Menggunakan ketuntasan basis berhingga secara implisit dan melandasi transformasi koordinat pada Subbab 8.C.</p>
  <h4>Kesalahan umum</h4><p>Menukar indeks baris dan kolom menjadi $\langle b_k|c_j\rangle$, yang sebenarnya menghasilkan matriks invers $S^\dagger$ alih-alih $S$.</p>
  </details>
  <details>
  <summary><h3>C. Transformasi komponen vektor keadaan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan matriks uniter $S$ untuk mengubah daftar komponen ket dari basis lama ke basis baru dan membuktikan invariansi norma serta tumpang tindih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung komponen vektor keadaan dalam basis baru $[\psi]_C = S[\psi]_B$ dan memverifikasi bahwa nilai hasil kali dalam tidak berubah.</p>
  <h4>Poin bahasan</h4><p>Persamaan transformasi $[\psi]_C = S[\psi]_B$; transformasi balik $[\psi]_B = S^\dagger [\psi]_C$; invariansi hasil kali dalam $[\phi]_C^\dagger [\psi]_C = [\phi]_B^\dagger S^\dagger S [\psi]_B = [\phi]_B^\dagger [\psi]_B$; sifat fisis bahwa probabilitas antara dua ket tidak boleh bergantung pada pilihan basis pengamat.</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor koordinat lama $[\psi]_B$ dan baru $[\psi]_C$; matriks transformasi uniter $S$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) pastikan orientasi matriks $S$ mengubah dari basis $B$ ke $C$; (2) kalikan $S$ dengan kolom $[\psi]_B$; (3) cek silang hasil menggunakan $\||[\psi]_C\|\| = \||[\psi]_B\|\|$ (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ket $|\psi\rangle \doteq (1, 0)^T$ di basis $Z$ diubah ke basis $X$ oleh Hadamard $S = \frac{1}{\sqrt{2}}\begin{pmatrix}1&1\\1&-1\end{pmatrix}$, menghasilkan $[\psi]_X = \frac{1}{\sqrt{2}}(1, 1)^T$. Normanya tetap $(1/2)+(1/2)=1$. Latihan: Ubah ket $|\chi\rangle \doteq \frac{1}{\sqrt{2}}(1, i)^T$ dari basis $Z$ ke basis $Y$ lalu periksa apakah hasilnya tepat $(1, 0)^T$.</p>
  <h4>Batas Cakupan</h4><p>Hanya transformasi komponen vektor (perubahan basis pasif). Transformasi aktif operator oleh $U \hat{A} U^\dagger$ diulas penuh pada Buku 26.</p>
  <h4>Keterkaitan</h4><p>Menerapkan matriks $S$ dari Subbab 8.B langsung ke perhitungan koordinat konkret.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $S$ secara tidak sengaja pada representasi yang sudah berada di basis $C$, atau melupakan tanda konjugat saat berbalik dari $C$ ke $B$.</p>
  </details>
  <details>
  <summary><h3>D. Komposisi perubahan basis dan grup matriks uniter</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana dua perubahan basis berurutan menghasilkan perkalian dua matriks uniter yang tetap bersifat uniter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung matriks komposisi dari basis $B \to C \to D$ dan membuktikan sifat tertutup perkalian matriks uniter.</p>
  <h4>Poin bahasan</h4><p>Jika $S_{C\leftarrow B}$ dan $S_{D\leftarrow C}$ uniter, maka $S_{D\leftarrow B} = S_{D\leftarrow C} S_{C\leftarrow B}$ juga uniter; bukti $(S_2 S_1)^\dagger (S_2 S_1) = S_1^\dagger S_2^\dagger S_2 S_1 = I$; struktur dasar grup $U(n)$ dan $SU(n)$ sebagai pengenal awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Komposisi matriks $S_2 S_1$; sifat determinan $|\det(S)| = 1$ untuk setiap $S \in U(n)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan perkalian: (1) tulis matriks transformasi tahap pertama di sebelah kanan; (2) tulis matriks tahap kedua di sebelah kiri; (3) kalikan secara matriks dan verifikasi $|\det(S_{\text{total}})| = 1$ (Sakurai &amp; Napolitano, 2021).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Transformasi dari $Z$ ke $X$ ($S_1 = H$) diikuti dari $X$ ke $Y$ ($S_2$) menghasilkan matriks dari $Z$ ke $Y$ ($S_2 S_1$). Ambil $S_2 = \frac{1}{2}\begin{pmatrix}1-i & 1+i \\ 1+i & 1-i\end{pmatrix}$, maka $S_2 S_1 = \frac{1}{\sqrt{2}}\begin{pmatrix}1 & -i \\ 1 & i\end{pmatrix}$. Latihan: Verifikasi bahwa matriks hasil memiliki $|\det(S_2 S_1)| = 1$ dan memenuhi $(S_2 S_1)^\dagger(S_2 S_1) = I$.</p>
  <h4>Batas Cakupan</h4><p>Teori representasi grup Lie $U(n)$ dan $SU(n)$ merupakan ranah lanjut di Buku 29 serta Fisika Partikel; di sini cukup sifat penutupan aljabarnya.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman perubahan basis Subbab 8.B–8.C untuk memudahkan rangkaian transformasi kompleks.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan matriks perubahan basis dengan urutan terbalik ($S_1 S_2$ alih-alih $S_2 S_1$), karena matriks uniter umumnya tidak komut.</p>
  </details>
  <details>
  <summary><h3>E. Contoh transformasi basis pada sistem tiga tingkat</h3></summary>
  <p><strong>Catatan:</strong> Menguji seluruh keterampilan perubahan basis pada ruang Hilbert $\mathbb{C}^3$ agar pembaca terbiasa melampaui batas intuitif dua dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan matriks Fourier diskrit $3 \times 3$ pada ket di $\mathbb{C}^3$ untuk berpindah ke basis simetri siklik.</p>
  <h4>Poin bahasan</h4><p>Konstruksi matriks transformasi Fourier diskrit (DFT) $F_3$ menggunakan akar satuan $\omega = e^{i2\pi/3}$; pembuktian sifat $1 + \omega + \omega^2 = 0$ yang menjamin ortonormalitas kolom-kolom $F_3$; interpretasi fisis keadaan siklik tiga situs.</p>
  <h4>Definisi &amp; notasi</h4><p>Akar ketiga satuan $\omega = e^{i2\pi/3} = -\frac{1}{2} + i\frac{\sqrt{3}}{2}$; matriks DFT $F_3 = \frac{1}{\sqrt{3}}\begin{pmatrix}1&1&1\\1&\omega&\omega^2\\1&\omega^2&\omega\end{pmatrix}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan: (1) pastikan semua entri memakai $\omega^* = \omega^2$; (2) hitung hasil kali baris $F_3$ dengan kolom $[\psi]$; (3) sederhanakan menggunakan identitas $\omega^3 = 1$ dan $1 + \omega + \omega^2 = 0$ (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan ket seragam $|\psi\rangle = \frac{1}{\sqrt{3}}(1, 1, 1)^T$. Penerapan $F_3$ memberi komponen pertama $\frac{1}{3}(1+1+1)=1$, komponen kedua $\frac{1}{3}(1+\omega+\omega^2)=0$, komponen ketiga $0$, yaitu $[\psi]_{\text{DFT}} = (1, 0, 0)^T$. Latihan: Hitung representasi DFT dari $|\phi\rangle = (0, 1, 0)^T$ dan buktikan bahwa normanya tetap $1$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma Fast Fourier Transform atau algoritma kuantum QFT (ranah Informasi Kuantum).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dengan generalisasi dimensi $n=3$ yang juga mengintip konsep transformasi Fourier pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung konjugat kompleks akar satuan (mengira $\omega^* = \omega$ atau $\omega^* = -\omega$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Aturan Born dan Amplitudo Probabilitas Pengukuran</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaitkan seluruh formalisme ruang Hilbert dengan prediksi eksperimen laboratorium melalui aturan Born, probabilitas hasil pengukuran tunggal, kolaps proyeksi ideal, dan pengukuran berurutan.</p>
  <details>
  <summary><h3>A. Rumusan formal aturan Born pada basis ortonormal</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan postulat probabilitas Max Born untuk memperoleh hasil ukur tertentu dari keadaan superposisi ternormalisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung distribusi probabilitas seluruh hasil pengukuran yang mungkin dari suatu ket pada basis ortonormal diskrit.</p>
  <h4>Poin bahasan</h4><p>Sejarah singkat usulan statistik Max Born (1926); postulat $P(b_k) = |\langle b_k|\psi\rangle|^2$ untuk ket ternormalisasi $|\psi\rangle$; syarat non-negatifitas $P(b_k) \ge 0$ dan total probabilitas $\sum_k P(b_k) = \langle\psi|\psi\rangle = 1$; peran basis non-degenerat.</p>
  <h4>Definisi &amp; notasi</h4><p>Probabilitas hasil $k$: $P(b_k) = |c_k|^2 = |\langle b_k|\psi\rangle|^2$; ruang sampel diskrit $\{b_1, \dots, b_n\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung: (1) pastikan $|\psi\rangle$ sudah ternormalisasi (bila belum, bagi dengan $\sqrt{\langle\psi|\psi\rangle}$); (2) hitung amplitudo $c_k = \langle b_k|\psi\rangle$; (3) kuadratkan modulusnya $P(b_k) = |c_k|^2$; (4) periksa bahwa $\sum_k P(b_k) = 1$ (Griffiths &amp; Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan ket tak ternormalisasi $|\tilde{\psi}\rangle = 2|e_1\rangle + i|e_2\rangle + (1-i)|e_3\rangle$. Norma kuadratnya $4 + 1 + 2 = 7$. Jadi $P(e_1) = 4/7$, $P(e_2) = 1/7$, dan $P(e_3) = 2/7$, dengan jumlah tepat $7/7 = 1$. Latihan: Hitung probabilitas masing-masing hasil pada ket $|\phi\rangle = (1+2i)|e_1\rangle - 2|e_2\rangle + i|e_3\rangle$.</p>
  <h4>Batas Cakupan</h4><p>Rumus berlaku bagi pengukuran projektif ideal (von Neumann) dengan eigenstate diskrit; kasus POVM umum atau distribusi kontinu dikaji masing-masing di cabang Informasi Kuantum dan Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan ekspansi basis Bab 6 dengan interpretasi eksperimen Bab 1 untuk memvalidasi teori.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengkuadratkan $|\langle b_k|\tilde{\psi}\rangle|^2$ tanpa menormalisasi ket awal terlebih dahulu sehingga jumlah probabilitas tidak sama dengan $1$.</p>
  </details>
  <details>
  <summary><h3>B. Penjumlahan probabilitas pada hasil pengukuran terdegenerasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara menghitung peluang apabila dua atau lebih ket basis ortonormal menghasilkan label nilai pengukuran yang identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung probabilitas suatu hasil ukur terdegenerasi dengan menjumlahkan modulus kuadrat di seluruh subruang degenerasi.</p>
  <h4>Poin bahasan</h4><p>Aturan Born untuk subruang eigen berdimensi $g > 1$: $P(a) = \sum_{m=1}^g |\langle a, m | \psi\rangle|^2$; alasan mengapa yang dijumlahkan adalah probabilitas (kuadrat modulus), bukan amplitudo, ketika hasil subruang terdegenerasi tidak dibedakan oleh detektor; ketidaktergantungan $P(a)$ terhadap pemilihan basis ortonormal di dalam subruang degenerasi tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks degenerasi $m = 1, \dots, g$; probabilitas gabungan $P(a) = \sum_{m=1}^g |\langle a, m|\psi\rangle|^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung: (1) kelompokkan seluruh ket basis yang memiliki label hasil $a$ sama; (2) hitung $|\langle a,m|\psi\rangle|^2$ untuk setiap anggota kelompok; (3) jumlahkan seluruh nilai kuadrat modulus tersebut (Cohen-Tannoudji dkk., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada ruang $\mathbb{C}^3$, ket $|e_1\rangle$ dan $|e_2\rangle$ sama-sama berenergi $E_0$, sementara $|e_3\rangle$ berenergi $E_1$. Untuk $|\psi\rangle = \frac{1}{\sqrt{6}}(|e_1\rangle + i|e_2\rangle + 2|e_3\rangle)$, peluang mengukur $E_0$ adalah $P(E_0) = |1/\sqrt{6}|^2 + |i/\sqrt{6}|^2 = 1/6 + 1/6 = 1/3$, sedangkan $P(E_1) = 4/6 = 2/3$. Latihan: Buktikan bahwa jika basis degenerasi diganti menjadi $|e_{\pm}\rangle = \frac{1}{\sqrt{2}}(|e_1\rangle \pm |e_2\rangle)$, nilai $P(E_0)$ tetap tepat $1/3$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas asal fisis degenerasi dari simetri Hamiltonian (ranah Buku 27–29).</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep subruang Bab 2 dan Bab 6 langsung ke dalam aturan statistik Subbab 9.A.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan amplitudo $\left|\sum_m \langle a,m|\psi\rangle\right|^2$ alih-alih menjumlahkan kuadrat modulus, yang menghasilkan nilai salah dan bergantung pada pemilihan basis degenerasi.</p>
  </details>
  <details>
  <summary><h3>C. Postulat reduksi keadaan (proyeksi Lüders-von Neumann)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan perubahan keadaan sistem tepat sesudah suatu pengukuran ideal menghasilkan nilai tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan ket pasca-pengukuran ternormalisasi untuk kasus non-degenerat maupun kasus terdegenerasi.</p>
  <h4>Poin bahasan</h4><p>Untuk hasil tak terdegenerasi $b_k$, keadaan langsung menjadi $|b_k\rangle$ (dengan probabilitas $P(b_k) > 0$); untuk hasil terdegenerasi $a$, keadaan diproyeksikan ke subruang eigen $V_a$ dan dinormalisasi ulang: $|\psi'\rangle = \frac{\sum_m \langle a,m|\psi\rangle|a,m\rangle}{\sqrt{P(a)}}$ (aturan Lüders); sifat konsistensi bahwa pengukuran ulang segera memberi hasil yang sama dengan peluang $1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ket sebelum ukur $|\psi\rangle$ dan sesudah ukur $|\psi'\rangle$; operator proyeksi subruang $\hat{P}_a$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah proyeksi: (1) pastikan $P(a) > 0$; (2) pertahankan hanya komponen ket $|\psi\rangle$ yang berada di subruang hasil $a$; (3) bagi vektor hasil dengan $\sqrt{P(a)}$ agar kembali bernorma $1$ (Sakurai &amp; Napolitano, 2021).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Melanjutkan contoh Subbab 9.B, jika hasil pengukuran adalah $E_0$, komponen pada subruang $E_0$ adalah $\frac{1}{\sqrt{6}}(|e_1\rangle + i|e_2\rangle)$ dengan $P(E_0) = 1/3$. Setelah normalisasi ulang diperoleh $|\psi'\rangle = \frac{1}{\sqrt{2}}(|e_1\rangle + i|e_2\rangle)$. Latihan: Hitung keadaan pasca-pengukuran bila hasil ukur pada $|\psi\rangle = \frac{1}{2}|e_1\rangle + \frac{1}{2}|e_2\rangle + \frac{1}{\sqrt{2}}|e_3\rangle$ adalah $E_0$.</p>
  <h4>Batas Cakupan</h4><p>Diskusi filosofis tentang masalah pengukuran (Kopenhagen, Many-Worlds, dekoherensi) tidak dibahas di buku ini dan diserahkan ke rumpun Fondasi dan Interpretasi Kuantum.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan konseptual langsung bagi pengukuran berurutan pada Subbab 9.D dan operator proyektor di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menghancurkan superposisi internal di dalam subruang terdegenerasi dengan membuang salah satu komponennya secara sembarangan.</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran berurutan dan aturan perkalian jalur</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis eksperimen dengan dua atau lebih tahap pengukuran berurutan pada basis yang berbeda menggunakan aturan Born dan proyeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung probabilitas bersyarat dan probabilitas bersama rangkaian pengukuran berurutan pada sistem dua dan tiga tingkat.</p>
  <h4>Poin bahasan</h4><p>Pengukuran tahap $1$ pada basis $B$ diikuti tahap $2$ pada basis $C$; probabilitas gabungan $P(b_k, c_j) = P(b_k) P(c_j|b_k) = |\langle b_k|\psi\rangle|^2 |\langle c_j|b_k\rangle|^2$; perbedaan mencolok terhadap ketiadaan pengukuran antara: $P_{\text{tanpaukur}}(c_j) = |\sum_k \langle c_j|b_k\rangle\langle b_k|\psi\rangle|^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Probabilitas bersama $P(b_k, c_j)$; probabilitas marginal dengan pengukuran antara $P_{\text{ukur}}(c_j) = \sum_k P(b_k, c_j)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbandingan: (1) untuk jalur terukur di tengah, hitung $|\langle c_j|b_k\rangle|^2 |\langle b_k|\psi\rangle|^2$ lalu jumlahkan atas $k$; (2) untuk jalur tak terukur, jumlahkan amplitudo $\sum_k \langle c_j|b_k\rangle\langle b_k|\psi\rangle$ terlebih dahulu baru kuadratkan modulusnya (Griffiths &amp; Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mulai dari $|\psi\rangle = |0\rangle$, ukur basis $X$ lalu basis $Z$. Peluang mendapat $|1\rangle$ di akhir adalah $P(+,1) + P(-,1) = (1/2)(1/2) + (1/2)(1/2) = 1/2$. Jika pengukuran $X$ di tengah ditiadakan, peluang mendapat $|1\rangle$ adalah $|\langle 1|0\rangle|^2 = 0$. Latihan: Hitung probabilitas marginal $P_{\text{ukur}}(1)$ jika pengukuran antara dilakukan pada basis $\theta = \pi/3$ di bidang $xz$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan sistem berhingga diskrit tanpa evolusi waktu antar kedua pengukuran.</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi eksperimen Stern-Gerlach berurutan di Bab 1 menjadi teorema kuantitatif umum.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa melakukan pengukuran di tengah lalu membuang catatannya tidak memengaruhi distribusi hasil akhir; keberadaan pengukuran antara justru menghapus suku interferensi.</p>
  </details>
  <details>
  <summary><h3>E. Distribusi rata-rata dan simpangan baku hasil pengukuran diskrit</h3></summary>
  <p><strong>Catatan:</strong> Menghitung nilai rata-rata statistik dan ketidakpastian hasil pengukuran diskrit langsung dari probabilitas Born tanpa memakai formalisme operator penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai rata-rata $\bar{a}$, rata-rata kuadrat $\overline{a^2}$, dan simpangan baku $\Delta a$ dari suatu keadaan superposisi.</p>
  <h4>Poin bahasan</h4><p>Definisi statistik standar dari distribusi diskrit: $\bar{a} = \sum_k a_k P(a_k)$ dan $\Delta a = \sqrt{\sum_k (a_k - \bar{a})^2 P(a_k)} = \sqrt{\overline{a^2} - (\bar{a})^2}$; kapan $\Delta a = 0$ (ketika sistem berada tepat pada satu ket eigen atau subruang berlabel sama).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai hasil ukur riil $a_k$; rata-rata $\bar{a}$; varians $(\Delta a)^2$; simpangan baku $\Delta a \ge 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) tentukan seluruh $P(a_k) = |\langle a_k|\psi\rangle|^2$; (2) hitung $\bar{a} = \sum_k a_k P(a_k)$; (3) hitung $\overline{a^2} = \sum_k a_k^2 P(a_k)$; (4) evaluasi $\Delta a = \sqrt{\overline{a^2} - (\bar{a})^2}$ (Griffiths &amp; Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem tiga tingkat memiliki hasil ukur $a_1 = -1$, $a_2 = 0$, $a_3 = +2$ dengan $|\psi\rangle = \frac{1}{2}|a_1\rangle + \frac{1}{\sqrt{2}}|a_2\rangle + \frac{1}{2}|a_3\rangle$. Probabilitasnya $1/4, 1/2, 1/4$. Rata-rata $\bar{a} = (-1)(1/4) + 0 + 2(1/4) = 0{,}25$. Rata-rata kuadrat $\overline{a^2} = 1(1/4) + 0 + 4(1/4) = 1{,}25$. Simpangan baku $\Delta a = \sqrt{1{,}25 - 0{,}0625} = \sqrt{1{,}1875} \approx 1{,}090$. Latihan: Tentukan simpangan baku untuk hasil ukur $a_1=+1, a_2=-1$ pada ket $|\psi\rangle = \cos(\theta/2)|a_1\rangle + \sin(\theta/2)|a_2\rangle$.</p>
  <h4>Batas Cakupan</h4><p>Penurunan umum nilai harapan menggunakan matriks Hermitean $\langle\psi|\hat{A}|\psi\rangle$ dan relasi ketidakpastian Robertson menjadi fokus Buku 26 dan Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dengan menyambungkan probabilitas Born ke statistika eksperimen dasar sebelum masuk ke operator proyektor di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $\Delta a$ dengan $\overline{a} - a_k$ tanpa kuadrat atau lupa bahwa varians nol hanya terjadi jika keadaan tidak berada dalam superposisi beberapa nilai $a_k$ berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Operator Proyektor dan Dekomposisi Identitas Diskrit</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan operator proyektor berperingkat satu dan proyektor subruang melalui perkalian luar Dirac, membuktikan sifat idempoten serta ortogonalitasnya, dan merumuskan relasi ketuntasan (dekomposisi identitas) untuk ruang berdimensi hingga.</p>
  <details>
  <summary><h3>A. Proyektor berperingkat satu dan sifat idempoten</h3></summary>
  <p><strong>Catatan:</strong> Mengonstruksi operator proyektor $\hat{P}_u = |u\rangle\langle u|$ dari sebuah ket ternormalisasi dan memverifikasi kedua sifat pencirinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membentuk matriks proyektor dari suatu ket satuan, membuktikan sifat $\hat{P}_u^2 = \hat{P}_u$ dan $\hat{P}_u^\dagger = \hat{P}_u$, serta menghitung aksinya pada ket uji.</p>
  <h4>Poin bahasan</h4><p>Definisi proyektor $\hat{P}_u = |u\rangle\langle u|$ dengan $\langle u|u\rangle = 1$; aksi $\hat{P}_u|\psi\rangle = \langle u|\psi\rangle|u\rangle$; sifat idempoten $\hat{P}_u^2 = |u\rangle\langle u|u\rangle\langle u| = |u\rangle\langle u| = \hat{P}_u$; sifat swa-damping (Hermitean) $\hat{P}_u^\dagger = \hat{P}_u$; nilai eigen proyektor hanya $0$ dan $1$ (Sakurai &amp; Napolitano, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Operator proyektor $\hat{P}_u = |u\rangle\langle u|$; jejak $\text{Tr}(\hat{P}_u) = 1$; nilai eigen $\lambda \in \{0, 1\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembentukan: (1) pastikan $|u\rangle$ ternormalisasi; (2) kalikan kolom $[u]$ dengan baris $[u^\dagger]$ untuk mendapat matriks $\hat{P}_u$; (3) uji idempotensi $\hat{P}_u^2 = \hat{P}_u$ dan $\text{Tr}(\hat{P}_u) = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $|+\rangle = \frac{1}{\sqrt{2}}(1, 1)^T$, proyektornya adalah $\hat{P}_+ = |+\rangle\langle +| = \frac{1}{2}\begin{pmatrix}1&1\\1&1\end{pmatrix}$. Pengkuadratan memberi $\hat{P}_+^2 = \frac{1}{4}\begin{pmatrix}2&2\\2&2\end{pmatrix} = \hat{P}_+$. Probabilitas hasil ukur $|+\rangle$ pada $|\psi\rangle$ juga dapat ditulis $\langle\psi|\hat{P}_+|\psi\rangle$. Latihan: Bentuk matriks proyektor $\hat{P}_{+i}$ untuk $|+i\rangle = \frac{1}{\sqrt{2}}(1, i)^T$ dan periksa $\hat{P}_{+i}^2 = \hat{P}_{+i}$.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan proyektor untuk mendefinisikan matriks densitas keadaan campuran $\hat{\rho} = \sum_i p_i |\psi_i\rangle\langle\psi_i|$ tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan perkalian luar Subbab 4.E dan memformalkan postulat proyeksi Subbab 9.C.</p>
  <h4>Kesalahan umum</h4><p>Membentuk $|u\rangle\langle u|$ dari vektor $|u\rangle$ yang belum ternormalisasi sehingga $\hat{P}_u^2 = \||u\rangle\|^2 \hat{P}_u \neq \hat{P}_u$.</p>
  </details>
  <details>
  <summary><h3>B. Proyektor subruang dan jumlah proyektor saling ortogonal</h3></summary>
  <p><strong>Catatan:</strong> Membangun proyektor pada subruang berdimensi $g > 1$ dan menetapkan syarat kapan penjumlahan dua proyektor tetap menghasilkan proyektor yang sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung matriks proyektor subruang dari basis ortonormalnya serta membuktikan bahwa $\hat{P}_1 + \hat{P}_2$ adalah proyektor hanya jika $\hat{P}_1 \hat{P}_2 = 0$.</p>
  <h4>Poin bahasan</h4><p>Definisi proyektor subruang $\hat{P}_U = \sum_{m=1}^g |u_m\rangle\langle u_m|$; sifat jejak $\text{Tr}(\hat{P}_U) = g = \dim(U)$; syarat ortogonalitas $\hat{P}_1 \hat{P}_2 = \hat{P}_2 \hat{P}_1 = 0$; pembuktian $(\hat{P}_1 + \hat{P}_2)^2 = \hat{P}_1 + \hat{P}_2 + \hat{P}_1\hat{P}_2 + \hat{P}_2\hat{P}_1$ (Cohen-Tannoudji dkk., 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>Proyektor subruang $\hat{P}_U$; proyektor komplemen $\hat{P}_{U^\perp} = \hat{I} - \hat{P}_U$; jejak $\text{Tr}(\hat{P}_U) = \dim(U)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji: (1) pastikan basis $\{|u_m\rangle\}$ saling ortonormal; (2) bentuk $\hat{P}_U = \sum_m |u_m\rangle\langle u_m|$; (3) uji ketidaktergantungan terhadap rotasi basis di dalam $U$; (4) periksa $\hat{P}_U \hat{P}_{U^\perp} = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di $\mathbb{C}^3$, biarkan $U = \text{span}\{|e_1\rangle, |e_2\rangle\}$. Maka $\hat{P}_U = |e_1\rangle\langle e_1| + |e_2\rangle\langle e_2| = \text{diag}(1, 1, 0)$ dengan $\text{Tr}(\hat{P}_U) = 2$, dan proyektor komplemennya $\hat{P}_{U^\perp} = \text{diag}(0, 0, 1)$. Latihan: Hitung proyektor $\hat{P}_U$ pada $\mathbb{C}^3$ untuk subruang yang direntang oleh $|e_1\rangle$ dan $\frac{1}{\sqrt{2}}(|e_2\rangle + |e_3\rangle)$, lalu verifikasi $\text{Tr}(\hat{P}_U) = 2$.</p>
  <h4>Batas Cakupan</h4><p>Hanya proyektor ortogonal (Hermitean); proyektor miring (oblique projectors) tidak digunakan dalam pengukuran ideal von Neumann.</p>
  <h4>Keterkaitan</h4><p>Memperluas proyektor berperingkat satu Subbab 10.A dengan konsep komplemen ortogonal Subbab 6.D.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan dua proyektor yang tidak saling ortogonal (misalnya $|0\rangle\langle 0| + |+\rangle\langle +|$) lalu mengira hasilnya masih proyektor.</p>
  </details>
  <details>
  <summary><h3>C. Relasi ketuntasan diskrit (resolution of the identity)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan identitas paling sering dipakai dalam manipulasi Dirac: $\sum_{k=1}^n |e_k\rangle\langle e_k| = \hat{I}$ untuk sembarang basis ortonormal lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan relasi ketuntasan pada ruang berdimensi hingga dan menyisipkannya untuk menyederhanakan ekspresi bra-ket.</p>
  <h4>Poin bahasan</h4><p>Bukti singkat dengan mengoperasikan $\sum_k |e_k\rangle\langle e_k|$ pada ket sembarang $|\psi\rangle = \sum_j c_j |e_j\rangle$; invariansi identitas terhadap perubahan basis ortonormal; teknik penyisipan identitas $\langle\phi|\psi\rangle = \langle\phi|\hat{I}|\psi\rangle = \sum_k \langle\phi|e_k\rangle\langle e_k|\psi\rangle$ (Sakurai &amp; Napolitano, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Operator identitas $\hat{I}$; jumlah proyektor lengkap $\sum_{k=1}^n |e_k\rangle\langle e_k| = \hat{I}$; delta Kronecker $\delta_{kj}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembuktian dan aplikasi: (1) operasikan $\hat{S} = \sum_k |e_k\rangle\langle e_k|$ pada $|\psi\rangle = \sum_j c_j |e_j\rangle$; (2) peroleh $\hat{S}|\psi\rangle = \sum_k \sum_j c_j \delta_{kj}|e_k\rangle = \sum_k c_k |e_k\rangle = |\psi\rangle$; (3) karena berlaku untuk semua $|\psi\rangle$, simpulkan $\hat{S} = \hat{I}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada basis $X$ di $\mathbb{C}^2$, $|+\rangle\langle +| + |-\rangle\langle -| = \frac{1}{2}\begin{pmatrix}1&1\\1&1\end{pmatrix} + \frac{1}{2}\begin{pmatrix}1&-1\\-1&1\end{pmatrix} = \begin{pmatrix}1&0\\0&1\end{pmatrix} = \hat{I}$. Latihan: Verifikasi secara matriks bahwa $|+i\rangle\langle +i| + |-i\rangle\langle -i| = \hat{I}$ dan sisipkan identitas tersebut untuk menghitung ulang $\langle 0|1\rangle = 0$.</p>
  <h4>Batas Cakupan</h4><p>Untuk ruang berdimensi tak hingga, arti konvergensi deret tak hingga $\sum_{n=1}^\infty |n\rangle\langle n| = \hat{I}$ akan diperjelas di Bab 11 dan Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan proyektor Subbab 10.A–10.B dengan aturan Born Bab 9 dan perubahan basis Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa jumlah $|e_k\rangle\langle e_k|$ selalu sama dengan $\hat{I}$ meskipun himpunan $\{|e_k\rangle\}$ belum lengkap atau belum ternormalisasi.</p>
  </details>
  <details>
  <summary><h3>D. Jejak operator dan probabilitas pengukuran dalam bentuk proyektor</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan ulang probabilitas Born dan jejak (trace) sebagai alat ringkas yang tidak bergantung pada pemilihan basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jejak suatu matriks, membuktikan sifat siklik jejak, dan menyatakan probabilitas Born sebagai $P(a) = \langle\psi|\hat{P}_a|\psi\rangle = \text{Tr}(\hat{P}_a |\psi\rangle\langle\psi|)$.</p>
  <h4>Poin bahasan</h4><p>Definisi $\text{Tr}(\hat{A}) = \sum_k \langle e_k|\hat{A}|e_k\rangle$; invariansi jejak terhadap perubahan basis ortonormal melalui penyisipan $\hat{I}$; sifat siklik $\text{Tr}(\hat{A}\hat{B}) = \text{Tr}(\hat{B}\hat{A})$; ekuivalensi $P(a) = \|\hat{P}_a|\psi\rangle\|^2 = \langle\psi|\hat{P}_a|\psi\rangle = \text{Tr}(\hat{P}_a |\psi\rangle\langle\psi|)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jejak $\text{Tr}(\hat{A}) \in \mathbb{C}$; proyektor keadaan $|\psi\rangle\langle\psi|$; probabilitas $P(a) = \text{Tr}(\hat{P}_a|\psi\rangle\langle\psi|)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah bukti invariansi: $\sum_j \langle c_j|\hat{A}|c_j\rangle = \sum_{j,k} \langle c_j|\hat{A}|b_k\rangle\langle b_k|c_j\rangle = \sum_k \langle b_k|\left(\sum_j |c_j\rangle\langle c_j|\right)\hat{A}|b_k\rangle = \sum_k \langle b_k|\hat{A}|b_k\rangle$ (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan $|\psi\rangle = \frac{1}{\sqrt{2}}(|0\rangle + i|1\rangle)$ dan $\hat{P}_+ = \frac{1}{2}\begin{pmatrix}1&1\\1&1\end{pmatrix}$. Maka $|\psi\rangle\langle\psi| = \frac{1}{2}\begin{pmatrix}1&-i\\i&1\end{pmatrix}$, sehingga $\hat{P}_+|\psi\rangle\langle\psi| = \frac{1}{4}\begin{pmatrix}1+i & 1-i \\ 1+i & 1-i\end{pmatrix}$. Jejaknya $\frac{1}{4}[(1+i)+(1-i)] = \frac{2}{4} = \frac{1}{2}$. Latihan: Evaluasi ulang $\langle\psi|\hat{P}_+|\psi\rangle$ secara langsung dan cocokkan hasilnya.</p>
  <h4>Batas Cakupan</h4><p>Jejak dibatasi pada matriks berdimensi hingga; konsep operator trace-class di ruang tak hingga berada di ranah Bidang 01 Matematika.</p>
  <h4>Keterkaitan</h4><p>Mempersingkat perumusan aturan Born Bab 9 memakai alat ketuntasan Subbab 10.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\text{Tr}(\hat{A}\hat{B}\hat{C})$ tetap sama untuk sembarang permutasi; hanya permutasi siklik yang selalu melestarikan jejak.</p>
  </details>
  <details>
  <summary><h3>E. Representasi matriks operator dari penyisipan identitas ganda</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan teknik dasar menyisipkan dua relasi ketuntasan untuk membangun representasi matriks sembarang operator linear dalam basis pilihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan aturan $A_{jk} = \langle c_j|\hat{A}|c_k\rangle$ dan mengubah representasi matriks sebuah proyektor dari basis lama ke basis baru.</p>
  <h4>Poin bahasan</h4><p>Ekspansi ganda $\hat{A} = \hat{I}\hat{A}\hat{I} = \sum_{j,k} |e_j\rangle \langle e_j|\hat{A}|e_k\rangle \langle e_k|$; rumus transformasi matriks antar basis $A' = S A S^\dagger$; aplikasi langsung pada proyektor $\hat{P}_u$ yang tetap berbentuk proyektor di setiap basis ortonormal.</p>
  <h4>Definisi &amp; notasi</h4><p>Elemen matriks $A_{jk} = \langle e_j|\hat{A}|e_k\rangle$; matriks perubahan basis $S_{mj} = \langle c_m|e_j\rangle$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyisipan ganda: (1) tulis $\hat{A} = \sum_{j,k} |e_j\rangle\langle e_j|\hat{A}|e_k\rangle\langle e_k|$; (2) evaluasi masing-masing bilangan kompleks $A_{jk} = \langle e_j|\hat{A}|e_k\rangle$; (3) susun ke dalam matriks $n \times n$ dengan baris $j$ dan kolom $k$ (Sakurai &amp; Napolitano, 2021).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan proyektor $\hat{P}_0 = |0\rangle\langle 0|$ di basis $Z$. Untuk memperoleh matriksnya di basis $X$, gunakan $S = H = \frac{1}{\sqrt{2}}\begin{pmatrix}1&1\\1&-1\end{pmatrix}$. Maka $\hat{P}_0' = H\begin{pmatrix}1&0\\0&0\end{pmatrix}H^\dagger = \frac{1}{2}\begin{pmatrix}1&1\\1&1\end{pmatrix}$. Latihan: Evaluasi keempat elemen $\langle \pm|\hat{P}_0|\pm\rangle$ secara langsung dan cocokkan dengan matriks hasil.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai penutup bagian berdimensi hingga; teori operator Hermitean, komutator, dan diagonalisasi penuh merupakan materi utama Buku 26.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 sekaligus menuntaskan paruh pertama buku (ruang berdimensi hingga) sebelum melompat ke ruang berdimensi tak hingga pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan indeks kolom $k$ pada bra dan baris $j$ pada ket sehingga matriks hasil menjadi transpose dari matriks yang benar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Dari Ruang Berdimensi Hingga ke Ruang Barisan $\ell^2$</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjadi jembatan bertahap menuju dimensi tak hingga dengan mengenalkan ruang barisan kuadrat-terjumlahkan $\ell^2$, sifat kelengkapan Cauchy, serta perbedaan mencolok antara basis aljabar dan basis ortonormal Hilbert.</p>
  <details>
  <summary><h3>A. Barisan tak hingga dan syarat kuadrat-terjumlahkan $\ell^2$</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan ruang Hilbert berdimensi tak hingga paling sederhana, yaitu ruang barisan bilangan kompleks yang jumlah kuadrat modulusnya konvergen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji apakah suatu barisan kompleks $\{c_n\}_{n=1}^\infty$ termasuk anggota ruang $\ell^2$ dan menghitung normanya.</p>
  <h4>Poin bahasan</h4><p>Definisi ruang $\ell^2(\mathbb{N}) = \{(c_1, c_2, \dots) : \sum_{n=1}^\infty |c_n|^2 &lt; \infty\}$; contoh keadaan osilator harmonik terpotong tak hingga dengan distribusi Poisson; contoh barisan harmonik $c_n = 1/n$ yang masuk $\ell^2$ vs $c_n = 1/\sqrt{n}$ yang gagal masuk $\ell^2$ meskipun $c_n \to 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Barisan $|\psi\rangle \leftrightarrow (c_n)_{n=1}^\infty$; norma $\ell^2$: $\|c\|_2 = \left(\sum_{n=1}^\infty |c_n|^2\right)^{1/2} &lt; \infty$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji keanggotaan $\ell^2$: (1) tulis bentuk umum $|c_n|^2$; (2) terapkan uji deret tak hingga (uji $p$, uji rasio, atau uji banding); (3) jika deret konvergen ke jumlah berhingga $S$, barisan masuk $\ell^2$ dengan norma $\sqrt{S}$ (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Barisan geometris $c_n = r^n$ ($n \ge 0$) dengan $r = 1/2$ memberi $\sum_{n=0}^\infty |c_n|^2 = \sum_{n=0}^\infty (1/4)^n = \frac{1}{1-1/4} = \frac{4}{3} &lt; \infty$. Jadi ia masuk $\ell^2$ dengan norma $2/\sqrt{3}$. Sebaliknya, $c_n = 1/\sqrt{n}$ ($n \ge 1$) menghasilkan deret harmonik divergen $\sum 1/n = \infty$ sehingga bukan anggota $\ell^2$. Latihan: Tentukan apakah $c_n = 1/n$ ($n \ge 1$) termasuk $\ell^2$ dan sebutkan normanya menggunakan $\sum_{n=1}^\infty 1/n^2 = \pi^2/6$.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian ketertutupan $\ell^2$ terhadap penjumlahan memakai pertidaksamaan Minkowski cukup dijelaskan secara intuitif melalui segitiga Bab 5.</p>
  <h4>Keterkaitan</h4><p>Memperluas ruang $\mathbb{C}^n$ dari Bab 8 ke jumlah komponen tak hingga yang dapat dicacah (countable).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa syarat $c_n \to 0$ saat $n \to \infty$ sudah cukup agar suatu barisan dapat dinormalisasi di ruang Hilbert kuantum.</p>
  </details>
  <details>
  <summary><h3>B. Hasil kali dalam di $\ell^2$ dan konvergensi mutlak</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan hasil kali dalam dua barisan di $\ell^2$ dan memastikan deret hasil kali silang selalu konvergen mutlak berkat Cauchy-Schwarz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung hasil kali dalam dua barisan geometris di $\ell^2$ dan menjelaskan jaminan konvergensi deretnya.</p>
  <h4>Poin bahasan</h4><p>Definisi $\langle a|b\rangle = \sum_{n=1}^\infty a_n^* b_n$; pembuktian bahwa $\sum |a_n^* b_n| \le \|a\|_2 \|b\|_2 &lt; \infty$ melalui versi berhingga Cauchy-Schwarz lalu mengambil limit $N \to \infty$; kestabilan struktur ruang hasil kali dalam pada dimensi tak hingga terhitung.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah parsial $S_N = \sum_{n=1}^N a_n^* b_n$; batas atas $\sum_{n=1}^\infty |a_n^* b_n| \le \|a\|_2 \|b\|_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung: (1) pastikan masing-masing barisan berada di $\ell^2$; (2) evaluasi jumlah parsial $\sum_{n=0}^N a_n^* b_n$; (3) ambil limit $N \to \infty$ untuk mendapat nilai eksak hasil kali dalam (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan $a_n = (1/2)^n$ dan $b_n = (i/3)^n$ untuk $n \ge 0$. Keduanya ada di $\ell^2$. Hasil kali dalamnya $\langle a|b\rangle = \sum_{n=0}^\infty (1/2)^n (i/3)^n = \sum_{n=0}^\infty (i/6)^n = \frac{1}{1 - i/6} = \frac{6}{6-i} = \frac{36 + 6i}{37}$. Latihan: Hitung norma masing-masing barisan dan verifikasi $|\langle a|b\rangle| \le \|a\|_2 \|b\|_2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ruang $\ell^p$ untuk $p \neq 2$, karena hanya $p=2$ yang sesuai dengan aturan probabilitas Born dan memiliki hasil kali dalam.</p>
  <h4>Keterkaitan</h4><p>Mengeneralisasi hasil kali dalam Bab 5 ke barisan tak hingga Subbab 11.A.</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan penjumlahan pada deret yang belum dibuktikan konvergen mutlak terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>C. Barisan Cauchy dan makna kelengkapan ruang Hilbert</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara fisis dan konseptual mengapa ruang keadaan kuantum mensyaratkan sifat lengkap (complete) sehingga setiap barisan pendekatan memiliki limit di dalam ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan ruang pra-Hilbert yang belum lengkap dengan ruang Hilbert lengkap serta mengilustrasikannya melalui limit barisan parsial.</p>
  <h4>Poin bahasan</h4><p>Definisi intuitif barisan Cauchy: $\||\psi_m\rangle - |\psi_n\rangle\| \to 0$ saat $m, n \to \infty$; mengapa sifat lengkap diperlukan agar jumlah tak hingga superposisi $\sum_{n=1}^\infty c_n |e_n\rangle$ benar-benar menjadi ket sah di dalam ruang; analogi mudah antara bilangan rasional $\mathbb{Q}$ (tak lengkap) dan bilangan riil $\mathbb{R}$ (lengkap); definisi ruang Hilbert sebagai ruang hasil kali dalam yang lengkap.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih norma $\||\psi_m\rangle - |\psi_n\rangle\|$; syarat Cauchy: untuk setiap $\epsilon &gt; 0$ ada $N$ sehingga $m, n &gt; N \implies \||\psi_m\rangle - |\psi_n\rangle\| &lt; \epsilon$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur pengujian ekor deret untuk $|\psi_N\rangle = \sum_{n=1}^N c_n |e_n\rangle$: untuk $m &gt; n$, $\||\psi_m\rangle - |\psi_n\rangle\|^2 = \sum_{k=n+1}^m |c_k|^2$. Jika $\sum |c_k|^2$ konvergen, ekor ini menuju $0$, sehingga $\{|\psi_N\rangle\}$ adalah barisan Cauchy (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tinjau pendekatan barisan $|\psi_N\rangle = \sum_{n=1}^N \frac{1}{2^n}|e_n\rangle$. Untuk $m &gt; n$, $\||\psi_m\rangle - |\psi_n\rangle\|^2 = \sum_{k=n+1}^m \frac{1}{4^k} &lt; \frac{1}{3 \cdot 4^n} \to 0$. Maka $|\psi_N\rangle$ konvergen menuju vektor sah di $\ell^2$. Latihan: Hitung batas atas ekor $\||\psi_m\rangle - |\psi_n\rangle\|^2$ untuk $c_n = 1/3^n$ dengan $n = 3$.</p>
  <h4>Batas Cakupan</h4><p>Bukti formal kelengkapan $\ell^2$ (teorema Riesz-Fischer) dinyatakan sebagai fakta terverifikasi dari Bidang 01 Matematika tanpa penurunan analisis fungsional penuh.</p>
  <h4>Keterkaitan</h4><p>Mengisi makna istilah Hilbert pada judul buku dan mempersiapkan pemahaman konvergensi dalam norma $L^2$ di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa ruang hasil kali dalam berdimensi tak hingga otomatis lengkap; himpunan polinomial di $[0,1]$ adalah contoh ruang hasil kali dalam yang tidak lengkap.</p>
  </details>
  <details>
  <summary><h3>D. Basis ortonormal terhitung (basis Hilbert) vs basis Hamel</h3></summary>
  <p><strong>Catatan:</strong> Membedakan basis ortonormal yang mengizinkan penjumlahan tak hingga konvergen dari basis aljabar biasa yang hanya mengizinkan penjumlahan berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa basis baku $\{|e_n\rangle\}_{n=1}^\infty$ di $\ell^2$ membentuk basis Hilbert yang merentang padat seluruh ruang.</p>
  <h4>Poin bahasan</h4><p>Basis aljabar (Hamel): hanya kombinasi linear berhingga; basis ortonormal Hilbert (Schauder): kombinasi linear tak hingga konvergen dalam norma; makna istilah terpisahkan (separable Hilbert space) bahwa ruang memiliki basis ortonormal yang dapat dicacah; relevansi bagi spektrum diskrit osilator harmonik dan sumur potensial.</p>
  <h4>Definisi &amp; notasi</h4><p>Basis ortonormal terhitung $\{|e_n\rangle\}_{n=1}^\infty$; konvergensi norma $\lim_{N\to\infty} \||\psi\rangle - \sum_{n=1}^N \langle e_n|\psi\rangle|e_n\rangle\| = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemeriksaan ekspansi: (1) pastikan $\langle e_m|e_n\rangle = \delta_{mn}$; (2) hitung koefisien $c_n = \langle e_n|\psi\rangle$; (3) verifikasi bahwa galat pemotongan $\||\psi\rangle\|^2 - \sum_{n=1}^N |c_n|^2$ menuju $0$ saat $N \to \infty$ (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Vektor $v = (1, 1/2, 1/4, 1/8, \dots) \in \ell^2$ memiliki norma kuadrat $\frac{4}{3}$. Pemotongan pada $N=3$ suku memberi jumlah kuadrat $1 + 1/4 + 1/16 = 21/16 = 1{,}3125$, sehingga galat kuadrat sisanya hanya $4/3 - 21/16 = 1/48 \approx 0{,}0208$. Latihan: Tentukan nilai $N$ terkecil agar galat norma kuadrat pemotongan $v$ kurang dari $0{,}001$.</p>
  <h4>Batas Cakupan</h4><p>Bukti keberadaan basis Hamel tak terhitung menggunakan lemma Zorn tidak dibahas (ranah Bidang 01 Matematika).</p>
  <h4>Keterkaitan</h4><p>Memantapkan konsep ketuntasan terhitung yang menjadi jembatan ke ruang fungsi $L^2$ di Bab 12 dan deret Fourier di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menulis konvergensi titik-demi-titik (pointwise) dan menganggapnya selalu sama dengan konvergensi norma ruang Hilbert.</p>
  </details>
  <details>
  <summary><h3>E. Contoh fisik diskrit tak hingga: keadaan koheren dalam basis bilangan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan ilustrasi fisika kuantum nyata di $\ell^2$, yaitu representasi keadaan koheren dalam basis jumlah kuanta $|n\rangle$ tanpa memasuki penurunan Hamiltonian osilator penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi normalisasi keadaan koheren dalam ruang $\ell^2$ dan menghitung probabilitas menemukan $n$ kuanta dari parameter $\alpha$.</p>
  <h4>Poin bahasan</h4><p>Definisi ket keadaan koheren $|\alpha\rangle = e^{-|\alpha|^2/2} \sum_{n=0}^\infty \frac{\alpha^n}{\sqrt{n!}}|n\rangle$ untuk $\alpha \in \mathbb{C}$; verifikasi normalisasi memakai deret Taylor $e^{|\alpha|^2}$; distribusi Poisson $P(n) = e^{-|\alpha|^2}\frac{|\alpha|^{2n}}{n!}$ dan rata-rata jumlah kuanta $\bar{n} = |\alpha|^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter kompleks $\alpha \in \mathbb{C}$; basis jumlah kuanta $\{|n\rangle\}_{n=0}^\infty$; probabilitas Poisson $P(n) = e^{-|\alpha|^2}|\alpha|^{2n}/n!$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi: (1) tulis koefisien $c_n = e^{-|\alpha|^2/2}\alpha^n/\sqrt{n!}$; (2) evaluasi $|c_n|^2 = e^{-|\alpha|^2}|\alpha|^{2n}/n!$; (3) jumlahkan dari $n=0$ sampai $\infty$ menggunakan $\sum_{n=0}^\infty x^n/n! = e^x$ sehingga diperoleh tepat $1$ (Cohen-Tannoudji dkk., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $|\alpha|^2 = 2$, peluang tidak ada kuanta ($n=0$) adalah $P(0) = e^{-2} \approx 0{,}1353$; peluang $n=1$ adalah $2e^{-2} \approx 0{,}2707$; dan peluang $n=2$ adalah $\frac{4}{2}e^{-2} = 2e^{-2} \approx 0{,}2707$. Latihan: Hitung probabilitas $P(n \ge 1)$ untuk $\alpha = 1 + i$ dan tentukan nilai rata-rata $\bar{n}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan keadaan koheren sebagai studi kasus ruang $\ell^2$. Operator tangga $\hat{a}, \hat{a}^\dagger$ dan sifat minimum-ketidakpastian osilator harmonik disimpan di Buku 26 dan Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dengan contoh fisika konkret yang membuktikan pentingnya kelengkapan ruang $\ell^2$.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor pengali $e^{-|\alpha|^2/2}$ di depan penjumlahan sehingga keadaan gagal ternormalisasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Ruang Fungsi Kuadrat-Terintegralkan $L^2(\mathbb{R})$ dan Syarat Fisik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memindahkan intuisi barisan $\ell^2$ ke ruang fungsi gelombang kontinu $L^2(\mathbb{R})$ dengan integral sebagai pengganti penjumlahan, membahas normalisasi, hasil kali dalam fungsi, dan syarat keterimaan fungsi gelombang fisis.</p>
  <details>
  <summary><h3>A. Integral kuadrat-terintegralkan dan normalisasi fungsi gelombang</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan ruang $L^2(\mathbb{R})$ beserta syarat fisis agar integral kerapatan probabilitas di seluruh garis riil bernilai $1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji apakah suatu fungsi gelombang $\psi(x)$ termasuk $L^2(\mathbb{R})$ dan menentukan konstanta normalisasinya.</p>
  <h4>Poin bahasan</h4><p>Definisi $L^2(\mathbb{R}) = \{\psi : \int_{-\infty}^{\infty} |\psi(x)|^2\,dx &lt; \infty\}$; makna satuan dimensi $[\psi(x)] = \text{L}^{-1/2}$ pada 1D agar $|\psi(x)|^2 dx$ tak berdimensi; contoh fungsi Gaussian (masuk $L^2$), gelombang datar $e^{ikx}$ (tidak masuk $L^2$), dan peluruhan daya $1/(x^2 + a^2)$ (Griffiths &amp; Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi gelombang $\psi(x) \in L^2(\mathbb{R})$; kerapatan probabilitas $\rho(x) = |\psi(x)|^2$ (m$^{-1}$); syarat normalisasi $\int_{-\infty}^{\infty} |\psi(x)|^2\,dx = 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur normalisasi: (1) tulis integral $I = \int_{-\infty}^{\infty} |\tilde{\psi}(x)|^2\,dx$; (2) periksa konvergensi di $x \to \pm\infty$ dan di titik singular; (3) jika $0 &lt; I &lt; \infty$, tetapkan $A = 1/\sqrt{I}$ sehingga $\psi(x) = A\tilde{\psi}(x)$ (sumber: Griffiths &amp; Schroeter, 2018; Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan fungsi eksponensial simetris $\tilde{\psi}(x) = e^{-\kappa|x|}$ dengan $\kappa &gt; 0$. Integralnya $I = 2\int_0^\infty e^{-2\kappa x}\,dx = 2 \cdot \frac{1}{2\kappa} = \frac{1}{\kappa}$. Maka konstanta normalisasi $A = \sqrt{\kappa}$, sehingga $\psi(x) = \sqrt{\kappa}e^{-\kappa|x|}$. Latihan: Normalisasi fungsi Gaussian $\tilde{\psi}(x) = e^{-x^2/(4\sigma^2)}$ menggunakan integral $\int_{-\infty}^\infty e^{-ax^2}\,dx = \sqrt{\pi/a}$.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi integral Lebesgue dan kelas ekuivalensi fungsi yang berbeda pada himpunan berukuran nol diserahkan ke Bidang 01 Matematika; cukup pemahaman operasional integral wajar dan tak wajar (Griffiths &amp; Schroeter, 2018).</p>
  <h4>Keterkaitan</h4><p>Mengeneralisasi syarat norma $\ell^2$ Bab 11 ke variabel kontinu $x$.</p>
  <h4>Kesalahan umum</h4><p>Mengira fungsi gelombang yang nilainya menuju nol di tak hingga seperti $1/\sqrt{|x|+1}$ pasti ternormalisasi, padahal integral kuadratnya divergen secara logaritmik.</p>
  </details>
  <details>
  <summary><h3>B. Hasil kali dalam fungsi dan ortogonalitas di $L^2$</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan hasil kali dalam dua fungsi kompleks pada suatu interval $[a, b]$ atau seluruh $\mathbb{R}$ beserta uji ortogonalitasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung hasil kali dalam $\langle\phi|\psi\rangle = \int \phi^*(x)\psi(x)\,dx$ dan memverifikasi ortogonalitas dua fungsi eigen sederhana.</p>
  <h4>Poin bahasan</h4><p>Definisi $\langle\phi|\psi\rangle = \int_a^b \phi^*(x)\psi(x)\,dx$; kesetaraan dengan tiga aksioma Bab 5; uji ortogonalitas dua fungsi paritas berlawanan (genap kali ganjil) pada interval simetris $[-L, L]$; contoh dua fungsi sinus harmonik pada $[0, L]$.</p>
  <h4>Definisi &amp; notasi</h4><p>Integral hasil kali dalam $\langle\phi|\psi\rangle$; interval integrasi $[a, b]$ atau $(-\infty, \infty)$; delta Kronecker $\delta_{mn}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) pastikan konjugasi kompleks dipasang pada fungsi pertama $\phi^*(x)$; (2) manfaatkan simetri genap/ganjil jika interval simetris; (3) integralkan dan sederhanakan hasilnya (Griffiths &amp; Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $[0, L]$, tinjau $\phi_1(x) = \sqrt{\frac{2}{L}}\sin(\pi x/L)$ dan $\phi_2(x) = \sqrt{\frac{2}{L}}\sin(2\pi x/L)$. Memakai identitas $2\sin A\sin B = \cos(A-B) - \cos(A+B)$, diperoleh $\langle\phi_1|\phi_2\rangle = \frac{1}{L}\int_0^L [\cos(\pi x/L) - \cos(3\pi x/L)]\,dx = 0$. Latihan: Hitung hasil kali dalam $\langle\psi_0|\psi_1\rangle$ antara fungsi Gaussian $e^{-x^2/2}$ dan $x e^{-x^2/2}$ di $(-\infty, \infty)$ dengan argumen paritas.</p>
  <h4>Batas Cakupan</h4><p>Penurunan mengapa fungsi-fungsi ini merupakan solusi persamaan Schrödinger diserahkan ke Buku 27.</p>
  <h4>Keterkaitan</h4><p>Memakai definisi hasil kali dalam Bab 5 untuk objek ruang $L^2$ Subbab 12.A.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengonjugasikan $\phi(x)$ saat bekerja dengan fungsi bernilai kompleks seperti $e^{ikx}$.</p>
  </details>
  <details>
  <summary><h3>C. Syarat penerimaan fisis: berhingga, kontinu, dan ekor meluruh</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan syarat tambahan di luar $L^2$ agar sebuah fungsi gelombang dapat mewakili keadaan fisik yang realistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi beberapa kandidat fungsi gelombang sepotong-sepotong dan mengidentifikasi mana yang memenuhi syarat $L^2$ dan kontinuitas.</p>
  <h4>Poin bahasan</h4><p>Perbedaan antara anggota $L^2$ murni (boleh tak kontinu atau tak terbatas di titik terisolasi) dengan fungsi gelombang fisis yang umumnya bernilai tunggal, kontinu, dan meluruh cukup cepat saat $|x| \to \infty$; contoh fungsi tangga (diskontinu, masih $L^2$) vs fungsi delta (bukan $L^2$).</p>
  <h4>Definisi &amp; notasi</h4><p>Limit sepihak $\lim_{x\to x_0^-} \psi(x) = \lim_{x\to x_0^+} \psi(x)$; integral ekor $\int_{|x|&gt;R} |\psi(x)|^2\,dx \to 0$ saat $R \to \infty$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist evaluasi kandidat fungsi: (1) periksa bernilai tunggal; (2) periksa kontinuitas pada titik sambung; (3) periksa konvergensi integral kuadrat; (4) catat perilaku turunan pertama jika dibutuhkan di ranah energi (Buku 27) (Griffiths &amp; Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Fungsi $\psi(x) = A e^{-x}$ untuk $x \ge 0$ dan $0$ untuk $x &lt; 0$ memenuhi $L^2$ ($I = A^2/2 &lt; \infty$), tetapi memiliki lompatan diskontinu di $x=0$ sehingga tidak memenuhi syarat kontinuitas bagi partikel dalam potensial berhingga. Latihan: Periksa syarat keanggotaan $L^2$ dan kontinuitas untuk fungsi segitiga simetris $\psi(x) = 1 - |x|$ pada $|x| \le 1$ dan $0$ di luar itu.</p>
  <h4>Batas Cakupan</h4><p>Syarat kontinuitas turunan pertama untuk lompatan potensial delta dibahas detail di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Melengkapi konsep ruang $L^2$ Subbab 12.A dengan filter fisika sebelum membahas ketidakterbatasan fungsi gelombang datar di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan keberadaan integral berhingga dengan kontinuitas fungsi; sebuah fungsi masih dapat menjadi anggota $L^2$ meskipun memiliki diskontinuitas lompatan.</p>
  </details>
  <details>
  <summary><h3>D. Cauchy-Schwarz dan ortogonalisasi fungsi (polinomial ortogonal)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan pertidaksamaan Cauchy-Schwarz integral dan proses Gram-Schmidt pada basis fungsi sederhana seperti $\{1, x, x^2\}$ pada $[-1, 1]$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan Gram-Schmidt di $L^2[-1, 1]$ untuk menurunkan tiga polinomial Legendre pertama (hingga faktor normalisasi).</p>
  <h4>Poin bahasan</h4><p>Bentuk integral Cauchy-Schwarz $\left|\int \phi^*\psi\,dx\right|^2 \le \left(\int|\phi|^2 dx\right)\left(\int|\psi|^2 dx\right)$; konstruksi polinomial ortogonal Legendre pada $[-1, 1]$ dari monomial $\{1, x, x^2\}$; gambaran umum bahwa polinomial Hermite dan Laguerre lahir dari bobot hasil kali dalam berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang $L^2[-1, 1]$; monomial $f_0(x)=1, f_1(x)=x, f_2(x)=x^2$; polinomial Legendre $P_0(x)=1, P_1(x)=x, P_2(x)=\frac{1}{2}(3x^2-1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah Gram-Schmidt untuk fungsi: (1) normalisasi $e_0(x) = 1/\sqrt{2}$; (2) kurangkan proyeksi $e_0$ dari $x$: $u_1(x) = x - \langle e_0|x\rangle e_0(x) = x$, lalu normalisasi menjadi $\sqrt{3/2}\,x$; (3) kurangkan proyeksi $e_0, e_1$ dari $x^2$ (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $f_2(x) = x^2$ di $[-1, 1]$, diperoleh $\langle e_0|x^2\rangle = \frac{1}{\sqrt{2}}\int_{-1}^1 x^2\,dx = \frac{\sqrt{2}}{3}$, dan $\langle e_1|x^2\rangle = 0$ (ganjil). Jadi $u_2(x) = x^2 - \frac{\sqrt{2}}{3}\cdot\frac{1}{\sqrt{2}} = x^2 - \frac{1}{3} = \frac{2}{3}P_2(x)$. Cek ortogonalitas: $\int_{-1}^1 1\cdot(x^2 - 1/3)\,dx = 2/3 - 2/3 = 0$. Latihan: Tentukan faktor normalisasi bagi $u_2(x)$ di $L^2[-1, 1]$.</p>
  <h4>Batas Cakupan</h4><p>Sifat fungsi radial atom hidrogen (polinomial Laguerre) dan harmonik bola penuh diserahkan ke Buku 28.</p>
  <h4>Keterkaitan</h4><p>Menerapkan algoritma Gram-Schmidt Subbab 6.C ke dunia fungsi kontinu.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan batas integrasi yang salah saat mengortogonalisasi polinomial Legendre (batasnya $[-1, 1]$, bukan $[0, 1]$).</p>
  </details>
  <details>
  <summary><h3>E. Ruang $L^2(\mathbb{R}^3)$ dan fungsi gelombang multi-dimensi</h3></summary>
  <p><strong>Catatan:</strong> Memperluas syarat normalisasi dan hasil kali dalam ke tiga dimensi menggunakan elemen volume $d^3 r$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menormalisasi fungsi gelombang radial eksponensial 3D dalam koordinat bola dan menghitung probabilitas dalam bola berjari-jari tertentu.</p>
  <h4>Poin bahasan</h4><p>Definisi $L^2(\mathbb{R}^3)$ dengan $\int_{\mathbb{R}^3} |\psi(\mathbf{r})|^2\,d^3r &lt; \infty$; dimensi $[\psi(\mathbf{r})] = \text{L}^{-3/2}$; elemen volume bola $d^3r = r^2\sin\theta\,dr\,d\theta\,d\phi$; contoh fungsi simetris bola $\psi(r) = A e^{-r/a_0}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor posisi $\mathbf{r} \in \mathbb{R}^3$; elemen volume $d^3 r$; kerapatan probabilitas radial $P(r) = 4\pi r^2 |\psi(r)|^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah normalisasi 3D simetris bola: (1) integralkan sudut padat $\int d\Omega = 4\pi$; (2) evaluasi $4\pi |A|^2 \int_0^\infty r^2 |f(r)|^2\,dr = 1$; (3) selesaikan untuk $A$ menggunakan $\int_0^\infty r^2 e^{-br}\,dr = 2/b^3$ (Griffiths &amp; Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $\psi(r) = A e^{-r/a}$, integralnya $4\pi |A|^2 \int_0^\infty r^2 e^{-2r/a}\,dr = 4\pi |A|^2 \cdot \frac{2}{(2/a)^3} = \pi a^3 |A|^2 = 1$. Maka $A = (\pi a^3)^{-1/2}$. Latihan: Tentukan nilai probabilitas menemukan partikel di dalam radius $r \le a$ (petunjuk: evaluasi $\frac{4}{a^3}\int_0^a r^2 e^{-2r/a}\,dr$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas asal potensial Coulomb $V(r) = -e^2/(4\pi\varepsilon_0 r)$ maupun bilangan kuantum $n, l, m$ (ranah Buku 28).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dengan perluasan 3D yang melengkapi intuisi ruang $L^2$ sebelum memasuki basis spektrum kontinu di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan faktor Jacobian $r^2$ pada elemen volume bola sehingga dimensi konstanta normalisasi salah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Basis Spektrum Kontinu, Eigenket Posisi, dan Delta Dirac</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan fungsi delta Dirac dan ket eigen posisi $|x\rangle$, menjelaskan mengapa $|x\rangle$ berada sedikit di luar $L^2$ murni namun tetap sangat ampuh melalui relasi ketuntasan kontinu $\int |x\rangle\langle x|\,dx = \hat{I}$.</p>
  <details>
  <summary><h3>A. Fungsi delta Dirac sebagai pengganti delta Kronecker</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan sifat operasional fungsi (distribusi) delta Dirac $\delta(x - x')$ untuk menyatakan ortonormalitas kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi integral penyaring, penskalaan argumen, dan sifat genap fungsi delta Dirac secara tepat.</p>
  <h4>Poin bahasan</h4><p>Definisi operasional melalui sifat penyaring $\int_{-\infty}^{\infty} f(x)\delta(x-x_0)\,dx = f(x_0)$; sifat genap $\delta(-x) = \delta(x)$; sifat penskalaan $\delta(ax) = \delta(x)/|a|$ untuk $a \neq 0$; representasi sebagai limit barisan fungsi Gaussian berlebar menuju nol (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>Distribusi delta Dirac $\delta(x - x')$ (berdimensi $\text{L}^{-1}$); konstanta skala $a \in \mathbb{R}\setminus\{0\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) pastikan titik puncak $x_0$ berada di dalam rentang integrasi (bila di luar, integral bernilai $0$); (2) bila argumen berupa $g(x)$, gunakan $\delta(g(x)) = \sum_i \frac{\delta(x-x_i)}{|g'(x_i)|}$ untuk semua akar sederhana $x_i$; (3) saring nilai $f(x_i)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Evaluasi $I = \int_{-2}^{2} (x^2 + 1)\delta(2x - 1)\,dx$. Akar dari $2x-1=0$ adalah $x_0 = 1/2$ (di dalam $[-2, 2]$) dan $|g'(x_0)| = 2$. Jadi $I = \frac{1}{2}[(1/2)^2 + 1] = \frac{1}{2}(5/4) = 5/8 = 0{,}625$. Latihan: Hitung $\int_{-3}^{3} e^x \delta(x^2 - 4)\,dx$.</p>
  <h4>Batas Cakupan</h4><p>Teori distribusi Schwartz (ruang fungsi uji $\mathcal{S}$ dan fungsional tempered) dikerjakan secara formal di Bidang 01 Matematika; di sini dipakai definisi operasional fisika kuantum.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan bahasa yang diperlukan untuk mendefinisikan ortonormalitas eigenket posisi di Subbab 13.B.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan $\delta(x)$ seperti fungsi biasa dengan nilai terdefinisi di titik $x=0$ atau melupakan faktor $1/|a|$ pada penskalaan $\delta(ax)$.</p>
  </details>
  <details>
  <summary><h3>B. Eigenket posisi $|x\rangle$ dan normalisasi delta</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan basis posisi kontinu $\{|x\rangle : x \in \mathbb{R}\}$ dan menjelaskan bahwa ket $|x\rangle$ bukan anggota sejati $L^2$ melainkan unsur ruang Hilbert diperkaya (rigged Hilbert space).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan syarat ortonormalitas delta $\langle x'|x\rangle = \delta(x'-x)$ dan memeriksa konsistensi dimensi satuan ket posisi.</p>
  <h4>Poin bahasan</h4><p>Syarat ortonormalitas kontinu $\langle x'|x\rangle = \delta(x' - x)$; karena $\langle x|x\rangle = \delta(0) = \infty$, partikel terlokalisasi sempurna di satu titik bukan keadaan $L^2$ yang dapat dinormalisasi; satuan dimensi $[|x\rangle] = \text{L}^{-1/2}$; konsep ringkas rigged Hilbert space sebagai pembenaran matematis (Sakurai &amp; Napolitano, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Eigenket posisi $|x\rangle$; bra $\langle x'|$; normalisasi $\langle x'|x\rangle = \delta(x' - x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji konsistensi dimensi: karena $[\delta(x'-x)] = \text{L}^{-1}$, produk $\langle x'|x\rangle$ berdimensi $\text{L}^{-1}$, sehingga $[|x\rangle] = [\langle x|] = \text{L}^{-1/2}$. Konsekuensinya, $[\langle x|\psi\rangle] = [\psi(x)] = \text{L}^{-1/2}$ bila $|\psi\rangle$ tak berdimensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Andaikan suatu keadaan didekati oleh pulsa kotak sangat sempit $\phi_\epsilon(x) = \frac{1}{\sqrt{\epsilon}}$ untuk $|x-x_0| &lt; \epsilon/2$ dan $0$ di luarnya. Norma kuadratnya $\int |\phi_\epsilon(x)|^2 dx = 1$, tetapi puncak $|\phi_\epsilon(x_0)| = 1/\sqrt{\epsilon} \to \infty$ saat $\epsilon \to 0$. Latihan: Hitung hasil kali dalam $\langle \phi_\epsilon | \psi \rangle$ untuk fungsi kontinu $\psi(x)$ lalu ambil limit $\epsilon \to 0$.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi topologis nuklir rigged Hilbert space (Gelfand triple) berada di Bidang 01 Matematika; cukup pemahaman bahwa $|x\rangle$ adalah idealisasi fisis batas resolusi detektor.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat delta Dirac Subbab 13.A ke representasi fungsi gelombang di Subbab 13.C.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa $|x\rangle$ dapat dipakai langsung sebagai keadaan fisik tunggal yang dapat disiapkan laboratorium tanpa lebar spasial $\Delta x &gt; 0$.</p>
  </details>
  <details>
  <summary><h3>C. Relasi ketuntasan posisi dan fungsi gelombang $\psi(x) = \langle x|\psi\rangle$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan keterkaitan fundamental antara ket abstrak $|\psi\rangle$ dan fungsi gelombang Schrödinger $\psi(x)$ melalui penyisipan identitas kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan ekspresi $\langle\phi|\psi\rangle = \int \phi^*(x)\psi(x)\,dx$ langsung dari relasi ketuntasan posisi $\int |x\rangle\langle x|\,dx = \hat{I}$.</p>
  <h4>Poin bahasan</h4><p>Relasi ketuntasan kontinu $\int_{-\infty}^{\infty} |x\rangle\langle x|\,dx = \hat{I}$; ekspansi ket $|\psi\rangle = \int |x\rangle \langle x|\psi\rangle\,dx = \int \psi(x)|x\rangle\,dx$; definisi resmi fungsi gelombang sebagai komponen ket pada basis posisi: $\psi(x) \equiv \langle x|\psi\rangle$; pembuktian aturan hasil kali dalam integral (Sakurai &amp; Napolitano, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Operator identitas kontinu $\hat{I} = \int_{-\infty}^{\infty} |x\rangle\langle x|\,dx$; fungsi gelombang $\psi(x) = \langle x|\psi\rangle$; $\langle\psi|x\rangle = \psi^*(x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Derivasi: $\langle\phi|\psi\rangle = \langle\phi|\left(\int_{-\infty}^{\infty} |x\rangle\langle x|\,dx\right)|\psi\rangle = \int_{-\infty}^{\infty} \langle\phi|x\rangle\langle x|\psi\rangle\,dx = \int_{-\infty}^{\infty} \phi^*(x)\psi(x)\,dx$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Terapkan identitas kontinu pada ket $|x'\rangle$: $\int |x\rangle\langle x|x'\rangle\,dx = \int |x\rangle\delta(x-x')\,dx = |x'\rangle$, terbukti konsisten. Probabilitas menemukan partikel pada interval $[a, b]$ diperoleh dari $\int_a^b |\langle x|\psi\rangle|^2\,dx = \int_a^b |\psi(x)|^2\,dx$. Latihan: Tunjukkan bahwa untuk $|\psi\rangle = \int \psi(x)|x\rangle\,dx$, syarat $\langle\psi|\psi\rangle = 1$ setara dengan $\int |\psi(x)|^2\,dx = 1$.</p>
  <h4>Batas Cakupan</h4><p>Aksi operator posisi $\hat{x}|x\rangle = x|x\rangle$ cukup disebut sebagai asal label $x$; pembahasan komutator $[\hat{x}, \hat{p}] = i\hbar$ adalah cakupan Buku 26.</p>
  <h4>Keterkaitan</h4><p>Menyatukan konsep Bab 10 (ketuntasan diskrit) dan Bab 12 (ruang $L^2$) dalam satu bahasa Dirac yang utuh.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan $\psi(x)$ dan $|\psi\rangle$ secara bertukar-tukar tanpa menyadari bahwa $\psi(x)$ hanyalah koefisien ekspansi pada satu basis tertentu.</p>
  </details>
  <details>
  <summary><h3>D. Probabilitas interval kontinu dan proyektor jendela spasial</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa peluang menemukan partikel tepat di satu titik $x_0$ bernilai nol dan menggantinya dengan proyektor interval $[a, b]$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis operator proyektor untuk detektor spasial berlebar $[a, b]$ dan menghitung probabilitas serta keadaan pasca-deteksi.</p>
  <h4>Poin bahasan</h4><p>Proyektor interval $\hat{P}_{[a,b]} = \int_a^b |x\rangle\langle x|\,dx$; sifat idempoten $\hat{P}_{[a,b]}^2 = \hat{P}_{[a,b]}$ yang dibuktikan menggunakan delta Dirac; probabilitas deteksi $P([a,b]) = \langle\psi|\hat{P}_{[a,b]}|\psi\rangle = \int_a^b |\psi(x)|^2\,dx$; proyeksi fungsi gelombang ke dalam jendela $[a,b]$ dan normalisasi ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Proyektor spasial $\hat{P}_{[a,b]}$; probabilitas $P([a,b]) \in [0, 1]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi idempotensi: $\hat{P}_{[a,b]}^2 = \int_a^b dx \int_a^b dx' |x\rangle\langle x|x'\rangle\langle x'| = \int_a^b dx \int_a^b dx' |x\rangle\delta(x-x')\langle x'| = \int_a^b |x\rangle\langle x|\,dx = \hat{P}_{[a,b]}$ (Cohen-Tannoudji dkk., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan $\psi(x) = \sqrt{\kappa}e^{-\kappa|x|}$ dengan $\kappa = 1$ m$^{-1}$. Peluang menemukan partikel di interval $[0, 1]$ m adalah $P = \int_0^1 e^{-2x}\,dx = \frac{1 - e^{-2}}{2} \approx 0{,}4323$. Latihan: Hitung probabilitas menemukan partikel pada $|x| &gt; 1$ m dan tulis bentuk fungsi gelombang terproyeksi pada interval $[-1, 1]$ m.</p>
  <h4>Batas Cakupan</h4><p>Proyeksi tajam pada jendela $[a, b]$ menghasilkan diskontinuitas di $x=a,b$ yang menaikkan ekspektasi energi kinetik; efek dinamika pasca-proyeksi tersebut dibahas di Buku 26–27.</p>
  <h4>Keterkaitan</h4><p>Mengadaptasi konsep proyektor Bab 10 ke dalam domain kontinu Subbab 13.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira $|\psi(x_0)|^2$ adalah probabilitas langsung alih-alih kerapatan probabilitas yang wajib dikalikan $dx$ atau diintegralkan.</p>
  </details>
  <details>
  <summary><h3>E. Representasi integral pada basis posisi tiga dimensi</h3></summary>
  <p><strong>Catatan:</strong> Memperluas sifat delta Dirac dan ketuntasan kontinu ke ruang tiga dimensi menggunakan vektor $\mathbf{r}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan delta Dirac 3D dalam koordinat Kartesian dan bola serta menulis ekspansi $|\psi\rangle = \int \psi(\mathbf{r})|\mathbf{r}\rangle\,d^3r$.</p>
  <h4>Poin bahasan</h4><p>Ortonormalitas $\langle\mathbf{r}'|\mathbf{r}\rangle = \delta^{(3)}(\mathbf{r}'-\mathbf{r}) = \delta(x'-x)\delta(y'-y)\delta(z'-z)$; relasi ketuntasan $\int |\mathbf{r}\rangle\langle\mathbf{r}|\,d^3r = \hat{I}$; bentuk koordinat bola $\delta^{(3)}(\mathbf{r}'-\mathbf{r}) = \frac{\delta(r'-r)\delta(\theta'-\theta)\delta(\phi'-\phi)}{r^2\sin\theta}$ (Sakurai &amp; Napolitano, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Eigenket 3D $|\mathbf{r}\rangle$; delta 3D $\delta^{(3)}(\mathbf{r}'-\mathbf{r})$ (dimensi $\text{L}^{-3}$); $[\psi(\mathbf{r})] = \text{L}^{-3/2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah cek penyaringan bola: evaluasi $\int f(\mathbf{r}) \delta^{(3)}(\mathbf{r}-\mathbf{r}_0)\,r^2\sin\theta\,dr\,d\theta\,d\phi$; faktor $r^2\sin\theta$ saling meniadakan dengan penyebut sehingga tersisa tepat $f(\mathbf{r}_0)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Evaluasi $\int_{\mathbb{R}^3} (x^2 + y^2 + z^2)\delta(x-1)\delta(y+2)\delta(z-2)\,d^3r = 1^2 + (-2)^2 + 2^2 = 9$. Latihan: Periksa dimensi satuan dari $\int |\mathbf{r}\rangle\langle\mathbf{r}|\,d^3r$ agar sama dengan operator identitas tak berdimensi.</p>
  <h4>Batas Cakupan</h4><p>Hanya memetakan representasi posisi 3D; koordinat bola untuk fungsi gelombang sudut $Y_l^m(\theta, \phi)$ dibahas di Buku 28 dan Buku 29.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan membuka jalan menuju pasangan basis komplementernya, yaitu basis momentum di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menulis $\delta^{(3)}(\mathbf{r}'-\mathbf{r})$ sebagai $\delta(r'-r)\delta(\theta'-\theta)\delta(\phi'-\phi)$ tanpa membagi faktor Jacobian $r^2\sin\theta$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Basis Momentum, Transformasi Fourier, dan Relasi Ketuntasan Kontinu</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan eigenket momentum $|p\rangle$, menurunkan kernel perubahan basis $\langle x|p\rangle = \frac{1}{\sqrt{2\pi\hbar}}e^{ipx/\hbar}$, dan menunjukkan bahwa transformasi Fourier adalah perubahan basis uniter di ruang $L^2(\mathbb{R})$.</p>
  <details>
  <summary><h3>A. Eigenket momentum $|p\rangle$ dan normalisasi delta</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan basis momentum kontinu beserta ortonormalitas delta dan relasi ketuntasannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis relasi ortonormalitas serta ketuntasan pada basis momentum dan menguji konsistensi dimensi satuannya.</p>
  <h4>Poin bahasan</h4><p>Basis $\{|p\rangle : p \in \mathbb{R}\}$; ortonormalitas $\langle p'|p\rangle = \delta(p'-p)$; relasi ketuntasan $\int_{-\infty}^{\infty} |p\rangle\langle p|\,dp = \hat{I}$; fungsi gelombang momentum $\tilde{\psi}(p) \equiv \langle p|\psi\rangle$; interpretasi $|\tilde{\psi}(p)|^2 dp$ sebagai probabilitas mengukur momentum pada $[p, p+dp]$ (Sakurai &amp; Napolitano, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Eigenket momentum $|p\rangle$ (dimensi $(\text{kg}\cdot\text{m/s})^{-1/2}$); delta momentum $\delta(p'-p)$; fungsi gelombang momentum $\tilde{\psi}(p)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji dimensi: jika $[\langle p'|p\rangle] = [p]^{-1}$, maka $[|\tilde{\psi}(p)|^2 dp] = [p]^{-1}[p] = 1$ (tak berdimensi). Ekspansi ket: $|\psi\rangle = \int_{-\infty}^{\infty} \tilde{\psi}(p)|p\rangle\,dp$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan partikel dengan $\tilde{\psi}(p) = \sqrt{a}\,e^{-a|p|}$ ($a &gt; 0$). Normalisasi $\int_{-\infty}^\infty |\tilde{\psi}(p)|^2 dp = 2a \int_0^\infty e^{-2ap} dp = 1$. Jika $a = 1/p_0$, peluang $|p| \le p_0$ adalah $1 - e^{-2} \approx 0{,}8647$. Latihan: Tentukan dimensi satuan $a$ agar $\tilde{\psi}(p)$ sah secara fisika.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan penurunan operator momentum $\hat{p} = -i\hbar\frac{\partial}{\partial x}$ dan komutator kanonik menjadi inti Buku 26.</p>
  <h4>Keterkaitan</h4><p>Sejajar penuh dengan basis posisi Bab 13 dan segera dihubungkan dengan kernel transformasi di Subbab 14.B.</p>
  <h4>Kesalahan umum</h4><p>Mencampur konvensi normalisasi bilangan gelombang $k$ dengan momentum $p = \hbar k$ sehingga kehilangan faktor $\hbar$ di dalam delta atau integral.</p>
  </details>
  <details>
  <summary><h3>B. Kernel perubahan basis $\langle x|p\rangle$ dan gelombang datar</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bentuk eksplisit fungsi transformasi dari basis momentum ke basis posisi sebagai analogi kontinu matriks uniter $S_{jk} = \langle c_j|b_k\rangle$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi ortogonalitas dan ketuntasan gelombang datar $\langle x|p\rangle = \frac{1}{\sqrt{2\pi\hbar}}e^{ipx/\hbar}$ menggunakan integral Fourier delta Dirac.</p>
  <h4>Poin bahasan</h4><p>Kernel transformasi $\langle x|p\rangle = \frac{1}{\sqrt{2\pi\hbar}} e^{ipx/\hbar}$ dan konjugatnya $\langle p|x\rangle = \frac{1}{\sqrt{2\pi\hbar}} e^{-ipx/\hbar}$; kaitannya dengan panjang gelombang de Broglie $p = h/\lambda = \hbar k$; bukti sifat uniter kontinu $\int \langle x'|p\rangle\langle p|x\rangle\,dp = \delta(x'-x)$ (Cohen-Tannoudji dkk., 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta Planck tereduksi $\hbar \approx 1{,}0546 \times 10^{-34}$ J s; bilangan gelombang $k = p/\hbar$ (m$^{-1}$); kernel $\langle x|p\rangle = (2\pi\hbar)^{-1/2}e^{ipx/\hbar}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi sifat uniter: $\int_{-\infty}^{\infty} \langle x'|p\rangle\langle p|x\rangle\,dp = \frac{1}{2\pi\hbar}\int_{-\infty}^{\infty} e^{ip(x'-x)/\hbar}\,dp = \frac{1}{2\pi}\int_{-\infty}^{\infty} e^{ik(x'-x)}\,dk = \delta(x'-x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Periksa dimensi satuan $\langle x|p\rangle$: $[\hbar]^{-1/2} = (\text{L}\cdot [p])^{-1/2} = [|x\rangle][|p\rangle]$, konsisten sempurna. Modulus kuadratnya $|\langle x|p\rangle|^2 = \frac{1}{2\pi\hbar}$ bernilai konstan di seluruh ruang (partikel bermomentum pasti tersebar merata). Latihan: Verifikasi ortonormalitas $\int_{-\infty}^{\infty} \langle p'|x\rangle\langle x|p\rangle\,dx = \delta(p'-p)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan gelombang datar sebagai solusi persamaan Schrödinger partikel bebas (ranah Buku 27).</p>
  <h4>Keterkaitan</h4><p>Merupakan perluasan kontinu dari matriks transformasi uniter Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan faktor $(2\pi\hbar)^{-1/2}$ secara simetris sehingga transformasi bolak-balik merusak norma.</p>
  </details>
  <details>
  <summary><h3>C. Transformasi Fourier sebagai perubahan basis uniter</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan pasangan transformasi Fourier-Plancherel secara otomatis hanya dengan menyisipkan relasi ketuntasan posisi dan momentum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung fungsi gelombang momentum $\tilde{\psi}(p)$ dari fungsi gelombang posisi Gaussian $\psi(x)$ dan sebaliknya.</p>
  <h4>Poin bahasan</h4><p>Penyisipan $\hat{I} = \int |x\rangle\langle x|\,dx$ ke dalam $\langle p|\psi\rangle$ menghasilkan $\tilde{\psi}(p) = \frac{1}{\sqrt{2\pi\hbar}}\int_{-\infty}^{\infty} e^{-ipx/\hbar}\psi(x)\,dx$; transformasi balik $\psi(x) = \frac{1}{\sqrt{2\pi\hbar}}\int_{-\infty}^{\infty} e^{ipx/\hbar}\tilde{\psi}(p)\,dp$; paket gelombang Gaussian berubah menjadi Gaussian kembali dengan lebar berbanding terbalik (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan Fourier $(\psi(x), \tilde{\psi}(p))$; lebar spasial $\sigma_x$ dan lebar momentum $\sigma_p = \hbar/(2\sigma_x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung paket Gaussian $\psi(x) = (2\pi\sigma_x^2)^{-1/4} e^{-x^2/(4\sigma_x^2)}$: (1) masukkan ke integral Fourier; (2) lengkapi kuadrat pada eksponen $-\frac{x^2}{4\sigma_x^2} - \frac{ipx}{\hbar}$; (3) evaluasi integral Gaussian standar $\int e^{-ax^2}dx = \sqrt{\pi/a}$ untuk memperoleh $\tilde{\psi}(p)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk paket Gaussian dengan $\sigma_x = 1{,}0 \times 10^{-10}$ m ($1$ Å), hasil Fourier memberikan $\tilde{\psi}(p) = \left(\frac{2\sigma_x^2}{\pi\hbar^2}\right)^{1/4} e^{-\sigma_x^2 p^2 / \hbar^2}$, sehingga $\sigma_p = \frac{\hbar}{2\sigma_x} \approx 5{,}27 \times 10^{-25}$ kg m/s. Latihan: Tentukan bentuk $\tilde{\psi}(p)$ untuk fungsi gelombang eksponensial $\psi(x) = \sqrt{\kappa}e^{-\kappa|x|}$ (hasil berupa distribusi Lorentzian).</p>
  <h4>Batas Cakupan</h4><p>Teorema Plancherel formal di ruang Lebesgue $L^1 \cap L^2$ tidak dibuktikan secara ketat (Bidang 01 Matematika). Implikasi filosofis prinsip ketidakpastian penuh diserahkan ke Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kernel Subbab 14.B secara langsung untuk memetakan dua representasi utama ruang $L^2$.</p>
  <h4>Kesalahan umum</h4><p>Tertukar tanda eksponen pada transformasi maju ($-ipx/\hbar$) dan balik ($+ipx/\hbar$), yang membalik arah momentum gelombang.</p>
  </details>
  <details>
  <summary><h3>D. Teorema Parseval-Plancherel dan pelestarian norma</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa probabilitas total dan hasil kali dalam tetap sama persis saat dihitung di ruang posisi maupun di ruang momentum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan kesamaan $\int |\psi(x)|^2 dx = \int |\tilde{\psi}(p)|^2 dp$ dan menggunakannya untuk mengevaluasi integral tak wajar yang rumit.</p>
  <h4>Poin bahasan</h4><p>Derivasi cepat melalui penyisipan ketuntasan ganda: $\int \phi^*(x)\psi(x)\,dx = \langle\phi|\psi\rangle = \int \tilde{\phi}^*(p)\tilde{\psi}(p)\,dp$; makna fisis invariansi probabilitas total terhadap pilihan representasi posisi atau momentum (Griffiths &amp; Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas Parseval-Plancherel: $\int_{-\infty}^{\infty} |\psi(x)|^2\,dx = \int_{-\infty}^{\infty} |\tilde{\psi}(p)|^2\,dp$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah bukti: (1) mulai dari $\langle\phi|\psi\rangle$; (2) sisipkan $\int |x\rangle\langle x|\,dx$ untuk memperoleh integral posisi; (3) sisipkan $\int |p\rangle\langle p|\,dp$ untuk memperoleh integral momentum; (4) samakan keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $\psi(x) = \sqrt{\kappa}e^{-\kappa|x|}$, transformasi Fouriernya $\tilde{\psi}(p) = \sqrt{\frac{2\kappa^3}{\pi\hbar}}\frac{\hbar^2}{p^2 + \hbar^2\kappa^2}$. Evaluasi integral momentum $\int_{-\infty}^\infty |\tilde{\psi}(p)|^2 dp = \frac{2\kappa^3\hbar^3}{\pi}\int_{-\infty}^\infty \frac{dp}{(p^2+\hbar^2\kappa^2)^2} = 1$, sama persis dengan norma ruang posisi. Latihan: Gunakan identitas Parseval untuk menghitung nilai integral $\int_{-\infty}^\infty \frac{\sin^2(ak)}{k^2}\,dk$ dari transformasi Fourier fungsi kotak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik residu kompleks untuk menghitung integral Fourier secara lanjut.</p>
  <h4>Keterkaitan</h4><p>Merupakan analogi kontinu dari invariansi norma matriks uniter di Bab 8 dan mempersiapkan versi diskrit di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor $2\pi$ atau $\hbar$ ketika memakai konvensi transformasi Fourier tak simetris (semua $1/(2\pi)$ di satu sisi).</p>
  </details>
  <details>
  <summary><h3>E. Transformasi Fourier tiga dimensi dan sifat pergeseran fase</h3></summary>
  <p><strong>Catatan:</strong> Memperluas pasangan posisi-momentum ke ruang 3D serta menjelaskan pengaruh pergeseran posisi $x_0$ terhadap fase di ruang momentum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung efek translasi $\psi(x - x_0)$ dan modulasi $e^{ip_0 x/\hbar}\psi(x)$ di ruang representasi komplementernya.</p>
  <h4>Poin bahasan</h4><p>Bentuk 3D $\langle\mathbf{r}|\mathbf{p}\rangle = (2\pi\hbar)^{-3/2}e^{i\mathbf{p}\cdot\mathbf{r}/\hbar}$; sifat pergeseran spasial: $\psi(x - x_0) \leftrightarrow e^{-ipx_0/\hbar}\tilde{\psi}(p)$ (hanya mengubah fase, tidak mengubah distribusi momentum $|\tilde{\psi}(p)|^2$); sifat modulasi fase: $e^{ip_0 x/\hbar}\psi(x) \leftrightarrow \tilde{\psi}(p - p_0)$ (menggeser pusat momentum ke $p_0$).</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor posisi $\mathbf{r}$, momentum $\mathbf{p}$; pergeseran spasial $x_0$ (m); pergeseran momentum $p_0$ (kg m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembuktian sifat pergeseran: substitusi variabel $u = x - x_0$ ke dalam integral Fourier $\frac{1}{\sqrt{2\pi\hbar}}\int e^{-ipx/\hbar}\psi(x-x_0)\,dx$, lalu tarik faktor $e^{-ipx_0/\hbar}$ ke luar integral (Cohen-Tannoudji dkk., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Paket gelombang Gaussian berpusat di $x_0 = 2$ nm dengan kecepatan awal sesuai $p_0$ memiliki fungsi gelombang $\psi(x) = (2\pi\sigma_x^2)^{-1/4} e^{-(x-x_0)^2/(4\sigma_x^2) + ip_0 x/\hbar}$. Di ruang momentum, kerapatan probabilitasnya $|\tilde{\psi}(p)|^2$ tepat berpusat di $p_0$ dan bebas dari $x_0$. Latihan: Tunjukkan bahwa menggeser $x_0$ sebesar $5$ nm tidak mengubah distribusi momentum terukur sedikit pun.</p>
  <h4>Batas Cakupan</h4><p>Generator translasi uniter $\hat{T}(a) = e^{-i\hat{p}a/\hbar}$ dipelajari penuh pada dinamika dan simetri Buku 26.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dengan kelengkapan alat ruang kontinu sebelum kembali ke sistem terbatas (deret Fourier) di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa faktor fase spasial $e^{ip_0 x/\hbar}$ tidak berpengaruh fisis seperti fase global konstan $e^{i\alpha}$; nyatanya fase bergantung-$x$ menggeser momentum rata-rata partikel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Deret Fourier dan Basis Ortogonal pada Interval Terbatas</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji ruang Hilbert fungsi pada domain terbatas $[0, L]$ atau $[-L, L]$, menunjukkan bagaimana deret Fourier membentuk basis ortonormal terhitung di ruang kontinu, serta melatih perhitungan koefisien dan galat pemotongan.</p>
  <details>
  <summary><h3>A. Basis eksponensial kompleks pada interval periodik $[-L/2, L/2]$</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa himpunan fungsi eksponensial $\phi_n(x) = \frac{1}{\sqrt{L}}e^{i2\pi nx/L}$ membentuk basis ortonormal lengkap di $L^2[-L/2, L/2]$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan ortonormalitas basis eksponensial kompleks dan menguraikan fungsi periodik sederhana ke dalam deret Fourier.</p>
  <h4>Poin bahasan</h4><p>Definisi $\phi_n(x) = \frac{1}{\sqrt{L}}e^{i2\pi nx/L}$ untuk $n \in \mathbb{Z}$; bukti ortonormalitas $\int_{-L/2}^{L/2} \phi_m^*(x)\phi_n(x)\,dx = \delta_{mn}$; ekspansi $f(x) = \sum_{n=-\infty}^{\infty} c_n \phi_n(x)$ dengan $c_n = \langle\phi_n|f\rangle$; perbandingan dengan batas $L \to \infty$ yang melahirkan transformasi Fourier Bab 14 (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang domain $L$ (m); indeks diskrit $n \in \mathbb{Z}$; koefisien Fourier $c_n = \frac{1}{\sqrt{L}}\int_{-L/2}^{L/2} e^{-i2\pi nx/L} f(x)\,dx$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah ekspansi: (1) pastikan domain memiliki panjang $L$; (2) hitung suku terpisah $n = 0$ (rata-rata) agar tidak membagi dengan nol; (3) integralkan untuk $n \neq 0$ memakai $\int e^{i\alpha x}dx = e^{i\alpha x}/(i\alpha)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan $f(x) = \cos(2\pi x/L)$ pada $[-L/2, L/2]$. Karena $\cos\theta = \frac{1}{2}(e^{i\theta} + e^{-i\theta})$, diperoleh $c_1 = c_{-1} = \frac{\sqrt{L}}{2}$ dan semua $c_n$ lainnya nol. Cek Parseval: $|c_1|^2 + |c_{-1}|^2 = \frac{L}{2} = \int_{-L/2}^{L/2} \cos^2(2\pi x/L)\,dx$. Latihan: Tentukan semua koefisien $c_n$ untuk $f(x) = \frac{1}{\sqrt{L}}\sin(4\pi x/L)$ dan periksa apakah normanya tepat $1$.</p>
  <h4>Batas Cakupan</h4><p>Kondisi Dirichlet rinci tentang lonjakan Gibbs di titik diskontinuitas dibahas ringkas di Subbab 15.D tanpa analisis harmonik penuh.</p>
  <h4>Keterkaitan</h4><p>Menjembatani barisan $\ell^2$ (Bab 11) dan transformasi Fourier kontinu (Bab 14) dalam satu kerangka $L^2$ terbatas.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus integral umum yang memuat penyebut $n$ untuk suku $n = 0$, sehingga terjadi pembagian oleh nol.</p>
  </details>
  <details>
  <summary><h3>B. Basis sinus ortonormal pada interval $[0, L]$</h3></summary>
  <p><strong>Catatan:</strong> Melatih ekspansi keadaan pada interval $[0, L]$ dengan syarat batas bernilai nol di kedua ujung menggunakan fungsi sinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koefisien ekspansi $c_n$ suatu keadaan awal segitiga atau parabolik dalam basis sinus ternormalisasi.</p>
  <h4>Poin bahasan</h4><p>Basis $\psi_n(x) = \sqrt{\frac{2}{L}}\sin\left(\frac{n\pi x}{L}\right)$ untuk $n = 1, 2, 3, \dots$; bukti ortonormalitas di $[0, L]$; hubungan langsung dengan fungsi eigen sumur potensial tak hingga (yang secara teknis diselesaikan di Buku 27); distribusi probabilitas $|c_n|^2$ (Griffiths &amp; Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan kuantum $n = 1, 2, 3, \dots$; koefisien $c_n = \sqrt{\frac{2}{L}}\int_0^L \sin(n\pi x/L)\psi(x)\,dx$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) pastikan fungsi awal $\psi(x)$ ternormalisasi pada $[0, L]$; (2) integralkan $\psi(x)$ terhadap $\sqrt{2/L}\sin(n\pi x/L)$; (3) periksa peluruhan $c_n$ terhadap $n$ dan hitung beberapa suku pertama $|c_n|^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan fungsi konstan ternormalisasi $\psi(x) = 1/\sqrt{L}$ pada $(0, L)$. Diperoleh $c_n = \frac{\sqrt{2}}{L}\int_0^L \sin(n\pi x/L)\,dx = \frac{\sqrt{2}}{n\pi}[1 - (-1)^n]$. Jadi $c_n = 0$ untuk $n$ genap, $c_1 = \frac{2\sqrt{2}}{\pi} \approx 0{,}9003$ ($|c_1|^2 \approx 0{,}8106$), dan $c_3 = \frac{2\sqrt{2}}{3\pi} \approx 0{,}3001$ ($|c_3|^2 \approx 0{,}0901$). Latihan: Hitung $|c_5|^2$ dan jumlahkan $|c_1|^2 + |c_3|^2 + |c_5|^2$.</p>
  <h4>Batas Cakupan</h4><p>Buku 25 menggunakan basis sinus semata-mata sebagai contoh basis ortonormal $L^2[0, L]$. Energi $E_n$ dan evolusi waktu $e^{-iE_n t/\hbar}$ dibahas penuh di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Menerapkan alat hasil kali dalam Bab 12 untuk mengekspansi fungsi gelombang pada domain tertutup.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa apakah $c_n$ lenyap untuk $n$ genap ketika $\psi(x)$ simetris terhadap titik tengah $x = L/2$.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan kelengkapan dan korespondensi dengan $\ell^2$</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa pemetaan $\psi(x) \mapsto (c_n)$ merupakan isometri uniter yang menghubungkan $L^2[0, L]$ langsung dengan ruang barisan $\ell^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi identitas Parseval untuk deret Fourier dan menafsirkan galat kuadrat pemotongan secara fisis.</p>
  <h4>Poin bahasan</h4><p>Relasi ketuntasan $\sum_{n=1}^{\infty} \psi_n^*(x')\psi_n(x) = \delta(x'-x)$ pada $(0, L)$; identitas Parseval $\int_0^L |\psi(x)|^2\,dx = \sum_{n=1}^{\infty} |c_n|^2$; isomorfisme antara semua ruang Hilbert terpisahkan berdimensi tak hingga dengan $\ell^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah parsial $\psi_N(x) = \sum_{n=1}^N c_n \psi_n(x)$; residu norma kuadrat $R_N = 1 - \sum_{n=1}^N |c_n|^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi kecukupan pemotongan: (1) pastikan $\psi(x)$ ternormalisasi; (2) hitung $\sum_{n=1}^N |c_n|^2$; (3) residu $R_N = 1 - \sum_{n=1}^N |c_n|^2$ adalah peluang total berada di semua mode $n &gt; N$ (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Melanjutkan contoh Subbab 15.B ($\psi(x) = 1/\sqrt{L}$), dua suku ganjil pertama ($n=1, 3$) memberi $|c_1|^2 + |c_3|^2 = \frac{8}{\pi^2}(1 + \frac{1}{9}) = \frac{80}{9\pi^2} \approx 0{,}9006$. Artinya, residu probabilitas di seluruh mode $n \ge 5$ tinggal $9{,}94\%$. Latihan: Menggunakan identitas $\sum_{k=0}^\infty \frac{1}{(2k+1)^2} = \frac{\pi^2}{8}$, buktikan bahwa $\sum_{n=1}^\infty |c_n|^2 = 1$ secara eksak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian teorema Riesz-Fischer atau isomorfisme abstrak ruang Hilbert secara formal (Bidang 01 Matematika).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan kembali dunia barisan (Bab 11) dengan dunia fungsi kontinu (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa koefisien terpotong sudah tepat bila jumlah $|c_n|^2$ melampaui $0{,}9$ tanpa memperhitungkan bahwa error titik-demi-titik mungkin masih besar di dekat tepi diskontinuitas.</p>
  </details>
  <details>
  <summary><h3>D. Konvergensi dalam norma vs konvergensi titik (fenomena Gibbs)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara jelas mengapa deret Fourier dapat memiliki galat norma menuju nol namun tetap memperlihatkan osilasi lebih (overshoot) di titik lompatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan konvergensi rata-rata kuadrat ($L^2$) dari konvergensi seragam dan memperkirakan laju peluruhan $c_n$ dari kehalusan fungsi.</p>
  <h4>Poin bahasan</h4><p>Hubungan antara kehalusan fungsi dan laju peluruhan $|c_n|$: fungsi berdiskontinuitas lompatan meluruh $\sim 1/n$; fungsi kontinu namun sudut patah (segitiga) meluruh $\sim 1/n^2$; fungsi halus kelas $C^\infty$ meluruh lebih cepat dari polinomial; fenomena Gibbs ($\sim 9\%$ lonjakan pada lompatan) yang lebarnya menyusut sehingga luas kuadratnya tetap menuju $0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju peluruhan asimtotik $|c_n| = O(n^{-k})$; galat rata-rata kuadrat $\|\psi - \psi_N\|_2 \to 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan diagnosa cepat: periksa berapa kali $\psi(x)$ dapat diturunkan secara kontinu sebelum memunculkan diskontinuitas lompatan (dengan syarat batas periodik); bila lompatan muncul pada turunan ke-$(k-1)$, maka $|c_n|$ meluruh secepat $O(n^{-k})$ (Griffiths &amp; Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Fungsi konstan $\psi(x) = 1/\sqrt{L}$ di $[0, L]$ melompat di $x=0$ dan $x=L$ (turunan ke-$0$), maka $|c_n| \propto 1/n$ sehingga $|c_n|^2 \propto 1/n^2$. Bandingkan dengan fungsi segitiga simetris (kontinu di ujung, patah di tengah $L/2$), maka $|c_n| \propto 1/n^2$ sehingga $|c_n|^2 \propto 1/n^4$: konvergensi jauh lebih cepat. Latihan: Prediksi laju peluruhan $|c_n|^2$ untuk fungsi parabolik $\psi(x) = A x(L-x)$ pada $[0, L]$.</p>
  <h4>Batas Cakupan</h4><p>Penurunan konstanta Wilbraham-Gibbs ($\approx 0{,}0895$ dari integral sinus $\text{Si}(\pi)$) cukup dikutip nilainya sebagai wawasan numerik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bahasan konvergensi Subbab 15.C dengan intuisi analitis praktis bagi pemodelan kuantum numerik.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\psi_N(x)$ pasti mendekati nilai $\psi(x)$ secara seragam di setiap titik hanya karena $\|\psi - \psi_N\|_2 \to 0$.</p>
  </details>
  <details>
  <summary><h3>E. Contoh fungsi halus: perbandingan sinus tunggal vs superposisi parabolik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan seberapa rapat sebuah fungsi gelombang parabolik halus direpresentasikan hanya dengan satu suku dasar $\psi_1(x)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung fraksi probabilitas mode dasar $|c_1|^2$ pada fungsi parabolik ternormalisasi di $[0, L]$ dan menafsirkannya.</p>
  <h4>Poin bahasan</h4><p>Normalisasi $\psi(x) = \sqrt{\frac{30}{L^5}} x(L-x)$ pada $[0, L]$; evaluasi eksak $c_1 = \frac{8\sqrt{15}}{\pi^3} \approx 0{,}99928$; fakta mencengangkan bahwa $|c_1|^2 \approx 99{,}855\%$ dari seluruh keadaan berada hanya pada satu mode dasar (Griffiths &amp; Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi uji $\psi(x) = \sqrt{30/L^5}\,x(L-x)$; tumpang tindih $|c_1|^2 = 960/\pi^6 \approx 0{,}99855$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi: (1) pastikan $\int_0^L \psi^2(x)\,dx = \frac{30}{L^5}\int_0^L x^2(L-x)^2\,dx = 1$; (2) hitung $c_1 = \sqrt{\frac{2}{L}}\int_0^L \psi(x)\sin(\pi x/L)\,dx$ memakai integrasi parsial dua kali; (3) evaluasi $|c_1|^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh numerik: Dengan $\pi^6 \approx 961{,}389$, diperoleh $|c_1|^2 = 960/\pi^6 \approx 0{,}99855$. Residu probabilitas pada seluruh mode $n \ge 2$ hanyalah $0{,}145\%$. Latihan: Tentukan nilai $c_2$ dengan argumen simetri cermin terhadap $x = L/2$, lalu hitung taksiran atas untuk $|c_3|^2$.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan energi rata-rata Hamiltonian pada fungsi parabolik ini diserahkan ke Buku 27.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dengan studi kasus kuantitatif elegan yang mendemonstrasikan efisiensi basis ortonormal pada fungsi halus.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung integral $x^2(L-x)^2$ sehingga konstanta normalisasi $\sqrt{30/L^5}$ meleset.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Relasi Ketuntasan, Identitas Parseval, dan Rekonstruksi Keadaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengonsolidasikan konsep ketuntasan (completeness) baik diskrit maupun kontinu, membahas ketidaksamaan Bessel sebagai uji himpunan tak lengkap, dan menyajikan metode rekonstruksi keadaan dari himpunan proyeksi.</p>
  <details>
  <summary><h3>A. Ketidaksamaan Bessel dan diagnosa himpunan tak lengkap</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan batas atas jumlah kuadrat proyeksi ketika suatu himpunan ortonormal belum tentu lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan ketidaksamaan Bessel untuk mendeteksi adanya vektor basis yang hilang dalam suatu ekspansi keadaan.</p>
  <h4>Poin bahasan</h4><p>Bukti singkat ketidaksamaan Bessel dari non-negativitas $\||\psi\rangle - \sum_{k=1}^N c_k |e_k\rangle\|^2 \ge 0$; tanda kesamaan terjadi untuk seluruh $|\psi\rangle$ jika dan hanya jika himpunan ortonormal tersebut lengkap (identitas Parseval); interpretasi fisis residu sebagai komponen yang jatuh di luar subruang deteksi (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan ortonormal $\{|e_k\rangle\}_{k=1}^N$; residu norma kuadrat $R = \||\psi\rangle\|^2 - \sum_{k=1}^N |\langle e_k|\psi\rangle|^2 \ge 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur diagnosa: (1) pastikan $\langle e_i|e_j\rangle = \delta_{ij}$; (2) hitung $S = \sum_{k=1}^N |\langle e_k|\psi\rangle|^2$; (3) bila $S &lt; \||\psi\rangle\|^2$, simpulkan himpunan belum lengkap dan vektor sisa $|\psi_{\text{sisa}}\rangle = |\psi\rangle - \sum c_k |e_k\rangle$ ortogonal terhadap seluruh $|e_k\rangle$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\mathbb{C}^3$, himpunan $\{|e_1\rangle, |e_2\rangle\}$ diuji terhadap $|\psi\rangle = (1, 1, 1)^T$ ($\|\psi\|^2 = 3$). Didapat $S = 1^2 + 1^2 = 2 &lt; 3$. Sisa residu $R = 1$ tepat dihasilkan oleh vektor $(0, 0, 1)^T$ yang hilang dari basis. Latihan: Tunjukkan bahwa apabila $S = \||\psi\rangle\|^2$ hanya untuk satu vektor uji $|\psi\rangle$, itu belum cukup membuktikan kelengkapan basis untuk seluruh ruang.</p>
  <h4>Batas Cakupan</h4><p>Kondisi cukup formal bagi kelengkapan himpunan fungsi eigen Sturm-Liouville dibahas secara formal dalam Analisis Fungsional / Persamaan Diferensial (Bidang 01).</p>
  <h4>Keterkaitan</h4><p>Merupakan sintesis umum dari ketidaklengkapan pemotongan Bab 11 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan himpunan ortonormal sudah lengkap hanya dengan menguji satu ket uji $|\psi\rangle$ yang kebetulan sudah berada di dalam rentangnya.</p>
  </details>
  <details>
  <summary><h3>B. Empat pernyataan ekuivalen kelengkapan basis</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan empat rumusan kelengkapan yang kerap muncul bergantian dalam buku teks fisika kuantum agar pembaca mengenali kesetaraannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan identitas Parseval dan relasi ketuntasan $\sum_n |e_n\rangle\langle e_n| = \hat{I}$ dari pernyataan bahwa tidak ada vektor tak nol yang ortogonal terhadap seluruh basis.</p>
  <h4>Poin bahasan</h4><p>Empat syarat ekuivalen untuk himpunan ortonormal $\{|e_n\rangle\}$ di ruang Hilbert $\mathcal{H}$: (1) ekspansi $|\psi\rangle = \sum_n \langle e_n|\psi\rangle|e_n\rangle$; (2) relasi ketuntasan $\sum_n |e_n\rangle\langle e_n| = \hat{I}$; (3) identitas Parseval $\sum_n |\langle e_n|\psi\rangle|^2 = \||\psi\rangle\|^2$; (4) satu-satunya vektor yang memenuhi $\langle e_n|\phi\rangle = 0$ untuk semua $n$ adalah $|\phi\rangle = \mathbf{0}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Keempat ekuivalensi berlaku untuk basis ortonormal diskrit maupun (dengan penyesuaian integral) spektrum kontinu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur implikasi logis: $(1) \iff (2) \implies (3) \implies (4) \implies (1)$. Contoh bukti $(3) \implies (4)$: jika $\langle e_n|\phi\rangle = 0$ untuk semua $n$, maka $\||\phi\rangle\|^2 = \sum_n 0 = 0$, sehingga $|\phi\rangle = \mathbf{0}$ (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Himpunan semua fungsi genap ternormalisasi di $L^2[-L, L]$ gagal memenuhi syarat (4) karena fungsi ganjil tak nol seperti $\sin(\pi x/L)$ ortogonal terhadap seluruh anggota himpunan genap tersebut. Maka himpunan genap tidak lengkap di $L^2[-L, L]$. Latihan: Buktikan bahwa himpunan $\{\sqrt{2/L}\cos(n\pi x/L)\}_{n=1}^\infty$ tidak lengkap di $L^2[0, L]$ dengan mencari satu fungsi konstan tak nol yang ortogonal padanya.</p>
  <h4>Batas Cakupan</h4><p>Konvergensi operator $\sum |e_n\rangle\langle e_n| = \hat{I}$ bersifat kuat (strong operator topology), bukan konvergensi norma seragam; rincian topologis tersebut berada di Bidang 01 Matematika.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh pembahasan basis diskrit (Bab 8, 10, 11, 15) menjadi satu kriteria tunggal.</p>
  <h4>Kesalahan umum</h4><p>Menganggap himpunan fungsi eigen genap saja cukup untuk mengekspansi sembarang fungsi di interval simetris $[-L, L]$.</p>
  </details>
  <details>
  <summary><h3>C. Spektrum campuran: gabungan bagian diskrit dan kontinu</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bentuk relasi ketuntasan pada sistem fisika nyata yang memiliki sekaligus keadaan terikat (diskrit) dan keadaan hamburan (kontinu).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis relasi ketuntasan gabungan $\sum_n |n\rangle\langle n| + \int |k\rangle\langle k|\,dk = \hat{I}$ dan menguraikan ket uji ke dalam kedua komponennya.</p>
  <h4>Poin bahasan</h4><p>Struktur spektrum campuran pada potensial sumur berhingga atau atom hidrogen (keadaan terikat $E &lt; 0$ diskrit dan keadaan terionisasi $E &gt; 0$ kontinu); ortogonalitas antara subruang terikat dan kontinu $\langle n|k\rangle = 0$; identitas Parseval gabungan $\sum_n |c_n|^2 + \int |c(k)|^2\,dk = 1$ (Sakurai &amp; Napolitano, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks terikat $n$; indeks kontinu $k$; probabilitas total terikat $P_{\text{terikat}} = \sum_n |c_n|^2$ dan hamburan $P_{\text{kontinu}} = \int |c(k)|^2\,dk$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan: (1) pastikan keadaan terikat dan hamburan saling ortogonal; (2) tulis $\hat{I} = \hat{P}_{\text{diskrit}} + \hat{P}_{\text{kontinu}}$; (3) periksa bahwa $P_{\text{terikat}} + P_{\text{kontinu}} = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Apabila sebuah paket gelombang elektron diarahkan pada atom sehingga peluang tertangkap di keadaan terikat $n=1$ adalah $0{,}22$ dan $n=2$ adalah $0{,}08$ (keadaan terikat lain nol), maka total peluang berada di spektrum kontinu (hamburan bebas) pasti tepat $1 - (0{,}22 + 0{,}08) = 0{,}70$. Latihan: Tulis bentuk ekspansi $|\psi\rangle$ dan norma $\langle\psi|\psi\rangle$ untuk spektrum campuran.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan eksplisit fungsi gelombang kontinu Coulomb pada atom hidrogen tidak dibahas di buku ini (ranah Buku 28 dan cabang Hamburan).</p>
  <h4>Keterkaitan</h4><p>Menyatukan relasi ketuntasan diskrit Bab 10/15 dan kontinu Bab 13/14 dalam satu persamaan operasional.</p>
  <h4>Kesalahan umum</h4><p>Melupakan suku integral kontinu ketika mengekspansi paket gelombang pada sumur berhingga atau atom hidrogen, sehingga melanggar normalisasi.</p>
  </details>
  <details>
  <summary><h3>D. Rekonstruksi keadaan murni dari pengukuran multi-basis (pengantar tomografi)</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa pengukuran pada satu basis saja gagal menangkap fase relatif dan bagaimana pengukuran pada beberapa basis memungkinkan rekonstruksi ket.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merekonstruksi vektor Bloch keadaan murni dua tingkat dari tiga nilai probabilitas pengukuran pada basis $Z$, $X$, dan $Y$.</p>
  <h4>Poin bahasan</h4><p>Masalah fase yang hilang: dari basis $Z$ saja hanya diperoleh $|c_0|$ dan $|c_1|$, sedangkan fase relatif $\phi$ lenyap; solusi untuk $\mathbb{C}^2$: tiga pasang probabilitas di basis $Z, X, Y$ menentukan komponen Bloch $(r_x, r_y, r_z)$ secara tunggal: $r_x = P(+)-P(-)$, $r_y = P(+i)-P(-i)$, $r_z = P(0)-P(1)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Probabilitas terukur $P(0), P(1), P(+), P(-), P(+i), P(-i)$; vektor Bloch rekonstruksi $\vec{r} = (r_x, r_y, r_z)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah rekonstruksi: (1) hitung $r_z = 2P(0) - 1$; (2) hitung $r_x = 2P(+) - 1$; (3) hitung $r_y = 2P(+i) - 1$; (4) periksa apakah $r_x^2 + r_y^2 + r_z^2 = 1$ (konsistensi keadaan murni); (5) pulihkan $\theta = \arccos(r_z)$ dan $\phi = \text{atan2}(r_y, r_x)$ (Cohen-Tannoudji dkk., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Data eksperimen memberi $P(0) = 0{,}5$, $P(+) = 0{,}5$, dan $P(+i) = 1{,}0$. Diperoleh $r_z = 0$, $r_x = 0$, $r_y = 1$, sehingga $\theta = \pi/2, \phi = \pi/2$ dan keadaan rekonstruksinya adalah $|+i\rangle = \frac{1}{\sqrt{2}}(|0\rangle + i|1\rangle)$. Latihan: Rekonstruksi sudut Bloch $(\theta, \phi)$ untuk data $P(0) = 0{,}75$, $P(+) = 0{,}5 + \frac{\sqrt{3}}{4}$, dan $P(+i) = 0{,}5$.</p>
  <h4>Batas Cakupan</h4><p>Tomografi keadaan campuran berderau (maximum likelihood estimation) berada di ranah Informasi Kuantum (bukan fokus utama Buku 25).</p>
  <h4>Keterkaitan</h4><p>Menyatukan geometri bola Bloch (Bab 7) dan aturan Born (Bab 9) sebagai aplikasi rekonstruksi keadaan.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa mengetahui $P(0)$ dan $P(+)$ saja sudah cukup menentukan ket dua tingkat; masih terdapat ambiguitas tanda $\pm r_y$ (konjugasi fase) yang memerlukan basis $Y$.</p>
  </details>
  <details>
  <summary><h3>E. Himpunan overcomplete sebagai perbandingan konseptual</h3></summary>
  <p><strong>Catatan:</strong> Memberi wawasan singkat bahwa relasi ketuntasan terkadang tetap dapat dibangun oleh himpunan tak ortogonal yang jumlah vektornya berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi relasi ketuntasan bagi himpunan tiga ket simetris (Mercedes-Benz frame) di $\mathbb{C}^2$ dan membedakannya dari basis ortonormal.</p>
  <h4>Poin bahasan</h4><p>Definisi tiga vektor simetris $120^\circ$ di ekuator bola Bloch (atau bidang riil 2D): $|v_k\rangle = \cos(2\pi k/3)|0\rangle + \sin(2\pi k/3)|1\rangle$ ($k=0,1,2$); bukti $\frac{2}{3}\sum_{k=0}^2 |v_k\rangle\langle v_k| = \hat{I}$; hilangnya keunikan ekspansi; pengantar singkat ketuntasan keadaan koheren $\frac{1}{\pi}\int |\alpha\rangle\langle\alpha|\,d^2\alpha = \hat{I}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga vektor bingkai $\{|v_0\rangle, |v_1\rangle, |v_2\rangle\}$; faktor bobot $2/3$ agar jumlah proyektor sama dengan $\hat{I}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi matriks: jumlahkan tiga matriks proyektor $|v_k\rangle\langle v_k|$ dengan sudut $\theta_k = 0, 2\pi/3, 4\pi/3$ memakai $\sum \cos^2\theta_k = 3/2$, $\sum \sin^2\theta_k = 3/2$, dan $\sum \cos\theta_k\sin\theta_k = 0$. Kalikan $2/3$ untuk memperoleh tepat $\hat{I}$ (Cohen-Tannoudji dkk., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $k=0,1,2$, $|v_0\rangle=(1,0)^T$, $|v_1\rangle=(-1/2, \sqrt{3}/2)^T$, $|v_2\rangle=(-1/2, -\sqrt{3}/2)^T$. Elemen diagonal atas jumlah proyektornya $1 + 1/4 + 1/4 = 3/2$. Dikalikan $2/3$ menghasilkan $1$. Latihan: Hitung elemen off-diagonal jumlah ketiga proyektor tersebut dan buktikan bernilai tepat $0$.</p>
  <h4>Batas Cakupan</h4><p>Teori frame umum dan pengukuran POVM tidak dikembangkan lebih jauh di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dengan memperluas cakrawala pembaca bahwa ketuntasan lebih luas dari sekadar basis ortonormal, sebelum beralih ke sistem majemuk di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ekspansi koefisien pada himpunan overcomplete bersifat unik atau bebas dari faktor skala penyeimbang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Produk Tensor, Superposisi Multi-Partikel, dan Keadaan Terketerikatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan konstruksi produk tensor $\mathcal{H}_A \otimes \mathcal{H}_B$ untuk menggabungkan dua ruang Hilbert sistem berbeda, memperlihatkan ledakan dimensi eksponensial, serta membedakan keadaan terpisah (separable) dari keadaan terketerikatan (entangled).</p>
  <details>
  <summary><h3>A. Konstruksi produk tensor dan pertumbuhan dimensi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara membentuk ruang keadaan gabungan untuk dua sistem kuantum beserta dimensi dan basis ortonormalnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun basis ortonormal dari $\mathbb{C}^2 \otimes \mathbb{C}^2$ serta menghitung dimensi ruang Hilbert untuk $N$ sistem dua tingkat.</p>
  <h4>Poin bahasan</h4><p>Definisi produk tensor $\mathcal{H}_{AB} = \mathcal{H}_A \otimes \mathcal{H}_B$; basis tergabung $\{|a_i\rangle \otimes |b_j\rangle\}$ (disingkat $|a_i, b_j\rangle$ atau $|a_i b_j\rangle$); aturan perkalian dimensi $\dim(\mathcal{H}_A \otimes \mathcal{H}_B) = (\dim\mathcal{H}_A)(\dim\mathcal{H}_B)$; pertumbuhan eksponensial $2^N$ untuk $N$ sistem dua tingkat (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>Produk tensor $\otimes$; ket gabungan $|a_i\rangle \otimes |b_j\rangle$; dimensi gabungan $d_A \cdot d_B$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan basis dan hasil kali dalam: (1) pasangkan setiap anggota basis $A$ dengan setiap anggota basis $B$; (2) gunakan definisi hasil kali dalam $(\langle a_1|\langle b_1|)(|a_2\rangle|b_2\rangle) = \langle a_1|a_2\rangle\langle b_1|b_2\rangle$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk dua sistem dua tingkat ($d_A = d_B = 2$), ruang gabungannya berdimensi $2 \times 2 = 4$ dengan basis $\{|00\rangle, |01\rangle, |10\rangle, |11\rangle\}$. Untuk $N = 10$ sistem dua tingkat, dimensinya melonjak menjadi $2^{10} = 1024$. Latihan: Tentukan dimensi ruang Hilbert bagi sistem gabungan satu partikel tiga tingkat dan dua partikel dua tingkat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konstruksi simetris/antisimetris partikel identik (boson dan fermion) karena hal tersebut menjadi inti Buku 31.</p>
  <h4>Keterkaitan</h4><p>Mengkontraskan produk tensor dengan jumlah langsung $U \oplus W$ yang pernah diperkenalkan di Subbab 2.D.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan dimensi ruang gabungan ($2 + 2 = 4$ kebetulan sama, tetapi untuk $3$ qubit bukan $2+2+2=6$ melainkan $2^3 = 8$).</p>
  </details>
  <details>
  <summary><h3>B. Keadaan produk (terpisah) vs keadaan terketerikatan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan keadaan yang masih dapat difaktorkan menjadi masing-masing subsistem dari keadaan superposisi gabungan yang mustahil difaktorkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji secara aljabar menggunakan determinan koefisien apakah sebuah ket murni di $\mathbb{C}^2 \otimes \mathbb{C}^2$ bersifat terpisah atau terketerikatan.</p>
  <h4>Poin bahasan</h4><p>Keadaan terpisah (separable/product): $|\psi\rangle = |\alpha\rangle_A \otimes |\beta\rangle_B$; keadaan terketerikatan (entangled): tidak ada $|\alpha\rangle_A, |\beta\rangle_B$ yang dapat memfaktorkannya; uji determinan $2 \times 2$ untuk $|\psi\rangle = c_{00}|00\rangle + c_{01}|01\rangle + c_{10}|10\rangle + c_{11}|11\rangle$: terpisah jika dan hanya jika $c_{00}c_{11} - c_{01}c_{10} = 0$ (Griffiths &amp; Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks koefisien $C = \begin{pmatrix}c_{00}&c_{01}\\c_{10}&c_{11}\end{pmatrix}$; determinan $\det(C) = c_{00}c_{11} - c_{01}c_{10}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji keterpisahan pada $\mathbb{C}^2 \otimes \mathbb{C}^2$: (1) susun keempat amplitudo menjadi matriks $C$ berukuran $2 \times 2$; (2) hitung $\det(C) = c_{00}c_{11} - c_{01}c_{10}$; (3) bila $\det(C) = 0$, faktorkan $|\psi\rangle$ ke bentuk $|\alpha\rangle|\beta\rangle$; (4) bila $\det(C) \neq 0$, nyatakan terketerikatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji $|\psi_1\rangle = \frac{1}{2}(|00\rangle + |01\rangle + |10\rangle + |11\rangle)$. Diperoleh $\det(C) = \frac{1}{4}(1\cdot 1 - 1\cdot 1) = 0$, sehingga terpisah: $|\psi_1\rangle = |+\rangle_A |+\rangle_B$. Sebaliknya, $|\Phi^+\rangle = \frac{1}{\sqrt{2}}(|00\rangle + |11\rangle)$ memberi $\det(C) = \frac{1}{2}(1\cdot 1 - 0) = \frac{1}{2} \neq 0$, sehingga terketerikatan. Latihan: Uji apakah $|\psi_2\rangle = \frac{1}{2}(|00\rangle - |01\rangle + |10\rangle + |11\rangle)$ terpisah atau terketerikatan.</p>
  <h4>Batas Cakupan</h4><p>Kriteria keterpisahan umum untuk keadaan campuran (PPT/Peres-Horodecki) dan ukuran entropi keterikatan penuh berada di cabang Informasi Kuantum.</p>
  <h4>Keterkaitan</h4><p>Menggunakan struktur produk tensor Subbab 17.A untuk memperlihatkan konsekuensi paling khas superposisi multi-partikel.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap superposisi yang melibatkan lebih dari satu suku basis (seperti $|00\rangle + |01\rangle + |10\rangle + |11\rangle$) pasti merupakan keadaan terketerikatan.</p>
  </details>
  <details>
  <summary><h3>C. Keempat keadaan Bell sebagai basis ortonormal terketerikatan</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan basis Bell di $\mathbb{C}^2 \otimes \mathbb{C}^2$ dan membuktikan sifat ortonormal serta relasi ketuntasannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan keempat keadaan Bell, memverifikasi ortonormalitas antar pasangan, dan mengekspansi ket komputasi $|00\rangle, |01\rangle, |10\rangle, |11\rangle$ dalam basis Bell.</p>
  <h4>Poin bahasan</h4><p>Definisi $|\Phi^\pm\rangle = \frac{1}{\sqrt{2}}(|00\rangle \pm |11\rangle)$ dan $|\Psi^\pm\rangle = \frac{1}{\sqrt{2}}(|01\rangle \pm |10\rangle)$; keempatnya saling ortonormal dan membentuk basis lengkap di $\mathbb{C}^4$; seluruhnya memiliki $|\det(C)| = 1/2$ (keterikatan maksimal) (Cohen-Tannoudji dkk., 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>Basis Bell $\{|\Phi^+\rangle, |\Phi^-\rangle, |\Psi^+\rangle, |\Psi^-\rangle\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah inversi basis: jumlah/kurangkan pasangan $|\Phi^\pm\rangle$ dan $|\Psi^\pm\rangle$ untuk memperoleh $|00\rangle = \frac{1}{\sqrt{2}}(|\Phi^+\rangle + |\Phi^-\rangle)$, $|11\rangle = \frac{1}{\sqrt{2}}(|\Phi^+\rangle - |\Phi^-\rangle)$, $|01\rangle = \frac{1}{\sqrt{2}}(|\Psi^+\rangle + |\Psi^-\rangle)$, dan $|10\rangle = \frac{1}{\sqrt{2}}(|\Psi^+\rangle - |\Psi^-\rangle)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Periksa ortogonalitas $\langle\Phi^+|\Phi^-\rangle = \frac{1}{2}(\langle 00|00\rangle - \langle 11|11\rangle) = \frac{1}{2}(1-1) = 0$. Ekspansi ket $|\chi\rangle = |00\rangle$ dalam basis Bell memberi probabilitas $1/2$ untuk $|\Phi^+\rangle$ dan $1/2$ untuk $|\Phi^-\rangle$. Latihan: Tunjukkan bahwa $|\Psi^-\rangle$ tetap bernilai $-|\Psi^-\rangle$ (hanya berubah fase global) apabila kedua basis lokal ditukar $|0\rangle \leftrightarrow |1\rangle$.</p>
  <h4>Batas Cakupan</h4><p>Penerapan basis Bell dalam protokol teleportasi kuantum atau pengujian ketidaksetaraan CHSH dibahas pada rumpun Informasi Kuantum dan Fondasi Kuantum.</p>
  <h4>Keterkaitan</h4><p>Menyatukan konsep basis ortonormal Bab 6 dengan keadaan terketerikatan Subbab 17.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap keadaan $|\Phi^+\rangle$ hanya berubah tanda ketika diukur pada basis $X$ lokal; pada kenyataannya $|\Phi^+\rangle = \frac{1}{\sqrt{2}}(|++\rangle + |--\rangle)$ tetap memiliki korelasi sempurna.</p>
  </details>
  <details>
  <summary><h3>D. Produk tensor fungsi gelombang dua partikel di $L^2(\mathbb{R}^2)$</h3></summary>
  <p><strong>Catatan:</strong> Memperluas gagasan produk tensor ke koordinat kontinu dua partikel 1D untuk membangun $\psi(x_1, x_2)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan fungsi gelombang dua partikel terpisah $\psi_A(x_1)\psi_B(x_2)$ dari fungsi gelombang terkorelasikan yang tak dapat difaktorkan.</p>
  <h4>Poin bahasan</h4><p>Keadaan $|\psi\rangle = \iint \psi(x_1, x_2)|x_1\rangle|x_2\rangle\,dx_1\,dx_2$; syarat normalisasi $\iint |\psi(x_1, x_2)|^2\,dx_1\,dx_2 = 1$; contoh keadaan produk Gaussian vs keadaan terkorelasi yang bergantung pada jarak relatif $(x_1 - x_2)$ dan pusat massa $(x_1 + x_2)/2$ (Griffiths &amp; Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinat dua partikel $x_1, x_2 \in \mathbb{R}$; dimensi $[\psi(x_1, x_2)] = \text{L}^{-1}$; relasi ketuntasan $\iint |x_1, x_2\rangle\langle x_1, x_2|\,dx_1\,dx_2 = \hat{I}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji keterpisahan kontinu sederhana: suatu fungsi tak nol $\psi(x_1, x_2)$ dapat difaktorkan menjadi $f(x_1)g(x_2)$ apabila rasio $\psi(x_1, x_2)/\psi(x_1, x_2')$ tidak bergantung pada $x_1$ (bila penyebut tak nol).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tinjau $\psi(x_1, x_2) = A e^{-(x_1^2 + x_2^2)/2}$. Rasio $\psi(x_1, x_2)/\psi(x_1, 0) = e^{-x_2^2/2}$ bebas dari $x_1$, sehingga terpisah dengan $A = 1/\sqrt{\pi}$. Sebaliknya, $\phi(x_1, x_2) = B e^{-(x_1^2 + x_2^2 + x_1 x_2)/2}$ memiliki suku silang $x_1 x_2$ sehingga tak terpisah (terketerikatan posisi). Latihan: Hitung konstanta normalisasi $A$ untuk $\psi(x_1, x_2) = A e^{-(x_1^2 + 4x_2^2)}$ pada $\mathbb{R}^2$.</p>
  <h4>Batas Cakupan</h4><p>Simetrisasi fungsi gelombang untuk fermion/boson identik disimpan secara penuh untuk Buku 31.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ruang $L^2$ Bab 12 dengan struktur produk tensor Subbab 17.A.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan dimensi fungsi gelombang dua partikel 1D ($\text{L}^{-1}$) dengan satu partikel 1D ($\text{L}^{-1/2}$).</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran lokal parsial pada keadaan terketerikatan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan proyektor lokal $\hat{P}_A \otimes \hat{I}_B$ untuk melihat bagaimana pengukuran pada satu subsistem memengaruhi keadaan subsistem pasangan secara instan dalam prediksi korelasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung probabilitas hasil ukur pada subsistem $A$ saja serta keadaan pasca-pengukuran sistem $AB$ menggunakan proyektor $\hat{P}_A \otimes \hat{I}_B$.</p>
  <h4>Poin bahasan</h4><p>Konstruksi proyektor lokal $\hat{M}_0 = |0\rangle\langle 0|_A \otimes \hat{I}_B$; penerapan aturan Born $P_A(0) = \langle\psi|\hat{M}_0|\psi\rangle$; keadaan pasca-pengukuran ternormalisasi $|\psi'\rangle = \hat{M}_0|\psi\rangle / \sqrt{P_A(0)}$; catatan tegas bahwa korelasi statistik ini tidak memungkinkan pengiriman pesan lebih cepat dari cahaya (no-signaling).</p>
  <h4>Definisi &amp; notasi</h4><p>Operator identitas lokal $\hat{I}_B$; proyektor lokal $\hat{P}_a \otimes \hat{I}_B$; probabilitas marginal $P_A(a)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) tulis $|\psi\rangle$ dalam basis $\{|a_i\rangle_A |b_j\rangle_B\}$; (2) pertahankan hanya suku dengan $a_i = a$ yang sesuai hasil detektor $A$; (3) jumlahkan kuadrat modulus suku-suku tersebut untuk memperoleh $P_A(a)$; (4) bagi vektor sisa dengan $\sqrt{P_A(a)}$ (Sakurai &amp; Napolitano, 2021).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan $|\psi\rangle = \frac{1}{\sqrt{3}}|00\rangle + \sqrt{\frac{2}{3}}|11\rangle$. Pengukuran basis $Z$ pada partikel $A$ memberi $P_A(0) = 1/3$ (pasca-ukur menjadi $|00\rangle$) dan $P_A(1) = 2/3$ (pasca-ukur menjadi $|11\rangle$). Latihan: Hitung probabilitas $P_A(+)$ jika partikel $A$ diukur di basis $X$, lalu tentukan ket pasca-pengukuran partikel $B$ saat $A$ mendapat hasil $|+\rangle$.</p>
  <h4>Batas Cakupan</h4><p>Diskusi mendalam non-lokalitas EPR dan pelanggaran pertidaksamaan Bell diserahkan ke rumpun Fondasi dan Interpretasi Kuantum.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dengan memadukan proyektor Bab 10, aturan Born Bab 9, dan produk tensor.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pengukuran lokal pada partikel $A$ saja dapat dipakai sebagai telegraf superluminal ke pengamat $B$ tanpa komunikasi klasik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Formalisme Ruang Hilbert dan Jembatan ke Dinamika Kuantum</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh struktur statis ruang Hilbert Buku 25 menjadi satu panduan kerja terpadu, mengulas studi kasus ringkas lintas basis, serta meletakkan jembatan mulus menuju operator, komutator, dan persamaan Schrödinger di Buku 26.</p>
  <details>
  <summary><h3>A. Ringkasan aksioma statis ruang keadaan kuantum</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh definisi, aksioma, dan aturan hitung utama Buku 25 dalam satu kerangka ringkas yang siap dirujuk saat membaca buku-buku kuantum lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum lima pilar formalisme ruang keadaan kuantum dari prinsip superposisi hingga aturan Born dan relasi ketuntasan.</p>
  <h4>Poin bahasan</h4><p>Lima pilar statis: (1) ruang Hilbert kompleks terpisahkan $\mathcal{H}$ (ket $|\psi\rangle$, sinar $e^{i\alpha}|\psi\rangle$); (2) ruang dual bra $\langle\phi|$ dan hasil kali dalam seskuilinear; (3) ortogonalitas, normalisasi, dan Cauchy-Schwarz; (4) relasi ketuntasan diskrit/kontinu dan transformasi uniter antar basis; (5) aturan Born, proyeksi Lüders, dan produk tensor multi-partikel (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>Peta simbol baku: $|\psi\rangle$, $\langle\phi|$, $\langle\phi|\psi\rangle$, $\hat{P}_a$, $\hat{I}$, $\ell^2$, $L^2(\mathbb{R})$, $\mathcal{H}_A \otimes \mathcal{H}_B$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur audit satu masalah statis: (1) identifikasi ruang Hilbert dan dimensinya; (2) periksa normalisasi; (3) tetapkan basis ortonormal atau kontinu yang cocok; (4) terapkan ketuntasan untuk berpindah basis atau menghitung peluang Born.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh sintesis: Untuk ket $|\psi\rangle = \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)$, identifikasi ruang $\mathbb{C}^2$, norma $1$, ubah ke basis $X$ via Hadamard menjadi $(1, 0)^T$, dan simpulkan $P(+) = 1$. Latihan: Buat bagan alur satu halaman yang memetakan kapan memakai $\mathbb{C}^n$, $\ell^2$, $L^2(\mathbb{R})$, atau produk tensor.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang penurunan teknis bab-bab sebelumnya; hanya menyintesis keterkaitannya.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Bab 1–17 sebagai satu sistem formal yang utuh.</p>
  <h4>Kesalahan umum</h4><p>Menghafalkan rumus individual tanpa memahami apakah objek yang dihadapi berada di ruang diskrit, $\ell^2$, atau $L^2$.</p>
  </details>
  <details>
  <summary><h3>B. Daftar periksa verifikasi dimensional dan matematis</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan prosedur pemeriksaan cepat untuk menangkap kesalahan tanda konjugat, faktor fase, normalisasi, dan satuan dimensi sebelum memercayai hasil hitungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit suatu perhitungan bra-ket atau integral gelombang untuk menemukan kesalahan konjugasi, faktor $\hbar$, atau dimensi.</p>
  <h4>Poin bahasan</h4><p>Lima uji kewarasan (sanity check): (1) seluruh probabilitas riil di $[0, 1]$ dan berjumlah/berintegral $1$; (2) setiap perubahan basis uniter melestarikan norma; (3) satuan ket diskrit tak berdimensi, ket posisi $\text{L}^{-1/2}$, ket momentum $[p]^{-1/2}$; (4) konjugasi kompleks diterapkan di sisi bra; (5) fase relatif dipertahankan sepanjang ekspansi (Sakurai &amp; Napolitano, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Dimensi baku: $[\delta(x)] = \text{L}^{-1}$, $[\psi(x)] = \text{L}^{-1/2}$, $[\psi(\mathbf{r})] = \text{L}^{-3/2}$, $[\tilde{\psi}(p)] = [p]^{-1/2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit hitungan: (1) periksa dimensi kedua ruas; (2) uji kasus batas sederhana ($\theta=0$ atau $x_0=0$); (3) periksa batas jumlah probabilitas sama dengan $1$; (4) pastikan konjugasi diterapkan tepat sekali pada bra.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh audit: Seseorang menulis $\psi(x) = \frac{1}{\sqrt{2\pi}}e^{ipx/\hbar}$ sebagai fungsi gelombang ternormalisasi di $L^2(\mathbb{R})$ dan $\langle\phi|\psi\rangle = \int \phi(x)\psi^*(x)\,dx$. Dua kesalahan terdeteksi: gelombang datar bukan anggota $L^2$ (dimensi dan normalisasi keliru), dan konjugasi kompleks tertukar ke sisi kanan. Latihan: Temukan minimal dua kesalahan pada rumus $\sum_n |n\rangle\langle n| = \int |x\rangle\langle x|\,dx = \delta(x-x')$.</p>
  <h4>Batas Cakupan</h4><p>Daftar periksa hanya berlaku untuk besaran ruang keadaan statis; audit satuan energi dan waktu pada evolusi Schrödinger disajikan di Buku 26.</p>
  <h4>Keterkaitan</h4><p>Menerapkan pelajaran dari seluruh subbab 'Kesalahan umum' di Bab 1–17 menjadi satu alat kerja praktis.</p>
  <h4>Kesalahan umum</h4><p>Langsung menerima hasil integral kompleks bernilai negatif atau melebihi $1$ sebagai probabilitas tanpa menjalankan uji kewarasan.</p>
  </details>
  <details>
  <summary><h3>C. Studi kasus terpadu: paket gelombang pada dua celah ideal</h3></summary>
  <p><strong>Catatan:</strong> Memadukan konsep superposisi, normalisasi $L^2$, kernel Fourier, dan aturan Born dalam satu studi kasus klasik-kuantum terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung distribusi posisi dan momentum sebuah paket gelombang ganda simetris secara analitik dari superposisi dua Gaussian.</p>
  <h4>Poin bahasan</h4><p>Konstruksi keadaan superposisi dua paket Gaussian terpisah sejauh $2d$: $\psi(x) = N[\psi_+(x) + e^{i\delta}\psi_-(x)]$; perhitungan konstanta normalisasi $N$ yang memperhitungkan suku tumpang tindih $\text{Re}(e^{i\delta}\langle\psi_+|\psi_-\rangle)$; transformasi Fourier menuju ruang momentum $\tilde{\psi}(p)$ yang memunculkan pola interferensi $\cos(pd/\hbar + \delta/2)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak pisah pusat $2d$ (m); lebar tiap paket $\sigma_x$ (m); fase relatif $\delta$ (rad); faktor tumpang tindih $e^{-d^2/(2\sigma_x^2)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung $\langle\psi_+|\psi_-\rangle = e^{-d^2/(2\sigma_x^2)}$; (2) peroleh $N = [2 + 2e^{-d^2/(2\sigma_x^2)}\cos\delta]^{-1/2}$; (3) terapkan sifat pergeseran Fourier Subbab 14.E untuk mendapat $|\tilde{\psi}(p)|^2$ (Cohen-Tannoudji dkk., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $d \gg \sigma_x$ (dua celah terpisah jauh), tumpang tindih di ruang posisi mendekati $0$ sehingga $N \approx 1/\sqrt{2}$. Namun di ruang momentum, distribusi menjadi $|\tilde{\psi}(p)|^2 \propto e^{-2\sigma_x^2 p^2/\hbar^2}\cos^2(pd/\hbar + \delta/2)$: muncul rumbai interferensi tajam dengan jarak puncak $\Delta p = \pi\hbar/d$. Latihan: Tentukan nilai konstanta normalisasi $N$ eksak bila $d = \sigma_x$ dan $\delta = \pi$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada momen tepat sesaat setelah melewati celah; penyebaran paket gelombang terhadap waktu $t &gt; 0$ memerlukan operator evolusi di Buku 26–27.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan seluruh kompetensi utama dari Bab 1 (interferensi), Bab 12 ($L^2$), dan Bab 14 (Fourier).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku tumpang tindih $\langle\psi_+|\psi_-\rangle$ dalam normalisasi ketika jarak antar paket $d$ sebanding dengan lebar $\sigma_x$.</p>
  </details>
  <details>
  <summary><h3>D. Jembatan menuju Buku 26: operator Hermitean dan persamaan Schrödinger</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara terukur bagaimana seluruh fondasi statis Buku 25 langsung dimanfaatkan sebagai bahasa utama di Buku 26.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan setiap objek statis Buku 25 (ket, ketuntasan, basis) ke pasangan dinamisnya di Buku 26 (operator Hermitean, komutator, evolusi waktu).</p>
  <h4>Poin bahasan</h4><p>Pengantar ringkas tiga langkah lanjutan di Buku 26: (1) mengganti label basis diskrit/kontinu menjadi eigenket operator Hermitean $\hat{A}|a\rangle = a|a\rangle$; (2) menyatakan rata-rata Bab 9 sebagai nilai harapan $\langle\psi|\hat{A}|\psi\rangle$; (3) memperkenalkan dinamika waktu $|\psi(t)\rangle = \hat{U}(t)|\psi(0)\rangle$ melalui persamaan Schrödinger bergantung waktu $i\hbar\frac{d}{dt}|\psi(t)\rangle = \hat{H}|\psi(t)\rangle$.</p>
  <h4>Definisi &amp; notasi</h4><p>Operator Hermitean $\hat{A} = \hat{A}^\dagger$; operator evolusi uniter $\hat{U}(t)$; Hamiltonian $\hat{H}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist kesiapan masuk Buku 26: pastikan pembaca lancar mengubah ket ke bra, menyisipkan $\sum_n |n\rangle\langle n| = \hat{I}$ atau $\int |x\rangle\langle x|\,dx = \hat{I}$, dan mengonversi representasi posisi-momentum via Fourier (Sakurai &amp; Napolitano, 2021).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh transisi: Pada Buku 25 kita menulis $\bar{a} = \sum_k a_k |\langle a_k|\psi\rangle|^2$. Di Buku 26, dengan mendefinisikan $\hat{A} = \sum_k a_k |a_k\rangle\langle a_k|$ (dekomposisi spektral memakai proyektor Bab 10), rumus yang sama berubah padat menjadi $\langle\psi|\hat{A}|\psi\rangle$. Latihan: Tunjukkan bahwa apabila $|\psi(t)\rangle = \hat{U}(t)|\psi(0)\rangle$ dengan $\hat{U}^\dagger\hat{U} = \hat{I}$, maka norma $\langle\psi(t)|\psi(t)\rangle$ selalu lestari sepanjang waktu.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai pratinjau transisi; bukti sifat Hermitean, aljabar komutator $[\hat{x},\hat{p}] = i\hbar$, dan penyelesaian persamaan Schrödinger tetap menjadi domain Buku 26–27.</p>
  <h4>Keterkaitan</h4><p>Menjaga kesinambungan bersih antar buku di rumpun Prinsip dan Postulat Mekanika Kuantum.</p>
  <h4>Kesalahan umum</h4><p>Mencampur persamaan evolusi waktu secara tidak perlu pada permasalahan basis statis.</p>
  </details>
  <details>
  <summary><h3>E. Peta lanjutan menuju Buku 27–31 dan rujukan analisis fungsional</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan peta belajar terarah setelah Buku 25 agar pembaca tahu secara persis di buku mana setiap topik lanjutan akan diselesaikan secara mendalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencocokkan kebutuhan lanjutan (solusi sumur, atom hidrogen, momentum sudut, ketidakpastian, spin, atau teorema fungsional) ke buku tujuan yang tepat.</p>
  <h4>Poin bahasan</h4><p>Pemetaan ringkas: Buku 27 (persamaan Schrödinger bergantung vs tak bergantung waktu, partikel dalam kotak); Buku 28 (atom hidrogen, polinomial Laguerre, harmonik bola); Buku 29 (momentum sudut kuantum, koefisien Clebsch-Gordan); Buku 30 (prinsip ketidakpastian Heisenberg/Robertson dari Cauchy-Schwarz); Buku 31 (spin-1/2, matriks Pauli, Fermi-Dirac, Bose-Einstein); Bidang 01 Matematika (analisis fungsional formal, teorema spektral, distribusi Schwartz).</p>
  <h4>Definisi &amp; notasi</h4><p>Peta ketergantungan: Buku 24 $\to$ Buku 25 $\to$ Buku 26 $\to$ Buku 27–31.</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan pemilihan rujukan lanjutan: untuk latihan formal Dirac dan spin-1/2 gunakan Sakurai &amp; Napolitano (2021); untuk alur aksiomatik berjenjang gunakan Shankar (1994); untuk aplikasi gelombang $L^2$ dasar gunakan Griffiths &amp; Schroeter (2018); untuk pelengkap komprehensif gunakan Cohen-Tannoudji dkk. (2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pemilihan bacaan: Jika ingin membuktikan ketidakpastian Robertson $\Delta A\,\Delta B \ge \frac{1}{2}|\langle[\hat{A},\hat{B}]\rangle|$, gunakan bukti Cauchy-Schwarz dari Subbab 5.C lalu lanjutkan ke Buku 30. Jika ingin memahami mengapa operator tak terbatas seperti posisi memiliki domain rapat tetapi bukan seluruh $L^2$, rujuk buku Analisis Fungsional di Bidang 01 Matematika. Latihan: Tentukan minimal dua prasyarat dari Buku 25 yang akan langsung dipakai pada masing-masing Buku 27, 29, dan 31.</p>
  <h4>Batas Cakupan</h4><p>Subbab penutup pemetaan buku; tidak memperkenalkan teorema atau soal fisika kuantum baru.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 18 bab Buku 25 secara tuntas dan terhubung ke seluruh cabang Fisika Kuantum.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan prasyarat formalisme ruang Hilbert sebelum memasuki topik momentum sudut abstrak atau mekanika kuantum relativistik.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li><strong>Sakurai, J. J., &amp; Napolitano, J. (2021).</strong> <em>Modern Quantum Mechanics</em> (ed. ke-3). Cambridge University Press. ISBN 978-1-108-47322-4. DOI: 10.1017/9781108587280. (Rujukan utama eksperimen Stern-Gerlach berurutan, notasi Dirac bra-ket, korespondensi dual, perubahan basis uniter, proyektor, delta Dirac, dan representasi posisi-momentum.)</li>
  <li><strong>Shankar, R. (1994).</strong> <em>Principles of Quantum Mechanics</em> (ed. ke-2). Springer. ISBN 978-0-306-44790-7. (Rujukan utama aksioma ruang vektor kompleks, ruang dual, algoritma Gram-Schmidt, ketuntasan, ruang barisan $\ell^2$, pertidaksamaan Bessel, dan produk tensor.)</li>
  <li><strong>Griffiths, D. J., &amp; Schroeter, D. F. (2018).</strong> <em>Introduction to Quantum Mechanics</em> (ed. ke-3). Cambridge University Press. ISBN 978-1-107-18963-8. DOI: 10.1017/9781316995433. (Rujukan utama ruang fungsi $L^2$, normalisasi fungsi gelombang, aturan Born, basis sinus pada $[0, L]$, dan identitas Parseval-Plancherel.)</li>
  <li><strong>Cohen-Tannoudji, C., Diu, B., &amp; Laloë, F. (2019).</strong> <em>Quantum Mechanics, Volume 1: Basic Concepts, Tools, and Applications</em> (ed. ke-2). John Wiley &amp; Sons. ISBN 978-3-527-34553-3. (Rujukan utama interferensi amplitudo, bola Bloch, keadaan koheren, proyektor subruang, basis Bell, dan studi kasus paket gelombang.)</li>
</ol>

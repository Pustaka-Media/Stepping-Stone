<h1>Radiometrik Dating: Carbon-14, U-Pb, dan K-Ar</h1>

<h2>Daftar Bab Buku 37</h2>

<p><strong>Batas Cakupan:</strong> C-14 dating (5730 tahun); U-Pb dan Pb-Pb dating zircon; K-Ar dan Ar-Ar; AMS (accelerator mass spectrometry). TIDAK membahas geologi detail (di luar 12 bidang: bidang 09 ILMU LINGKUNGAN). Fokus buku berada pada fisika peluruhan, konstanta nuklir, instrumentasi pengukuran isotop, koreksi fraksinasi/latar, dan evaluasi ketidakpastian kuantitatif.</p>

<p><strong>Catatan Umum:</strong> Blueprint ini mencakup 21 bab dan 107 subbab dengan Brief 8 label lengkap pada setiap subbab, seluruh perhitungan numerik telah diverifikasi dengan Python, dan seluruh rujukan primer berasal dari literatur otoritatif terverifikasi.</p>

<details>
<summary><h2>Bab 1: Fondasi Fisika Jam Radiometrik dan Sistem Tertutup</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan hukum peluruhan eksponensial, parameter konstanta peluruhan, rasio induk-anak, dan asumsi fisik sistem tertutup sebagai landasan kuantitatif semua kronometer nuklir.</p>
  <details>
  <summary><h3>A. Hukum Peluruhan Eksponensial sebagai Jam Nuklir</h3></summary>
  <p><strong>Catatan:</strong> Penurunan hukum $N(t)=N_0 e^{-\lambda t}$ dan akumulasi nuklida anak $D^*(t)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan umur radiometrik dasar dari persamaan laju peluruhan nuklir.</p>
  <h4>Poin bahasan</h4><p>Laju peluruhan acak; konstanta peluruhan $\lambda$; waktu paruh $T_{1/2}$ dan umur rata-rata $\tau$; hubungan $D^*(t)=N(t)(e^{\lambda t}-1)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$N(t)$ jumlah inti induk; $D^*(t)$ inti anak radiogenik; $D_0$ inti anak awal; satuan $\lambda$ dalam $\text{a}^{-1}$ atau $\text{s}^{-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasi $dN/dt = -\lambda N$ menghasilkan $N(t)=N_0 e^{-\lambda t}$; substitusi $N_0=N+D^*$ memberi $t=(1/\lambda)\ln(1+D^*/N)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $D^*/N=0{,}10$ dan $\lambda=1{,}55125\times 10^{-10}\,\text{a}^{-1}$ ($^{238}\text{U}$), maka $t=614{,}4\,\text{Ma}$. Latihan: hitung $t$ saat $D^*/N=1{,}00$.</p>
  <h4>Batas Cakupan</h4><p>Membahas kinetika peluruhan ideal; penentuan konstanta cabang dibahas di Bab 12 dan rantai berantai di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar matematis untuk Bab 2–15 di seluruh buku.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan $N_0$ dengan $N(t)$ sehingga umur terlalu pendek pada sistem berumur panjang. (Steiger & Jäger, 1977)</p>
  </details>

  <details>
  <summary><h3>B. Persamaan Isochron dan Eliminasi Anak Awal</h3></summary>
  <p><strong>Catatan:</strong> Strategi normalisasi terhadap isotop stabil non-radiogenik $D_s$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan garis isochron untuk memisahkan komponen anak awal $D_0$ dari komponen radiogenik.</p>
  <h4>Poin bahasan</h4><p>Pembagian dengan isotop referensi stabil $D_s$; kemiringan $m=e^{\lambda t}-1$; intersep $(D/D_s)_0$; persyaratan ko-genetik dan homogenitas awal.</p>
  <h4>Definisi &amp; notasi</h4><p>$D_s$ isotop stabil (misalnya $^{204}\text{Pb}$ atau $^{36}\text{Ar}$); $m$ gradien garis; $\text{MSWD}$ sebagai indikator sebaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari $D=D_0+N(e^{\lambda t}-1)$, bagi dengan $D_s$ diperoleh $D/D_s=(D_0/D_s)+(N/D_s)(e^{\lambda t}-1)$. Regresi bobot dua sumbu menghasilkan $t$ dan intersep.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga sampel dengan $(N/D_s, D/D_s)=(1,0{,}71),(3,0{,}75),(5,0{,}79)$ memberi $m=0{,}020$ dan intersep $0{,}69$. Latihan: tentukan $t$ bila $\lambda=10^{-10}\,\text{a}^{-1}$.</p>
  <h4>Batas Cakupan</h4><p>Prinsip matematis umum; aplikasi spesifik isochron $^{40}\text{Ar}/^{39}\text{Ar}$ dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Melandasi analisis kontaminasi $^{204}\text{Pb}$ (Bab 9) dan $^{40}\text{Ar}$ atmosfer (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Memakai regresi kuadrat terkecil biasa tanpa memperhatikan kesalahan di sumbu $N/D_s$. (Steiger & Jäger, 1977)</p>
  </details>

  <details>
  <summary><h3>C. Syarat Sistem Tertutup dan Suhu Penutupan</h3></summary>
  <p><strong>Catatan:</strong> Konsep difusi termal isotop anak dan definisi suhu penutupan Dodson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara fisik kapan jam radiometrik mulai mencatat waktu tanpa pertukaran massa.</p>
  <h4>Poin bahasan</h4><p>Difusi Arrhenius $D(T)=D_0 e^{-E_a/RT}$; laju pendinginan $dT/dt$; suhu penutupan $T_c$; perbedaan antara umur kristalisasi dan umur pendinginan.</p>
  <h4>Definisi &amp; notasi</h4><p>$E_a$ energi aktivasi difusi; $D_0$ faktor frekuensi; $R$ konstanta gas; $T_c$ suhu penutupan (K atau $^\circ\text{C}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jam mulai menutup ketika laju pelolosan difusif jauh lebih kecil dari laju peluruhan atau pendinginan melewati $T_c$ yang bergantung pada ukuran butir $a$ dan faktor geometri $A$.</p>
  <h4>Contoh &amp; latihan</h4><p>Zirkon memiliki $T_c > 900\,^\circ\text{C}$ untuk sistem $\text{U}-\text{Pb}$, sedangkan biotit untuk $\text{K}-\text{Ar}$ sekitar $300\,^\circ\text{C}$. Latihan: bandingkan respons kedua mineral pada pendinginan lambat.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fisika difusi termal; tidak membahas stratigrafi atau sejarah tektonik regional.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat memahami kehilangan Pb (Bab 10) dan kehilangan Ar (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan semua umur radiometrik sebagai umur pembentukan batuan tanpa memeriksa $T_c$. (Schoene, 2014)</p>
  </details>

  <details>
  <summary><h3>D. Konstanta Peluruhan Konvensi Internasional</h3></summary>
  <p><strong>Catatan:</strong> Peran konvensi IUGS Steiger-Jäger (1977) dan pembaruan modern Jaffey (1971) serta Renne (2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi nilai standar $\lambda$ yang dipakai lintas laboratorium agar umur dapat dibandingkan.</p>
  <h4>Poin bahasan</h4><p>Perbandingan $\lambda_{238}$, $\lambda_{235}$, $\lambda_e$, dan $\lambda_\beta$; rasio alamiah $^{238}\text{U}/^{235}\text{U}$ ($137{,}88$ vs $137{,}818$); dampak ketidakpastian $\lambda$ pada akurasi absolut.</p>
  <h4>Definisi &amp; notasi</h4><p>$\lambda_{238}=1{,}55125\times 10^{-10}\,\text{a}^{-1}$; $\lambda_{235}=9{,}8485\times 10^{-10}\,\text{a}^{-1}$; $\lambda_{\text{tot}}(^{40}\text{K})=5{,}543\times 10^{-10}\,\text{a}^{-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu laporkan konstanta peluruhan yang digunakan bersama umur. Untuk perbandingan antar-sistem ($\text{U}-\text{Pb}$ vs $^{40}\text{Ar}/^{39}\text{Ar}$), pisahkan galat analitik internal dari galat sistematis $\lambda$.</p>
  <h4>Contoh &amp; latihan</h4><p>Perubahan rasio $^{238}\text{U}/^{235}\text{U}$ dari $137{,}88$ ke $137{,}818$ menggeser rasio $^{207}\text{Pb}^*/^{206}\text{Pb}^*$ pada $4567\,\text{Ma}$ dari $0{,}62490$ ke $0{,}62519$. Latihan: hitung selisih persennya.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan konvensi; detail optimasi $^{40}\text{K}$ dibahas pada Bab 12 dan Bab 14.</p>
  <h4>Keterkaitan</h4><p>Dipakai secara konsisten oleh seluruh contoh perhitungan di Bab 2–20.</p>
  <h4>Kesalahan umum</h4><p>Mencampur hasil dari publikasi lama dan baru yang memakai konstanta $\lambda$ berbeda tanpa kalibrasi ulang. (Jaffey et al., 1971; Steiger & Jäger, 1977)</p>
  </details>

  <details>
  <summary><h3>E. Rentang Dinamis dan Pemilihan Kronometer</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan jendela waktu efektif $^{14}\text{C}$, $^{40}\text{K}-^{40}\text{Ar}$, dan $\text{U}-\text{Pb}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kronometer nuklir yang tepat berdasarkan perkiraan umur, jenis sampel, dan batas deteksi.</p>
  <h4>Poin bahasan</h4><p>Aturan praktis $\sim 8-10\,T_{1/2}$ untuk peluruhan menuju nol ($^{14}\text{C}$); batas bawah akumulasi anak untuk sistem berumur panjang; komparasi matriks sampel (organik, zirkon, sanidin).</p>
  <h4>Definisi &amp; notasi</h4><p>$t_{\text{maks}}$ batas umur atas; $t_{\text{min}}$ batas umur bawah berdasarkan sensitivitas spektrometer massa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi tiga kriteria: (1) rasio $t/T_{1/2}$ berada di zona sensitif; (2) mineral/karbon tersedia dalam jumlah cukup; (3) $T_c$ sesuai peristiwa yang ingin ditentukan waktunya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk arang berusia $19{,}0\,\text{ka}$ ($F=0{,}10$), $^{14}\text{C}$ sangat ideal sedangkan $\text{U}-\text{Pb}$ belum menghasilkan Pb radiogenik terukur. Latihan: pilih metode untuk sampel $500\,\text{Ma}$ dan $3{,}0\,\text{ka}$.</p>
  <h4>Batas Cakupan</h4><p>Orientasi tingkat sistem; instrumen pencacahan dan AMS dibahas pada Bab 16–18.</p>
  <h4>Keterkaitan</h4><p>Menutup fondasi umum sebelum masuk ke bagian $^{14}\text{C}$ (Bab 2–6).</p>
  <h4>Kesalahan umum</h4><p>Memakai $^{14}\text{C}$ pada sampel organik berusia $>60\,\text{ka}$ yang sudah menyamai latar laboratorium. (Reimer et al., 2020)</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Fisika Produksi dan Keseimbangan Radiokarbon (C-14)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme nuklir pembentukan $^{14}\text{C}$ di atmosfer atas, keseimbangan reservoar, dan perbedaan mendasar antara waktu paruh Libby dan Cambridge.</p>
  <details>
  <summary><h3>A. Reaksi Nuklir Produksi $^{14}\text{C}$ oleh Sinar Kosmik</h3></summary>
  <p><strong>Catatan:</strong> Reaksi tangkapan neutron termal $^{14}\text{N}(n,p)^{14}\text{C}$ di stratosfer bawah dan troposfer atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan rantai fisik produksi $^{14}\text{C}$ mulai dari partikel sinar kosmik primer hingga pembentukan $^{14}\text{CO}_2$.</p>
  <h4>Poin bahasan</h4><p>Kaskade neutron sekunder; penampang lintang tangkapan $^{14}\text{N}(n,p)^{14}\text{C}$ ($\sim 1{,}83\,\text{barn}$ termal); oksidasi cepat $^{14}\text{C} \to {}^{14}\text{CO} \to {}^{14}\text{CO}_2$; laju produksi rata-rata global.</p>
  <h4>Definisi &amp; notasi</h4><p>$P$ laju produksi ($\text{atom}\,\text{cm}^{-2}\,\text{s}^{-1}$); $\sigma_{np}$ penampang lintang; $^{14}\text{C}/^{12}\text{C} \approx 1{,}18\times 10^{-12}$ modern.</p>
  <h4>Rumus &amp; prosedur</h4><p>Modulasi fluks sinar kosmik oleh aktivitas matahari dan medan geomagnetik mengubah $P(t)$, sehingga keseimbangan awal tidak konstan sepanjang waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $1{,}0\,\text{mg}$ karbon modern ($5{,}014\times 10^{19}$ atom C), jumlah atom $^{14}\text{C}$ adalah $5{,}916\times 10^7$ atom. Latihan: hitung jumlah atom setelah 2 waktu paruh Cambridge.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fisika produksi nuklir; dinamika siklus karbon atmosfer–laut detail tidak dibahas (ranah Ilmu Lingkungan).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan alasan fisik di balik perlunya kurva kalibrasi IntCal20 (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Menganggap fluks produksi $^{14}\text{C}$ konstan mutlak selama $50{,}000$ tahun terakhir. (Libby et al., 1949)</p>
  </details>

  <details>
  <summary><h3>B. Waktu Paruh Libby versus Waktu Paruh Cambridge</h3></summary>
  <p><strong>Catatan:</strong> Asal-usul konvensi $5568$ tahun (Libby) versus nilai fisis $5730$ tahun (Cambridge).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung umur radiokarbon konvensional dan membedakannya dari umur fisis sebelum kalibrasi.</p>
  <h4>Poin bahasan</h4><p>$\tau_{\text{Lib}}=8033$ tahun vs $\tau_{\text{Cam}}=8267$ tahun; alasan komunitas mempertahankan $T_{1/2}=5568$ tahun untuk konsistensi laporan $^14\text{C}$ BP; konversi faktor $1{,}029$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\lambda_{\text{Lib}}=1{,}2449\times 10^{-4}\,\text{a}^{-1}$; $\lambda_{\text{Cam}}=1{,}2097\times 10^{-4}\,\text{a}^{-1}$; $F$ fraksi modern ($F^{14}\text{C}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Umur konvensional: $t_{\text{conv}}=-8033\ln F$ (BP terhadap 1950); umur fisis: $t_{\text{true}}=-8266{,}6\ln F$. Selisih sistematis $+2{,}9\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $F=0{,}500$, $t_{\text{conv}}=5568\,\text{BP}$ dan $t_{\text{true}}=5730\,\text{tahun}$ (selisih $162\,\text{tahun}$). Pada $F=0{,}010$, selisih mencapai $1076\,\text{tahun}$. Latihan: hitung untuk $F=0{,}250$.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan teoritis dari $F$; efek bom nuklir dan Suess dibahas di Bab 3.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar persamaan koreksi fraksinasi di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan langsung umur konvensional BP dengan tahun kalender Masehi tanpa kalibrasi. (Libby et al., 1949; Reimer et al., 2020)</p>
  </details>

  <details>
  <summary><h3>C. Peluruhan Beta-Minus $^{14}\text{C}$ dan Spektrum Energi</h3></summary>
  <p><strong>Catatan:</strong> Transformasi nuklir $^{14}\text{C}\to{}^{14}\text{N}+e^-+\bar{\nu}_e$ dengan $Q=156{,}5\,\text{keV}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan rendahnya energi endpoint beta $^{14}\text{C}$ dengan tantangan pencacahan radiometrik klasik.</p>
  <h4>Poin bahasan</h4><p>Nilai $Q_\beta=156{,}5\,\text{keV}$; energi rata-rata elektron $\sim 49{,}5\,\text{keV}$; sifat transisi diperbolehkan (allowed) namun terhambat (alasan $T_{1/2}$ panjang); atenuasi diri dalam sampel padat.</p>
  <h4>Definisi &amp; notasi</h4><p>$E_{\text{maks}}$ energi maksimum elektron; $A=\lambda N$ aktivitas spesifik (Bq atau dpm/g C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $1{,}0\,\text{mg}$ karbon modern ($N_{14}=5{,}916\times 10^7$), aktivitasnya hanya $0{,}0002\,\text{Bq}$ ($0{,}014\,\text{dpm}$). Pencacahan $1000\,\text{s}$ dengan efisiensi $10\%$ memberi $<1$ cacahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan dengan $1\,\text{g}$ karbon modern yang memberi sekitar $13{,}6\,\text{dpm}$. Latihan: hitung massa karbon minimal agar mendapat $1000$ cacahan dalam $1000\,\text{s}$ pada efisiensi $50\%$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sifat peluruhan $^{14}\text{C}$; instrumen pencacahan gas/cair dibahas pada Bab 3.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan alasan fisik beralihnya laboratorium ke AMS (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan rendahnya energi beta sehingga sampel tebal menahan elektron sebelum mencapai detektor. (Libby et al., 1949)</p>
  </details>

  <details>
  <summary><h3>D. Definisi Fraksi Modern ($F^{14}\text{C}$), pMC, dan $\Delta^{14}\text{C}$</h3></summary>
  <p><strong>Catatan:</strong> Standar pelaporan internasional menggunakan oksalat NIST (OXI/OXII).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi data pengukuran mentah antara notasi $F^{14}\text{C}$, persen karbon modern (pMC), dan $\Delta^{14}\text{C}$.</p>
  <h4>Poin bahasan</h4><p>Standar acuan 1950 Masehi; definisi $F^{14}\text{C}=A_{SN}/A_{ON}$; hubungan $\text{pMC}=100\times F^{14}\text{C}$; koreksi peluruhan standar sejak 1950 untuk $\Delta^{14}\text{C}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$A_{SN}$ aktivitas sampel ternormalisasi $\delta^{13}\text{C}=-25\,\text{per mil}$; $A_{ON}$ aktivitas standar oksalat ternormalisasi $-19\,\text{per mil}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\Delta^{14}\text{C}=[F^{14}\text{C}\,e^{\lambda_{\text{Cam}}(1950-x)}-1]\times 1000\,\text{per mil}$, dengan $x$ tahun pengukuran atau pembentukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sampel dengan $F^{14}\text{C}=0{,}750$ setara dengan $75{,}0\,\text{pMC}$ dan umur konvensional $2311\,\text{BP}$. Latihan: hitung $F^{14}\text{C}$ dari umur konvensional $412\,\text{BP}$.</p>
  <h4>Batas Cakupan</h4><p>Standardisasi metrik laboratorium; mekanisme instrumen pengukur $\delta^{13}\text{C}$ di luar cakupan mendalam.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung sebagai masukan kurva kalibrasi Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai $A_{ON}$ tanpa mengoreksi peluruhan standar selama dekade penyimpanan. (Reimer et al., 2020)</p>
  </details>

  <details>
  <summary><h3>E. Efek Reservoar Laut dan Pertukaran Karbon Lokal</h3></summary>
  <p><strong>Catatan:</strong> Pengurangan rasio $^{14}\text{C}/^{12}\text{C}$ pada organisme laut dan perairan kaya karbonat tua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran umur semu akibat offset reservoar $\Delta R$.</p>
  <h4>Poin bahasan</h4><p>Umur reservoar laut permukaan global ($\sim 400\,\text{tahun}$); offset lokal $\Delta R$ akibat upwelling atau karbonat larut (efek air keras); pemisahan kurva IntCal20 dan Marine20.</p>
  <h4>Definisi &amp; notasi</h4><p>$R(t)$ selisih umur laut–atmosfer; $\Delta R$ deviasi lokal terhadap model laut global.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sampel campuran laut–darat dengan fraksi laut $f_m$, offset efektif diaproksimasi sebagai $f_m(R+\Delta R)$ sebelum kalibrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sampel kerang dengan umur konvensional $2400\,\text{BP}$ pada zona dengan offset $400\,\text{tahun}$ tampak lebih tua sekitar $400\,\text{tahun}$ dibanding kayu sejaman. Latihan: perkirakan umur atmosfer setara jika $f_m=0{,}5$.</p>
  <h4>Batas Cakupan</h4><p>Membahas koreksi fisik terhadap umur semu; ekologi laut dan kimia karbonat rinci tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Terkait erat dengan pemilihan kurva kalibrasi di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengkalibrasi tulang ikan laut atau kerang menggunakan kurva terestrial IntCal20. (Reimer et al., 2020)</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Metode Pencacahan Radiometrik Klasik (Gas & LSC)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik klasik pengukuran $^{14}\text{C}$ berbasis peluruhan beta menggunakan pencacah proporsional gas dan sintilasi cair (LSC) beserta pengendalian latar belakang.</p>
  <details>
  <summary><h3>A. Pencacah Proporsional Gas (GPC)</h3></summary>
  <p><strong>Catatan:</strong> Konversi karbon sampel menjadi gas $\text{CO}_2$, $\text{CH}_4$, atau $\text{C}_2\text{H}_2$ untuk pencacahan internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip kerja dan persyaratan kemurnian gas pada pencacah proporsional.</p>
  <h4>Poin bahasan</h4><p>Konstruksi anoda kawat halus dan katoda silinder; tegangan kerja daerah proporsional; efek gas elektronegatif ($\text{O}_2$, halida) yang menelan elektron primer.</p>
  <h4>Definisi &amp; notasi</h4><p>$G$ faktor penguatan gas; $V_p$ tegangan plateau; $R_b$ laju cacah latar (cpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktivitas bersih dihitung sebagai $A_{\text{net}} = (N_s/t_s) - (N_b/t_b)$ dengan ketidakpastian Poisson $\sigma = \sqrt{N_s/t_s^2 + N_b/t_b^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sampel memberi $25{,}0\,\text{cpm}$ dan latar $2{,}0\,\text{cpm}$ selama $1000\,\text{menit}$, maka $A_{\text{net}}=23{,}0\pm 0{,}16\,\text{cpm}$. Latihan: hitung ketidakpastian bila waktu cacah dipersingkat menjadi $100\,\text{menit}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fisika deteksi proporsional; desain vakum glass-line hanya diringkas.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding sensitivitas terhadap AMS di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kontaminasi radon ($^{222}\text{Rn}$) yang meningkatkan laju cacah latar palsu. (Libby et al., 1949)</p>
  </details>

  <details>
  <summary><h3>B. Spektrometri Sintilasi Cair (LSC) dengan Benzena</h3></summary>
  <p><strong>Catatan:</strong> Sintesis benzena ($\text{C}_6\text{H}_6$) sebagai pelarut sekaligus pembawa karbon sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan konversi energi beta menjadi foton optik dan pemrosesan pulsa pada LSC.</p>
  <h4>Poin bahasan</h4><p>Faktor penguatan massa karbon (78 g benzena mengandung 72 g C); koktail sintilator PPO/POPOP; pasangan PMT koinsidensi untuk menekan derau termal.</p>
  <h4>Definisi &amp; notasi</h4><p>$\varepsilon$ efisiensi deteksi; $E_{\text{fom}}=\varepsilon^2/B$ angka mutu (*figure of merit*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Maksimalkan $\varepsilon^2/B$ untuk mempercepat waktu cacah yang diperlukan guna mencapai galat statistik target pada sampel tua.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika efisiensi $\varepsilon=70\%$ dan latar $B=0{,}50\,\text{cpm}$, maka $\text{FOM}=0{,}49/0{,}50=0{,}98$. Latihan: bandingkan dengan $\varepsilon=65\%$ dan $B=0{,}20\,\text{cpm}$.</p>
  <h4>Batas Cakupan</h4><p>Membahas prinsip fisik LSC; prosedur kimia sintesis benzena dibahas sebatas keamanan dasar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi GPC sebelum membahas teknik reduksi latar pada Subbab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Tidak memperhitungkan efek *quenching* kimia/warna yang menurunkan efisiensi cahaya. (Libby et al., 1949)</p>
  </details>

  <details>
  <summary><h3>C. Perisai Pasif dan Anti-Koinsidensi Aktif</h3></summary>
  <p><strong>Catatan:</strong> Pengurangan latar sinar kosmik (muon) dan radioaktivitas lingkungan (timbal, beton).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang konfigurasi perisai bertingkat untuk menurunkan batas deteksi umur $^{14}\text{C}$.</p>
  <h4>Poin bahasan</h4><p>Perisai timbal tua rendah-$^{210}\text{Pb}$; perisai tembaga elektrolitik; detektor veto plastik/NaI untuk menolak sinyal muon kosmik.</p>
  <h4>Definisi &amp; notasi</h4><p>$B_0$ latar tanpa perisai; $B_{\text{veto}}$ latar setelah anti-koinsidensi; $t_{\text{maks}}$ umur batas atas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas umur maksimum proporsional terhadap $\ln(A_{\text{mod}} / (k\sqrt{B/t}))$ dengan $k=2$ atau $3$ standar deviasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Menurunkan latar dari $5{,}0$ menjadi $0{,}2\,\text{cpm}$ memperpanjang batas deteksi umur sekitar $\frac{1}{2}\times 8033\ln(25)\approx 12{,}900\,\text{tahun}$. Latihan: hitung kenaikan bila $B$ turun 4 kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Prinsip atenuasi radiasi laboratorium; proteksi radiasi fasilitas tinggi berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menentukan apakah sampel berusia $>40\,\text{ka}$ dapat diukur secara radiometrik.</p>
  <h4>Kesalahan umum</h4><p>Memakai timbal baru yang mengandung $^{210}\text{Pb}$ sehingga justru menambah latar beta bremsstrahlung. (Libby et al., 1949)</p>
  </details>

  <details>
  <summary><h3>D. Efek Bom Nuklir dan Efek Suess</h3></summary>
  <p><strong>Catatan:</strong> Gangguan antropogenik modern terhadap rasio $^{14}\text{C}/^{12}\text{C}$ atmosfer sejak abad ke-19.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pergeseran akibat pembakaran bahan bakar fosil (efek Suess) dan uji coba termonuklir 1955–1963.</p>
  <h4>Poin bahasan</h4><p>Karbon fosil bebas-$^{14}\text{C}$ mengencerkan atmosfer; lonjakan bomb-peak hampir 2 kali lipat ($\sim 200\,\text{pMC}$) pada 1963 di belahan bumi utara; penurunan pasca-traktat.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{F}^{14}\text{C} > 1$ penanda karbon pasca-1950; laju peluruhan semu biosfer $\sim 1-2\%/\text{tahun}$ pasca-puncak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sampel pasca-1950 tidak menghasilkan umur BP positif; gunakan kurva kalibrasi bom (Bomb21) dan konteks urutan waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Kadar $F^{14}\text{C}=1{,}10$ bisa merujuk pada sekitar tahun 1958 (sisi naik) atau akhir 1990-an (sisi turun). Latihan: jelaskan data tambahan apa yang memisahkan dua solusi itu.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada dampak radiometrik terhadap kalibrasi; tidak membahas sejarah kebijakan nuklir.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan batas atas kurva IntCal20 (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan pembacaan umur BP negatif sebagai kesalahan instrumen. (Reimer et al., 2020)</p>
  </details>

  <details>
  <summary><h3>E. Batas Statistik Poisson pada Pencacahan Rendah</h3></summary>
  <p><strong>Catatan:</strong> Distribusi probabilitas cacahan sangat rendah saat sampel mendekati umur $40-50\,\text{ka}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas umur minimum (*greater-than age*) ketika sinyal sampel tidak berbeda nyata dari latar.</p>
  <h4>Poin bahasan</h4><p>Asimetri ketidakpastian saat diubah dari aktivitas ($\pm\sigma_A$) ke umur ($-\ln A$); kriteria $2\sigma$ untuk umur tak hingga; perbedaan galat Poisson teoritis dan *error multiplier* laboratorium.</p>
  <h4>Definisi &amp; notasi</h4><p>$A_{\text{lim}} = 2\sigma_b$; $t_{\text{min}} = -8033\ln(A_{\text{lim}}/A_{\text{mod}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan mengubah $A=0\pm\sigma$ menjadi nilai umur tunggal; laporkan sebagai $>t_{\text{min}}$ BP.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $F=0{,}0010\pm 0{,}0006$, maka $F+2\sigma=0{,}0022$ dan $t_{\text{min}}=-8033\ln(0{,}0022)=49{,}150\,\text{BP}$. Latihan: hitung untuk $F=0{,}003\pm 0{,}001$.</p>
  <h4>Batas Cakupan</h4><p>Statistik pencacahan tunggal; propagasi galat gabungan IntCal dibahas pada Bab 5.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi kualitas data pra-kalibrasi di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan umur simetris $\pm$ pada batas deteksi ekstrem padahal transformasi logaritma bersifat asimetris. (Reimer et al., 2020)</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Fraksinasi Isotop dan Koreksi Kontaminasi C-14</h2></summary>
<p><strong>Catatan:</strong> Bab ini merinci koreksi fraksinasi isotop stabil $\delta^{13}\text{C}$ serta pemodelan kuantitatif kontaminasi karbon tua dan karbon modern dalam sampel.</p>
  <details>
  <summary><h3>A. Fraksinasi Isotop Stabil dan Hukum Massa</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan alami $^{12}\text{C}$, $^{13}\text{C}$, dan $^{14}\text{C}$ akibat perbedaan massa dalam reaksi fisik-biologis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koreksi aktivitas $^{14}\text{C}$ dari nilai terukur $\delta^{13}\text{C}$.</p>
  <h4>Poin bahasan</h4><p>Hubungan skala massa: pergeseran relatif $^{14}\text{C}/^{12}\text{C}$ sekitar dua kali pergeseran $^{13}\text{C}/^{12}\text{C}$; nilai tipikal tanaman C3 ($-25\,\text{per mil}$), C4 ($-12\,\text{per mil}$), karbonat laut ($0\,\text{per mil}$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\delta^{13}\text{C}=\left[\frac{(^{13}\text{C}/^{12}\text{C})_{\text{sampel}}}{(^{13}\text{C}/^{12}\text{C})_{\text{VPDB}}}-1\right]\times 1000\,\text{per mil}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Normalisasi aktivitas ke $-25\,\text{per mil}$: $A_{SN}=A_S\left[\frac{0{,}975}{1+\delta^{13}\text{C}/1000}\right]^2$, setara koreksi $\approx 16\,\text{tahun}$ per $1\,\text{per mil}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Tanaman C4 ($\delta^{13}\text{C}=-12\,\text{per mil}$) berbeda $+13\,\text{per mil}$ dari C3 ($-25\,\text{per mil}$), sehingga tanpa koreksi tampak lebih muda $\sim 208\,\text{tahun}$. Latihan: hitung koreksi untuk karbonat $\delta^{13}\text{C}=0\,\text{per mil}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fisika koreksi fraksinasi; jalur biokimia fotosintesis C3/C4 tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Wajib dilakukan sebelum menghitung $F^{14}\text{C}$ (Bab 2.D) dan kalibrasi (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan $\delta^{13}\text{C}$ pada sampel tulang atau jagung (C4) sehingga menghasilkan bias sistematis ratusan tahun. (Reimer et al., 2020)</p>
  </details>

  <details>
  <summary><h3>B. Dampak Kontaminasi Karbon Modern (*Dead* vs *Modern*)</h3></summary>
  <p><strong>Catatan:</strong> Persamaan pencampuran dua komponen untuk mengukur pergeseran umur akibat kontaminasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung bias umur sampel tua akibat masuknya $1\%$ karbon modern.</p>
  <h4>Poin bahasan</h4><p>Model linier fraksi: $F_{\text{ukur}}=(1-f)F_{\text{asli}}+f F_{\text{kontam}}$; asimetri dampak ekstrem antara karbon modern pada sampel tua dan karbon fosil pada sampel muda.</p>
  <h4>Definisi &amp; notasi</h4><p>$f$ fraksi massa karbon kontaminan; $F_{\text{kontam}}=1$ (modern) atau $0$ (fosil/mati).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sampel berusia $40\,\text{ka}$ ($F_{\text{asli}}=0{,}00689$), kontaminasi $1\%$ karbon modern memberi $F_{\text{ukur}}=0{,}01682$, sehingga umur turun drastis menjadi $32{,}817\,\text{BP}$ (bias $-7{,}2\,\text{ka}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebaliknya, $1\%$ karbon fosil pada sampel berusia $5568\,\text{BP}$ ($F=0{,}500$) hanya menggeser $F$ ke $0{,}495$ ($t=5649\,\text{BP}$, bias $+81\,\text{tahun}$). Latihan: hitung bias $0{,}5\%$ karbon modern pada sampel $35\,\text{ka}$.</p>
  <h4>Batas Cakupan</h4><p>Model pencampuran biner ideal; strategi praperlakuan kimia dibahas singkat pada Subbab 4.C.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan ketatnya pengendalian latar kosong pada laboratorium AMS (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Menganggap kontaminasi $1\%$ selalu menimbulkan galat umur $1\%$ pada semua rentang waktu. (Reimer et al., 2020)</p>
  </details>

  <details>
  <summary><h3>C. Praperlakuan Fisik-Kimia ABA dan ABOx</h3></summary>
  <p><strong>Catatan:</strong> Penghilangan karbonat dan asam humat mobile dari arang dan kayu sebelum grafitisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih skema praperlakuan yang sesuai jenis material untuk meminimalkan karbon asing.</p>
  <h4>Poin bahasan</h4><p>Metode ABA (*Acid-Base-Acid*): HCl untuk karbonat, NaOH untuk asam humat, HCl ulang untuk mencegah serapan $\text{CO}_2$ atmosfer; varian ABOx dengan oksidasi $\text{K}_2\text{Cr}_2\text{O}_7$ untuk sampel tua.</p>
  <h4>Definisi &amp; notasi</h4><p>Hasil bersih (*yield*) karbon; blanko proses (*process blank*) $F_{\text{blank}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau persentase kehilangan massa dan bandingkan umur dari beberapa fraksi ekstraksi (misalnya residu vs asam humat).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika residu arang tua menghasilkan $38\,\text{ka}$ dengan ABA dan $45\,\text{ka}$ dengan ABOx, maka residu ABA masih menyimpan kontaminan modern. Latihan: perkirakan fraksi kontaminasi modern penyebab selisih tersebut.</p>
  <h4>Batas Cakupan</h4><p>Prinsip pengendalian kontaminasi fisik; protokol keselamatan bahan kimia rinci berada di ranah Kimia.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke koreksi blanko pada Subbab 4.D.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan langkah asam akhir setelah NaOH sehingga karbonat sekunder menyerap $\text{CO}_2$ udara modern. (Reimer et al., 2020)</p>
  </details>

  <details>
  <summary><h3>D. Koreksi Blanko Latar dan Ketidakpastiannya</h3></summary>
  <p><strong>Catatan:</strong> Pengurangan sinyal karbon asing yang masuk selama pembakaran, grafitisasi, dan pengukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan koreksi blanko proporsional massa sampel pada data AMS.</p>
  <h4>Poin bahasan</h4><p>Blanko pembakaran (karbon mati seperti grafit atau kayu fosil); ketergantungan kontaminasi tetap ($\mu\text{g C}$) terhadap massa sampel kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>$m_c$ massa kontaminan tetap ($\mu\text{g}$); $m_s$ massa sampel; $F_b=m_c/m_s$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Koreksi: $F_{\text{kor}} = \frac{F_{\text{ukur}} - F_b}{1 - F_b}$ jika kontaminan modern ($F_c=1$). Propagasi galat memasukkan $\sigma_{F_b}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika blanko tetap $2\,\mu\text{g C}$ modern pada sampel $1000\,\mu\text{g C}$, maka $F_b=0{,}002$; pada sampel mikro $100\,\mu\text{g C}$, $F_b$ melonjak 10 kali menjadi $0{,}020$. Latihan: hitung $F_{\text{kor}}$ untuk $F_{\text{ukur}}=0{,}025$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada model koreksi matematis; sumber kontaminan alat dibahas pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menentukan batas bawah massa sampel AMS pada laboratorium modern.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu nilai blanko konstan untuk sampel makro ($1\,\text{mg}$) dan sampel mikro ($50\,\mu\text{g}$). (Synal, 2013)</p>
  </details>

  <details>
  <summary><h3>E. Deteksi Integritas Sampel Melalui Rasio C/N</h3></summary>
  <p><strong>Catatan:</strong> Indikator kualitas fisik-kimia kolagen tulang sebelum penanggalan radiokarbon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaring sampel tulang terdegradasi sebelum menghabiskan waktu mesin AMS.</p>
  <h4>Poin bahasan</h4><p>Rasio atom C/N kolagen utuh ($2{,}9-3{,}6$); persentase rendemen kolagen ($>1\%$ berat kering); pemeriksaan ultrafiltrasi $>30\,\text{kDa}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\%\text{C}$, $\%\text{N}$, dan rasio molar $(\text{C}/\text{N})_{\text{mol}}=\frac{\%\text{C}/12{,}011}{\%\text{N}/14{,}007}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tolak atau ulangi ekstraksi bila $(\text{C}/\text{N})_{\text{mol}}$ keluar dari rentang $2{,}9-3{,}6$ karena menandakan masuknya karbon eksogen kaya-C (asam humat).</p>
  <h4>Contoh &amp; latihan</h4><p>Tulang dengan $\%\text{C}=40\%$ dan $\%\text{N}=14\%$ memiliki $(\text{C}/\text{N})_{\text{mol}}=3{,}33$ (layak). Latihan: evaluasi sampel dengan $\%\text{C}=42\%$ dan $\%\text{N}=10\%$.</p>
  <h4>Batas Cakupan</h4><p>Kriteria kendali mutu fisik sampel tulang; tafonomi dan patologi tulang di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menutup persiapan sampel sebelum proses kalibrasi IntCal20 (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan penanggalan tulang dengan rasio C/N $5{,}0$ yang pasti terkontaminasi karbon tanah. (Reimer et al., 2020)</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Kurva Kalibrasi Radiokarbon (IntCal20) dan Statistik Bayesian</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara menerjemahkan umur konvensional BP ke tahun kalender (cal BP) menggunakan kurva IntCal20, plateau kalibrasi, dan model Bayesian dasar.</p>
  <details>
  <summary><h3>A. Arsitektur Kurva IntCal20 (0–55 cal kBP)</h3></summary>
  <p><strong>Catatan:</strong> Konstruksi kurva kalibrasi belahan bumi utara dari cincin pohon, speleotem, dan sedimen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan sumber arsip independen yang menambatkan skala waktu $^{14}\text{C}$ ke tahun kalender.</p>
  <h4>Poin bahasan</h4><p>Cincin pohon absolut ($0-13{,}9\,\text{cal kBP}$); ekstensi speleotem $\text{U}-\text{Th}$, sedimen danau berlapis (varve), dan koral hingga $55\,\text{cal kBP}$; pembaruan terhadap IntCal13.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{cal BP}$ tahun kalender sebelum 1950; $\mu(t)$ nilai rata-rata kurva; $\sigma_c(t)$ pita ketidakpastian kurva.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurva IntCal20 memetakan tahun kalender $\theta$ ke umur radiokarbon harapan $\mu(\theta)\pm\sigma_c(\theta)$ melalui model spline Bayesian.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sekitar $2400\,\text{BP}$, kurva IntCal20 mendatar akibat perubahan fluks kosmik sehingga satu umur $^{14}\text{C}$ memetakan ke rentang kalender yang lebar (~$350\,\text{tahun}$). Latihan: bandingkan lebar interval di lereng curam vs plateau.</p>
  <h4>Batas Cakupan</h4><p>Membahas prinsip fisik dan statistik kurva; paleoklimatologi arsip lingkungan tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Mengubah data Bab 2–4 menjadi rentang tahun kalender siap pakai.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan hubungan satu-ke-satu linear antara umur BP dan tahun kalender. (Reimer et al., 2020)</p>
  </details>

  <details>
  <summary><h3>B. Transformasi Probabilitas Non-Gaussian</h3></summary>
  <p><strong>Catatan:</strong> Penerapan teorema Bayes untuk membentuk distribusi probabilitas umur kalender (cal BP).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan menafsirkan fungsi kepadatan probabilitas terkalibrasi termasuk interval HPD 68,3% dan 95,4%.</p>
  <h4>Poin bahasan</h4><p>Likelihood Gaussian di domain BP; konvolusi variansi sampel dan kurva $\sigma_{\text{tot}}=\sqrt{\sigma_s^2+\sigma_c^2}$; distribusi multimodal akibat lekukan kurva.</p>
  <h4>Definisi &amp; notasi</h4><p>$P(\theta|y)\propto \exp\left[-\frac{(y-\mu(\theta))^2}{2(\sigma_s^2+\sigma_c^2)}\right]$ (dengan prior seragam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Normalisasi luas total kurva probabilitas menjadi $1$, lalu ambil wilayah kepadatan tertinggi (*Highest Posterior Density*, HPD) $95{,}4\%$ sebagai interval laporan utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah sampel $1000\pm 30\,\text{BP}$ dapat menghasilkan dua puncak HPD terpisah (mis. $68\%$ dan $27\%$ bobot). Latihan: jelaskan mengapa mengambil titik tengah keduanya keliru.</p>
  <h4>Batas Cakupan</h4><p>Teori kalibrasi sampel tunggal; urutan bertingkat dibahas pada Subbab 5.D.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan penafsiran batas presisi pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Merata-ratakan interval multimodal menjadi satu angka tunggal $\pm$ yang tidak mewakili puncak probabilitas. (Reimer et al., 2020)</p>
  </details>

  <details>
  <summary><h3>C. Plateau Kalibrasi dan Efek Wiggle-Matching</h3></summary>
  <p><strong>Catatan:</strong> Strategi mempersempit ketidakpastian pada daerah datar kurva (mis. plateau Hallstatt).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang pencuplikan urutan cincin pohon dengan jarak tahun pasti untuk teknik wiggle-matching.</p>
  <h4>Poin bahasan</h4><p>Masalah plateau $2500-2400\,\text{BP}$ (Hallstatt); batasan jarak tahun antar-cincin pohon $\Delta\theta$ diketahui tepat; kecocokan simultan banyak titik pada kurva.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta\theta_i = \theta_i - \theta_{i-1}$ jarak waktu pasti antar-sampel kayu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gabungkan likelihood berantai dengan prior ketat $\theta_i = \theta_{i-1} + \Delta\theta_i$ sehingga kemungkinan posisi kurva menyusut drastis.</p>
  <h4>Contoh &amp; latihan</h4><p>Lima sampel kayu terpisah $20\,\text{tahun}$ memangkas lebar interval dari $\sim 350\,\text{tahun}$ menjadi $<40\,\text{tahun}$. Latihan: sebutkan syarat material agar wiggle-matching valid.</p>
  <h4>Batas Cakupan</h4><p>Metode statistik-kronologis pada sampel berurutan; dendrokronologi biologis di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke model sekuens umum pada Subbab 5.D.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan wiggle-matching pada sampel yang selisih tahun pastinya hanya berupa tebakan kasar. (Reimer et al., 2020)</p>
  </details>

  <details>
  <summary><h3>D. Pemodelan Sekuens Bayesian Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Pemanfaatan informasi urutan stratigrafi relatif sebagai prior matematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penyempitan interval posterior ketika dua atau lebih tanggal dibatasi hubungan lebih tua/muda.</p>
  <h4>Poin bahasan</h4><p>Prior urutan $\theta_1 > \theta_2 > \theta_3$; batas fase (*boundary*); indeks kesepakatan (*agreement index* $A_{\text{model}}$) sebagai uji konsistensi terhadap outlier.</p>
  <h4>Definisi &amp; notasi</h4><p>$P(\boldsymbol{\theta}|\mathbf{y})\propto P(\mathbf{y}|\boldsymbol{\theta})P(\boldsymbol{\theta})$; ambang konsistensi klasik $A_{\text{model}}>60\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buang atau periksa ulang sampel outlier yang menabrak prior urutan secara signifikan alih-alih melonggarkan model tanpa alasan fisik.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua tanggal yang bertumpang tindih di batas $3000\,\text{BP}$ terpisah lebih rapi ketika prior $\theta_{\text{bawah}} > \theta_{\text{atas}}$ diberlakukan. Latihan: identifikasi penyebab fisik jika $A_{\text{model}}$ anjlok ke $20\%$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip Bayesian; tutorial perangkat lunak spesifik (seperti OxCal) diringkas sebagai konsep.</p>
  <h4>Keterkaitan</h4><p>Menyediakan alat verifikasi silang antar-metode di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan prior urutan yang tidak terbukti secara fisik sehingga memaksa hasil keliru. (Reimer et al., 2020)</p>
  </details>

  <details>
  <summary><h3>E. Perbedaan Belahan Bumi Utara dan Selatan (SHCal20)</h3></summary>
  <p><strong>Catatan:</strong> Gradien inter-hemisfer $^{14}\text{C}$ akibat dominasi luas samudra di belahan bumi selatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kurva kalibrasi atmosfer yang sesuai lintang lokasi pengambilan sampel.</p>
  <h4>Poin bahasan</h4><p>Offset rata-rata SHCal20 terhadap IntCal20 sekitar $40\,\text{tahun}$; zona pencampuran ekuatorial/tropis (ITCZ); sensitivitas terhadap monsun.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta_{\text{SH-NH}} \approx 40\,\text{tahun}$ (bervariasi terhadap waktu).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan IntCal20 untuk belahan bumi utara, SHCal20 untuk belahan bumi selatan, dan kurva campuran dengan ketidakpastian offset di sabuk tropis.</p>
  <h4>Contoh &amp; latihan</h4><p>Di dekat khatulistiwa, sampel kayu tropis dapat memiliki offset campuran $0-40\,\text{tahun}$ dibanding lintang tinggi utara. Latihan: nilai dampaknya terhadap tanggal berpresisi $\pm 20\,\text{tahun}$.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan kurva fisik; meteorologi sirkulasi atmosfer global di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menutup blok teori $^{14}\text{C}$ sebelum studi evaluasi batas pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan kurva atmosfer belahan bumi pada sampel berpresisi tinggi. (Reimer et al., 2020)</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Evaluasi Kritis, Batas Deteksi, dan Jaminan Mutu C-14</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan validasi data $^{14}\text{C}$ melalui uji silang standar, audit anggaran ketidakpastian, dan protokol pelaporan ilmiah.</p>
  <details>
  <summary><h3>A. Anggaran Ketidakpastian Lengkap C-14</h3></summary>
  <p><strong>Catatan:</strong> Penggabungan galat pencacahan/AMS, normalisasi standar, blanko, $\delta^{13}\text{C}$, dan kurva kalibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun anggaran galat terpisah antara komponen acak dan komponen sistematis.</p>
  <h4>Poin bahasan</h4><p>Sumber galat: statistik Poisson ($\sqrt{N}$), reprodusibilitas standar oksalat, ketidakpastian blanko proses, fraksinasi, dan pita kurva IntCal20.</p>
  <h4>Definisi &amp; notasi</h4><p>$\sigma_{\text{total}} = \sqrt{\sigma_{\text{stat}}^2 + \sigma_{\text{std}}^2 + \sigma_{\text{blank}}^2 + \sigma_{\text{fraks}}^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kontribusi variansi masing-masing suku ($\sigma_i^2 / \sigma_{\text{total}}^2$) untuk mengidentifikasi faktor pembatas presisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $\sigma_{\text{stat}}=20\,\text{BP}$ dan $\sigma_{\text{std}}=15\,\text{BP}$, galat gabungan adalah $25{,}0\,\text{BP}$ (bukan $35\,\text{BP}$). Latihan: tambahkan $\sigma_{\text{blank}}=10\,\text{BP}$ dan hitung kontribusi persennya.</p>
  <h4>Batas Cakupan</h4><p>Analisis ketidakpastian kuantitatif untuk $^{14}\text{C}$; anggaran galat $\text{U}-\text{Pb}$ dibahas di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar pelaporan hasil sebelum masuk ke rantai peluruhan uranium di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan seluruh ketidakpastian secara linier atau hanya melaporkan galat pencacahan mesin. (Reimer et al., 2020)</p>
  </details>

  <details>
  <summary><h3>B. Uji Interkomparasi Laboratorium Internasional</h3></summary>
  <p><strong>Catatan:</strong> Pemanfaatan sampel standar buta (VIRI, SIRI) untuk memantau akurasi lintas fasilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung *z-score* kinerja laboratorium terhadap nilai konsensus internasional.</p>
  <h4>Poin bahasan</h4><p>Definisi nilai konsensus dan deviasi standar target; skor $z=(x-x_0)/\sigma_0$; pemisahan bias sistematis dari derau acak.</p>
  <h4>Definisi &amp; notasi</h4><p>$|z|\le 2$ memuaskan; $2<|z|<3$ peringatan; $|z|\ge 3$ tidak memuaskan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur minimal satu material referensi sekunder bersertifikat dalam setiap batch grafitisasi/pengukuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Laboratorium melaporkan $4580\pm 25\,\text{BP}$ untuk konsensus $4550\pm 15\,\text{BP}$; selisih $30\,\text{BP}$ terhadap gabungan $\sigma=29{,}2\,\text{BP}$ memberi $|z|=1{,}03$ (baik). Latihan: evaluasi hasil $4630\pm 20\,\text{BP}$.</p>
  <h4>Batas Cakupan</h4><p>Metrik penjaminan mutu laboratorium radiokarbon; akreditasi administratif ISO di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan peran standar zirkon (Bab 11) dan sanidin FCs (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan satu standar primer (OXII) saja tanpa standar sekunder untuk validasi matriks. (Synal, 2013)</p>
  </details>

  <details>
  <summary><h3>C. Efek Kayu Tua (*Old Wood Effect*)</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan antara umur pertumbuhan cincin kayu dalam dan umur peristiwa pemanfaatan/kematian pohon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi bias sistematis saat menanggali arang dari pohon berumur panjang.</p>
  <h4>Poin bahasan</h4><p>Perbedaan antara kayu teras (*heartwood*) dan kayu gubal (*sapwood*)/kulit; spesies berumur ratusan hingga ribuan tahun; pencampuran potongan arang.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta t_{\text{ow}} = t_{\text{kayu}} - t_{\text{peristiwa}} \ge 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Utamakan ranting berumur pendek, biji-bijian, atau cincin terluar di bawah kulit pohon; perlakukan tanggal arang tak teridentifikasi sebagai batas tertua (*terminus post quem*).</p>
  <h4>Contoh &amp; latihan</h4><p>Arang dari kayu teras pohon berusia $400\,\text{tahun}$ menghasilkan tanggal $^{14}\text{C}$ yang tampak $200-400\,\text{tahun}$ lebih tua daripada peristiwa pembakarannya. Latihan: rancang strategi pengambilan sampel alternatif.</p>
  <h4>Batas Cakupan</h4><p>Analisis sumber bias umur terhadap peristiwa fisik; botani anatomi kayu tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan pemodelan Bayesian Bab 5.D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tanggal arang selalu sama tepat dengan tanggal terjadinya peristiwa manusia/alam. (Reimer et al., 2020)</p>
  </details>

  <details>
  <summary><h3>D. Analisis Sampel Mikro ($<100\,\mu\text{g C}$)</h3></summary>
  <p><strong>Catatan:</strong> Tantangan rasio blanko terhadap sampel dan efisiensi pengubahan $\text{CO}_2$ pada massa sangat kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas ketidakpastian minimum saat mengukur sampel mikro dengan AMS.</p>
  <h4>Poin bahasan</h4><p>Kenaikan pengaruh blanko tetap $m_c$; pengenceran dengan gas pembawa mati; metode *gas ion source* langsung tanpa grafitisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{m}_s$ massa sampel; $m_c/m_s$ rasio kontaminasi fraksional.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat $m_s<100\,\mu\text{g}$, karakterisasi $m_c$ dan $F_c$ wajib dilakukan pada massa yang setara menggunakan standar referensi kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Blanko $1\,\mu\text{g C}$ pada sampel $50\,\mu\text{g C}$ menyumbang $2\%$ massa karbon (setara offset besar pada sampel tua). Latihan: hitung massa minimal agar kontribusi blanko $<0{,}5\%$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada batas fisis pengukuran mikro; desain fisik sumber ion dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan bagian $^{14}\text{C}$ dengan instrumen AMS pada Bab 16–18.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi blanko $1\,\text{mg}$ ke sampel $30\,\mu\text{g}$ tanpa pengukuran verifikasi ukuran mikro. (Synal, 2013)</p>
  </details>

  <details>
  <summary><h3>E. Standar Pelaporan Publikasi Radiokarbon</h3></summary>
  <p><strong>Catatan:</strong> Kelengkapan metadata minimal yang memungkinkan pembaca memverifikasi dan mengkalibrasi ulang data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel pelaporan hasil $^{14}\text{C}$ yang memenuhi standar reproduksibilitas.</p>
  <h4>Poin bahasan</h4><p>Kode laboratorium unik; umur konvensional BP dan $1\sigma$; $\delta^{13}\text{C}$; jenis material dan praperlakuan; versi kurva kalibrasi (IntCal20) dan perangkat lunak.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvensi `LabID | Material | 14C Age (BP) | ±1σ | δ13C (‰) | cal BP (95.4%)`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu sertakan umur BP mentah bersama rentang kalibrasi agar data dapat dikalibrasi ulang saat IntCal versi baru dirilis.</p>
  <h4>Contoh &amp; latihan</h4><p>Laporan tanpa kode lab dan $\delta^{13}\text{C}$ tidak dapat diaudit ulang terhadap bias fraksinasi atau reservoar. Latihan: audit sebuah contoh baris tabel fiktif dan lengkapi kolom yang hilang.</p>
  <h4>Batas Cakupan</h4><p>Format pelaporan ilmiah fisika; kebijakan repositori data jurnal tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menutup blok $^{14}\text{C}$ (Bab 2–6) menuju kronometer panjang $\text{U}-\text{Pb}$ (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Hanya mempublikasikan rentang kalender *cal BC/AD* tanpa mencantumkan umur BP mentah. (Reimer et al., 2020)</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Rantai Peluruhan Uranium-Timbal dan Kesetimbangan Sekuler</h2></summary>
<p><strong>Catatan:</strong> Bab ini memulai bagian U-Pb dengan menguraikan fisika dua rantai peluruhan independen ($^{238}\text{U}\to{}^{206}\text{Pb}$ dan $^{235}\text{U}\to{}^{207}\text{Pb}$) beserta syarat kesetimbangan sekuler.</p>
  <details>
  <summary><h3>A. Dua Rantai Uranium Independen dan Rasio Isotop</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan waktu paruh $^{238}\text{U}$ ($4{,}4683\,\text{Ga}$) dan $^{235}\text{U}$ ($0{,}7038\,\text{Ga}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keunggulan fisis dua jam terkopel secara kimiawi dalam satu kristal mineral.</p>
  <h4>Poin bahasan</h4><p>8 peluruhan $\alpha$ + 6 $\beta^-$ pada rantai $^{238}\text{U}$; 7 $\alpha$ + 4 $\beta^-$ pada rantai $^{235}\text{U}$; rantai paralel $^{232}\text{Th}\to{}^{208}\text{Pb}$ sebagai sistem pendukung.</p>
  <h4>Definisi &amp; notasi</h4><p>$\lambda_{238}=1{,}55125\times 10^{-10}\,\text{a}^{-1}$; $\lambda_{235}=9{,}8485\times 10^{-10}\,\text{a}^{-1}$; $U_R={}^{238}\text{U}/^{235}\text{U}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena laju peluruhan $^{235}\text{U}$ sekitar $6{,}35$ kali lebih cepat dari $^{238}\text{U}$, perbandingan kedua jam menguji otomatis apakah sistem tetap tertutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $t=1000\,\text{Ma}$, rasio $^{206}\text{Pb}^*/^{238}\text{U}=0{,}16780$ sedangkan $^{207}\text{Pb}^*/^{235}\text{U}=1{,}67741$. Latihan: hitung perbandingan keduanya di $t=2000\,\text{Ma}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fisika dua rantai uranium; detail peluruhan alpha WKB dibahas di Buku 33.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penurunan kurva concordia pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai $U_R$ kuno ($137{,}88$) secara tidak konsisten saat membandingkan data presisi tinggi yang memakai $137{,}818$. (Jaffey et al., 1971; Schoene, 2014)</p>
  </details>

  <details>
  <summary><h3>B. Kesetimbangan Sekuler dan Disekuilibrium Awal</h3></summary>
  <p><strong>Catatan:</strong> Kondisi $\lambda_1 N_1 = \lambda_2 N_2 = \dots$ bagi nuklida perantara ($^{234}\text{U}$, $^{230}\text{Th}$, $^{226}\text{Ra}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koreksi defisit $^{230}\text{Th}$ pada zirkon muda akibat perbedaan koefisien partisi kimia.</p>
  <h4>Poin bahasan</h4><p>Waktu paruh nuklida perantara terpanjang ($^{234}\text{U}\approx 245{,}5\,\text{ka}$; $^{230}\text{Th}\approx 75{,}4\,\text{ka}$); pengecualian $\text{Th}$ dari kisi zirkon menghasilkan kekurangan $^{206}\text{Pb}$ awal.</p>
  <h4>Definisi &amp; notasi</h4><p>$f=(\text{Th}/\text{U})_{\text{zirkon}}/(\text{Th}/\text{U})_{\text{magma}}$; koreksi umur $\Delta t_{206}\approx (f-1)/\lambda_{230}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Koreksi penting untuk zirkon berusia $<10\,\text{Ma}$ karena efek absolutnya ($\sim 80-100\,\text{ka}$) relatif besar terhadap umur total.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $f=0{,}2$, maka $(f-1)/\lambda_{230}\approx -87\,\text{ka}$ (zirkon tampak $\sim 87\,\text{ka}$ lebih muda). Latihan: hitung persen bias pada zirkon $1\,\text{Ma}$ vs $100\,\text{Ma}$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan koreksi disekuilibrium; penanggalan $\text{U}-\text{Th}$ seri pendek berada di luar fokus buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan deviasi kecil data CA-ID-TIMS zirkon muda (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan koreksi $^{230}\text{Th}$ pada zirkon Kuarter atau Neogen muda. (Schoene, 2014)</p>
  </details>

  <details>
  <summary><h3>C. Pelolosan Gas Radon ($^{222}\text{Rn}$) sebagai Nuklida Perantara</h3></summary>
  <p><strong>Catatan:</strong> Potensi gangguan rantai $^{238}\text{U}$ akibat sifat gas mulia dari $^{222}\text{Rn}$ ($T_{1/2}=3{,}82\,\text{hari}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah difusi radon dari mineral padat dapat mengganggu rasio $^{206}\text{Pb}^*/^{238}\text{U}$.</p>
  <h4>Poin bahasan</h4><p>Waktu paruh singkat $^{222}\text{Rn}$ vs difusi lambat pada zirkon utuh; dampak besar pada kristal rusak radiasi (metamikt); ketiadaan ekuivalen radon panjang di rantai $^{235}\text{U}$ ($^{219}\text{Rn}$, $3{,}96\,\text{s}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang difusi $L_D = \sqrt{D\cdot\tau_{\text{Rn}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pelolosan radon signifikan hanya terjadi jika domain kristal teretak atau metamikt sehingga jalur difusi menuju batas butir sangat pendek.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan risiko $^{222}\text{Rn}$ ($T_{1/2}=3{,}82\,\text{hari}$) dengan $^{219}\text{Rn}$ ($3{,}96\,\text{s}$): rasio waktu hidup $\sim 8{,}3\times 10^4$ kali lebih lama pada rantai $^{238}\text{U}$. Latihan: tafsirkan arah pergeseran titik pada diagram concordia bila $^{222}\text{Rn}$ hilang.</p>
  <h4>Batas Cakupan</h4><p>Analisis fisika rantai; pengukuran radon lingkungan rumah berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kerusakan kisi kristal pada Bab 10 dengan akurasi $^{206}\text{Pb}/^{238}\text{U}$.</p>
  <h4>Kesalahan umum</h4><p>Menyangkal semua anomali $^{206}\text{Pb}$ sebagai kehilangan Pb tanpa memeriksa kemungkinan gangguan radon pada sampel metamikt. (Schoene, 2014)</p>
  </details>

  <details>
  <summary><h3>D. Struktur Kisi Zirkon ($\text{ZrSiO}_4$) dan Diskriminasi Pb</h3></summary>
  <p><strong>Catatan:</strong> Keunggulan kristalografi zirkon yang menerima $\text{U}^{4+}$ tetapi menolak $\text{Pb}^{2+}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara fisik mengapa rasio $\text{U}/\text{Pb}_c$ pada zirkon sangat tinggi sejak kristalisasi.</p>
  <h4>Poin bahasan</h4><p>Kecocokan jari-jari ion $\text{U}^{4+}$ dan $\text{Th}^{4+}$ terhadap situs $\text{Zr}^{4+}$; ketidaksesuaian ukuran dan muatan $\text{Pb}^{2+}$; ketahanan kimia dan termal tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien partisi $K_D(\text{U}) \gg K_D(\text{Pb})$; kadar Pb awal sangat rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih zirkon jernih bebas inklusi mineral lain agar rasio $^{206}\text{Pb}/^{204}\text{Pb}$ tetap tinggi ($>10^3-10^4$).</p>
  <h4>Contoh &amp; latihan</h4><p>Inklusi apatit atau feldspat kaya Pb umum menurunkan rasio $^{206}\text{Pb}/^{204}\text{Pb}$ dari $>5000$ menjadi $<100$. Latihan: hitung sensitivitas koreksi Pb umum pada kedua kondisi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Sifat fisika-kimia kristal sebagai jam nuklir; petrogenesis geologi detail tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melandasi protokol koreksi Pb umum pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganalisis zirkon berisi inklusi mikro sehingga dikira mengandung Pb awal kisi zirkon. (Schoene, 2014)</p>
  </details>

  <details>
  <summary><h3>E. Kerusakan Radiasi (*Metamiktisasi*) dan *Annealing*</h3></summary>
  <p><strong>Catatan:</strong> Pengaruh energi rekoil nuklir $\alpha$ terhadap keutuhan kisi kristal zirkon seiring waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dosis kumulatif $\alpha$ dan mengenali ambang kerusakan kristal yang memicu kehilangan Pb.</p>
  <h4>Poin bahasan</h4><p>Energi rekoil inti anak $\sim 70-100\,\text{keV}$ menyebabkan ribuan perpindahan atom; dosis $\alpha$ kumulatif $D_\alpha$; pemulihan kisi parsial lewat *thermal annealing*.</p>
  <h4>Definisi &amp; notasi</h4><p>$D_\alpha = 8N_{238}(e^{\lambda_{238}t}-1) + 7N_{235}(e^{\lambda_{235}t}-1) + 6N_{232}(e^{\lambda_{232}t}-1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan dosis $D_\alpha$ sebagai prediktor awal potensi kehilangan Pb sebelum penanggalan presisi tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Zirkon tua berkadar $\text{U}$ tinggi ($>1000\,\text{ppm}$) mengalami tumpang tindih zona rusak dan mudah mengalami difusi Pb. Latihan: bandingkan akumulasi $D_\alpha$ zirkon $100\,\text{ppm}$ vs $2000\,\text{ppm}$ pada $1\,\text{Ga}$.</p>
  <h4>Batas Cakupan</h4><p>Fisika kerusakan radiasi pada kisi zirkon; tidak membahas mineralogi batuan metamorf luas.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat teknik abrasi kimia (*chemical abrasion*) di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memilih zirkon paling keruh dan besar dengan asumsi ukuran besar selalu lebih akurat. (Schoene, 2014)</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Diagram Concordia Wetherill dan Tera-Wasserburg</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan perumusan matematis, kurva numerik, dan interpretasi geometris dua representasi utama sistem U-Pb: Wetherill dan Tera-Wasserburg.</p>
  <details>
  <summary><h3>A. Penurunan Kurva Concordia Wetherill</h3></summary>
  <p><strong>Catatan:</strong> Kurva parametrik $(x(t),y(t))=(^{207}\text{Pb}^*/^{235}\text{U},\,^{206}\text{Pb}^*/^{238}\text{U})$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koordinat concordia Wetherill dan memeriksa syarat titik konkordan.</p>
  <h4>Poin bahasan</h4><p>Persamaan $x=e^{\lambda_{235}t}-1$ dan $y=e^{\lambda_{238}t}-1$; kelengkungan ke arah sumbu $x$ akibat $\lambda_{235}>\lambda_{238}$; kesamaan umur $t_{68}=t_{75}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$x={}^{207}\text{Pb}^*/^{235}\text{U}$; $y={}^{206}\text{Pb}^*/^{238}\text{U}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Subtitusikan $t$ yang sama ke kedua persamaan eksponensial untuk membentuk lokus sistem tertutup ideal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $t=500\,\text{Ma}$, $(x,y)=(0{,}63628,\,0{,}08065)$; pada $t=2000\,\text{Ma}$, $(x,y)=(6{,}16853,\,0{,}36377)$. Latihan: hitung $(x,y)$ untuk $t=1500\,\text{Ma}$.</p>
  <h4>Batas Cakupan</h4><p>Geometri kurva ideal; galat analitik dan korelasi elips dibahas pada Subbab 8.D.</p>
  <h4>Keterkaitan</h4><p>Dasar langsung penafsiran garis discordia di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan rasio terukur yang belum dikoreksi $^{204}\text{Pb}$ langsung di atas kurva concordia. (Schoene, 2014)</p>
  </details>

  <details>
  <summary><h3>B. Kurva Concordia Tera-Wasserburg (Terbalik)</h3></summary>
  <p><strong>Catatan:</strong> Representasi $(^{238}\text{U}/^{206}\text{Pb},\,^{207}\text{Pb}/^{206}\text{Pb})$ yang memisahkan Pb umum secara linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keunggulan Tera-Wasserburg untuk data in-situ (LA-ICP-MS, SIMS) dan zirkon muda.</p>
  <h4>Poin bahasan</h4><p>Koordinat $X=1/(e^{\lambda_{238}t}-1)$ dan $Y=(1/U_R)\frac{e^{\lambda_{235}t}-1}{e^{\lambda_{238}t}-1}$; korelasi galat yang jauh lebih kecil antar-sumbu.</p>
  <h4>Definisi &amp; notasi</h4><p>$X={}^{238}\text{U}/^{206}\text{Pb}$; $Y={}^{207}\text{Pb}/^{206}\text{Pb}$; sumbu $Y$ intersep Pb umum ($\approx 0{,}84-0{,}87$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarik garis pencampuran lurus dari komposisi Pb umum di sumbu $Y$ melewati kumpulan titik data; intersep bawah dengan concordia memberi umur kristalisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $t=100\,\text{Ma}$, $X=63{,}98$ dan $Y=0{,}04804$ (dengan $U_R=137{,}818$). Latihan: bandingkan kemiringan kurva pada $100\,\text{Ma}$ vs $3000\,\text{Ma}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sifat matematis Tera-Wasserburg; instrumentasi LA-ICP-MS dibahas pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8.A dengan koreksi $^{207}\text{Pb}$ di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan korelasi galat nol secara mutlak padahal kedua rasio berbagi $^{206}\text{Pb}$ di penyebut. (Schoene, 2014)</p>
  </details>

  <details>
  <summary><h3>C. Persamaan Umur $^{207}\text{Pb}^*/^{206}\text{Pb}^*$ dan Metode Pb-Pb</h3></summary>
  <p><strong>Catatan:</strong> Penentuan umur tanpa mengukur konsentrasi mutlak uranium terhadap timbal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan persamaan transendental rasio $^{207}\text{Pb}^*/^{206}\text{Pb}^*$ secara numerik (Newton-Raphson).</p>
  <h4>Poin bahasan</h4><p>Pembagian dua persamaan U-Pb menghilangkan $N_{238}$ dan $N_{235}$ langsung; hanya bergantung pada $U_R$ dan konstanta peluruhan; kebal terhadap kehilangan Pb modern ($t=0$).</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{76}^* = \frac{1}{U_R}\frac{e^{\lambda_{235}t}-1}{e^{\lambda_{238}t}-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena tidak mempunyai bentuk aljabar tertutup, cari akar $f(t)=R_{76}^*(t)-R_{76,\text{ukur}}^*=0$ melalui iterasi numerik.</p>
  <h4>Contoh &amp; latihan</h4><p>Rasio $R_{76}^*=0{,}12304$ ($U_R=137{,}818$) tepat sesuai dengan $t=2000\,\text{Ma}$; pada $t=4567\,\text{Ma}$, $R_{76}^*=0{,}62519$. Latihan: cek sensitivitas $\Delta R_{76}/\Delta t$ di $100\,\text{Ma}$ vs $3000\,\text{Ma}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sifat numerik Pb-Pb; aplikasi meteorit kosmokronologi di luar fokus utama (Jaffey et al., 1971; Schoene, 2014).</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi presisi umur tua di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan umur $^{207}\text{Pb}^*/^{206}\text{Pb}^*$ untuk zirkon berusia $<500\,\text{Ma}$ padahal kemiringan kurva sangat landai. (Jaffey et al., 1971; Schoene, 2014)</p>
  </details>

  <details>
  <summary><h3>D. Elips Ketidakpastian dan Koefisien Korelasi Galat ($\rho$)</h3></summary>
  <p><strong>Catatan:</strong> Pengaruh rasio bersama pada ketidakpastian dua sumbu concordia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar dan menafsirkan orientasi elips galat $2\sigma$ pada diagram Wetherill dan Tera-Wasserburg.</p>
  <h4>Poin bahasan</h4><p>Korelasi kuat $\rho>0{,}8-0{,}95$ pada diagram Wetherill akibat galat penentuan $\text{U}$ atau $^{206}\text{Pb}/^{204}\text{Pb}$ memengaruhi kedua sumbu; konvensi plotting $2\sigma$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\rho = \frac{\text{Cov}(x,y)}{\sigma_x \sigma_y}$; matriks kovariansi $2\times 2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\rho$ dari data rasio terukur; selalu laporkan $\rho$ dalam tabel data agar analisis concordia dapat direproduksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $\rho=0{,}95$, elips galat Wetherill memanjang sejajar kemiringan kurva concordia sehingga kesalahan kecil tidak langsung memutus concordia. Latihan: tafsirkan dua data dengan jarak sama namun $\rho=0$ vs $\rho=0{,}95$.</p>
  <h4>Batas Cakupan</h4><p>Prinsip statistik kovariansi 2D; regresi discordia dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Prasyarat pelaporan standar data U-Pb di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengplot kotak galat silang independen ($\rho=0$) yang mendistorsi uji konkordansi. (Schoene, 2014)</p>
  </details>

  <details>
  <summary><h3>E. Definisi Umur Konkordan dan Rata-Rata Berbobot</h3></summary>
  <p><strong>Catatan:</strong> Kriteria statistik untuk menguji apakah sekumpulan elips memotong concordia secara konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung umur rata-rata berbobot dan memeriksa nilai MSWD serta probabilitas kecocokan.</p>
  <h4>Poin bahasan</h4><p>Perhitungan bobot invers variansi $w_i=1/\sigma_i^2$; MSWD (*Mean Square Weighted Deviation*) ideal $\approx 1$; pemisahan ketidakpastian analitik, tracer, dan konstanta peluruhan ($X/Y/Z$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\bar{t}=\frac{\sum w_i t_i}{\sum w_i}$; $\text{MSWD}=\frac{1}{n-1}\sum \frac{(t_i-\bar{t})^2}{\sigma_i^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai $\text{MSWD}\gg 1$ menandakan adanya sebaran berlebih (warisan atau kehilangan Pb) yang tidak dapat dijelaskan galat analitik.</p>
  <h4>Contoh &amp; latihan</h4><p>Lima zirkon dengan umur $(500,501,499,500,500)\pm 1\,\text{Ma}$ menghasilkan $\text{MSWD}=0{,}50$ (sangat konsisten). Latihan: hitung MSWD bila satu titik bergeser ke $505\pm 1\,\text{Ma}$.</p>
  <h4>Batas Cakupan</h4><p>Pengujian populasi tunggal; campuran populasi banyak umur dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur kelayakan hasil akhir U-Pb.</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan nilai $\text{MSWD}=15$ dengan memperbesar batang galat akhir tanpa meneliti penyebab fisik sebaran. (Schoene, 2014)</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Koreksi Timbal Umum (Common Pb) pada Sistem U-Pb</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan sumber timbal non-radiogenik (blanko laboratorium dan Pb awal kristal) serta tiga metode koreksi standar ($^{204}\text{Pb}$, $^{207}\text{Pb}$, $^{208}\text{Pb}$).</p>
  <details>
  <summary><h3>A. Sumber Timbal Umum: Kisi Awal versus Blanko</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan komponen Pb non-radiogenik yang ikut terukur bersama Pb radiogenik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan koreksi menggunakan komposisi Pb blanko laboratorium terhadap model evolusi Pb kerak.</p>
  <h4>Poin bahasan</h4><p>Kontaminasi blanko kimia saat pelarutan ID-TIMS; inklusi mikro kaya Pb umum; model evolusi Stacey-Kramers (1975) untuk mengestimasi komposisi Pb awal.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{Pb}_c$ timbal umum; $r_{64}={}^{206}\text{Pb}/^{204}\text{Pb}$ sebagai indikator kemurnian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk data ID-TIMS dengan blanko terukur, kurangi massa blanko terlebih dahulu dengan komposisi isotop blanko laboratorium sebelum memakai model Pb awal untuk sisanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila sampel mengandung $10\,\text{pg}$ $\text{Pb}^*$ dan blanko kimia $1\,\text{pg}$ $\text{Pb}_c$, maka $9\%$ sinyal Pb berasal dari luar kristal. Latihan: jelaskan efeknya jika umur kristal sangat muda ($<10\,\text{Ma}$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fisika pencampuran isotop; resep pemurnian asam di laboratorium berada di ranah Kimia.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar operasional untuk Subbab 9.B–D.</p>
  <h4>Kesalahan umum</h4><p>Mengurangi seluruh Pb umum dengan komposisi blanko padahal sebagian berasal dari inklusi mineral tua. (Schoene, 2014)</p>
  </details>

  <details>
  <summary><h3>B. Koreksi $^{204}\text{Pb}$ Langsung</h3></summary>
  <p><strong>Catatan:</strong> Pemanfaatan isotop stabil non-radiogenik $^{204}\text{Pb}$ sebagai pelacak Pb umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus koreksi $^{206}\text{Pb}^*/^{238}\text{U}$ dan $^{207}\text{Pb}^*/^{235}\text{U}$ berbasis $^{204}\text{Pb}$.</p>
  <h4>Poin bahasan</h4><p>Persamaan $^{206}\text{Pb}^* = {}^{206}\text{Pb}_m - {}^{204}\text{Pb}_m (^{206}\text{Pb}/^{204}\text{Pb})_c$; sensitivitas terhadap interferensi isobar $^{204}\text{Hg}$ pada LA-ICP-MS.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{64,m}$ rasio terukur; $R_{64,c}$ rasio Pb umum asumsi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangi kedua isotop ($^{206}\text{Pb}$ dan $^{207}\text{Pb}$) secara proporsional terhadap $^{204}\text{Pb}_m$, lalu propagasikan ketidakpastian $^{204}\text{Pb}$ yang kerap mendominasi galat.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $R_{64,m}=1000$ dan $R_{64,c}=18{,}5$, koreksi membuang $1{,}85\%$ dari $^{206}\text{Pb}_m$. Latihan: hitung persen yang dibuang bila $R_{64,m}=100$.</p>
  <h4>Batas Cakupan</h4><p>Formulasi matematis; mitigasi interferensi Hg pada ICP-MS dibahas pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Alternatif utamanya adalah koreksi $^{207}\text{Pb}$ (Subbab 9.C).</p>
  <h4>Kesalahan umum</h4><p>Memakai koreksi $^{204}\text{Pb}$ pada instrumen yang sinyal $^{204}\text{Pb}$-nya tenggelam dalam derau $^{204}\text{Hg}$. (Schoene, 2014)</p>
  </details>

  <details>
  <summary><h3>C. Koreksi $^{207}\text{Pb}$ pada Diagram Tera-Wasserburg</h3></summary>
  <p><strong>Catatan:</strong> Proyeksi dari komposisi Pb umum melewati titik terukur menuju kurva concordia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung fraksi Pb umum ($f_{206}$) tanpa perlu mengukur $^{204}\text{Pb}$.</p>
  <h4>Poin bahasan</h4><p>Asumsi sistem konkordan (tanpa kehilangan Pb); sangat efektif pada zirkon muda ($<500\,\text{Ma}$) yang kaya $^{206}\text{Pb}^*$ tetapi sangat miskin $^{207}\text{Pb}^*$.</p>
  <h4>Definisi &amp; notasi</h4><p>$f_{206} = \frac{R_{76,m} - R_{76}^*}{R_{76,c} - R_{76}^*}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Iterasikan nilai $t$ hingga rasio $^{206}\text{Pb}^*/^{238}\text{U}$ yang sudah dikoreksi $(1-f_{206})$ konsisten dengan $R_{76}^*(t)$ pada kurva concordia.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $R_{76,m}=0{,}090$, $R_{76}^*=0{,}050$, dan $R_{76,c}=0{,}850$, maka $f_{206}=0{,}040/0{,}800=5{,}0\%$. Latihan: hitung $f_{206}$ saat $R_{76,m}=0{,}058$.</p>
  <h4>Batas Cakupan</h4><p>Hanya sah bila tidak ada kehilangan Pb; gagal jika titik mengalami diskordansi ganda.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri Tera-Wasserburg (Bab 8.B) dengan pengolahan data LA-ICP-MS.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan koreksi $^{207}\text{Pb}$ pada kristal tua yang mengalami kehilangan Pb sehingga menghasilkan umur palsu terlalu muda. (Schoene, 2014)</p>
  </details>

  <details>
  <summary><h3>D. Koreksi $^{208}\text{Pb}$ untuk Mineral Rendah-Thorium</h3></summary>
  <p><strong>Catatan:</strong> Pemanfaatan $^{208}\text{Pb}$ (anak $^{232}\text{Th}$) sebagai pelacak Pb umum bila kadar Th sangat rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kapan koreksi $^{208}\text{Pb}$ lebih unggul dibanding $^{204}\text{Pb}$ atau $^{207}\text{Pb}$.</p>
  <h4>Poin bahasan</h4><p>Kesesuaian tinggi pada rutil atau titanit dengan $\text{Th}/\text{U}\ll 1$; pengurangan komponen radiogenik $^{208}\text{Pb}^*$ dari rasio $^{232}\text{Th}$ terukur.</p>
  <h4>Definisi &amp; notasi</h4><p>$f_{206} = \frac{(^{208}\text{Pb}/^{206}\text{Pb})_m - (^{208}\text{Pb}^*/^{206}\text{Pb}^*)}{(^{208}\text{Pb}/^{206}\text{Pb})_c - (^{208}\text{Pb}^*/^{206}\text{Pb}^*)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat utama: sistem $\text{Th}-\text{Pb}$ dan $\text{U}-\text{Pb}$ sama-sama tertutup agar komponen $^{208}\text{Pb}^*$ dapat dihitung akurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rutil dengan $\text{Th}/\text{U}=0{,}01$, hampir seluruh $^{208}\text{Pb}$ terukur berasal dari Pb umum sehingga rasio $^{208}\text{Pb}/^{206}\text{Pb}$ sensitif terhadap kontaminasi. Latihan: sebutkan mengapa metode ini tidak disarankan pada monasit.</p>
  <h4>Batas Cakupan</h4><p>Koreksi alternatif mineral rendah-Th; detail kimia rutil di luar fokus buku.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan tiga metode koreksi Pb umum.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan koreksi $^{208}\text{Pb}$ pada mineral tinggi-Th yang sistem $\text{Th}-\text{Pb}$-nya terganggu. (Schoene, 2014)</p>
  </details>

  <details>
  <summary><h3>E. Audit Sensitivitas Pilihan Komposisi Pb Umum</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi besarnya pergeseran umur terhadap ketidakpastian asumsi $(^{206}\text{Pb}/^{204}\text{Pb})_c$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas kemurnian $R_{64,m}$ minimal sebelum pilihan model Pb umum mendominasi galat umur.</p>
  <h4>Poin bahasan</h4><p>Analisis variasi nilai intersep Pb umum ($\pm 0{,}05$ pada $R_{76,c}$); batas kritis sampel muda vs tua.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta t / \Delta R_{76,c}$ sensitivitas umur terhadap model Pb umum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan perhitungan ulang dengan dua batas model Pb umum ekstrem; jika selisih umur melebihi galat analitik $2\sigma$, masukkan ketidakpastian model ke laporan akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sampel dengan $R_{64,m}=5000$, mengubah $R_{64,c}$ dari $18{,}0$ ke $19{,}0$ hanya menggeser Pb radiogenik $0{,}02\%$. Latihan: hitung pergeseran bila $R_{64,m}=50$.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi statistik asumsi koreksi; pemodelan geokimia mantel tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Menutup bab koreksi Pb sebelum masuk ke gangguan sistem terbuka (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Tidak menyertakan ketidakpastian komposisi Pb umum saat mengoreksi titik dengan Pb umum $>10\%$. (Schoene, 2014)</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Diskordansi, Kehilangan Timbal, dan Garis Discordia</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis pola titik yang jatuh di luar kurva concordia akibat kehilangan Pb episodik, difusi kontinu, dan pencampuran domain umur.</p>
  <details>
  <summary><h3>A. Model Kehilangan Pb Episodik (Wetherill 1956)</h3></summary>
  <p><strong>Catatan:</strong> Representasi garis lurus *discordia* yang menghubungkan umur kristalisasi $t_1$ dan gangguan termal $t_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan intersep atas ($t_1$) dan intersep bawah ($t_2$) dari garis discordia pada diagram Wetherill.</p>
  <h4>Poin bahasan</h4><p>Persamaan garis lurus antara dua titik concordia $(x_1,y_1)$ dan $(x_2,y_2)$; fraksi kehilangan Pb $f_{\text{loss}}$ sebagai posisi titik sepanjang segmen garis.</p>
  <h4>Definisi &amp; notasi</h4><p>$t_1$ umur kristalisasi awal; $t_2$ umur peristiwa kehilangan Pb; $f_{\text{loss}} \in [0,1]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan regresi linear berbobot (mis. York regression) pada deretan titik ko-genetik; hitung titik potongnya dengan kurva concordia.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika zirkon $2000\,\text{Ma}$ kehilangan $50\%$ Pb pada $t_2=500\,\text{Ma}$, titiknya jatuh tepat di tengah segmen antara $(6{,}169, 0{,}364)$ dan $(0{,}636, 0{,}081)$. Latihan: hitung posisi $f_{\text{loss}}=0{,}20$.</p>
  <h4>Batas Cakupan</h4><p>Model dua tahap ideal; kehilangan multi-tahap di luar kesederhanaan garis tunggal.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar interpretasi saat titik U-Pb tidak konkordan.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan intersep bawah garis discordia yang sangat tersebar ($\text{MSWD}>20$) sebagai peristiwa nyata. (Schoene, 2014)</p>
  </details>

  <details>
  <summary><h3>B. Kehilangan Pb Modern versus Difusi Kontinu</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan geometris antara garis menuju titik asal $(0,0)$ dan kurva difusi Tilton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kehilangan Pb akibat pelapukan modern ($t_2=0$) dari difusi volume kontinu sepanjang sejarah kristal.</p>
  <h4>Poin bahasan</h4><p>Kasus khusus $t_2=0$ mempertahankan rasio $^{207}\text{Pb}^*/^{206}\text{Pb}^*$; lengkungan kecil kurva difusi kontinu dekat titik asal.</p>
  <h4>Definisi &amp; notasi</h4><p>Garis radial dari $(0,0)$ menuju concordia pada $t_1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada kehilangan Pb modern murni, umur $^{207}\text{Pb}^*/^{206}\text{Pb}^*$ seluruh titik tetap sama meskipun derajat diskordansi berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Sekelompok kristal dengan derajat diskordansi $10\%, 30\%, 50\%$ namun semuanya memberi $t_{76}=2500\pm 5\,\text{Ma}$ kuat mengindikasikan $t_2\approx 0$. Latihan: jelaskan mengapa hal ini tidak berlaku jika $t_2=500\,\text{Ma}$.</p>
  <h4>Batas Cakupan</h4><p>Model fisik difusi ideal; kimia pelapukan air tanah detail berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menyokong pemanfaatan umur Pb-Pb pada zirkon tua (Bab 8.C).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan garis lurus menuju $(0,0)$ tanpa menguji apakah intersep bawah berbeda nyata dari nol. (Schoene, 2014)</p>
  </details>

  <details>
  <summary><h3>C. Zirkon Warisan (*Inherited Cores*) dan Pencampuran Umur</h3></summary>
  <p><strong>Catatan:</strong> Pola titik di sepanjang garis pencampuran antara inti tua dan mantel muda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali pencampuran domain kristal pada analisis balok/spot yang melintasi batas inti–tepi.</p>
  <h4>Poin bahasan</h4><p>Posisi titik antara dua umur sejati pada concordia; ketidaksesuaian geometri dengan kehilangan Pb bila tidak ditandai pencitraan CL (katodoluminesensi).</p>
  <h4>Definisi &amp; notasi</h4><p>Fraksi massa inti $f_c$ dan tepi $1-f_c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan citra CL untuk menempatkan berkas analisis laser/ion sepenuhnya di dalam satu domain pertumbuhan tunggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Spot laser $30\,\mu\text{m}$ yang memotong $50\%$ inti $1800\,\text{Ma}$ dan $50\%$ tepi $400\,\text{Ma}$ menghasilkan umur semu di tengah garis pencampuran yang tidak bermakna fisis. Latihan: rancang strategi pengambilan titik alternatif.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi pencampuran isotop; sejarah tektonik regional tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Melengkapi panduan pemilihan titik untuk LA-ICP-MS dan SIMS (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan titik campuran inti–tepi sebagai umur kristalisasi baru. (Schoene, 2014)</p>
  </details>

  <details>
  <summary><h3>D. Persentase Diskordansi dan Ambang Penyaringan</h3></summary>
  <p><strong>Catatan:</strong> Definisi kuantitatif tingkat penyimpangan sebuah analisis terhadap kurva concordia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung persentase diskordansi dan memilih batas toleransi yang konsisten.</p>
  <h4>Poin bahasan</h4><p>Rumus umum: $\%\text{disc}=100\times(1 - t_{68}/t_{76})$ (untuk sampel tua) atau perbandingan rasio $^{206}\text{Pb}/^{238}\text{U}$ terhadap nilai konkordan; batas umum $5-10\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>$t_{68}$ umur $^{206}\text{Pb}/^{238}\text{U}$; $t_{76}$ umur $^{207}\text{Pb}/^{206}\text{Pb}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hati-hati pada sampel muda ($<500\,\text{Ma}$) di mana galat besar pada $t_{76}$ membuat rumus $t_{68}/t_{76}$ menjadi tidak stabil; gunakan uji tumpang tindih elips dengan concordia.</p>
  <h4>Contoh &amp; latihan</h4><p>Titik dengan $t_{68}=1800\,\text{Ma}$ dan $t_{76}=2000\,\text{Ma}$ memiliki diskordansi $10{,}0\%$. Latihan: hitung ulang jika $t_{68}=1940\,\text{Ma}$.</p>
  <h4>Batas Cakupan</h4><p>Metrik kendali mutu data; tidak menggantikan inspeksi visual diagram concordia (Schoene, 2014).</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk penyaringan dataset di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyaring data zirkon $100\,\text{Ma}$ dengan ambang $\%\text{disc}<5\%$ berbasis rasio $t_{68}/t_{76}$ yang bising. (Schoene, 2014)</p>
  </details>

  <details>
  <summary><h3>E. Diskordansi Terbalik (*Reverse Discordance*)</h3></summary>
  <p><strong>Catatan:</strong> Fenomena titik jatuh di sebelah kiri/atas kurva concordia ($t_{68} > t_{75}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi penyebab analitis dan fisik di balik diskordansi terbalik.</p>
  <h4>Poin bahasan</h4><p>Efek matriks SIMS/LA-ICP-MS saat kalibrasi $\text{U}/\text{Pb}$ tidak tepat; redistribusi radiogenik Pb di tingkat mikron pada kristal rusak; kehilangan U modern.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{disc} < 0$ (titik di atas kurva concordia Wetherill).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa terlebih dahulu standar primer/sekunder dalam sesi yang sama untuk menyingkirkan bias matriks kalibrasi sebelum mengusulkan mekanisme kehilangan U.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika seluruh standar sekunder dalam satu sesi melayang $+3\%$ di atas concordia, diskordansi terbalik pada sampel merupakan artefak kalibrasi. Latihan: sebutkan langkah koreksi sesi yang tepat.</p>
  <h4>Batas Cakupan</h4><p>Identifikasi artefak dan batas sistem; fisika plasma laser diuraikan singkat di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan anomali sebelum instrumen U-Pb pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua titik di atas concordia otomatis hasil pencucian uranium alamiah. (Schoene, 2014)</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Instrumentasi U-Pb (ID-TIMS, LA-ICP-MS, SIMS) dan Jaminan Mutu</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan secara kuantitatif tiga platform instrumen utama penanggalan U-Pb: resolusi ruang, presisi umur, biaya sampel, dan prosedur kendali mutu.</p>
  <details>
  <summary><h3>A. ID-TIMS dan Abrasi Kimia (CA-ID-TIMS)</h3></summary>
  <p><strong>Catatan:</strong> Teknik pengenceran isotop spektrometri massa ionisasi termal sebagai standar emas presisi U-Pb.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana *tracer* isotop ($^{205}\text{Pb}-^{233}\text{U}-^{235}\text{U}$) dan abrasi kimia mencapai presisi $<0{,}1\%$.</p>
  <h4>Poin bahasan</h4><p>Pemanasan (*annealing*) $900\,^\circ\text{C}$ diikuti pelarutan parsial HF untuk membuang zona rusak kehilangan Pb; penimbangan presisi; pengenceran isotop untuk mengeliminasi fraksinasi kimia.</p>
  <h4>Definisi &amp; notasi</h4><p>Presisi umur internal $\pm 0{,}05-0{,}1\%$; standar tracer bersama (EARTHTIME).</p>
  <h4>Rumus &amp; prosedur</h4><p>Penggunaan tracer terkalibrasi bersama menghilangkan bias sistematis antar-laboratorium sehingga memisahkan galat analitik ($X$), tracer ($Y$), dan konstanta peluruhan ($Z$).</p>
  <h4>Contoh &amp; latihan</h4><p>Zirkon $500{,}0\,\text{Ma}$ dengan presisi $0{,}05\%$ menghasilkan ketidakpastian $\pm 0{,}25\,\text{Ma}$. Latihan: bandingkan dengan presisi $2\%$ pada platform in-situ.</p>
  <h4>Batas Cakupan</h4><p>Prinsip pengukuran fisik; protokol penanganan asam HF tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur kalibrasi bagi LA-ICP-MS dan SIMS (Subbab 11.B–C).</p>
  <h4>Kesalahan umum</h4><p>Melewatkan langkah abrasi kimia pada zirkon tua yang memiliki domain metamikt tipis. (Schoene, 2014)</p>
  </details>

  <details>
  <summary><h3>B. LA-ICP-MS: Resolusi Tinggi dan Fraksinasi Laser</h3></summary>
  <p><strong>Catatan:</strong> Ablasi laser terfokus ($10-40\,\mu\text{m}$) yang diumpankan ke plasma induktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengendalikan fraksinasi $\text{Pb}/\text{U}$ yang bergantung pada kedalaman kawah laser.</p>
  <h4>Poin bahasan</h4><p>Efek pemanasan laser (*down-hole fractionation*); kalibrasi *standard-sample bracketing*; koreksi interferensi isobar $^{204}\text{Hg}$ memakai $^{202}\text{Hg}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Presisi tipikal $\pm 1-2\%$ ($2\sigma$); laju analisis ratusan titik per hari.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih rasio kedalaman-diameter kawah rendah dan samakan parameter laser antara sampel dan standar primer (mis. 91500, GJ-1).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika diameter kawah $25\,\mu\text{m}$ dan ablasi terlalu dalam ($>20\,\mu\text{m}$), rasio $^{206}\text{Pb}/^{238}\text{U}$ menyimpang linier terhadap waktu ablasi. Latihan: sebutkan strategi pemodelan regresi sinyal ke $t=0$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fisika ablasi dan koreksi rasio; konstruksi obor plasma komersial di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan metode koreksi $^{207}\text{Pb}$ (Bab 9.C).</p>
  <h4>Kesalahan umum</h4><p>Memakai standar yang berbeda matriks kristal (mis. kaca NIST) sebagai standar primer untuk zirkon. (Schoene, 2014)</p>
  </details>

  <details>
  <summary><h3>C. SIMS (SHRIMP / Cameca): Skala Sub-Mikron</h3></summary>
  <p><strong>Catatan:</strong> Bombardemen berkas ion primer ($\text{O}_2^-$) pada permukaan kristal dengan kedalaman kawah $<2\,\mu\text{m}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai keunggulan SIMS untuk kristal berlapis tipis dan sampel non-destruktif.</p>
  <h4>Poin bahasan</h4><p>Resolusi massa tinggi ($M/\Delta M > 5000$) memisahkan interferensi molekuler; kalibrasi empiris $\text{Pb}/\text{U}$ terhadap $\text{UO}/\text{U}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Spot lateral $10-25\,\mu\text{m}$; kedalaman $<2\,\mu\text{m}$; presisi $\pm 1-2\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau kestabilan kurva kalibrasi $\ln(\text{Pb}^+/\text{U}^+)$ vs $\ln(\text{UO}^+/\text{U}^+)$ pada standar referensi selama satu sesi panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sampel tepi pertumbuhan zirkon selebar $12\,\mu\text{m}$, SIMS unggul karena ablasi dangkal mencegah tembus ke inti tua. Latihan: bandingkan jumlah massa sampel yang terbuang terhadap LA-ICP-MS.</p>
  <h4>Batas Cakupan</h4><p>Prinsip sputtering ion; desain lensa elektrostatik terperinci di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan tiga platform pada Subbab 11.D.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan titik SIMS di permukaan tidak datar atau dekat rekahan yang mendistorsi ekstraksi ion. (Schoene, 2014)</p>
  </details>

  <details>
  <summary><h3>D. Matriks Perbandingan Platform dan Pemilihan Strategi</h3></summary>
  <p><strong>Catatan:</strong> Kriteria kuantitatif memilih ID-TIMS, LA-ICP-MS, atau SIMS sesuai tujuan fisika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun keputusan instrumen berdasarkan presisi, resolusi ruang, dan batas sampel.</p>
  <h4>Poin bahasan</h4><p>Perbandingan presisi ($0{,}05\%$ vs $1-2\%$ vs $1-2\%$), sifat destruktif (total vs mikro-kawah), kecepatan per sampel, dan ketahanan terhadap efek matriks.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio biaya/presisi dan kebutuhan resolusi spasial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan LA-ICP-MS untuk survei populasi besar, SIMS untuk lapisan tipis bernilai tinggi, dan CA-ID-TIMS untuk kalibrasi batas umur tunggal berpresisi tertinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menambatkan batas antar-skala waktu dengan galat $<0{,}2\,\text{Ma}$ pada $250\,\text{Ma}$, hanya CA-ID-TIMS ($<0{,}08\%$) yang memenuhi syarat. Latihan: pilih metode untuk 150 butir zirkon detrital.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan teknis fisika pengukuran; rincian harga kontrak komersial tidak dicantumkan.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan dari blok U-Pb (Bab 7–11) menuju blok K-Ar dan Ar-Ar (Bab 12–15).</p>
  <h4>Kesalahan umum</h4><p>Memaksa akurasi $\pm 0{,}2\%$ dari satu titik tunggal LA-ICP-MS tanpa verifikasi ID-TIMS. (Schoene, 2014)</p>
  </details>

  <details>
  <summary><h3>E. Pelaporan Standar $X/Y/Z$ dan Standar Sekunder</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan ketidakpastian analitik, tracer/kalibrasi, dan konstanta peluruhan sesuai rekomendasi EARTHTIME.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaporkan umur U-Pb secara transparan agar dapat dibandingkan lintas metode.</p>
  <h4>Poin bahasan</h4><p>Notasi $\pm X / Y / Z$: $X$ analitik internal, $Y$ termasuk tracer/standar, $Z$ termasuk ketidakpastian $\lambda$; peran standar sekunder buta (mis. Plešovice, Temora).</p>
  <h4>Definisi &amp; notasi</h4><p>$\sigma_X \le \sigma_Y \le \sigma_Z$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $X$ saat membandingkan dua lapisan di lab dan tracer yang sama; gunakan $Z$ saat membandingkan umur U-Pb dengan $^{40}\text{Ar}/^{39}\text{Ar}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Umur dilaporkan sebagai $251{,}941 \pm 0{,}037 / 0{,}081 / 0{,}28\,\text{Ma}$. Latihan: pilih komponen galat mana yang relevan untuk membandingkan dengan tanggal $^{40}\text{Ar}/^{39}\text{Ar}$.</p>
  <h4>Batas Cakupan</h4><p>Konvensi pelaporan fisika isotop; protokol pengelolaan metadata jurnal tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai kembali pada perbandingan lintas sistem di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan umur U-Pb dan $^{40}\text{Ar}/^{39}\text{Ar}$ memakai galat analitik internal $X$ saja. (Schoene, 2014; Renne et al., 2010)</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Fisika Peluruhan Bercabang Kalium-40 (K-Ar)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memulai bagian K-Ar dengan membedah peluruhan bercabang $^{40}\text{K}$ menjadi $^{40}\text{Ca}$ dan $^{40}\text{Ar}$, konstanta peluruhan standar, dan optimasi modern Renne (2010–2011).</p>
  <details>
  <summary><h3>A. Peluruhan Bercabang $^{40}\text{K}$ ke $^{40}\text{Ca}$ dan $^{40}\text{Ar}$</h3></summary>
  <p><strong>Catatan:</strong> Skema peluruhan ganda: $\beta^-$ ($89{,}52\%$) ke $^{40}\text{Ca}$ dan tangkapan elektron/$\beta^+$ ($10{,}48\%$) ke $^{40}\text{Ar}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan umur K-Ar dari konstanta parsial $\lambda_e$ dan $\lambda_\beta$.</p>
  <h4>Poin bahasan</h4><p>Nilai konvensi Steiger-Jäger (1977): $\lambda_e=5{,}810\times 10^{-11}\,\text{a}^{-1}$, $\lambda_\beta=4{,}962\times 10^{-10}\,\text{a}^{-1}$, $\lambda_{\text{tot}}=5{,}543\times 10^{-10}\,\text{a}^{-1}$; alasan memilih $^{40}\text{Ar}$ dibanding $^{40}\text{Ca}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$T_{1/2}=1{,}2505\,\text{Ga}$; fraksi cabang $f_{\text{Ar}}=\lambda_e/\lambda_{\text{tot}}=0{,}1048$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi fraksi cabang ke hukum peluruhan menghasilkan $t=\frac{1}{\lambda_{\text{tot}}}\ln\left(1+\frac{\lambda_{\text{tot}}}{\lambda_e}\frac{^{40}\text{Ar}^*}{^{40}\text{K}}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $t=28{,}201\,\text{Ma}$, rasio $^{40}\text{Ar}^*/^{40}\text{K}=1{,}651\times 10^{-3}$; pada $t=1000\,\text{Ma}$, rasio menjadi $7{,}764\times 10^{-2}$. Latihan: hitung rasio pada $t=100\,\text{Ma}$.</p>
  <h4>Batas Cakupan</h4><p>Persamaan ideal; pembaruan optimasi $\lambda$ Renne dibahas pada Subbab 12.B.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung untuk metode $^{40}\text{Ar}/^{39}\text{Ar}$ pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan faktor cabang $\lambda_{\text{tot}}/\lambda_e\approx 9{,}54$ dari persamaan umur. (Steiger & Jäger, 1977)</p>
  </details>

  <details>
  <summary><h3>B. Kalibrasi Ulang Konstanta $^{40}\text{K}$ (Renne 2010–2011)</h3></summary>
  <p><strong>Catatan:</strong> Pengurangan bias sistematis $\sim 1\%$ antara jam $^{40}\text{Ar}/^{39}\text{Ar}$ dan $\text{U}-\text{Pb}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara fisik penyebab selisih sistematik $\sim 1\%$ pada standar konvensi 1977.</p>
  <h4>Poin bahasan</h4><p>Perbandingan umur Fish Canyon sanidine (FCs) terhadap pasangan $\text{U}-\text{Pb}$ zirkon; optimasi gabungan $\lambda_e$ dan rasio standar ($^{40}\text{Ar}^*/^{40}\text{K}$); koreksi data LSC pada tanggapan 2011.</p>
  <h4>Definisi &amp; notasi</h4><p>$\lambda_{\text{tot}}$ revisi vs Steiger-Jäger (1977); umur acuan FCs $\approx 28{,}201\,\text{Ma}$ (astronomis) / $28{,}294\,\text{Ma}$ (Renne 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu sebutkan set konstanta peluruhan dan umur standar monitor saat melaporkan hasil $^{40}\text{Ar}/^{39}\text{Ar}$ agar konversi ulang antar-skala tetap akurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Selisih $\sim 0{,}8-1{,}0\%$ pada sampel berusia $1000\,\text{Ma}$ berarti perbedaan absolut $8-10\,\text{Ma}$ antara konstanta 1977 dan revisi modern. Latihan: hitung selisih absolut pada $100\,\text{Ma}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kalibrasi fisik konstanta; sejarah panjang konferensi geokronologi tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan ketidakpastian $^{40}\text{K}$ dengan pelaporan $X/Y/Z$ di Bab 11.E.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai konstanta Renne (2010) tanpa mencatat koreksi komentar Schwarz/Renne (2011). (Renne et al., 2010; Renne et al., 2011)</p>
  </details>

  <details>
  <summary><h3>C. Rasio $^{40}\text{K}/\text{K}_{\text{total}}$ dan Pengukuran Konsentrasi Kalium</h3></summary>
  <p><strong>Catatan:</strong> Pemanfaatan kelimpahan konstan $^{40}\text{K}/\text{K}=0{,}01167\%$ atom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah mol $^{40}\text{K}$ dari kadar berat $\text{K}_2\text{O}$ sampel pada metode K-Ar klasik.</p>
  <h4>Poin bahasan</h4><p>Fraksi massa kalium; isotop $^{39}\text{K}$ ($93{,}258\%$) dan $^{41}\text{K}$ ($6{,}730\%$); teknik fotometri nyala, ICP-OES, atau ID-MS pada alikuot terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>$n_{^{40}\text{K}} = 0{,}0001167 \times n_{\text{K}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada metode K-Ar klasik, pengukuran K dan Ar dilakukan pada dua pecahan sampel berbeda sehingga menuntut homogenitas sampel tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sampel $1\,\text{g}$ mengandung $5{,}0\%$ massa K ($1{,}279\,\text{mmol K}$) memiliki $1{,}492\times 10^{-7}\,\text{mol}$ $^{40}\text{K}$. Latihan: hitung jumlah mol $^{40}\text{K}$ bila kadar K turun ke $1{,}0\%$.</p>
  <h4>Batas Cakupan</h4><p>Metode K-Ar klasik; pengukuran simultan K sebagai $^{39}\text{Ar}$ dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan keterbatasan alikuot terpisah yang mendorong lahirnya $^{40}\text{Ar}/^{39}\text{Ar}$.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sampel heterogen (seperti butiran fenokris) memiliki kadar K identik pada dua alikuot berbeda. (Steiger & Jäger, 1977)</p>
  </details>

  <details>
  <summary><h3>D. Ekstraksi Gas Argon dan Pengenceran Isotop $^{38}\text{Ar}$</h3></summary>
  <p><strong>Catatan:</strong> Peleburan sampel dalam ruang vakum ultratinggi (UHV) menggunakan spike $^{38}\text{Ar}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip penghitungan volume mutlak $^{40}\text{Ar}$ radiogenik menggunakan tracer gas mulia.</p>
  <h4>Poin bahasan</h4><p>Furnace induksi/laser; pemurnian gas aktif memakai *getter* Zr-Al untuk membuang $\text{H}_2\text{O}$, $\text{CO}_2$, $\text{N}_2$; rasio terukur $^{40}\text{Ar}/^{38}\text{Ar}$ dan $^{36}\text{Ar}/^{38}\text{Ar}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$^{40}\text{Ar}^* = {}^{40}\text{Ar}_m - 295{,}5\,({}^{36}\text{Ar}_m)$ (atau $298{,}56$ menurut Lee et al. 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur rasio isotop terhadap spike $^{38}\text{Ar}$ dalam mode statik spektrometer massa sektor magnetik tanpa menyalakan pompa vakum.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan spike $^{38}\text{Ar}$ terkalibrasi, setiap perubahan kecil efisiensi ionisasi tidak merusak akurasi rasio $^{40}\text{Ar}/^{38}\text{Ar}$. Latihan: jelaskan efek bila pompa ion tetap terbuka saat pengukuran.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fisika pengukuran gas mulia; skema mekanik katup UHV tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Prasyarat memahami koreksi argon atmosfer di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan koreksi interferensi $^{36}\text{HCl}^+$ terhadap puncak massa $36$ yang memalsukan koreksi atmosfer. (Steiger & Jäger, 1977)</p>
  </details>

  <details>
  <summary><h3>E. Pemilihan Mineral Pembawa Kalium untuk K-Ar</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan kadar K dan suhu penutupan $T_c$ sanidin, muskovit, biotit, dan hornblende.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih mineral yang paling tahan terhadap kehilangan argon dan memiliki sinyal radiogenik kuat.</p>
  <h4>Poin bahasan</h4><p>Sanidin ($\text{K}$ tinggi, retensi baik), muskovit ($T_c\approx 350\,^\circ\text{C}$), biotit ($T_c\approx 300\,^\circ\text{C}$), hornblende ($T_c\approx 500\,^\circ\text{C}$, K rendah).</p>
  <h4>Definisi &amp; notasi</h4><p>Kadar $\text{K}_2\text{O}$ ($\%$ berat) dan $T_c$ ($^\circ\text{C}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Utamakan sanidin segar untuk penentuan umur erupsi cepat; gunakan hornblende hanya bila membutuhkan ketahanan termal tinggi dan sadar akan risiko argon berlebih.</p>
  <h4>Contoh &amp; latihan</h4><p>Sanidin dengan $10\%$ $\text{K}_2\text{O}$ menghasilkan $^{40}\text{Ar}^*$ sepuluh kali lebih banyak dibanding hornblende $1\%$ $\text{K}_2\text{O}$ pada umur sama. Latihan: pilih mineral terbaik untuk tuf muda $1\,\text{Ma}$.</p>
  <h4>Batas Cakupan</h4><p>Sifat retensi termal dan kadar K; tidak membahas identifikasi petrografi mikroskopis rinci.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis kehilangan dan kelebihan Ar pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan plagioklas teralterasi serisit untuk K-Ar tanpa memeriksa adanya kontaminasi mineral sekunder. (Renne et al., 2010)</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Argon Atmosfer, Argon Berlebih, dan Kehilangan Argon</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas tiga gangguan fisik paling krusial dalam kronometer K-Ar: kontaminasi udara ($^{40}\text{Ar}/^{36}\text{Ar}$), argon berlebih (*excess Ar*), dan kehilangan argon difusif.</p>
  <details>
  <summary><h3>A. Koreksi Argon Atmosfer dan Persentase $^{40}\text{Ar}^*$</h3></summary>
  <p><strong>Catatan:</strong> Pengurangan kontaminasi argon udara menggunakan rasio atmosfer standar dan isotop $^{36}\text{Ar}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung fraksi $^{40}\text{Ar}^*$ radiogenik dan dampaknya pada pembesaran galat umur.</p>
  <h4>Poin bahasan</h4><p>Rasio udara Nier ($295{,}5$) vs Lee ($298{,}56$); faktor perbesaran ketidakpastian ketika $\%^{40}\text{Ar}^* < 20\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\%^{40}\text{Ar}^* = \frac{^{40}\text{Ar}_m - R_{\text{atm}}\,^{36}\text{Ar}_m}{^{40}\text{Ar}_m}\times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika sampel hanya memiliki $5\%$ $^{40}\text{Ar}^*$, galat kecil pada pengukuran $^{36}\text{Ar}$ membesar hingga sekitar $20$ kali lipat pada umur akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sampel dengan $^{40}\text{Ar}/^{36}\text{Ar}=328{,}3$ (dengan $R_{\text{atm}}=295{,}5$), fraksi radiogenik hanya $10{,}0\%$. Latihan: hitung fraksi radiogenik bila rasio naik ke $591{,}0$.</p>
  <h4>Batas Cakupan</h4><p>Koreksi standar udara; metode isochron bebas-asumsi dibahas pada Bab 14.C (Renne et al., 2010).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batas bawah umur efektif K-Ar pada basal muda.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan umur K-Ar berpresisi tinggi pada sampel dengan $\%^{40}\text{Ar}^* < 2\%$ tanpa memeriksa korelasi galat. (Renne et al., 2010)</p>
  </details>

  <details>
  <summary><h3>B. Fisika Argon Berlebih (*Excess* $^{40}\text{Ar}$) pada Sampel Muda</h3></summary>
  <p><strong>Catatan:</strong> Inklusi argon radiogenik tua yang terperangkap saat pendinginan cepat atau tekanan fluida tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung bias umur relatif akibat komponen $^{40}\text{Ar}$ berlebih yang konstan.</p>
  <h4>Poin bahasan</h4><p>Perbedaan antara *excess Ar* (terperangkap dari lingkungan) dan *inherited Ar* (sisa kristal tua); dampak paling parah pada batuan vulkanik berumur $<5\,\text{Ma}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta t_{\text{bias}} = t_{\text{semu}} - t_{\text{asli}}$; rasio $^{40}\text{Ar}_{\text{ex}}/^{40}\text{K}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada umur muda, pergeseran absolut akibat $^{40}\text{Ar}_{\text{ex}}$ tetap hampir konstan sehingga bias persentase melonjak tajam saat $t_{\text{asli}} \to 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Tambahan $^{40}\text{Ar}_{\text{ex}}/^{40}\text{K}=10^{-5}$ memberi bias $+0{,}172\,\text{Ma}$: berarti $+34{,}4\%$ pada sampel $0{,}5\,\text{Ma}$, $+17{,}2\%$ pada $1{,}0\,\text{Ma}$, dan hanya $+3{,}4\%$ pada $5{,}0\,\text{Ma}$. Latihan: hitung bias pada $0{,}2\,\text{Ma}$.</p>
  <h4>Batas Cakupan</h4><p>Model bias aditif sederhana; teknik deteksi isochron terbalik dibahas di Bab 14.C.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan utama mengapa K-Ar klasik rawan bias pada sampel muda.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rasio atmosfer $295{,}5$ pasti berlaku tanpa menguji keberadaan *excess Ar*. (Renne et al., 2010)</p>
  </details>

  <details>
  <summary><h3>C. Kehilangan Argon Difusif dan Profil Reset Termal</h3></summary>
  <p><strong>Catatan:</strong> Pelepasan atom gas mulia $^{40}\text{Ar}$ yang tidak terikat secara kimiawi dalam kisi kristal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan geometri pelepasan gas dengan bentuk spektrum umur bertahap (*step-heating*).</p>
  <h4>Poin bahasan</h4><p>Energi aktivasi rendah untuk situs tertepi vs energi tinggi untuk inti kristal; pola tangga naik (*staircase*) pada spektrum umur.</p>
  <h4>Definisi &amp; notasi</h4><p>Fraksi gas terlepas $f_{39}$ terhadap suhu langkah pemanasan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Model difusi Fickian dalam domain bola atau pelat memprediksi fraksi kehilangan gas sebagai fungsi suhu dan durasi pemanasan ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Kehilangan $20\%$ argon di tepi kristal pada peristiwa pemanasan belakangan menghasilkan umur langkah awal rendah yang naik menuju nilai plateau di suhu tinggi. Latihan: bedakan pola kehilangan Ar dari *excess Ar* berbentuk pelana (*saddle*).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi pola difusi; termokronologi MDD multi-domain mendalam berada di luar fokus buku.</p>
  <h4>Keterkaitan</h4><p>Melandasi interpretasi spektrum $^{40}\text{Ar}/^{39}\text{Ar}$ pada Bab 14.B.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan seluruh langkah gas menjadi satu umur total (*total fusion age*) ketika terjadi kehilangan Ar parsial. (Renne et al., 2010)</p>
  </details>

  <details>
  <summary><h3>D. Argon Akibat Alterasi Hidrotermal dan Efek Rekoil $^{39}\text{Ar}$</h3></summary>
  <p><strong>Catatan:</strong> Gangguan fisik akibat pelapukan kristal serta perpindahan atom $^{39}\text{Ar}$ selama iradiasi neutron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan artefak rekoil laboratorium dari gangguan termal alamiah.</p>
  <h4>Poin bahasan</h4><p>Jarak rekoil $^{39}\text{Ar}$ ($\sim 0{,}1\,\mu\text{m}$) keluar dari tepi butir sangat halus (lempung, glaukonit) menaikkan umur semu; solusi enkapsulasi vakum.</p>
  <h4>Definisi &amp; notasi</h4><p>$f_{\text{rekoil}}$ fraksi $^{39}\text{Ar}$ yang hilang dari kisi padat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan enkapsulasi ampul kuarsa vakum untuk menangkap $^{39}\text{Ar}$ yang terlepas sehingga rasio umur total (*total gas*) tetap terukur benar.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $10\%$ $^{39}\text{Ar}$ terlempar keluar dari mineral berukuran $1\,\mu\text{m}$, umur semu tanpa enkapsulasi naik sekitar $+11\%$. Latihan: hitung kenaikan bila $f_{\text{rekoil}}=0{,}05$.</p>
  <h4>Batas Cakupan</h4><p>Analisis efek fisik nuklir saat iradiasi; reaksi pengganggu K/Ca dibahas pada Bab 14.D.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ukuran butir sampel dengan ketepatan $^{40}\text{Ar}/^{39}\text{Ar}$.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan umur semu tinggi pada lempung halus sebagai usia tua asli tanpa memeriksa rekoil. (Renne et al., 2010)</p>
  </details>

  <details>
  <summary><h3>E. Deteksi Dini Kontaminasi Menggunakan Rasio $\text{Ca}/\text{K}$ dan $\text{Cl}/\text{K}$</h3></summary>
  <p><strong>Catatan:</strong> Pemanfaatan $^{37}\text{Ar}$ (dari Ca) dan $^{38}\text{Ar}$ (dari Cl) sebagai pelacak kimia in-situ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memantau keseragaman fasa mineral selama pemanasan bertahap.</p>
  <h4>Poin bahasan</h4><p>Rasio $\text{Ca}/\text{K}$ proporsional terhadap $^{37}\text{Ar}_{\text{Ca}}/^{39}\text{Ar}_{\text{K}}$; lonjakan rasio menandakan peleburan fasa pengotor (mis. plagioklas atau inklusi fluida).</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{\text{Ca/K}} = c_{\text{Ca}}\,(^{37}\text{Ar}/^{39}\text{Ar})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati apakah langkah pembentuk plateau memiliki rasio $\text{Ca}/\text{K}$ dan $\text{Cl}/\text{K}$ yang datar dan sesuai komposisi mineral target.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sanidin murni, lonjakan $\text{Ca}/\text{K}$ pada langkah suhu rendah mengindikasikan kontaminasi fasa sekunder sehingga langkah tersebut harus dikecualikan. Latihan: tafsirkan lonjakan $\text{Cl}/\text{K}$ yang beriringan dengan umur sangat tua.</p>
  <h4>Batas Cakupan</h4><p>Diagnostik fisika-isotop iradiasi; detail mineralogi kimiawi berada di luar fokus utama.</p>
  <h4>Keterkaitan</h4><p>Menyokong verifikasi plateau pada Bab 14.B.</p>
  <h4>Kesalahan umum</h4><p>Menerima langkah suhu rendah berumur anomal sebagai bagian dari plateau tanpa memeriksa plot $\text{Ca}/\text{K}$. (Renne et al., 2010)</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Metode 40Ar/39Ar, Parameter J, dan Spektrum Plateau</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas lompatan metodologis dari K-Ar ke $^{40}\text{Ar}/^{39}\text{Ar}$ melalui aktivasi neutron, parameter fluks $J$, spektrum pemanasan bertahap, dan isochron terbalik.</p>
  <details>
  <summary><h3>A. Aktivasi Neutron $^{39}\text{K}(n,p)^{39}\text{Ar}$ dan Parameter $J$</h3></summary>
  <p><strong>Catatan:</strong> Pengubahan sebagian kalium stabil menjadi gas argon untuk diukur pada alikuot yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan umur $^{40}\text{Ar}/^{39}\text{Ar}$ dan cara menentukan parameter $J$ dari standar monitor.</p>
  <h4>Poin bahasan</h4><p>Iradiasi neutron cepat; definisi $J=(e^{\lambda_{\text{tot}}t_m}-1)/F_m$; keuntungan utama rasio tunggal tanpa menimbang konsentrasi mutlak K atau Ar.</p>
  <h4>Definisi &amp; notasi</h4><p>$F = {}^{40}\text{Ar}^*/^{39}\text{Ar}_K$; $t_m$ umur standar monitor (mis. FCs $28{,}201\,\text{Ma}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun standar monitor diapit di antara sampel dalam paket iradiasi; ukur $J$ sepanjang posisi paket untuk interpolasi gradien fluks neutron.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $J=0{,}00500$, nilai $F=1{,}0$ memberi $t=9{,}00\,\text{Ma}$; $F=5{,}0$ memberi $44{,}55\,\text{Ma}$; dan $F=20{,}0$ memberi $171{,}95\,\text{Ma}$. Latihan: hitung $t$ saat $F=2{,}0$ dan $J=0{,}00500$.</p>
  <h4>Batas Cakupan</h4><p>Persamaan ideal; reaksi pengganggu K dan Ca dibahas pada Subbab 14.D.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar operasional untuk Subbab 14.B–C.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan monitor hanya di satu ujung kapsul sehingga mengabaikan gradien fluks neutron. (Renne et al., 2010)</p>
  </details>

  <details>
  <summary><h3>B. Spektrum Pemanasan Bertahap (*Step-Heating*) dan Kriteria Plateau</h3></summary>
  <p><strong>Catatan:</strong> Pelepasan gas argon berurutan dari suhu rendah ke peleburan total menggunakan laser CO$_2$ atau tanur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kriteria kuantitatif untuk menerima sebuah *plateau age* yang valid.</p>
  <h4>Poin bahasan</h4><p>Kriteria standar: $\ge 3$ langkah berurutan; mencakup $\ge 50\%$ (sering $\ge 70\%$) total $^{39}\text{Ar}_K$; tumpang tindih pada $2\sigma$; MSWD mendekati $1$.</p>
  <h4>Definisi &amp; notasi</h4><p>$t_p$ umur plateau; $P_{\text{fit}}$ probabilitas kecocokan statistik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rata-rata berbobot langkah plateau; bandingkan terhadap umur gas total (*integrated age*) untuk mendeteksi gangguan difusi atau excess Ar.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 6 langkah berurutan membawa $78\%$ $^{39}\text{Ar}_K$ dengan $\text{MSWD}=1{,}1$, plateau diterima. Jika 3 langkah hanya membawa $35\%$, data belum membentuk plateau yang kuat. Latihan: evaluasi dua kasus batas.</p>
  <h4>Batas Cakupan</h4><p>Kriteria statistik spektrum; analisis sejarah pendinginan lambat MDD di luar fokus.</p>
  <h4>Keterkaitan</h4><p>Berdampingan dengan uji isochron terbalik di Subbab 14.C.</p>
  <h4>Kesalahan umum</h4><p>Memilih secara subjektif dua langkah yang kebetulan mirip untuk disebut plateau. (Renne et al., 2010)</p>
  </details>

  <details>
  <summary><h3>C. Diagram Isochron Terbalik ($^{36}\text{Ar}/^{40}\text{Ar}$ vs $^{39}\text{Ar}/^{40}\text{Ar}$)</h3></summary>
  <p><strong>Catatan:</strong> Metode bebas-asumsi rasio atmosfer yang sekaligus mendeteksi *excess Ar*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca umur dari intersep sumbu-$X$ dan komposisi argon terjebak dari intersep sumbu-$Y$.</p>
  <h4>Poin bahasan</h4><p>Keunggulan korelasi galat rendah dibanding isochron normal ($^{40}\text{Ar}/^{36}\text{Ar}$ vs $^{39}\text{Ar}/^{36}\text{Ar}$); pengujian apakah intersep $Y$ sama dengan $1/295{,}5$ ($0{,}003384$) atau $1/298{,}56$ ($0{,}003349$).</p>
  <h4>Definisi &amp; notasi</h4><p>$X={}^{39}\text{Ar}_K/^{40}\text{Ar}$; $Y={}^{36}\text{Ar}/^{40}\text{Ar}$; $F_{\text{iso}}=1/X_{\text{int}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika intersep sumbu-$Y$ secara statistik lebih rendah dari $0{,}00335$ (artinya $^{40}\text{Ar}/^{36}\text{Ar}>298{,}56$), terbukti ada *excess Ar* sehingga umur isochron lebih akurat daripada plateau.</p>
  <h4>Contoh &amp; latihan</h4><p>Intersep $X=0{,}200$ dengan $J=0{,}00500$ memberi $F=5{,}00$ ($t=44{,}55\,\text{Ma}$), bahkan jika intersep $Y$ turun ke $0{,}0025$ ($^{40}\text{Ar}/^{36}\text{Ar}=400$). Latihan: hitung umur bila $X_{\text{int}}=0{,}500$.</p>
  <h4>Batas Cakupan</h4><p>Persyaratan sebaran titik yang cukup lebar pada sumbu $X$; koreksi nuklir dilakukan lebih dulu.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar verifikasi utama terhadap hasil Bab 13.B dan 14.B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan intersep $Y$ yang sangat jauh dari rasio udara padahal menandakan komponen *excess Ar* tak homogen. (Renne et al., 2010)</p>
  </details>

  <details>
  <summary><h3>D. Koreksi Reaksi Nuklir Pengganggu pada Iradiasi</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan isotop $^{36}\text{Ar}$, $^{39}\text{Ar}$, dan $^{40}\text{Ar}$ yang berasal dari Ca dan K saat iradiasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan faktor koreksi garam Ca dan K murni untuk mencegah bias umur.</p>
  <h4>Poin bahasan</h4><p>Reaksi utama: $^{40}\text{Ca}(n,n\alpha)^{36}\text{Ar}$, $^{42}\text{Ca}(n,\alpha)^{39}\text{Ar}$, dan $^{40}\text{K}(n,p)^{40}\text{Ar}$; peluruhan cepat $^{37}\text{Ar}$ ($T_{1/2}=35{,}0\,\text{hari}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor koreksi reaktor $(^{39}\text{Ar}/^{37}\text{Ar})_{\text{Ca}}$, $(^{36}\text{Ar}/^{37}\text{Ar})_{\text{Ca}}$, $(^{40}\text{Ar}/^{39}\text{Ar})_K$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur garam $\text{CaF}_2$ dan $\text{K}_2\text{SO}_4$ yang diiradiasi bersamaan dengan sampel; koreksi juga peluruhan $^{37}\text{Ar}$ sejak tanggal akhir iradiasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sampel berusia $<1\,\text{Ma}$ dengan kadar K rendah, produksi $^{40}\text{Ar}_K$ di reaktor dapat menyumbang bias nyata bila tidak dikoreksi. Latihan: sebutkan dampak jika pengukuran ditunda terlalu lama (>6 bulan) bagi $^{37}\text{Ar}$.</p>
  <h4>Batas Cakupan</h4><p>Koreksi fisika reaktor untuk $^{40}\text{Ar}/^{39}\text{Ar}$; proteksi radiasi reaktor di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi praproses data sebelum plotting isochron terbalik (Subbab 14.C).</p>
  <h4>Kesalahan umum</h4><p>Menunda pengukuran sampel kaya Ca hingga $^{37}\text{Ar}$ meluruh habis sehingga koreksi Ca gagal. (Renne et al., 2010)</p>
  </details>

  <details>
  <summary><h3>E. Ketidakpastian Total, Standar Sekunder, dan Diskriminasi Massa</h3></summary>
  <p><strong>Catatan:</strong> Penggabungan galat analitik, parameter $J$, koreksi reaktor, dan konstanta $^{40}\text{K}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung diskriminasi massa spektrometer dari pengukuran udara standar dan menyusun galat total.</p>
  <h4>Poin bahasan</h4><p>Kalibrasi pipet udara untuk menentukan diskriminasi per satuan massa (AMU); kontrol standar sekunder (mis. Taylor Creek Rhyolite / Alder Creek Sanidine).</p>
  <h4>Definisi &amp; notasi</h4><p>$D_{\text{mass}}=(R_{\text{ukur}}/R_{\text{benar}})^{1/\Delta m}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Laporkan tiga tingkat ketidakpastian: analitik saja, termasuk galat $J$, dan penuh (termasuk konstanta peluruhan dan umur monitor).</p>
  <h4>Contoh &amp; latihan</h4><p>Bila rasio udara terukur $^{40}\text{Ar}/^{36}\text{Ar}=301{,}0$ dibanding nilai acuan $298{,}56$, koreksi diskriminasi $\Delta m=4$ adalah $0{,}20\%$ per AMU. Latihan: hitung dampaknya pada rasio $^{40}\text{Ar}/^{39}\text{Ar}$ ($\Delta m=1$).</p>
  <h4>Batas Cakupan</h4><p>Metrik kalibrasi akhir; perbandingan langsung dengan U-Pb dibahas di Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menutup blok $^{40}\text{Ar}/^{39}\text{Ar}$ sebelum mengulas prinsip AMS di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan ketidakpastian $J$ dan umur standar saat membandingkan tanggal dari dua iradiasi berbeda. (Renne et al., 2010; Renne et al., 2011)</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Keterbatasan, Bias Sistematis, dan Protokol Kualitas K-Ar/Ar-Ar</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum skenario kegagalan fisik kronometer berbasis argon, teknik peleburan kristal tunggal, serta verifikasi keandalan data di batas bawah dan batas atas umur.</p>
  <details>
  <summary><h3>A. Penanggalan Kristal Tunggal (*Single-Crystal Laser Fusion*)</h3></summary>
  <p><strong>Catatan:</strong> Identifikasi populasi kontaminan (xenokris) yang tidak terlihat pada analisis kumpulan butir (*bulk*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan distribusi probabilitas umur dari puluhan butir sanidin tunggal untuk mengisolasi populasi termuda yang konsisten.</p>
  <h4>Poin bahasan</h4><p>Keunggulan laser fusi total pada butir individu; deteksi bimodalitas/ekor tua akibat kontaminasi; filter statistik deviasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Distribusi KDE/histogram umur butir tunggal; umur rata-rata berbobot populasi utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buang ekor umur tua akibat xenokris hanya bila terpisah jelas secara statistik ($>2-3\sigma$) dan didukung evaluasi kimia/optik.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 20 butir sanidin, 17 butir berkumpul di $1{,}20\pm 0{,}01\,\text{Ma}$ dan 3 butir di $1{,}8-4{,}2\,\text{Ma}$; rata-rata *bulk* akan bias ke atas sekitar $+0{,}3\,\text{Ma}$. Latihan: hitung selisihnya terhadap populasi utama.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada strategi sampling statistik; prosedur petrografi optik berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemanasan bertahap di Bab 14.B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rata-rata semua 20 butir tanpa menyaring xenokris tua yang nyata. (Renne et al., 2010)</p>
  </details>

  <details>
  <summary><h3>B. Batas Bawah Umur K-Ar dan Ar-Ar pada Skala Kuarter</h3></summary>
  <p><strong>Catatan:</strong> Tantangan rasio sinyal-terhadap-derau pada sampel berumur $<100\,\text{ka}$ hingga beberapa ribu tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kuantitas gas radiogenik minimum yang diperlukan spektrometer modern agar umur dapat dibedakan dari nol.</p>
  <h4>Poin bahasan</h4><p>Kombinasi $\text{K}_2\text{O}$ tinggi, massa sampel memadai, blanko instrumen ultrarendah, dan detektor multi-kolektor Faradays/CDD generasi baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju produksi $^{40}\text{Ar}^* \approx 5{,}81\times 10^{-11}\,\text{mol/mol } ^{40}\text{K/tahun}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk umur $10\,\text{ka}$, fraksi $^{40}\text{Ar}^*/^{40}\text{K}$ hanya $5{,}81\times 10^{-7}$ sehingga blanko instrumen harus ditekan hingga tingkat sub-femtomol.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $t=10\,\text{ka}$ dengan $1\%$ $^{40}\text{Ar}^*$, galat kecil pada koreksi udara langsung mendominasi ketidakpastian umur. Latihan: sebutkan syarat mineral agar penanggalan Ar-Ar $<50\,\text{ka}$ berhasil.</p>
  <h4>Batas Cakupan</h4><p>Batas fisika instrumen; tidak membahas aplikasi arkeologi spesifik.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan area tumpang tindih dengan batas atas $^{14}\text{C}$ ($30-55\,\text{ka}$, Bab 19).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kontribusi blanko dingin (*cold blank*) saat menganalisis sampel ultramuda. (Renne et al., 2010)</p>
  </details>

  <details>
  <summary><h3>C. Ketahanan Blanko dan Efek Memori Spektrometer</h3></summary>
  <p><strong>Catatan:</strong> Sisa gas argon dari sampel tua yang tertinggal di dinding baja tahan karat atau filamen sumber ion.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang urutan analisis sampel dan siklus *bake-out* guna menekan efek memori.</p>
  <h4>Poin bahasan</h4><p>Pelepasan bertahap argon adsorpsi; kenaikan blanko setelah analisis sampel berumur miliar tahun atau tinggi-*excess Ar*; pengukuran blanko di antara setiap 2–3 sampel.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju naik blanko (*growth curve* statik) dan tingkat pengurangan memori.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan sampel berdasarkan kisaran umur (muda lebih dulu, tua di akhir) dan periksa tren blanko terhadap waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila sampel $1000\,\text{Ma}$ meninggalkan sisa $0{,}1\%$ di ruang vakum, analisis berikutnya berupa sampel $1\,\text{Ma}$ akan tampak $+100\%$ lebih tua. Latihan: rancang urutan analisis 5 sampel berbeda umur.</p>
  <h4>Batas Cakupan</h4><p>Prosedur kendali mutu vakum laboratorium; teknik fabrikasi katup logam tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan manajemen memori pada sumber ion AMS (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Mengukur blanko hanya sekali di pagi hari lalu menggunakannya untuk seluruh sesi seharian. (Renne et al., 2010)</p>
  </details>

  <details>
  <summary><h3>D. Validasi Konsistensi Silang di Dalam Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Pengujian berkala rasio umur dua standar berbeda ($R$-value) guna mengeliminasi ketergantungan pada umur absolut standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung *intercalibration factor* ($R$-value) dan mengonversi data lama ke skala kalibrasi terbaru.</p>
  <h4>Poin bahasan</h4><p>Definisi $R=F_a/F_b=(e^{\lambda t_a}-1)/(e^{\lambda t_b}-1)$; sifat kebal terhadap perubahan $\lambda$ untuk koreksi antar-standar.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{\text{FCs/GA1550}}$ sebagai jembatan kalibrasi internasional.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan dan publikasikan rasio $F$ mentah bersama nama standar sehingga publikasi lama mudah dikonversi ulang saat konstanta peluruhan diperbarui.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dua laboratorium sepakat pada $R=0{,}282\pm 0{,}001$ antara dua standar, perbedaan umur akhir keduanya murni berasal dari pilihan nilai acuan standar. Latihan: jelaskan keunggulan menyimpan $R$ dibanding umur saja.</p>
  <h4>Batas Cakupan</h4><p>Konvensi metrik interkalibrasi; pengelolaan basis data publik di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 12.B dengan perbandingan lintas sistem di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Hanya mempublikasikan umur akhir dalam Ma tanpa menyertakan nilai $F$ atau $J$. (Renne et al., 2010; Renne et al., 2011)</p>
  </details>

  <details>
  <summary><h3>E. Daftar Periksa Audit Kelayakan Data Ar-Ar</h3></summary>
  <p><strong>Catatan:</strong> Prosedur verifikasi 6 poin sebelum menerbitkan umur $^{40}\text{Ar}/^{39}\text{Ar}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah suatu dataset $^{40}\text{Ar}/^{39}\text{Ar}$ siap dipakai untuk interpretasi ilmiah.</p>
  <h4>Poin bahasan</h4><p>Verifikasi: (1) $\%^{40}\text{Ar}^*$ memadai; (2) plateau $\ge 50\%$ $^{39}\text{Ar}_K$; (3) isochron terbalik selaras; (4) rasio $\text{Ca}/\text{K}$ stabil; (5) konstanta dan monitor terdokumentasi; (6) MSWD wajar.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor kelayakan terstruktur berbasis ambang kuantitatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika salah satu dari poin (1)–(3) gagal, tandai data sebagai informatif terbatas dan selidiki gangguan fisik (*excess Ar*, kehilangan Ar, atau alterasi).</p>
  <h4>Contoh &amp; latihan</h4><p>Dataset dengan plateau cantik ($80\%$ $^{39}\text{Ar}$) namun intersep isochron $Y$ memberi $^{40}\text{Ar}/^{36}\text{Ar}=380\pm 15$ wajib ditandai mengandung *excess Ar*. Latihan: susun keputusan akhir dari contoh data semu tersebut.</p>
  <h4>Batas Cakupan</h4><p>Protokol evaluasi akhir untuk bagian argon; bukan panduan penulisan naskah jurnal.</p>
  <h4>Keterkaitan</h4><p>Menutup blok K-Ar/Ar-Ar (Bab 12–15) menuju AMS (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Menerima umur plateau tanpa pernah membandingkannya dengan intersep isochron terbalik. (Renne et al., 2010)</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Prinsip Fisika Accelerator Mass Spectrometry (AMS)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mengapa spektrometer massa konvensional gagal mengukur $^{14}\text{C}$ pada kadar $10^{-12}-10^{-15}$ dan bagaimana akselerator tandem menyingkirkan isobar $^{14}\text{N}$ serta molekul pengganggu.</p>
  <details>
  <summary><h3>A. Penghitungan Atom versus Penghitungan Peluruhan</h3></summary>
  <p><strong>Catatan:</strong> Keunggulan faktor $\sim 10^5-10^6$ kali pada sensitivitas AMS dibanding pencacahan radiometrik klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perbandingan efisiensi waktu antara mendeteksi atom $^{14}\text{C}$ langsung dan menunggu peluruhannya.</p>
  <h4>Poin bahasan</h4><p>Hubungan $N=A\tau_{\text{Cam}}$: untuk $^{14}\text{C}$, setiap $1$ peluruhan per detik diwakili $\sim 2{,}6\times 10^{11}$ atom; penyusutan massa sampel dari gram menjadi sub-miligram.</p>
  <h4>Definisi &amp; notasi</h4><p>$N_{14}$ jumlah atom; $A$ aktivitas (Bq); $\varepsilon_{\text{AMS}}$ efisiensi total instrumen ($\sim 1-5\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah cacahan teoritis dalam waktu $t$: $C_{\text{decay}} = \varepsilon_d (N/\tau) t$ vs $C_{\text{AMS}} = \varepsilon_{\text{AMS}} N$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari $1{,}0\,\text{mg}$ karbon modern ($5{,}916\times 10^7$ atom $^{14}\text{C}$), efisiensi AMS $1\%$ mampu mengumpulkan hingga $5{,}9\times 10^5$ atom tanpa menunggu ribuan jam. Latihan: hitung perbandingan rasio untuk isotop lebih panjang seperti $^{10}\text{Be}$ ($T_{1/2}=1{,}39\,\text{Ma}$).</p>
  <h4>Batas Cakupan</h4><p>Analisis fisika prinsip; desain ruang lab dan perisai akselerator diringkas pada Bab 17–18.</p>
  <h4>Keterkaitan</h4><p>Menjawab keterbatasan massa yang ditemukan pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira AMS tetap memerlukan sampel beberapa gram seperti pencacahan beta klasik. (Synal, 2013)</p>
  </details>

  <details>
  <summary><h3>B. Masalah Isobar $^{14}\text{N}$ dan Solusi Ion Negatif</h3></summary>
  <p><strong>Catatan:</strong> Penghapusan latar isobar bermassa sama ($M\approx 14\,\text{u}$) yang jumlahnya $10^{12}$ kali lipat $^{14}\text{C}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara fisika kuantum mengapa ion negatif $\text{N}^-$ tidak stabil sedangkan $\text{C}^-$ stabil.</p>
  <h4>Poin bahasan</h4><p>Afinitas elektron karbon ($+1{,}26\,\text{eV}$) positif sedangkan nitrogen negatif (tidak membentuk ion negatif stabil); eliminasi alami $^{14}\text{N}$ di sumber ion sputter sesium.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta M/M$ untuk memisahkan $^{14}\text{C}-^{14}\text{N}$ membutuhkan resolusi $>80{,}000$ bila menggunakan ion positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Memakai sumber ion negatif langsung memangkas latar $^{14}\text{N}$ beberapa belas orde besaran sebelum berkas masuk ke magnet analisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika berkas ion positif biasa digunakan, rasio $^{14}\text{N}/^{14}\text{C}$ atmosfer membuat puncak $^{14}\text{C}$ tenggelam sepenuhnya di kaki puncak $^{14}\text{N}$. Latihan: bandingkan tantangan serupa pada pasangan $^{10}\text{Be}-^{10}\text{B}$.</p>
  <h4>Batas Cakupan</h4><p>Mekanisme eliminasi isobar $^{14}\text{C}$; isotop kosmogenik lain dibahas ringkas pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan langkah eliminasi molekul di Subbab 16.C.</p>
  <h4>Kesalahan umum</h4><p>Beranggapan magnet sektor biasa sudah cukup memisahkan $^{14}\text{C}$ dari $^{14}\text{N}$ pada massa rendah. (Synal, 2013)</p>
  </details>

  <details>
  <summary><h3>C. Pemecahan Molekul Isobar ($^{13}\text{CH}^-$, $^{12}\text{CH}_2^-$)</h3></summary>
  <p><strong>Catatan:</strong> Penghancuran pengganggu molekuler bermassa $14$ pada terminal tegangan tinggi akselerator tandem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme pengupasan elektron (*stripping*) dan ketidakstabilan ion molekul bermuatan ganda/tiga.</p>
  <h4>Poin bahasan</h4><p>Tegangan terminal ($0{,}2-6\,\text{MV}$); tumbukan di *stripper* gas (Ar/He) atau foil karbon tipis; muatan akhir $1+$, $3+$, atau $4+$; ledakan Coulomb memisahkan atom penyusun molekul.</p>
  <h4>Definisi &amp; notasi</h4><p>$E_k = (q+1)eV_T$ energi kinetik setelah akselerasi dua tahap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada keadaan muatan $q\ge 3+$ (atau $1+$ pada sistem kompak dengan tekanan gas tinggi), ion molekul $^{13}\text{CH}^{3+}$ terdisosiasi menjadi fragmen ringan yang tersaring magnet energi tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tegangan terminal $V_T=200\,\text{kV}$ (sistem MICADAS) dan muatan $1+$, energi ion mencapai $400\,\text{keV}$ dengan penghancuran molekul lewat gas He sangat efektif. Latihan: hitung energi akhir untuk $V_T=3\,\text{MV}$ dan $q=3+$.</p>
  <h4>Batas Cakupan</h4><p>Fisika disosiasi molekul; arsitektur sirkuit tegangan tinggi dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemurnian ion dengan analisis energi di detektor (Bab 17.D).</p>
  <h4>Kesalahan umum</h4><p>Mengira ion $^{12}\text{CH}_2^{3+}$ dapat bertahan utuh sampai ke detektor akhir. (Synal, 2013)</p>
  </details>

  <details>
  <summary><h3>D. Parameter Rasio Dinamis dan Atenuasi Berkas $^{12}\text{C}$/$^{13}\text{C}$</h3></summary>
  <p><strong>Catatan:</strong> Pengukuran simultan arus listrik makroskopik (nA–$\mu$A) bersama cacahan partikel tunggal (Hz).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio $^{14}\text{C}/^{12}\text{C}$ dari data arus Faraday cup dan cacahan detektor partikel.</p>
  <h4>Poin bahasan</h4><p>Perbedaan besaran arus sekitar $12-15$ orde besaran; *fast pulsing* atau *bouncing* magnet injeksi untuk menghindari pemanasan berlebih; Faraday cup terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>$I_{12}$ arus $^{12}\text{C}$ ($\mu$A); $R_{14}$ laju cacah $^{14}\text{C}$ (cps); muatan $q e$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi arus ke laju atom per detik: $\dot{N}_{12}=I_{12}/(qe)$, lalu hitung rasio mentah $(^{14}\text{C}/^{12}\text{C})_m=R_{14}/\dot{N}_{12}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Arus $I_{12}=30\,\mu\text{A}$ pada keadaan muatan $1+$ setara $\sim 1{,}87\times 10^{14}$ ion/s; pada sampel modern ($1{,}18\times 10^{-12}$), laju cacah $^{14}\text{C}$ adalah $\sim 221\,\text{cps}$. Latihan: hitung laju cacah untuk sampel berumur $5{,}5\,T_{1/2}$.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran simultan dasar; koreksi fraksinasi instrumen diuraikan pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan bagaimana $F^{14}\text{C}$ dihitung langsung dari data mentah AMS.</p>
  <h4>Kesalahan umum</h4><p>Mengukur $^{14}\text{C}$ dengan arus statis $^{12}\text{C}$ tanpa memantau fluktuasi emisi sumber ion. (Synal, 2013)</p>
  </details>

  <details>
  <summary><h3>E. Evolusi Sistem AMS Kompak ($<250\,\text{kV}$)</h3></summary>
  <p><strong>Catatan:</strong> Miniaturisasi akselerator tandem dari ukuran ruang raksasa MV ke sistem meja 200 kV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efisiensi, ukuran fisik, dan keunggulan gas helium pada sistem AMS kompak.</p>
  <h4>Poin bahasan</h4><p>Transisi dari sistem $3-6\,\text{MV}$ (foil C, $q=3+/4+$) ke $200\,\text{kV}$ (gas He, $q=1+$, MICADAS); penurunan biaya operasi dan peningkatan transmisi total.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{SSAMS}$ / $\text{MICADAS}$; transmisi strip $\sim 40-50\%$ pada $q=1+$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sistem kompak dioptimalkan khusus untuk $^{14}\text{C}$, sedangkan sistem multi-MV tetap unggul untuk pemisahan isobar berat (mis. $^{36}\text{Cl}$, $^{41}\text{Ca}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Transmisi $^{14}\text{C}$ menuju keadaan muatan $1+$ dengan He mencapai $>45\%$, setara atau melampaui sistem tandem besar yang harus meloloskan muatan tinggi. Latihan: sebutkan batas fisik utama sistem 200 kV terhadap isotop berat.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan tren fisika akselerator; tidak memuat brosur komersial vendor.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung bagi rincian komponen di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyangka sistem kompak 200 kV dapat langsung menggantikan akselerator 5 MV untuk semua isotop kosmogenik berat. (Synal, 2013)</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Komponen Utama Sistem AMS dan Deteksi Partikel</h2></summary>
<p><strong>Catatan:</strong> Bab ini menelusuri lintasan fisik berkas ion di dalam sistem AMS dari sumber ion sputter sesium, magnet injeksi, terminal stripper, penganalisis elektrostatik, hingga detektor akhir.</p>
  <details>
  <summary><h3>A. Sumber Ion Sputter Sesium (Cs-Sputter)</h3></summary>
  <p><strong>Catatan:</strong> Produksi berkas ion negatif $\text{C}^-$ dari katoda grafit atau gas $\text{CO}_2$ langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme fisik sputtering permukaan dan efisiensi ionisasi negatif.</p>
  <h4>Poin bahasan</h4><p>Pemanasan reservoir Cs; lapisan tipis Cs berfungsi-kerja rendah di permukaan grafit; tegangan ekstraksi $30-50\,\text{kV}$; efek memori lintas-katoda.</p>
  <h4>Definisi &amp; notasi</h4><p>$I_{\text{katoda}}$ arus emisi; waktu pra-sputtering untuk membersihkan permukaan target.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan energi ion Cs dan pendinginan target stabil agar rasio fraksinasi isotop tidak bergeser drastis saat pembakaran grafit berlangsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Sumber gas $\text{CO}_2$ langsung memungkinkan pengukuran sampel $<20\,\mu\text{g C}$ tanpa melewati tahap grafitisasi padat. Latihan: bandingkan risiko kontaminasi antar-target padat vs gas.</p>
  <h4>Batas Cakupan</h4><p>Prinsip fisis sumber ion; rincian mekanik pendingin oli/air tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke penyaringan massa awal pada Subbab 17.B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pembersihan katoda dummy sebelum pengukuran sampel tua sehingga memori sumber ion meninggikan latar. (Synal, 2013)</p>
  </details>

  <details>
  <summary><h3>B. Magnet Injeksi dan *Sequential Bouncing*</h3></summary>
  <p><strong>Catatan:</strong> Penyaringan massa awal berdasarkan kekakuan magnetik $B\rho = mv/q$ sebelum akselerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana sistem injeksi menyalurkan $^{12}\text{C}^-$, $^{13}\text{C}^-$, dan $^{14}\text{C}^-$ bergantian dengan cepat.</p>
  <h4>Poin bahasan</h4><p>Kekakuan magnetik pada energi ekstraksi seragam ($B\propto \sqrt{m}$); mekanisme *bouncer* tegangan elektrostatik cepat (frekuensi ratusan Hz).</p>
  <h4>Definisi &amp; notasi</h4><p>$B\rho = \sqrt{2mE}/q$; siklus kerja (*duty cycle*) $\sim 90\%$ untuk $^{14}\text{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahan waktu injeksi $^{14}\text{C}$ paling lama dalam tiap siklus untuk memaksimalkan statistik cacahan, sementara pulsa singkat cukup bagi arus tinggi $^{12}\text{C}$ dan $^{13}\text{C}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan tegangan bouncer yang disesuaikan, perpindahan dari $^{12}\text{C}$ ke $^{14}\text{C}$ terjadi dalam skala sub-milidetik tanpa menunggu perubahan medan magnet lambat. Latihan: hitung rasio kekakuan magnetik $B_{14}/B_{12}$ pada energi sama.</p>
  <h4>Batas Cakupan</h4><p>Optika ion dasar; tidak membahas desain catu daya presisi elektronik.</p>
  <h4>Keterkaitan</h4><p>Meneruskan berkas terpilah ke tabung akselerasi pada Subbab 17.C.</p>
  <h4>Kesalahan umum</h4><p>Memakai siklus *duty cycle* yang terlalu panjang bagi $^{12}\text{C}$ sehingga kehilangan cacahan $^{14}\text{C}$ pada sampel tua. (Synal, 2013)</p>
  </details>

  <details>
  <summary><h3>C. Akselerator Tandem, *Stripper*, dan Penganalisis Energi</h3></summary>
  <p><strong>Catatan:</strong> Percepatan dua tahap dan penyaringan pasca-akselerasi menggunakan magnet energi tinggi serta ESA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan kombinasi filter magnetik ($mv/q$) dan elektrostatik ($E/q$) untuk menyaring fragmen molekul.</p>
  <h4>Poin bahasan</h4><p>Stripper gas vs foil; seleksi keadaan muatan $q$; lintasan melengkung ESA (*Electrostatic Analyzer*) yang membuang ion fragmen berenergi lain (mis. $^{13}\text{C}$ dari $^{13}\text{CH}$).</p>
  <h4>Definisi &amp; notasi</h4><p>$R_m = mv/q$ (magnetik) dan $R_e = E/q$ (elektrostatik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kombinasi berurutan magnet + ESA menjamin hanya ion dengan rasio massa-terhadap-muatan dan energi-terhadap-muatan tepat yang mencapai detektor akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Fragmen $^{13}\text{C}^{3+}$ hasil pecahan $^{13}\text{CH}^-$ memiliki kekakuan magnetik nyaris menyerupai $^{14}\text{C}^{3+}$ pada kondisi tertentu, namun energinya berbeda $13/14$ sehingga terbuang di ESA. Latihan: verifikasi rasio energi $E(^{13}\text{C})/E(^{14}\text{C})$.</p>
  <h4>Batas Cakupan</h4><p>Fisika optika ion tandem; pemeliharaan SF$_6$ isolasi tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Mengakhiri jalur berkas di detektor partikel (Subbab 17.D).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan filter magnet tunggal tanpa ESA sehingga ekor fragmen energi rendah lolos ke detektor. (Synal, 2013)</p>
  </details>

  <details>
  <summary><h3>D. Detektor Ionisasi Gas ($\Delta E-E$) dan Pemisahan Sinyal</h3></summary>
  <p><strong>Catatan:</strong> Identifikasi partikel tunggal berdasarkan kehilangan energi spesifik per satuan lintasan ($dE/dx$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sinyal $^{14}\text{C}$ sejati dari ion pengganggu ($^{14}\text{N}$, $^{13}\text{C}$) pada plot 2D $\Delta E-E$.</p>
  <h4>Poin bahasan</h4><p>Jendela masuk tipis (Si$_3$N$_4$); gas isobutana/argon tekanan rendah; anoda terbelah untuk mengukur $\Delta E$ dan $E_{\text{res}}$; rumus Bethe-Bloch ($\propto Z^2/v^2$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta E \propto Z^2 m / E$ sebagai penanda nomor atom $Z$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan gerbang (*gating*) 2D di sekitar kluster $^{14}\text{C}$ setelah kalibrasi memakai sampel standar modern sebelum membaca sampel tua.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena $^{14}\text{N}$ memiliki $Z=7$ lebih tinggi dari $^{14}\text{C}$ ($Z=6$), kehilangan energi $\Delta E$-nya $(7/6)^2\approx 1{,}36$ kali lebih besar sehingga terpisah jelas di spektrum 2D. Latihan: jelaskan efek bila tekanan gas detektor terlalu tinggi.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fisika deteksi ion berat ringan; sistem akuisisi sinyal ADC hanya diringkas.</p>
  <h4>Keterkaitan</h4><p>Menyediakan data cacahan bersih bagi reduksi data Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menghitung seluruh pulsa total energi tanpa memeriksa gerbang $\Delta E$ pada sampel mendekati latar. (Synal, 2013)</p>
  </details>

  <details>
  <summary><h3>E. Kendali Transmisi, Stabilitas Berkas, dan Vakum</h3></summary>
  <p><strong>Catatan:</strong> Pemantauan kestabilan transmisi ion dari Faraday cup tegangan rendah ke tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis penyimpangan transmisi atau kebocoran vakum yang menurunkan akurasi rasio.</p>
  <h4>Poin bahasan</h4><p>Rasio transmisi $T=I_{HE}/I_{LE}$; pengaruh tekanan gas sisa terhadap hamburan sudut kecil; waktu stabilisasi sumber ion.</p>
  <h4>Definisi &amp; notasi</h4><p>$T_{12}$ dan $T_{13}$ transmisi isotop stabil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila $T_{13}/T_{12}$ melenceng jauh dari standar atau berubah mendadak di tengah sesi, hentikan pengukuran untuk memeriksa tekanan stripper dan fokus lensa.</p>
  <h4>Contoh &amp; latihan</h4><p>Penurunan tekanan stripper $20\%$ mengubah efisiensi pembentukan muatan $1+$ sekaligus meningkatkan peluang molekul $^{13}\text{CH}$ lolos sebagai latar palsu. Latihan: sebutkan dua gejala awal kebocoran stripper.</p>
  <h4>Batas Cakupan</h4><p>Parameter pemantauan operasional fisika; perawatan mekanik pompa vakum di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan protokol jaminan mutu sesi AMS di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memproses ulang data dari sesi dengan rasio transmisi tak stabil tanpa menandainya. (Synal, 2013)</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kalibrasi, Latar, dan Jaminan Mutu Data AMS</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengolahan data mentah AMS menjadi $F^{14}\text{C}$ terkalibrasi, koreksi fraksinasi mesin, karakterisasi latar instrumen dan proses, serta penerapan pada isotop kosmogenik lain.</p>
  <details>
  <summary><h3>A. Koreksi Fraksinasi Isotop di Dalam Mesin AMS</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan isotop akibat efisiensi sputtering, transmisi, dan pengupasan elektron di akselerator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung normalisasi rasio $^{14}\text{C}/^{12}\text{C}$ menggunakan rasio $^{13}\text{C}/^{12}\text{C}$ yang diukur langsung di mesin.</p>
  <h4>Poin bahasan</h4><p>Keunggulan mengukur $^{13}\text{C}/^{12}\text{C}$ *online* (mencakup fraksinasi alami + instrumen sekaligus); perbedaan kecil terhadap $\delta^{13}\text{C}$ IRMS terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>$(^{14}\text{C}/^{12}\text{C})_N = (^{14}\text{C}/^{12}\text{C})_m \left[\frac{0{,}975}{1+\delta^{13}\text{C}_{\text{AMS}}/1000}\right]^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Normalisasi langsung memakai $^{13}\text{C}/^{12}\text{C}$ AMS mengoreksi pergeseran mesin *real-time* secara otomatis pada setiap siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika fraksinasi sumber ion menggeser $\delta^{13}\text{C}_{\text{AMS}}$ sebesar $-5\,\text{per mil}$ selama pengukuran, normalisasi otomatis mencegah bias umur sebesar $\sim 80\,\text{tahun}$. Latihan: mengapa $\delta^{13}\text{C}_{\text{AMS}}$ tidak sebaiknya dipakai langsung untuk studi diet?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada normalisasi fisik rasio AMS; pengukuran ekologi $\delta^{13}\text{C}$ tetap memakai IRMS.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan rumus dasar fraksinasi di Bab 4.A.</p>
  <h4>Kesalahan umum</h4><p>Mencampur $\delta^{13}\text{C}$ dari IRMS luar dengan rasio $^{14}\text{C}/^{12}\text{C}$ AMS yang sudah terfraksinasi mesin. (Synal, 2013)</p>
  </details>

  <details>
  <summary><h3>B. Latar Mesin versus Latar Proses Kimia</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan kontribusi latar dari ion liar instrumen terhadap karbon asing dari grafitisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur *machine blank* (grafit tua tak diolah) dan *process blank* (kayu/karbonat fosil terolah) secara terpisah.</p>
  <h4>Poin bahasan</h4><p>Umur batas mesin ($>55-60\,\text{ka}$, $F<0{,}001$); umur batas proses ($45-52\,\text{ka}$); strategi pelacakan sumber kontaminasi.</p>
  <h4>Definisi &amp; notasi</h4><p>$F_{\text{mesin}}$ vs $F_{\text{proses}}$; selisih $\Delta F = F_{\text{proses}}-F_{\text{mesin}}$ mengukur kebersihan lini kimia.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $F_{\text{proses}}$ naik tetapi $F_{\text{mesin}}$ tetap rendah, sumber masalah dipastikan berada pada tahap pembakaran atau grafitisasi, bukan akselerator.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika grafit komersial langsung memberi $F=0{,}0008$ ($57{,}3\,\text{ka}$) namun sampel blanko terolah memberi $F=0{,}0040$ ($44{,}4\,\text{ka}$), batas umur efektif lab ditentukan oleh lini kimia. Latihan: hitung massa karbon modern setara selisih $0{,}0032$ pada target $1\,\text{mg C}$.</p>
  <h4>Batas Cakupan</h4><p>Pemetaan latar laboratorium AMS; tidak membahas desain arsitektur ruang bersih.</p>
  <h4>Keterkaitan</h4><p>Menguatkan koreksi blanko yang dirumuskan di Bab 4.D.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengukur grafit komersial sebagai blanko tunggal lalu mengeklaim batas deteksi $58\,\text{ka}$ bagi sampel terolah. (Synal, 2013)</p>
  </details>

  <details>
  <summary><h3>C. Desain Urutan Batch (*Wheel*) dan Pengukuran Standar</h3></summary>
  <p><strong>Catatan:</strong> Penyusunan target dalam roda katoda (*wheel*) untuk memantau *drift* dan memori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang komposisi roda AMS yang seimbang antara standar primer, sekunder, blanko, dan sampel.</p>
  <h4>Poin bahasan</h4><p>Standar primer (OXII, 4–8 target per roda); standar sekunder berbagai umur; blanko mesin & proses; rotasi ulang beberapa kali untuk merata-ratakan *drift*.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio target standar+blanko terhadap total target tipikal $25-35\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan uji $\chi^2$ pada ulangan standar primer untuk memastikan tidak ada penyimpangan berlebih (*overdispersion*) di luar statistik Poisson.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu roda berisi $40$ posisi idealnya memuat $6$ OXII, $4$ standar sekunder, $4$ blanko, dan $26$ sampel tak dikenal. Latihan: identifikasi risiko jika seluruh standar OXII ditaruh berkelompok di awal roda.</p>
  <h4>Batas Cakupan</h4><p>Desain eksperimen pengukuran; perangkat lunak kontrol roda tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus penjaminan mutu $^{14}\text{C}$-AMS (terhubung ke Bab 6.B).</p>
  <h4>Kesalahan umum</h4><p>Mengurangi porsi standar dan blanko di bawah $10\%$ demi menghemat slot sehingga bias *drift* tak terdeteksi. (Synal, 2013)</p>
  </details>

  <details>
  <summary><h3>D. Statistik Pengulangan, *Error Multiplier*, dan Konsistensi</h3></summary>
  <p><strong>Catatan:</strong> Penilaian variabilitas antar-lintasan (*runs*) pada satu target AMS yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah ketidakpastian akhir harus didasarkan pada statistik cacahan Poisson atau deviasi standar internal antar-lintasan.</p>
  <h4>Poin bahasan</h4><p>Perbandingan $\sigma_{\text{int}}$ (variansi antar-putaran) terhadap $\sigma_{\text{stat}}$ (Poisson); laporan $\max(\sigma_{\text{int}}, \sigma_{\text{stat}})$; pelacakan efek terbakarnya katoda.</p>
  <h4>Definisi &amp; notasi</h4><p>$\sigma_{\text{lap}} = \max\left(\sigma_{\text{stat}},\,\sigma_{\text{int}}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Apabila rasio $\sigma_{\text{int}}/\sigma_{\text{stat}} > 1{,}5$ berulang pada satu target, periksa kestabilan arus dan potensi retaknya pelet grafit.</p>
  <h4>Contoh &amp; latihan</h4><p>Target dengan $100{,}000$ cacahan memberi $\sigma_{\text{stat}}=0{,}32\%$, namun jika 10 lintasan menyebar dengan $\sigma_{\text{int}}=0{,}65\%$, nilai $0{,}65\%$ wajib digunakan. Latihan: hitung dampak pergeseran itu terhadap ketidakpastian umur BP ($\approx 8033\,\sigma_F/F$).</p>
  <h4>Batas Cakupan</h4><p>Metrik reduksi data AMS; analisis statistika multivariat tingkat lanjut di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menyokong anggaran galat lengkap Bab 6.A.</p>
  <h4>Kesalahan umum</h4><p>Selalu mengambil nilai galat terkecil sehingga melaporkan presisi semu (*overconfident*). (Synal, 2013)</p>
  </details>

  <details>
  <summary><h3>E. Ekstensi Ringkas AMS ke Isotop Kosmogenik Panjang</h3></summary>
  <p><strong>Catatan:</strong> Sekilas perbandingan teknik AMS $^{14}\text{C}$ dengan $^{10}\text{Be}$, $^{26}\text{Al}$, dan $^{36}\text{Cl}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara konseptual perubahan tantangan pemisahan isobar saat berpindah dari $^{14}\text{C}$ ke nuklida lebih berat.</p>
  <h4>Poin bahasan</h4><p>Penggunaan molekul fluorida/oksida ($\text{BeO}^-$) karena $^{10}\text{Be}^-$ tidak stabil; keberadaan isobar stabil ($^{10}\text{B}$, $^{36}\text{S}$); kebutuhan tegangan terminal MV lebih tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>$T_{1/2}(^{10}\text{Be})\approx 1{,}39\,\text{Ma}$; $T_{1/2}(^{26}\text{Al})\approx 0{,}717\,\text{Ma}$; $T_{1/2}(^{36}\text{Cl})\approx 0{,}301\,\text{Ma}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pahami bahwa prinsip dasar seleksi magnet+ESA+$\Delta E-E$ tetap sama, tetapi kesulitan penolakan isobar menuntut akselerator berenergi lebih tinggi dan persiapan kimia ultramurni.</p>
  <h4>Contoh &amp; latihan</h4><p>Tidak seperti $^{14}\text{N}$ yang hilang sendiri di sumber ion negatif, $^{10}\text{B}$ tetap lolos sebagai ion negatif sehingga harus ditahan absorber atau dipisahkan di detektor gas berenergi tinggi. Latihan: simpulkan alasan sistem 200 kV terbatas pada $^{14}\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan konseptual singkat; penanggalan paparan permukaan geomorfologi tidak dibahas (di luar cakupan fisika inti buku ini).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 16–18 dengan peta besar kronometer Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menganggap protokol persiapan dan akselerator $^{14}\text{C}$ dapat langsung digunakan tanpa modifikasi untuk $^{36}\text{Cl}$. (Synal, 2013)</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Interkalibrasi Lintas Sistem: C-14, Ar-Ar, dan U-Pb</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan ketiga kronometer melalui studi perbandingan pada zona tumpang tindih, propagasi bias sistematis konstanta peluruhan, dan rekonsiliasi data yang tampak bertentangan.</p>
  <details>
  <summary><h3>A. Zona Tumpang Tindih Umur Antar-Kronometer</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan irisan rentang kerja $^{14}\text{C}$–$^{40}\text{Ar}/^{39}\text{Ar}$ ($10-55\,\text{ka}$) dan $^{40}\text{Ar}/^{39}\text{Ar}$–$\text{U}-\text{Pb}$ ($0{,}1-4500\,\text{Ma}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara kuantitatif mengapa penggabungan dua metode independen mendeteksi bias sistematis.</p>
  <h4>Poin bahasan</h4><p>Kelebihan independensi mekanisme peluruhan ($\beta^-$ vs $\alpha$ vs tangkapan elektron); sifat pelengkap suhu penutupan dan matriks sampel.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih relatif $\Delta_{\text{rel}} = (t_A - t_B)/t_B$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji konsistensi hanya sah bila memakai ketidakpastian total (termasuk galat konstanta peluruhan dan kalibrasi standar) untuk kedua sistem.</p>
  <h4>Contoh &amp; latihan</h4><p>Selisih $0{,}8\%$ antara tanggal Ar-Ar lama ($1977$) dan U-Pb pada $250\,\text{Ma}$ adalah $2{,}0\,\text{Ma}$—jauh melampaui galat analitik internal keduanya. Latihan: hitung apakah selisih $0{,}8\%$ terlihat pada sampel $20\,\text{ka}$ jika galat $^{14}\text{C}$ adalah $1\%$.</p>
  <h4>Batas Cakupan</h4><p>Metodologi perbandingan fisik antar-jam; tidak menguraikan kronologi sejarah bumi detail.</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka kerja langsung bagi Subbab 19.B–D.</p>
  <h4>Kesalahan umum</h4><p>Menarik kesimpulan kontradiksi fisik hanya dengan membandingkan dua umur menggunakan galat analitik internal. (Renne et al., 2010; Schoene, 2014)</p>
  </details>

  <details>
  <summary><h3>B. Rekonsiliasi $^{40}\text{Ar}/^{39}\text{Ar}$ terhadap $\text{U}-\text{Pb}$ pada Standar Acuan</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pasangan kristal ko-genetik (mis. sanidin–zirkon pada tuf yang sama) sebagai jangkar akurasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan bagaimana ketidaksesuaian sistematis dua sistem diselesaikan lewat optimasi parameter.</p>
  <h4>Poin bahasan</h4><p>Jembatan FCs sanidin vs zirkon U-Pb (Renne 2010–2011); pemisahan waktu tunggu magma (*pre-eruption residence*) zirkon dari konstanta peluruhan $^{40}\text{K}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta t_{\text{res}} = t_{\text{zirkon}} - t_{\text{sanidin}} \ge 0$ (waktu kristalisasi mendahului erupsi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan selisih sistematik konsisten lintas banyak pasangan berumur berbeda ($28\,\text{Ma}$ hingga $>1000\,\text{Ma}$) agar bias tidak tertukar dengan efek *residence* konstan.</p>
  <h4>Contoh &amp; latihan</h4><p>Waktu tinggal zirkon $0{,}1\,\text{Ma}$ tampak besar pada sampel $28\,\text{Ma}$ ($0{,}36\%$) namun hampir tak terlihat pada batuan $1100\,\text{Ma}$ ($0{,}009\%$). Latihan: tafsirkan implikasinya bagi optimasi $\lambda$.</p>
  <h4>Batas Cakupan</h4><p>Fisika interkalibrasi konstanta; dinamika ruang magma terperinci di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan pembahasan konstanta pada Bab 12.B.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan seluruh selisih Ar-Ar vs U-Pb pada satu konstanta peluruhan tanpa memeriksa efek *pre-eruption*. (Renne et al., 2010; Renne et al., 2011)</p>
  </details>

  <details>
  <summary><h3>C. Mengatasi Konflik $^{14}\text{C}$ versus $^{40}\text{Ar}/^{39}\text{Ar}$ pada Skala Muda</h3></summary>
  <p><strong>Catatan:</strong> Prosedur diagnosis bila tanggal $^{14}\text{C}$ terkalibrasi berbeda tajam dari tanggal $^{40}\text{Ar}/^{39}\text{Ar}$ pada erupsi $<55\,\text{ka}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar periksa penyebab potensial konflik antara kedua jam independen.</p>
  <h4>Poin bahasan</h4><p>Kemungkinan di sisi $^{14}\text{C}$: kontaminasi modern, efek reservoar, kayu tua. Kemungkinan di sisi Ar-Ar: *excess Ar*, xenokris, ketidakpastian udara/blanko.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji tumpang tindih interval $95\%$: $\theta_{\text{C14}} \cap \theta_{\text{ArAr}} \ne \emptyset$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi terlebih dahulu tanda diagnostik internal tiap metode (rasio C/N atau blanko $^{14}\text{C}$; isochron terbalik & $\text{Ca}/\text{K}$ Ar-Ar) sebelum mengutamakan salah satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Arang menghasilkan $35{,}0\pm 0{,}4\,\text{cal kBP}$ sementara sanidin memberi $42\pm 3\,\text{ka}$ dengan isochron normal; selidiki kontaminasi $1\%$ karbon modern pada arang atau *excess Ar* pada sanidin. Latihan: hitung fraksi karbon modern yang mampu menggeser $42\,\text{ka}$ ke $35\,\text{ka}$.</p>
  <h4>Batas Cakupan</h4><p>Logika diagnosis konflik data; studi kasus vulkanologi lapangan terperinci tidak dicakup.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4.B dan Bab 13.B dalam satu kasus uji silang.</p>
  <h4>Kesalahan umum</h4><p>Memilih tanggal yang 'paling sesuai dugaan awal' tanpa mengevaluasi bukti fisik kegagalan masing-masing jam. (Reimer et al., 2020; Renne et al., 2010)</p>
  </details>

  <details>
  <summary><h3>D. Prinsip Evaluasi Anggaran Galat Lintas Sistem</h3></summary>
  <p><strong>Catatan:</strong> Cara menggabungkan atau membandingkan data dari dua metode berbeda dengan ketidakpastian penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan perbandingan statistik bebas dari penghitungan ganda maupun pengabaian komponen sistematis.</p>
  <h4>Poin bahasan</h4><p>Kovariansi nol antar-sistem independen (berbeda konstanta dan kalibrator); penambahan kuadratik komponen sistematis saat menguji hipotesis kesamaan umur.</p>
  <h4>Definisi &amp; notasi</h4><p>$\sigma_{\Delta} = \sqrt{\sigma_{A,\text{tot}}^2 + \sigma_{B,\text{tot}}^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan uji statistik $z = |t_A - t_B| / \sigma_\Delta$; anggap konsisten jika $z \le 2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $t_{\text{UPb}}=100{,}0\pm 0{,}3\,\text{Ma}$ dan $t_{\text{ArAr}}=99{,}0\pm 0{,}5\,\text{Ma}$ (keduanya galat penuh), maka $\sigma_\Delta=0{,}583\,\text{Ma}$ dan $z=1{,}71$ (konsisten di $2\sigma$). Latihan: hitung $z$ bila kedua galat internal saja ($0{,}1\,\text{Ma}$).</p>
  <h4>Batas Cakupan</h4><p>Statistik dasar pengujian hipotesis dua umur; tidak membahas pemodelan bayesian gabungan besar.</p>
  <h4>Keterkaitan</h4><p>Standar verifikasi untuk sintesis akhir Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Menguji hipotesis kesamaan dua kronometer memakai galat internal $X$ saja. (Renne et al., 2010; Schoene, 2014)</p>
  </details>

  <details>
  <summary><h3>E. Matriks Keputusan Cepat Pemilihan Kronometer</h3></summary>
  <p><strong>Catatan:</strong> Tabel keputusan terpadu yang meringkas tiga sistem berdasarkan rentang umur, material, presisi, dan risiko utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rencana penanggalan optimal untuk sebuah objek tak dikenal dalam satu langkah terstruktur.</p>
  <h4>Poin bahasan</h4><p>Peta keputusan: (1) organik $<55\,\text{ka}\to{}^{14}\text{C}$-AMS; (2) mineral K segar $0{,}05-4500\,\text{Ma}\to{}^{40}\text{Ar}/^{39}\text{Ar}$; (3) zirkon/aksesori U-tinggi $1-4567\,\text{Ma}\to\text{U}-\text{Pb}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kombinasi kriteria: umur harapan, jenis kisi/karbon, $T_c$, dan tingkat presisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila tersedia dua jenis material yang cocok (mis. zirkon dan sanidin), rencanakan analisis ganda untuk memperoleh validasi silang internal.</p>
  <h4>Contoh &amp; latihan</h4><p>Tuf berusia perkiraan $15\,\text{Ma}$ yang mengandung zirkon dan sanidin dapat ditanggal dengan CA-ID-TIMS U-Pb dan $^{40}\text{Ar}/^{39}\text{Ar}$ kristal tunggal untuk memastikan tidak ada *excess Ar* maupun warisan. Latihan: rancang rencana serupa untuk kayu terawetkan di bawah lava muda.</p>
  <h4>Batas Cakupan</h4><p>Panduan pengambilan keputusan teknis fisika; bukan SOP logistik lapangan.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Bab 1–18 menuju studi kasus terintegrasi di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Memilih metode hanya karena paling familiar atau murah meski di luar jendela sensitivitasnya. (Reimer et al., 2020; Schoene, 2014; Renne et al., 2010)</p>
  </details>

</details>

<details>
<summary><h2>Bab 20: Studi Kasus Perhitungan Terpadu dan Verifikasi Numerik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan latihan kerja ujung-ke-ujung dengan angka nyata terverifikasi Python untuk melatih kemampuan komputasi radiometrik lintas ketiga metode.</p>
  <details>
  <summary><h3>A. Studi Kasus C-14: Konversi, Koreksi Fraksinasi, dan Bias Kontaminasi</h3></summary>
  <p><strong>Catatan:</strong> Alur kerja penuh dari nilai rasio terukur hingga evaluasi kontaminasi modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung umur konvensional BP, umur fisis Cambridge, koreksi $\delta^{13}\text{C}$, dan efek masuknya $1\%$ karbon modern.</p>
  <h4>Poin bahasan</h4><p>Langkah terurut: normalisasi $\delta^{13}\text{C}$ ke $-25\,\text{per mil}$, hitung $F^{14}\text{C}$, konversi $-8033\ln F$ dan $-8266{,}6\ln F$, lalu uji sensitivitas blanko.</p>
  <h4>Definisi &amp; notasi</h4><p>$F=0{,}100$, $\delta^{13}\text{C}=-12\,\text{per mil}$, $m_s=1{,}0\,\text{mg C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi tiap langkah dengan satuan konsisten; pastikan tanda positif/negatif koreksi fraksinasi masuk akal (karbon lebih berat $\to$ lebih tua setelah koreksi).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $F=0{,}100$, $t_{\text{conv}}=18{,}497\,\text{BP}$ dan $t_{\text{true}}=19{,}035\,\text{tahun}$ (selisih $538\,\text{tahun}$). Jika ditambah kontaminasi $1\%$ karbon fosil, $F$ menjadi $0{,}099$ ($t_{\text{conv}}=18{,}578\,\text{BP}$). Latihan: ulangi untuk kontaminasi $1\%$ karbon modern.</p>
  <h4>Batas Cakupan</h4><p>Contoh komputasi terkendali; kurva kalibrasi Bayesian IntCal20 memerlukan perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 2, 4, dan 5 secara bersamaan.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda saat mengoreksi $\delta^{13}\text{C}$ sehingga sampel C4 justru menjadi semakin muda. (Reimer et al., 2020)</p>
  </details>

  <details>
  <summary><h3>B. Studi Kasus U-Pb: Titik Concordia dan Diskordansi</h3></summary>
  <p><strong>Catatan:</strong> Perhitungan numerik koordinat Wetherill, Tera-Wasserburg, dan persentase diskordansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa konsistensi titik terukur terhadap kurva concordia pada umur $1000\,\text{Ma}$ dan $2500\,\text{Ma}$.</p>
  <h4>Poin bahasan</h4><p>Penerapan konstanta Jaffey (1971); perbandingan $U_R=137{,}88$ vs $137{,}818$; uji deviasi titik kehilangan Pb $30\%$ modern.</p>
  <h4>Definisi &amp; notasi</h4><p>$\lambda_{238}=1{,}55125\times 10^{-10}\,\text{a}^{-1}$; $\lambda_{235}=9{,}8485\times 10^{-10}\,\text{a}^{-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai teoritis $(x,y)$, kurangi rasio dengan faktor kehilangan Pb $(1-f_{\text{loss}})$, lalu buktikan bahwa $R_{76}^*$ tidak berubah pada kehilangan Pb modern.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $t=2500\,\text{Ma}$, concordia berada di $(10{,}72971,\,0{,}47375)$ dengan $R_{76}^*=0{,}16433$ (H12). Jika $30\%$ Pb hilang sekarang, titik pindah ke $(7{,}51080,\,0{,}33163)$ namun $R_{76}^*$ tetap $0{,}16433$. Latihan: ulangi untuk $t=1000\,\text{Ma}$.</p>
  <h4>Batas Cakupan</h4><p>Contoh komputasi ideal tanpa Pb umum; koreksi $^{204}\text{Pb}$ diuji terpisah di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan langsung Bab 7, 8, dan 10.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan konstanta $\lambda$ terlalu dini (2 digit) sehingga merusak konsistensi titik concordia. (Jaffey et al., 1971; Schoene, 2014)</p>
  </details>

  <details>
  <summary><h3>C. Studi Kasus K-Ar: Rasio Radiogenik dan Bias Excess Ar</h3></summary>
  <p><strong>Catatan:</strong> Perhitungan umur K-Ar dari $^{40}\text{Ar}^*/^{40}\text{K}$ dan simulasi pergeseran akibat argon berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung umur K-Ar serta memverifikasi ambang bahaya *excess Ar* pada sampel muda.</p>
  <h4>Poin bahasan</h4><p>Penerapan $\lambda_e=5{,}810\times 10^{-11}\,\text{a}^{-1}$ dan $\lambda_{\text{tot}}=5{,}543\times 10^{-10}\,\text{a}^{-1}$; penambahan komponen *excess Ar* konstan $10^{-5}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$^{40}\text{Ar}^*/^{40}\text{K}$; $t_{\text{semu}}$; bias persentase.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung umur bersih dahulu, tambahkan $^{40}\text{Ar}_{\text{ex}}/^{40}\text{K}$, lalu evaluasi kembali logaritma umur.</p>
  <h4>Contoh &amp; latihan</h4><p>Sampel $5{,}0\,\text{Ma}$ dengan tambahan *excess Ar* $10^{-5}$ tampak berumur $5{,}172\,\text{Ma}$ ($+3{,}4\%$), tetapi sampel $0{,}5\,\text{Ma}$ melonjak ke $0{,}672\,\text{Ma}$ ($+34{,}4\%$). Latihan: hitung ambang *excess Ar* maksimal agar bias pada $1{,}0\,\text{Ma}$ tetap $<5\%$.</p>
  <h4>Batas Cakupan</h4><p>Simulasi ideal satu komponen; isochron terbalik diuji pada Subbab 20.D.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 12 dan 13 secara terpadu.</p>
  <h4>Kesalahan umum</h4><p>Mengira *excess Ar* menimbulkan pergeseran persentase yang sama pada semua rentang umur. (Steiger & Jäger, 1977; Renne et al., 2010)</p>
  </details>

  <details>
  <summary><h3>D. Studi Kasus $^{40}\text{Ar}/^{39}\text{Ar}$: Parameter $J$ dan Isochron Terbalik</h3></summary>
  <p><strong>Catatan:</strong> Penyelesaian umur dari tiga pasangan data $(F, J)$ dan pengecekan intersep isochron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung umur $^{40}\text{Ar}/^{39}\text{Ar}$ serta membandingkan nilai $R_{\text{atm}}$ terhadap intersep sumbu-$Y$.</p>
  <h4>Poin bahasan</h4><p>Substitusi $t=\frac{1}{\lambda_{\text{tot}}}\ln(1+JF)$; konversi $X_{\text{int}}$ ke $F$; evaluasi keberadaan *excess Ar*.</p>
  <h4>Definisi &amp; notasi</h4><p>$J=0{,}00500$; $F=0{,}5,\,1{,}0,\,10{,}0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan hasil formula langsung dengan interpolasi linier aproksimasi ($t\approx JF/\lambda_{\text{tot}}$) untuk melihat di mana aproksimasi mulai gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $J=0{,}00500$: $F=1{,}0$ memberi $9{,}00\,\text{Ma}$ (vs linier $9{,}02\,\text{Ma}$), sementara $F=10{,}0$ memberi $88{,}02\,\text{Ma}$ (vs linier $90{,}20\,\text{Ma}$, galat $+2{,}5\%$). Latihan: hitung $t$ eksak dan linier untuk $F=20{,}0$.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tanpa koreksi Ca/K reaktor; lihat Bab 14.D untuk koreksi penuh.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan langsung Bab 14.A dan 14.C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan aproksimasi linier $t\approx JF/\lambda_{\text{tot}}$ untuk sampel tua ($>100\,\text{Ma}$). (Renne et al., 2010)</p>
  </details>

  <details>
  <summary><h3>E. Studi Kasus AMS: Perbandingan Laju Cacah dan Arus Faraday</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi kuantitatif arus ion $^{12}\text{C}$, laju cacah $^{14}\text{C}$, dan estimasi waktu pengukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung durasi pencacahan yang dibutuhkan AMS untuk mencapai galat statistik $0{,}3\%$ ($1\sigma$).</p>
  <h4>Poin bahasan</h4><p>Arus $I_{12}=30\,\mu\text{A}$ ($q=1+$); laju cacah modern $221\,\text{cps}$; target cacahan $N=1/0{,}003^2 \approx 111{,}111$ cacahan.</p>
  <h4>Definisi &amp; notasi</h4><p>$t_{\text{ukur}} = N / R_{14}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan waktu ukur sampel modern dengan sampel berusia $3\,T_{1/2}$ ($F=0{,}125$) yang laju cacahnya turun $8$ kali lipat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $221\,\text{cps}$, $111{,}111$ cacahan dicapai dalam $\sim 503\,\text{s}$ ($8{,}4\,\text{menit}$). Untuk sampel $3\,T_{1/2}$ ($27{,}6\,\text{cps}$), dibutuhkan $67\,\text{menit}$ untuk presisi yang sama. Latihan: hitung waktu yang dibutuhkan untuk sampel $F=0{,}01$.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan murni Poisson; overhead pergantian roda dan blanko belum dihitung.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung Bab 16.D dengan desain roda Bab 18.C.</p>
  <h4>Kesalahan umum</h4><p>Menjadwalkan waktu ukur seragam untuk sampel modern dan sampel sangat tua sehingga sampel tua menderita galat statistik besar. (Synal, 2013)</p>
  </details>

  <details>
  <summary><h3>F. Latihan Audit Mandiri: Menemukan Anomali pada 3 Laporan Ringkas</h3></summary>
  <p><strong>Catatan:</strong> Simulasi pemeriksaan mutu laporan $^{14}\text{C}$, $\text{U}-\text{Pb}$, dan $^{40}\text{Ar}/^{39}\text{Ar}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis masing-masing satu kesalahan metodologis tersembunyi pada tiga laporan simulasi.</p>
  <h4>Poin bahasan</h4><p>Kasus 1: laporan $^{14}\text{C}$ tulang tanpa C/N dan $\delta^{13}\text{C}$; Kasus 2: umur U-Pb concordia dengan $\text{MSWD}=12$ tanpa catatan $X/Y/Z$; Kasus 3: umur Ar-Ar plateau dari 2 langkah ($28\%$ $^{39}\text{Ar}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Rubrik audit kepatuhan standar internasional.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kelengkapan metadata, kesahihan statistik, dan apakah klaim fisik sesuai batas metode yang dipakai.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Kasus 3, memilih 2 langkah ($28\%$ gas) melanggar syarat minimal 3 langkah dan $\ge 50\%$ $^{39}\text{Ar}$ sehingga tidak boleh disebut umur plateau. Latihan: susun perbaikan wajib untuk Kasus 1 dan 2.</p>
  <h4>Batas Cakupan</h4><p>Latihan evaluasi komprehensif; tidak menilai tata bahasa naskah.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca masuk ke sintesis akhir Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Menerima angka akhir laporan tanpa memeriksa statistik sebaran ($\text{MSWD}$) maupun kualitas kimia. (Reimer et al., 2020; Schoene, 2014; Renne et al., 2010)</p>
  </details>

</details>

<details>
<summary><h2>Bab 21: Sintesis Fisika, Batas Cakupan, dan Arah Pengembangan Kronometri</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum kesatuan prinsip ketiga kronometer nuklir, batas kompetensi fisika dibandingkan bidang lain, serta perkembangan instrumentasi dan kalibrasi mutakhir.</p>
  <details>
  <summary><h3>A. Kesatuan Prinsip Fisika di Balik Tiga Jam Berbeda</h3></summary>
  <p><strong>Catatan:</strong> Refleksi lintas skala dari $10^2$ hingga $4{,}5\times 10^9$ tahun menggunakan satu hukum peluruhan universal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyintesis persamaan dasar, metode pemisahan anak awal, dan pengendalian sistem terbuka antar-$^{14}\text{C}$, $\text{U}-\text{Pb}$, dan $^{40}\text{Ar}/^{39}\text{Ar}$.</p>
  <h4>Poin bahasan</h4><p>Keseragaman struktur: peluruhan stokastik ($N_0 e^{-\lambda t}$), mitigasi latar awal (kalibrasi/isochron/Pb umum), dan pengujian tertutup (C/N, concordia, plateau).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks perbandingan 3 kronometer dari rentang waktu hingga mekanisme validasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan setiap masalah spesifik (mis. kontaminasi modern, kehilangan Pb, *excess Ar*) ke satu dari tiga kelas gangguan: nilai awal, konstanta peluruhan, atau sistem terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Concordia pada U-Pb dan isochron terbalik pada Ar-Ar sama-sama berperan sebagai uji otomatis sistem tertutup yang tak dimiliki $^{14}\text{C}$ tunggal (sehingga $^{14}\text{C}$ mengandalkan praperlakuan dan urutan Bayesian). Latihan: buat peta simetri serupa untuk sumber galat.</p>
  <h4>Batas Cakupan</h4><p>Sintesis tingkat konsep; tidak memperkenalkan persamaan baru.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh Bab 1–20 menjadi gambaran utuh.</p>
  <h4>Kesalahan umum</h4><p>Mempelajari ketiga metode sebagai resep terpisah tanpa memahami kesamaan struktur fisika dasarnya. (Steiger & Jäger, 1977; Schoene, 2014)</p>
  </details>

  <details>
  <summary><h3>B. Batas Tegas Disiplin Fisika versus Geologi dan Ilmu Lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Penegasan batas cakupan buku sesuai struktur 12 bidang Pustaka Media.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan kompetensi fisika nuklir/pengukuran dari tafsir geologi lapangan maupun siklus karbon ekosistem.</p>
  <h4>Poin bahasan</h4><p>Yang dicakup: hukum peluruhan, konstanta, fraksinasi, diagram concordia, aktivasi neutron, AMS, dan statistik galat. Yang diserahkan ke bidang lain: stratigrafi, tektonik, paleoklimatologi, dan kimia karbonat lingkungan detail.</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan lintas-bidang ke Bidang 09 (Ilmu Lingkungan) dan rumpun Fisika Nuklir lainnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat menyusun naskah buku penuh, jaga agar setiap contoh hanya dipakai untuk menguji mekanisme jam nuklir dan tidak melebar menjadi ulasan geologi regional.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh zirkon atau sanidin hanya dipakai sebagai wadah kristal penahan isotop dengan $T_c$ tertentu, bukan untuk mengulas peta formasi batuan tertentu. Latihan: tinjau ulang draf subbab agar tidak melampaui batas disiplin.</p>
  <h4>Batas Cakupan</h4><p>Batas editorial dan disiplin; menjaga konsistensi dengan *Batas Cakupan* di kepala berkas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi batas cakupan yang ditetapkan sejak Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan narasi sejarah geologi panjang yang menggeser fokus dari fisika kronometri. (Schoene, 2014)</p>
  </details>

  <details>
  <summary><h3>C. Pembaruan Konstanta Peluruhan dan Skala Waktu Masa Depan</h3></summary>
  <p><strong>Catatan:</strong> Tantangan mempersempit ketidakpastian absolut $\lambda_{238}$, $\lambda_{235}$, dan $\lambda_e$ menuju $<0{,}05\%$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dampak penyempurnaan konstanta peluruhan terhadap kalibrasi silang kronometer.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan eksperimen penghitungan langsung mutakhir dan interkalibrasi astro-kronologi; keterbatasan nilai $^{40}\text{K}$ akibat cabang kecil dan kompleksitas spektrum LSC.</p>
  <h4>Definisi &amp; notasi</h4><p>Target ketidakpastian sistematis $\sigma_\lambda / \lambda < 0{,}05\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan selalu data mentah (rasio isotop, $F$, $J$, kode standar) agar setiap kemajuan nilai $\lambda$ dapat diterapkan kembali tanpa menganalisis ulang sampel.</p>
  <h4>Contoh &amp; latihan</h4><p>Penurunan ketidakpastian $\lambda_{235}$ dan $\lambda_e$ secara langsung memangkas komponen galat $Z$ yang selama ini membatasi presisi perbandingan U-Pb vs Ar-Ar. Latihan: sebutkan data mentah wajib yang harus diarsipkan di repositori publik.</p>
  <h4>Batas Cakupan</h4><p>Prospek metrolgi fisika inti; tidak berspekulasi tentang hasil eksperimen yang belum terbit.</p>
  <h4>Keterkaitan</h4><p>Berlanjut dari Bab 1.D, 11.E, dan 12.B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung ulang umur tanpa mencatat kembali set konstanta peluruhan acuan baru yang dipakai. (Jaffey et al., 1971; Renne et al., 2011)</p>
  </details>

  <details>
  <summary><h3>D. Arah Pengembangan Instrumentasi: Sumber Ion Gas dan Multi-Kolektor</h3></summary>
  <p><strong>Catatan:</strong> Tren peningkatan sensitivitas pada sampel ultramikro untuk AMS dan detektor CDD/Faraday $10^{13}\,\Omega$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana kemajuan resistor umpan balik tinggi dan sumber ion gas menurunkan kebutuhan massa sampel.</p>
  <h4>Poin bahasan</h4><p>Resistor penguat $10^{13}\,\Omega$ menurunkan derau Johnson untuk arus kecil Ar/Pb; antarmuka EA-GIS (*Elemental Analyzer–Gas Ion Source*) mempercepat throughput $^{14}\text{C}$ mikro.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas sub-femtomol Ar/Pb dan $<10\,\mu\text{g C}$ pada AMS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi batas fundamental baru: ketika derau elektronik turun, blanko kimia dan kontaminasi atmosfer justru menjadi pembatas utama akurasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Resistor $10^{13}\,\Omega$ meningkatkan rasio sinyal-terhadap-derau sekitar $\sqrt{10}\approx 3{,}16$ kali dibanding resistor $10^{12}\,\Omega$ pada sinyal sangat kecil. Latihan: jelaskan konsekuensinya terhadap kecepatan respons detektor.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan tren teknologi instrumen; tidak memuat klaim performa pemasaran.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 11 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira sensitivitas elektronik lebih tinggi otomatis menghapus kebutuhan kontrol blanko kimia ketat. (Synal, 2013)</p>
  </details>

  <details>
  <summary><h3>E. Standar Reproduksibilitas dan Arsip Data Terbuka</h3></summary>
  <p><strong>Catatan:</strong> Pengelolaan data mentah, kode kalibrasi, dan transparansi prosedur analitik dalam publikasi modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun paket arsip minimum agar penanggalan radiometrik dapat diverifikasi ulang oleh laboratorium lain.</p>
  <h4>Poin bahasan</h4><p>Format tabel data mentah (FAIR); dokumentasi versi kurva kalibrasi (IntCal20), tracer, monitor, dan faktor koreksi; penyimpanan skrip analisis statistik.</p>
  <h4>Definisi &amp; notasi</h4><p>Metadata wajib: `SampleID`, `LabID`, `RawRatios`, `Errors`, `Rho/Blank`, `Constants`, `Standards`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terbitkan seluruh nilai yang tidak lulus uji (outlier, diskordan) beserta alasan pengecualiannya agar tidak terjadi bias seleksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Basis data terbuka memungkinkan peneliti menghitung ulang ribuan tanggal K-Ar/Ar-Ar dari tahun 1980-an ke konstanta Renne (2011) tanpa sampel fisik baru. Latihan: rancang templat arsip CSV untuk satu studi radiometrik.</p>
  <h4>Batas Cakupan</h4><p>Standar transparansi ilmiah; bukan panduan hukum hak cipta dataset.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan buku sebagai pedoman praktik baik bagi penulis dan pembaca.</p>
  <h4>Kesalahan umum</h4><p>Hanya mempublikasikan satu angka umur akhir tanpa data mentah pendukung. (Reimer et al., 2020; Schoene, 2014)</p>
  </details>

  <details>
  <summary><h3>F. Pertanyaan Terbuka dan Peta Bacaan Lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Daftar persoalan fisika pengukuran yang masih aktif diteliti beserta rujukan kunci untuk pendalaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengarahkan pembaca pada literatur primer otoritatif sesuai kronometer minat masing-masing.</p>
  <h4>Poin bahasan</h4><p>Topik terbuka: variasi kecil rasio $^{238}\text{U}/^{235}\text{U}$ alamiah; struktur halus kurva IntCal pasca-50 kBP; optimasi cabang langsung tangkapan elektron $^{40}\text{K}$; batas latar AMS kompak.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengelompokan pustaka kunci menurut $^{14}\text{C}$, $\text{U}-\text{Pb}$, $\text{K}-\text{Ar}/^{40}\text{Ar}/^{39}\text{Ar}$, dan AMS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar pustaka di akhir berkas sebagai titik awal pembacaan primer sebelum merancang eksperimen penanggalan baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembaca yang ingin memperdalam optimasi $^{40}\text{K}$ dapat memulai dari Renne et al. (2010) diikuti tanggapan koreksi Renne et al. (2011). Latihan: petakan tiga literatur wajib untuk rencana riset $^{14}\text{C}$-AMS.</p>
  <h4>Batas Cakupan</h4><p>Penutup terarah yang merujuk hanya pada sumber yang sudah diverifikasi di daftar pustaka.</p>
  <h4>Keterkaitan</h4><p>Mengakhiri Blueprint Buku 37 dan mengaitkan ke rumpun *Radioaktivitas dan Peluruhan*.</p>
  <h4>Kesalahan umum</h4><p>Merujuk literatur sekunder populer untuk menggantikan konvensi konstanta dari jurnal primer. (Libby et al., 1949; Reimer et al., 2020; Jaffey et al., 1971; Steiger & Jäger, 1977; Schoene, 2014; Renne et al., 2010; Renne et al., 2011; Synal, 2013)</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li><strong>[Libby49]</strong> Libby, W. F., Anderson, E. C., & Arnold, J. R. (1949). Age Determination by Radiocarbon Content: World-Wide Assay of Natural Radiocarbon. Science, 109(2827), 227-228. https://doi.org/10.1126/science.109.2827.227</li>
<li><strong>[Reimer20]</strong> Reimer, P. J., Austin, W. E. N., Bard, E., et al. (2020). The IntCal20 Northern Hemisphere Radiocarbon Age Calibration Curve (0-55 cal kBP). Radiocarbon, 62(4), 725-757. https://doi.org/10.1017/RDC.2020.41</li>
<li><strong>[Jaffey71]</strong> Jaffey, A. H., Flynn, K. F., Glendenin, L. E., Bentley, W. C., & Essling, A. M. (1971). Precision Measurement of Half-Lives and Specific Activities of 235U and 238U. Physical Review C, 4(5), 1889-1906. https://doi.org/10.1103/PhysRevC.4.1889</li>
<li><strong>[SJ77]</strong> Steiger, R. H., & Jäger, E. (1977). Subcommission on Geochronology: Convention on the Use of Decay Constants in Geo- and Cosmochronology. Earth and Planetary Science Letters, 36(3), 359-362. https://doi.org/10.1016/0012-821X(77)90060-7</li>
<li><strong>[Schoene14]</strong> Schoene, B. (2014). U-Th-Pb Geochronology. Dalam Treatise on Geochemistry (2nd ed., Vol. 4, hlm. 341-378). Elsevier. https://doi.org/10.1016/B978-0-08-095975-7.00310-7</li>
<li><strong>[Renne10]</strong> Renne, P. R., Mundil, R., Balco, G., Min, K., & Ludwig, K. R. (2010). Joint Determination of 40K Decay Constants and 40Ar*/40K for the Fish Canyon Sanidine Standard, and Improved Accuracy for 40Ar/39Ar Geochronology. Geochimica et Cosmochimica Acta, 74(18), 5349-5367. https://doi.org/10.1016/j.gca.2010.06.017</li>
<li><strong>[Renne11]</strong> Renne, P. R., Balco, G., Ludwig, K. R., Mundil, R., & Min, K. (2011). Response to the Comment by W. H. Schwarz et al. on Joint Determination of 40K Decay Constants. Geochimica et Cosmochimica Acta, 75(17), 5097-5100. https://doi.org/10.1016/j.gca.2011.06.021</li>
<li><strong>[Synal13]</strong> Synal, H.-A. (2013). Developments in Accelerator Mass Spectrometry. International Journal of Mass Spectrometry, 349-350, 192-202. https://doi.org/10.1016/j.ijms.2013.05.008</li>
</ul>

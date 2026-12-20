<h1>Soldering: Timah, Suhu, dan ESD Protection</h1>

<h2>Daftar Bab Buku 34</h2>

<p><strong>Batas Cakupan:</strong> Solder timah-timbal 60/40 dan 63/37 vs paduan bebas timbal (SAC305, Sn99.3Cu0.7, Sn42Bi58); suhu ujung soldering iron 300–350 °C untuk perakitan tangan dan kompensasi massa termal; kimia, klasifikasi J-STD-004, serta pembersihan flux; gelang anti-statik (ESD wrist strap) dengan resistor pengaman 1 MΩ; dan meja kerja anti-statik (workbench, matras disipatif, grounding, ionisasi). <strong>Pengecualian tegas:</strong> Buku ini TIDAK membahas SMT reflow oven (belum dialokasikan — kandidat buku baru).</p>

<p><strong>Rujukan Utama:</strong> IPC J-STD-001 &amp; IPC-A-610J (Maret 2024), <em>Acceptability of Electronic Assemblies</em> (<a href="https://www.7pcb.com/blog/why-ipc-a-610-requires-solder-joint">sudut pembasahan &lt;90° IPC-A-610</a>; <a href="https://www.pcbcart.com/article/content/ipc-610-class-3-inspection.html">panduan inspeksi Kelas 3 IPC-A-610J</a>); ANSI/ESD S20.20 &amp; ANSI/ESD S1.1 (<a href="https://desco.blog/2011/09/08/is-it-required-for-a-wrist-strap-to-have-a-resistance-of-1-megohm/">Desco / ESD Association 1 MΩ</a>; <a href="https://transforming-technologies.com/esd-fyi/esd-wrist-strap-testing-what-does-high-fail-vs-low-fail-mean/">uji High/Low Fail wrist strap</a>); Array Solders (2023), <em>TDS for SAC305 Solder Alloy</em> (<a href="https://arraysolders.com/wp-content/uploads/2023/06/TDS-for-Sac305.pdf">PDF resmi TDS SAC305</a>); referensi titik lebur paduan (<a href="https://netray.co/tools/solder-alloy-melting-point-reference-table">NetRay</a>; <a href="https://jlcpcb.com/blog/solder-melting-point-guide">JLCPCB 2026</a>).</p>

<details>
<summary><h2>Bab 1: Dasar Sambungan Solder dan Peran Perakitan Tangan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuka buku dengan memetakan struktur sambungan solder sebagai ikatan metalurgi dan mekanis pada perakitan tangan, bukan sekadar lem logam. Pembaca menelaah energi permukaan, pembentukan lapisan antarmetalik (IMC), geometri fillet, serta batas antara penyolderan tangan dengan proses reflow industri.</p>


  <details>
  <summary><h3>A. Ikatan Metalurgi vs Kontak Mekanis pada Pad Tembaga</h3></summary>
  <p><strong>Catatan:</strong> Membedakan mekanisme ikatan difusi atomik solder pada pad tembaga dari kontak tekan mekanis biasa dan menghitung dampak resistansi kontaknya pada jalur arus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan mekanisme ikatan difusi atomik solder pada pad tembaga dari kontak tekan mekanis biasa dan menghitung dampak resistansi kontaknya pada jalur arus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Reaksi difusi timah (Sn) dengan tembaga (Cu) membentuk lapisan Cu6Sn5 setebal 1–3 µm saat penyolderan optimal.</li>
    <li>Kontribusi resistansi kontak mekanis (orde mΩ) vs sambungan solder basah (<0,1 mΩ) pada arus beban 2 A.</li>
    <li>Peran kebersihan permukaan pad tembaga dari oksida Cu2O dan CuO sebelum logam cair menyentuh substrat.</li>
    <li>Mengapa sambungan mekanis tanpa pembasahan rentan korosi galvanik dan fluktuasi resistansi terhadap getaran.</li>
    <li>Rujukan: IPC-A-610J (2024) dan panduan metalurgi solder JLCPCB (2026).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sambungan solder yang valid ditandai oleh pembentukan senyawa antarmetalik (intermetallic compound/IMC) kontinu antara pad tembaga, kaki komponen, dan paduan solder cair pada sudut kontak θ < 90°.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Ikatan Metalurgi vs Kontak Mekanis pada Pad Tembaga: Reaksi difusi timah (Sn) dengan tembaga (Cu) membentuk lapisan Cu6Sn5 setebal 1–3 µm saat penyolderan optimal; Kontribusi resistansi kontak mekanis (orde mΩ) vs sambungan solder basah (<0,1 mΩ) pada arus beban 2 A; Peran kebersihan permukaan pad tembaga dari oksida Cu2O dan CuO sebelum logam cair menyentuh substrat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jalur catu daya 2 A dengan sambungan retak memiliki resistansi kontak R = 50 mΩ sehingga membuang daya P = I²R = 4 × 0,05 = 0,2 W sebagai panas lokal, sedangkan sambungan basah sehat (R = 0,5 mΩ) hanya membuang 0,002 W. Latihan: (1) Hitung daya disipasi pada arus 5 A bila R kontak naik dari 0,5 mΩ menjadi 20 mΩ [Jawaban: 0,0125 W vs 0,5 W]. (2) Berapa penurunan tegangan ΔV pada kasus 20 mΩ tersebut? [Jawaban: 0,1 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pad tembaga bersih dengan lapisan akhir HASL, ENIG, atau OSP yang belum mengalami oksidasi berat. Sumber: IPC-A-610J (2024) dan panduan metalurgi solder JLCPCB (2026).</p>

  <h4>Keterkaitan</h4>
  <p>Subbab pembuka Bab 1; menjadi landasan seluruh pembahasan paduan timah pada Bab 2–3 dan inspeksi IPC pada Bab 16. Terhubung langsung ke pembahasan sudut pembasahan pada Bab 1.B dan kriteria inspeksi Kelas 3 pada Bab 16.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka gumpalan timah yang hanya menempel bulat di atas pad sudah menghantarkan listrik secara andal jangka panjang.</p>

  </details>


  <details>
  <summary><h3>B. Tegangan Permukaan, Energi Antar-Muka, dan Sudut Pembasahan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung hubungan gaya tegangan permukaan menggunakan persamaan Young dan menafsirkan ambang sudut pembasahan θ < 90° pada pad PCB.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung hubungan gaya tegangan permukaan menggunakan persamaan Young dan menafsirkan ambang sudut pembasahan θ < 90° pada pad PCB.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan Young: γ_SV = γ_SL + γ_LV cos(θ) untuk kesetimbangan tiga fasa padat-cair-uap fluks.</li>
    <li>Perbandingan tegangan permukaan Sn63Pb37 (~0,49 N/m pada 220 °C) dengan SAC305 (~0,54 N/m pada 250 °C).</li>
    <li>Klasifikasi wetting penuh (θ < 30°), acceptable IPC (θ < 90°), dan non-wetting (θ ≥ 90°).</li>
    <li>Dampak lapisan oksida timah terhadap kenaikan semu sudut kontak dan kegagalan kapiler pada lubang through-hole.</li>
    <li>Rujukan: IPC-A-610 kriteria sudut pembasahan < 90° (7PCB / Bittele Electronics).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sudut pembasahan (wetting angle, θ) adalah sudut antara bidang singgung permukaan solder cair dan permukaan logam dasar pada garis tiga fasa. Nilai θ < 90° menandakan gaya adhesi melebihi kohesi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Tegangan Permukaan, Energi Antar-Muka, dan Sudut Pembasahan: Persamaan Young: γ_SV = γ_SL + γ_LV cos(θ) untuk kesetimbangan tiga fasa padat-cair-uap fluks; Perbandingan tegangan permukaan Sn63Pb37 (~0,49 N/m pada 220 °C) dengan SAC305 (~0,54 N/m pada 250 °C); Klasifikasi wetting penuh (θ < 30°), acceptable IPC (θ < 90°), dan non-wetting (θ ≥ 90°).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila γ_SV = 0,55 N/m, γ_SL = 0,15 N/m, dan γ_LV = 0,50 N/m, maka cos(θ) = (0,55 − 0,15)/0,50 = 0,80 sehingga θ = arccos(0,80) ≈ 36,9° (pembasahan baik). Latihan: (1) Hitung θ bila oksida menurunkan γ_SV efektif menjadi 0,30 N/m dengan γ_SL dan γ_LV tetap [Jawaban: ≈72,5°]. (2) Berapa γ_SV minimum agar θ < 90°? [Jawaban: >0,15 N/m].</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada kondisi kesetimbangan termal ketika solder masih cair dan fluks aktif membersihkan permukaan. Sumber: IPC-A-610 kriteria sudut pembasahan < 90° (7PCB / Bittele Electronics).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan ikatan metalurgi Bab 1.A dengan parameter fisika cair yang menentukan bentuk akhir fillet solder. Menjadi dasar pemilihan aktivitas fluks pada Bab 7 dan penilaian visual fillet pada Bab 16.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap solder bebas timbal pasti gagal membasahi karena sudut kontak alaminya sedikit lebih besar daripada Sn63Pb37.</p>

  </details>


  <details>
  <summary><h3>C. Lapisan Antarmetalik (IMC) Cu6Sn5 dan Cu3Sn</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pertumbuhan kinetik lapisan IMC selama pemanasan dan risiko kerapuhan bila ketebalan IMC melampaui batas aman.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan pertumbuhan kinetik lapisan IMC selama pemanasan dan risiko kerapuhan bila ketebalan IMC melampaui batas aman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembentukan awal Cu6Sn5 berbentuk kerang (scallop) selama detik-detik pertama penyolderan.</li>
    <li>Munculnya fasa sekunder Cu3Sn di antara tembaga dan Cu6Sn5 akibat pemanasan berlebih atau durasi lama.</li>
    <li>Pertumbuhan ketebalan mengikuti hukum parabolik x = k·√t pada suhu tetap di atas titik lebur.</li>
    <li>Efek kerapuhan getas (brittle fracture) bila tebal IMC melampaui 5–8 µm saat menerima getaran mekanis.</li>
    <li>Rujukan: JLCPCB Solder Melting Point & IMC Guide (2026) dan IPC J-STD-001.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Senyawa antarmetalik (IMC) adalah fasa kristal kaku (Cu6Sn5 dan Cu3Sn) hasil reaksi kimia padat-cair antara Sn dan Cu. Ketebalan ideal setelah penyolderan tangan berkisar 1–3 µm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Lapisan Antarmetalik (IMC) Cu6Sn5 dan Cu3Sn: Pembentukan awal Cu6Sn5 berbentuk kerang (scallop) selama detik-detik pertama penyolderan; Munculnya fasa sekunder Cu3Sn di antara tembaga dan Cu6Sn5 akibat pemanasan berlebih atau durasi lama; Pertumbuhan ketebalan mengikuti hukum parabolik x = k·√t pada suhu tetap di atas titik lebur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika laju pertumbuhan pada suhu tertentu mengikuti x(t) = 0,6·√t (µm, t dalam detik), pemanasan selama t = 4 s menghasilkan x = 1,2 µm (optimal), sedangkan t = 100 s menghasilkan x = 6,0 µm (mulai rapuh). Latihan: (1) Hitung ketebalan IMC pada t = 9 s [Jawaban: 1,8 µm]. (2) Berapa waktu t hingga tebal mencapai 3,0 µm? [Jawaban: 25 s].</p>

  <h4>Batas Cakupan</h4>
  <p>Koefisien k bergantung kuat pada suhu puncak, komposisi paduan (kehadiran Ni pada ENIG menghasilkan Ni3Sn4), dan durasi cair. Sumber: JLCPCB Solder Melting Point & IMC Guide (2026) dan IPC J-STD-001.</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam difusi Bab 1.A dengan fokus pada fasa kristal mikro yang tumbuh pada batas tembaga dan solder. Berkaitan erat dengan jendela waktu kontak (dwell time) pada Bab 5.C dan pencegahan pengelupasan pad pada Bab 6.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Memanaskan sambungan terus-menerus 15 detik dengan harapan sambungan semakin kuat karena lebih menyatu.</p>

  </details>


  <details>
  <summary><h3>D. Anatomi Fillet Through-Hole dan Pad Permukaan (SMD)</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi bagian kritis fillet solder pada kaki through-hole dan komponen chip/gull-wing untuk standar produksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi bagian kritis fillet solder pada kaki through-hole dan komponen chip/gull-wing untuk standar produksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fillet cekung (concave meniscus) 360° di sekitar kaki through-hole dan pembasahan minimum 75% (Kelas 2) atau pengisian vertikal penuh (Kelas 3).</li>
    <li>Komponen chip (resistor/kapasitor): tumit (heel), ujung (toe), dan tinggi naik solder pada terminasi.</li>
    <li>Kaki gull-wing (QFP/SOP): pentingnya pembasahan di daerah tumit (heel fillet) sebagai penahan tegangan mekanis utama.</li>
    <li>Perbedaan inspeksi visual luar dengan evaluasi void internal pada paket bawah (BGA/QFN).</li>
    <li>Rujukan: IPC-A-610J Rev J (Maret 2024) panduan inspeksi komponen chip dan gull-wing.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fillet solder adalah profil cekung logam beku yang menghubungkan permukaan pad PCB dengan terminasi atau kaki komponen. Bentuk cekung mendistribusikan tegangan mekanis secara merata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Anatomi Fillet Through-Hole dan Pad Permukaan (SMD): Fillet cekung (concave meniscus) 360° di sekitar kaki through-hole dan pembasahan minimum 75% (Kelas 2) atau pengisian vertikal penuh (Kelas 3); Komponen chip (resistor/kapasitor): tumit (heel), ujung (toe), dan tinggi naik solder pada terminasi; Kaki gull-wing (QFP/SOP): pentingnya pembasahan di daerah tumit (heel fillet) sebagai penahan tegangan mekanis utama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk kaki resistor chip 0805 dengan lebar W = 1,25 mm dan panjang terminasi L = 0,5 mm, pergeseran samping maksimum 25% (Kelas 3) adalah 0,3125 mm. Latihan: (1) Hitung batas pergeseran samping 50% pada kaki lebar 1,25 mm [Jawaban: 0,625 mm]. (2) Pada lubang plated-through 1,6 mm, berapa panjang pengisian vertikal 75%? [Jawaban: 1,2 mm].</p>

  <h4>Batas Cakupan</h4>
  <p>Persyaratan persentase pasti wajib mengacu langsung ke tabel IPC-A-610J sesuai kelas produk (Kelas 1, 2, atau 3). Sumber: IPC-A-610J Rev J (Maret 2024) panduan inspeksi komponen chip dan gull-wing.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep sudut pembasahan Bab 1.B ke geometri fisik PCB nyata. Menjadi acuan langsung saat mempraktikkan teknik penyolderan tangan pada Bab 17 dan audit kualitas pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengisi pad sampai menggembung cembung seperti bola agar terlihat kokoh padahal menyembunyikan retak dan non-wetting.</p>

  </details>


  <details>
  <summary><h3>E. Peta Batas Cakupan Buku: Perakitan Tangan vs Reflow Oven</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan peran buku ini pada perakitan tangan, rework, serta proteksi ESD tanpa merembes ke pengoperasian oven reflow industri.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menempatkan peran buku ini pada perakitan tangan, rework, serta proteksi ESD tanpa merembes ke pengoperasian oven reflow industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima pilar buku: paduan timah (Sn-Pb vs bebas timbal), suhu solder tangan 300–350 °C, flux, gelang ESD, dan workbench anti-statik.</li>
    <li>Alasan teknis mengapa suhu ujung solder tangan (300–350 °C) jauh lebih tinggi dari suhu puncak profil udara reflow (230–250 °C).</li>
    <li>Area di luar cakupan buku: pemrograman zona suhu, konveyor, dan nitrogenasi pada SMT reflow oven industri.</li>
    <li>Urutan keterampilan dari memahami material (Bab 2–4), kontrol panas (Bab 5–6), kimia fluks (Bab 7–9), hingga ESD (Bab 10–14).</li>
    <li>Rujukan: NetRay Solder Alloy Table dan batas cakupan Stepping-Stone Bidang 04.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyolderan tangan (hand soldering) memindahkan panas secara konduktif melalui titik kontak ujung besi solder selama 2–4 detik, berbeda dari oven reflow yang memanaskan seluruh papan secara konvektif/radiatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Peta Batas Cakupan Buku: Perakitan Tangan vs Reflow Oven: Lima pilar buku: paduan timah (Sn-Pb vs bebas timbal), suhu solder tangan 300–350 °C, flux, gelang ESD, dan workbench anti-statik; Alasan teknis mengapa suhu ujung solder tangan (300–350 °C) jauh lebih tinggi dari suhu puncak profil udara reflow (230–250 °C); Area di luar cakupan buku: pemrograman zona suhu, konveyor, dan nitrogenasi pada SMT reflow oven industri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada paduan SAC305 (liquidus 220 °C), ujung solder tangan biasanya disetel 330–350 °C (selisih +110 s.d. +130 °C) untuk mengimbangi gradien termal titik kontak, bukan karena sambungan harus mencapai 350 °C. Latihan: (1) Hitung selisih suhu ujung 320 °C terhadap titik lebur Sn63Pb37 (183 °C) [Jawaban: 137 °C]. (2) Berapa selisih ujung 350 °C terhadap liquidus SAC305 (220 °C)? [Jawaban: 130 °C].</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus eksklusif pada stasiun solder tangan, hot-air rework lokal hanya sebatas referensi, dan ruang kerja ESD. Sumber: NetRay Solder Alloy Table dan batas cakupan Stepping-Stone Bidang 04.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dengan menegaskan posisi modul terhadap lini produksi PCB lengkap. Membuka transisi menuju analisis metalurgi paduan timah-timbal pada Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetel ujung solder ke 245 °C karena membaca profil puncak reflow SAC305 di lembar data pasta solder.</p>

  </details>


</details>


<details>
<summary><h2>Bab 2: Paduan Timah-Timbal: Sn63Pb37 dan Sn60Pb40</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan diagram fasa timah-timbal (Sn-Pb), perbedaan perilaku eutektik Sn63Pb37 dengan non-eutektik Sn60Pb40, serta konteks regulasi pembatasan timbal dalam industri elektronika.</p>


  <details>
  <summary><h3>A. Diagram Fasa Sn-Pb dan Titik Eutektik 183 °C</h3></summary>
  <p><strong>Catatan:</strong> Membaca garis solidus, liquidus, dan daerah pasta pada diagram fasa Sn-Pb untuk menentukan rentang beku masing-masing paduan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca garis solidus, liquidus, dan daerah pasta pada diagram fasa Sn-Pb untuk menentukan rentang beku masing-masing paduan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komposisi eutektik 63% Sn / 37% Pb yang meleleh dan membeku pada satu titik tajam 183 °C.</li>
    <li>Komposisi Sn60Pb40 yang memiliki garis solidus 183 °C dan liquidus 190 °C (daerah pasta 7 °C).</li>
    <li>Risiko sambungan terganggu (disturbed joint) bila kaki komponen bergeser saat berada di daerah pasta 183–190 °C.</li>
    <li>Struktur mikro lamelar halus hasil pembekuan eutektik yang menghasilkan permukaan mengilap.</li>
    <li>Rujukan: NetRay Solder Alloy Melting Point Table dan JLCPCB Engineer Guide (2026).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Paduan eutektik adalah campuran logam dengan rasio tetap (Sn63Pb37) yang berpindah langsung dari padat ke cair pada suhu terendah tunggal (183 °C) tanpa rentang plastis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Diagram Fasa Sn-Pb dan Titik Eutektik 183 °C: Komposisi eutektik 63% Sn / 37% Pb yang meleleh dan membeku pada satu titik tajam 183 °C; Komposisi Sn60Pb40 yang memiliki garis solidus 183 °C dan liquidus 190 °C (daerah pasta 7 °C); Risiko sambungan terganggu (disturbed joint) bila kaki komponen bergeser saat berada di daerah pasta 183–190 °C.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rentang plastis Sn60Pb40 adalah ΔT = T_liquidus − T_solidus = 190 − 183 = 7 °C, sedangkan Sn63Pb37 adalah 0 °C. Jika sambungan mendingin pada laju 3,5 °C/s, Sn60Pb40 melewati fasa bubur selama 7/3,5 = 2,0 detik. Latihan: (1) Hitung durasi fasa pasta Sn60Pb40 bila laju pendinginan 2 °C/s [Jawaban: 3,5 detik]. (2) Berapa selisih titik lebur Sn63Pb37 vs Sn60Pb40 liquidus? [Jawaban: 7 °C].</p>

  <h4>Batas Cakupan</h4>
  <p>Data suhu berlaku pada tekanan atmosfer normal dengan kemurnian paduan komersial standar J-STD-006. Sumber: NetRay Solder Alloy Melting Point Table dan JLCPCB Engineer Guide (2026).</p>

  <h4>Keterkaitan</h4>
  <p>Menjabarkan material dasar pertama setelah konsep ikatan metalurgi di Bab 1. Menjadi pembanding langsung ketika menganalisis paduan bebas timbal pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira solder 60/40 dan 63/37 identik sepenuhnya karena hanya berbeda 3% rasio timah.</p>

  </details>


  <details>
  <summary><h3>B. Kelebihan Pembasahan, Penampilan Visual, dan Kemudahan Pengerjaan</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi mengapa paduan bertimbal masih menjadi standar keandalan pada perbaikan legacy, dirgantara, dan militer.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi mengapa paduan bertimbal masih menjadi standar keandalan pada perbaikan legacy, dirgantara, dan militer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tegangan permukaan Sn-Pb yang rendah membantu solder mengalir cepat ke celah lubang sempit.</li>
    <li>Penampilan permukaan mengilap halus sebagai indikator pembekuan bebas getaran pada Sn63Pb37.</li>
    <li>Toleransi lebih tinggi terhadap fluks rosin ringan (RMA) dibanding paduan bebas timbal.</li>
    <li>Pengecualian keandalan pada sistem dirgantara, militer, dan medis tertentu terhadap fenomena tin whiskers.</li>
    <li>Rujukan: JLCPCB Engineer Guide (2026) dan IPC-A-610J.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada paduan bertimbal, timbal (Pb) menurunkan energi permukaan timah sekaligus menekan pembentukan kumis timah (tin whiskers) yang berpotensi memicu hubung singkat pada jarak pin halus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Kelebihan Pembasahan, Penampilan Visual, dan Kemudahan Pengerjaan: Tegangan permukaan Sn-Pb yang rendah membantu solder mengalir cepat ke celah lubang sempit; Penampilan permukaan mengilap halus sebagai indikator pembekuan bebas getaran pada Sn63Pb37; Toleransi lebih tinggi terhadap fluks rosin ringan (RMA) dibanding paduan bebas timbal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada temperatur kerja 183 °C, Sn63Pb37 bekerja 37 °C lebih rendah daripada liquidus SAC305 (220 °C), sehingga mengurangi tegangan termal pada papan FR-4 standar (Tg ≈ 130–140 °C). Latihan: (1) Hitung selisih suhu kerja terhadap Tg FR-4 135 °C untuk Sn63Pb37 [Jawaban: 48 °C]. (2) Berapa selisihnya untuk SAC305? [Jawaban: 85 °C].</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan komersial umum tetap dibatasi oleh peraturan lingkungan di banyak yurisdiksi. Sumber: JLCPCB Engineer Guide (2026) dan IPC-A-610J.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat fasa Bab 2.A dengan hasil estetika serta inspeksi visual. Melanjutkan ke tinjauan regulasi dan keselamatan toksisitas timbal pada Bab 2.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai sambungan solder buram pada papan bebas timbal sebagai sambungan dingin hanya berdasarkan kebiasaan melihat kilau Sn63Pb37.</p>

  </details>


  <details>
  <summary><h3>C. Varian Khusus Sn62Pb36Ag2 dan Mitigasi Silver Leaching</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran tambahan 2% perak dalam solder bertimbal untuk komponen berlapis perak seperti keramik dan kapasitor tebal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan peran tambahan 2% perak dalam solder bertimbal untuk komponen berlapis perak seperti keramik dan kapasitor tebal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik lebur eutektik Sn62Pb36Ag2 turun menjadi 179 °C (4 °C di bawah Sn63Pb37).</li>
    <li>Mekanisme silver leaching: pelarutan elektroda perak (Ag) ke dalam timah cair yang tidak mengandung perak.</li>
    <li>Aplikasi pada komponen film tebal hibrida, resistor terminasi AgPd, dan kapasitor keramik sensitif.</li>
    <li>Kenaikan biaya material akibat kandungan 2% Ag dibandingkan timah-timbal standar.</li>
    <li>Rujukan: NetRay Solder Alloy Reference Table.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Silver leaching (pemuluran/pelarutan perak) terjadi ketika solder tanpa perak melarutkan lapisan perak tipis pada terminasi komponen sehingga menghancurkan kontak listriknya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Varian Khusus Sn62Pb36Ag2 dan Mitigasi Silver Leaching: Titik lebur eutektik Sn62Pb36Ag2 turun menjadi 179 °C (4 °C di bawah Sn63Pb37); Mekanisme silver leaching: pelarutan elektroda perak (Ag) ke dalam timah cair yang tidak mengandung perak; Aplikasi pada komponen film tebal hibrida, resistor terminasi AgPd, dan kapasitor keramik sensitif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam 100 g kawat solder Sn62Pb36Ag2 terdapat tepat 2 g perak murni (Ag). Bila komponen sensitif hanya tahan panas 185 °C, margin terhadap Sn62Pb36Ag2 adalah 6 °C dibanding 2 °C pada Sn63Pb37. Latihan: (1) Hitung massa Sn, Pb, dan Ag dalam gulungan 500 g Sn62Pb36Ag2 [Jawaban: 310 g Sn, 180 g Pb, 10 g Ag]. (2) Berapa penurunan titik lebur terhadap liquidus Sn60Pb40? [Jawaban: 11 °C].</p>

  <h4>Batas Cakupan</h4>
  <p>Direkomendasikan hanya ketika lembar data komponen mencantumkan terminasi perak murni atau kebutuhan leleh 179 °C. Sumber: NetRay Solder Alloy Reference Table.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas keluarga Sn-Pb setelah 63/37 dan 60/40 dengan satu elemen paduan ketiga. Berkaitan dengan pemilihan paduan khusus suhu rendah pada Bab 3.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan kawat Sn60Pb40 biasa pada sensor hibrida berujung perak hingga elektroda lepas.</p>

  </details>


  <details>
  <summary><h3>D. Dampak Toksisitas Timbal, Regulasi RoHS, dan Higiene Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan prosedur keselamatan kerja praktis saat menangani kawat solder bertimbal dan mematuhi batas regulasi RoHS.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan prosedur keselamatan kerja praktis saat menangani kawat solder bertimbal dan mematuhi batas regulasi RoHS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Timbal tidak menguap signifikan pada 350 °C (titik didih Pb 1.749 °C), tetapi asap berasal dari pirolisis fluks rosin.</li>
    <li>Jalur paparan utama timbal adalah ingesti tangan-ke-mulut dari residu debu dan dros oksida pada meja kerja.</li>
    <li>Aturan higiene wajib: mencuci tangan sebelum makan/minum, tidak makan di meja solder, dan pemisahan limbah terak timah.</li>
    <li>Ringkasan konteks RoHS yang membatasi Pb < 0,1% berat pada produk elektronik konsumen.</li>
    <li>Rujukan: Praktik standar K3 bengkel elektronika dan batas kepatuhan RoHS.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas maksimum konsentrasi timbal menurut regulasi RoHS adalah 0,1% berat (1.000 ppm) per material homogen pada produk yang tercakup aturan tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Dampak Toksisitas Timbal, Regulasi RoHS, dan Higiene Bengkel: Timbal tidak menguap signifikan pada 350 °C (titik didih Pb 1.749 °C), tetapi asap berasal dari pirolisis fluks rosin; Jalur paparan utama timbal adalah ingesti tangan-ke-mulut dari residu debu dan dros oksida pada meja kerja; Aturan higiene wajib: mencuci tangan sebelum makan/minum, tidak makan di meja solder, dan pemisahan limbah terak timah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gulungan 250 g solder Sn60Pb40 terdapat 100 g timbal (400.000 ppm), yakni 400× batas 1.000 ppm RoHS. Untuk pengisapan asap fluks di meja kerja, jarak corong fume extractor ideal 10–15 cm dari titik solder. Latihan: (1) Hitung massa timbal dalam 1 roll 454 g (1 lb) Sn63Pb37 [Jawaban: 167,98 g Pb]. (2) Berapa kali lipat konsentrasi Pb 37% dibanding batas 0,1%? [Jawaban: 370×].</p>

  <h4>Batas Cakupan</h4>
  <p>Ketentuan pengecualian RoHS berbeda per sektor (medis, militer, perbaikan alat lama) dan wajib dicek menurut yurisdiksi. Sumber: Praktik standar K3 bengkel elektronika dan batas kepatuhan RoHS.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi aspek teknis paduan Sn-Pb dengan konsekuensi kesehatan dan lingkungan. Berlanjut ke pembahasan ventilasi asap fluks pada Bab 9 dan pemilahan sampah logam di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira memakai masker kain tipis sudah menyaring gas asam fluks atau mengira tidak ada risiko residu timbal di jari.</p>

  </details>


  <details>
  <summary><h3>E. Perbandingan Diameter Kawat dan Rasio Inti Fluks untuk Perakitan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Memilih diameter kawat solder (0,3–1,0 mm) dan persentase inti fluks (1,1–3,3%) sesuai ukuran pad dan kaki komponen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih diameter kawat solder (0,3–1,0 mm) dan persentase inti fluks (1,1–3,3%) sesuai ukuran pad dan kaki komponen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Diameter 0,3–0,5 mm untuk SMD halus (0402, QFP pitch 0,5 mm) guna mencegah bridging berlebih.</li>
    <li>Diameter 0,6–0,8 mm sebagai ukuran serbaguna untuk through-hole PCB modern dan konektor kecil.</li>
    <li>Diameter 1,0–1,2 mm untuk lug arus besar, jack audio, dan bidang ground berkapasitas panas tinggi.</li>
    <li>Hitung volume logam per sentimeter kawat menggunakan rumus silinder V = π·r²·L.</li>
    <li>Rujukan: Katalog teknis kawat solder berinti fluks J-STD-006.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kawat solder berinti (flux-cored wire) menyatukan logam pengisi dan persentase fluks berdasarkan massa (biasanya 1,1%–3,3% berat) dalam satu gulungan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Perbandingan Diameter Kawat dan Rasio Inti Fluks untuk Perakitan Tangan: Diameter 0,3–0,5 mm untuk SMD halus (0402, QFP pitch 0,5 mm) guna mencegah bridging berlebih; Diameter 0,6–0,8 mm sebagai ukuran serbaguna untuk through-hole PCB modern dan konektor kecil; Diameter 1,0–1,2 mm untuk lug arus besar, jack audio, dan bidang ground berkapasitas panas tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kawat diameter d = 0,8 mm (r = 0,4 mm) sepanjang L = 10 mm memiliki volume V = π × (0,4)² × 10 ≈ 5,03 mm³, jauh lebih terkontrol daripada d = 1,2 mm (11,31 mm³). Latihan: (1) Hitung rasio volume kawat 1,0 mm terhadap 0,5 mm pada panjang sama [Jawaban: 4×]. (2) Berapa massa fluks dalam 200 g kawat berinti fluks 2,2%? [Jawaban: 4,4 g].</p>

  <h4>Batas Cakupan</h4>
  <p>Volume rongga fluks sedikit mengurangi volume logam aktual sekitar 10–15% dibanding silinder pejal. Sumber: Katalog teknis kawat solder berinti fluks J-STD-006.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani pilihan paduan Sn-Pb dengan bentuk fisik kawat yang dipakai di meja kerja. Menjadi dasar penghitungan kebutuhan solder pada proyek perakitan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kawat 1,2 mm untuk menyolder IC LQFP lalu berulang kali menyedot jembatan timah.</p>

  </details>


</details>


<details>
<summary><h2>Bab 3: Paduan Bebas Timbal: SAC305, SnCu, dan Suhu Rendah</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah karakteristik paduan bebas timbal utama (SAC305, Sn99.3Cu0.7, dan Sn42Bi58), sifat mekanis dan listriknya, serta tantangan kenaikan suhu terhadap PCB dan komponen.</p>


  <details>
  <summary><h3>A. Komposisi dan Sifat Fisik SAC305 (Sn96.5Ag3.0Cu0.5)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan parameter utama SAC305 dari lembar data resmi dan membandingkannya dengan Sn63Pb37.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan parameter utama SAC305 dari lembar data resmi dan membandingkannya dengan Sn63Pb37.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komposisi berat: 96,5% Sn, 3,0% Ag, dan 0,5% Cu dengan rentang leleh 217–220 °C.</li>
    <li>Densitas 7,4 g/cm³, kuat tarik 40–50 MPa, konduktivitas listrik 8,5 × 10⁶ S/m, dan konduktivitas termal 50 W/m·K.</li>
    <li>Koefisien ekspansi termal (CTE) 24 × 10⁻⁶ /°C pada rentang 25–150 °C.</li>
    <li>Tekstur permukaan agak kusam/kristalin alami sebagai sifat normal pendinginan paduan Sn-Ag-Cu.</li>
    <li>Rujukan: Array Solders TDS SAC305 (Juni 2023) dan NetRay Solder Alloy Table.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SAC305 (Sn96.5Ag3.0Cu0.5) adalah paduan near-eutektik bebas timbal standar industri elektronika konsumen dengan selisih solidus–liquidus hanya 3 °C (217–220 °C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Komposisi dan Sifat Fisik SAC305 (Sn96.5Ag3.0Cu0.5): Komposisi berat: 96,5% Sn, 3,0% Ag, dan 0,5% Cu dengan rentang leleh 217–220 °C; Densitas 7,4 g/cm³, kuat tarik 40–50 MPa, konduktivitas listrik 8,5 × 10⁶ S/m, dan konduktivitas termal 50 W/m·K; Koefisien ekspansi termal (CTE) 24 × 10⁻⁶ /°C pada rentang 25–150 °C.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Batang sambungan SAC305 sepanjang ΔL dengan CTE α = 24 × 10⁻⁶ /°C yang dipanaskan dari 25 °C ke 125 °C (ΔT = 100 °C) mengalami regangan termal ε = α·ΔT = 2,4 × 10⁻³ (0,24%). Dengan densitas 7,4 g/cm³, volume 10 cm³ memiliki massa 74 g. Latihan: (1) Hitung hambatan jenis ρ dari konduktivitas σ = 8,5 × 10⁶ S/m [Jawaban: ≈1,18 × 10⁻⁷ Ω·m atau 11,8 µΩ·cm]. (2) Hitung massa 100 cm³ paduan SAC305 [Jawaban: 740 g].</p>

  <h4>Batas Cakupan</h4>
  <p>Data sifat mekanis berasal dari uji spesimen curah (bulk) pada 25 °C dan bervariasi pada sambungan mikro. Sumber: Array Solders TDS SAC305 (Juni 2023) dan NetRay Solder Alloy Table.</p>

  <h4>Keterkaitan</h4>
  <p>Memulai alternatif bebas timbal langsung setelah tuntas membedah Sn-Pb di Bab 2. Terhubung dengan setelan suhu ujung solder bebas timbal di Bab 5.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang atau menyolder ulang semua sambungan SAC305 yang tampak satin/buram karena disangka cold joint.</p>

  </details>


  <details>
  <summary><h3>B. Paduan Ekonomis Sn99.3Cu0.7 dan Tantangan Pembasahan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan biaya, titik lebur, dan keuletan Sn99.3Cu0.7 terhadap SAC305 untuk perakitan hemat anggaran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan biaya, titik lebur, dan keuletan Sn99.3Cu0.7 terhadap SAC305 untuk perakitan hemat anggaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik lebur eutektik Sn99.3Cu0.7 adalah 227 °C (10 °C lebih tinggi dari solidus SAC305).</li>
    <li>Ketiadaan unsur perak (Ag) memangkas biaya bahan baku secara signifikan namun menurunkan ketahanan kelelahan termal.</li>
    <li>Kecenderungan erosi/pelarutan ujung besi solder lebih cepat bila ujung berlapis besi tipis tidak terawat.</li>
    <li>Varian mikro-paduan nikel/germanium (SN100C) untuk memperhalus butir dan mengurangi dros.</li>
    <li>Rujukan: JLCPCB Solder Guide (2026) dan NetRay Solder Table.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sn99.3Cu0.7 adalah paduan eutektik biner timah-tembaga tanpa perak yang ekonomis namun memerlukan margin suhu lebih tinggi karena titik lebur 227 °C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Paduan Ekonomis Sn99.3Cu0.7 dan Tantangan Pembasahan: Titik lebur eutektik Sn99.3Cu0.7 adalah 227 °C (10 °C lebih tinggi dari solidus SAC305); Ketiadaan unsur perak (Ag) memangkas biaya bahan baku secara signifikan namun menurunkan ketahanan kelelahan termal; Kecenderungan erosi/pelarutan ujung besi solder lebih cepat bila ujung berlapis besi tipis tidak terawat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Titik lebur Sn99.3Cu0.7 (227 °C) berada 44 °C di atas Sn63Pb37 (183 °C) dan 7 °C di atas liquidus SAC305 (220 °C). Jika harga SAC305 sekitar 2× Sn99.3Cu0.7 karena 3% Ag, penghematan bahan untuk 5 kg kawat cukup signifikan pada produksi massal. Latihan: (1) Hitung selisih suhu lebur Sn99.3Cu0.7 terhadap Sn63Pb37 [Jawaban: 44 °C]. (2) Berapa massa tembaga dalam 500 g kawat Sn99.3Cu0.7? [Jawaban: 3,5 g].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak ideal untuk sirkuit yang mengalami siklus suhu ekstrem atau getaran tinggi. Sumber: JLCPCB Solder Guide (2026) dan NetRay Solder Table.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas opsi bebas timbal setelah SAC305 bagi bengkel atau produksi tanpa perak. Menjadi dasar pemilihan mata solder dan perawatan tip pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan Sn99.3Cu0.7 pada setelan suhu rendah (280 °C) lalu menyalahkan kawat solder saat aliran macet.</p>

  </details>


  <details>
  <summary><h3>C. Paduan Suhu Rendah Sn42Bi58 untuk Komponen Sensitif Panas</h3></summary>
  <p><strong>Catatan:</strong> Merancang skenario step-soldering dan pelepasan komponen rapuh menggunakan paduan eutektik bismut 138 °C.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang skenario step-soldering dan pelepasan komponen rapuh menggunakan paduan eutektik bismut 138 °C.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komposisi 42% Sn / 58% Bi memiliki titik lebur eutektik 138 °C (45 °C di bawah Sn63Pb37).</li>
    <li>Keunggulan untuk LED plastik murah, layar OLED fleksibel, dan konektor nylon yang meleleh di atas 200 °C.</li>
    <li>Kerapuhan mekanis (ketahanan jatuh/drop-test rendah) sehingga tidak cocok untuk port USB berbeban fisik.</li>
    <li>Bahaya kontaminasi silang bila Sn42Bi58 tercampur timah-timbal membentuk fasa eutektik terner 96 °C.</li>
    <li>Rujukan: JLCPCB Engineer Guide (2026) dan tabel paduan NetRay.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sn42Bi58 (timah-bismut) adalah paduan bebas timbal bersuhu leleh sangat rendah (138 °C) yang memanfaatkan bismut untuk menekan titik beku tetapi memiliki sifat mekanis lebih getas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Paduan Suhu Rendah Sn42Bi58 untuk Komponen Sensitif Panas: Komposisi 42% Sn / 58% Bi memiliki titik lebur eutektik 138 °C (45 °C di bawah Sn63Pb37); Keunggulan untuk LED plastik murah, layar OLED fleksibel, dan konektor nylon yang meleleh di atas 200 °C; Kerapuhan mekanis (ketahanan jatuh/drop-test rendah) sehingga tidak cocok untuk port USB berbeban fisik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada step-soldering, sambungan pertama memakai SAC305 (liquidus 220 °C) dan komponen sensitif kedua disolder dengan Sn42Bi58 (138 °C), menghasilkan jarak aman termal 82 °C sehingga sambungan pertama tidak ikut mencair. Latihan: (1) Hitung selisih suhu lebur Sn63Pb37 (183 °C) terhadap Sn42Bi58 (138 °C) [Jawaban: 45 °C]. (2) Berapa massa Bi dalam 100 g kawat Sn42Bi58? [Jawaban: 58 g].</p>

  <h4>Batas Cakupan</h4>
  <p>Wajib membersihkan seluruh sisa solder bertimbal sebelum menggunakan paduan bismut pada perbaikan PCB. Sumber: JLCPCB Engineer Guide (2026) dan tabel paduan NetRay.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi spektrum titik lebur bebas timbal dari tinggi (227 °C) hingga rendah (138 °C). Terhubung dengan teknik pelepasan komponen (desoldering) pada Bab 17.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai solder Sn42Bi58 untuk mencabut konektor lama lalu membiarkan sisa Bi bercampur ke sambungan bertimbal baru.</p>

  </details>


  <details>
  <summary><h3>D. Dampak Suhu Bebas Timbal terhadap Ekspansi Sumbu-Z PCB FR-4</h3></summary>
  <p><strong>Catatan:</strong> Menghitung risiko retak barrel via akibat lonjakan ekspansi termal ketika suhu melewati Tg substrat FR-4.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung risiko retak barrel via akibat lonjakan ekspansi termal ketika suhu melewati Tg substrat FR-4.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Suhu transisi gelas (Tg) FR-4 standar ~130–140 °C dibandingkan High-Tg FR-4 >170 °C.</li>
    <li>Koefisien ekspansi sumbu-Z melonjak drastis di atas Tg sehingga meregangkan dinding tembaga lubang via.</li>
    <li>Gejala barrel crack yang bersifat intermiten (putus saat papan panas, tersambung saat dingin).</li>
    <li>Peran pembatasan lama kontak panas (dwell time) dan pemanasan awal (preheating) pada papan tebal.</li>
    <li>Rujukan: JLCPCB Solder Melting Point Guide (2026).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Glass Transition Temperature (Tg) adalah suhu ketika matriks resin epoksi FR-4 melunak dan koefisien muai termal sumbu-Z meningkat tajam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Dampak Suhu Bebas Timbal terhadap Ekspansi Sumbu-Z PCB FR-4: Suhu transisi gelas (Tg) FR-4 standar ~130–140 °C dibandingkan High-Tg FR-4 >170 °C; Koefisien ekspansi sumbu-Z melonjak drastis di atas Tg sehingga meregangkan dinding tembaga lubang via; Gejala barrel crack yang bersifat intermiten (putus saat papan panas, tersambung saat dingin).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada papan tebal h = 1,6 mm, jika resin memuai 3% sepanjang sumbu-Z selama pemanasan berlebih, regangan total Δh = 0,03 × 1,6 = 0,048 mm (48 µm) yang menarik dinding tembaga tipis 20–25 µm di dalam lubang via. Latihan: (1) Hitung Δh pada papan 2,0 mm untuk ekspansi 2,5% [Jawaban: 0,05 mm atau 50 µm]. (2) Berapa selisih suhu aman antara Tg High-Tg (170 °C) dan standar (135 °C)? [Jawaban: 35 °C].</p>

  <h4>Batas Cakupan</h4>
  <p>Papan berlapis banyak (>4 lapis) atau tebal >1,6 mm memiliki sensitivitas jauh lebih tinggi terhadap pemanasan lokal. Sumber: JLCPCB Solder Melting Point Guide (2026).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan titik lebur tinggi Bab 3.A–B dengan keandalan fisik papan sirkuit cetak. Menjadi alasan pengaturan suhu stasiun solder di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyolder ulang satu kaki pada papan 6 lapis dengan ujung 400 °C tanpa preheating lalu mengabaikan delaminasi di sekitar pad.</p>

  </details>


  <details>
  <summary><h3>E. Bahaya Pencampuran Paduan dan Aturan Pelabelan Stasiun Kerja</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kontaminasi silang antara gulungan solder Sn-Pb, SAC305, dan SnBi pada bengkel multi-paduan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah kontaminasi silang antara gulungan solder Sn-Pb, SAC305, dan SnBi pada bengkel multi-paduan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Efek pencampuran Sn63Pb37 dengan SAC305: penurunan kelelahan termal akibat segregasi timbal di batas butir.</li>
    <li>Kode warna, wadah terpisah, serta ujung mata solder (tip) khusus untuk tiap jenis paduan.</li>
    <li>Prosedur penggantian tip dan pembersihan sponge/brass wool sebelum berpindah jenis timah.</li>
    <li>Pencatatan batch solder untuk keperluan kepatuhan kualitas dan pelacakan rework.</li>
    <li>Rujukan: IPC J-STD-001 praktik pengendalian material dan J-STD-006.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kontaminasi paduan terjadi ketika solder bebas timbal dan bertimbal atau bismut bercampur dalam satu sambungan di atas proporsi toleransi sehingga membentuk fasa rendah atau getas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Bahaya Pencampuran Paduan dan Aturan Pelabelan Stasiun Kerja: Efek pencampuran Sn63Pb37 dengan SAC305: penurunan kelelahan termal akibat segregasi timbal di batas butir; Kode warna, wadah terpisah, serta ujung mata solder (tip) khusus untuk tiap jenis paduan; Prosedur penggantian tip dan pembersihan sponge/brass wool sebelum berpindah jenis timah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 1 stasiun memiliki 3 gulungan (Sn63Pb37, SAC305, Sn42Bi58), minimal sediakan 3 tip terdedikasi berlabel. Penandaan tip bebas timbal (LF) mencegah pencampuran tak sengaja yang menurunkan kualitas sambungan RoHS. Latihan: (1) Jika toleransi Pb adalah 0,1% (1.000 ppm), berapa mg kontaminasi Pb maksimum dalam 10 g sambungan? [Jawaban: 10 mg]. (2) Sebutkan 2 warna pemisah standar yang bisa Anda pakai di meja kerja [Jawaban: mis. merah untuk Pb, hijau untuk Lead-Free].</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada setiap meja perakitan yang menangani perbaikan perangkat lama sekaligus prototipe bebas timbal. Sumber: IPC J-STD-001 praktik pengendalian material dan J-STD-006.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dengan tata kelola praktis agar semua sifat logam yang dibahas tidak rusak di meja kerja. Transisi langsung ke perbandingan struktur tabel dan pemilihan paduan di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu ujung besi solder untuk menyolder papan lead-free dan papan bertimbal bergantian tanpa pembersihan.</p>

  </details>


</details>


<details>
<summary><h2>Bab 4: Perbandingan Paduan dan Strategi Pemilihan Berdasarkan Aplikasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan data Sn-Pb dan bebas timbal dalam kerangka pemilihan berbasis aplikasi, keandalan mekanis, biaya, serta batasan regulasi.</p>


  <details>
  <summary><h3>A. Matriks Perbandingan 5 Paduan Utama pada Perakitan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun perbandingan kuantitatif 5 paduan solder berdasarkan komposisi, titik lebur, sifat eutektik, dan aplikasi utama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun perbandingan kuantitatif 5 paduan solder berdasarkan komposisi, titik lebur, sifat eutektik, dan aplikasi utama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sn63Pb37 (183 °C, eutektik), Sn60Pb40 (183–190 °C, non-eutektik), SAC305 (217–220 °C, near-eutektik).</li>
    <li>Sn99.3Cu0.7 (227 °C, eutektik), dan Sn42Bi58 (138 °C, eutektik suhu rendah).</li>
    <li>Perbandingan keuletan mekanis, kemudahan inspeksi visual, dan sensitivitas terhadap oksidasi.</li>
    <li>Penentuan paduan default untuk bengkel prototipe vs lini kepatuhan RoHS penuh.</li>
    <li>Rujukan: NetRay Reference Table, JLCPCB Guide (2026), dan Array Solders TDS.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan paduan optimal meminimalkan tegangan termal dan risiko cacat sekaligus memenuhi aturan regulasi serta beban mekanis aplikasi akhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Matriks Perbandingan 5 Paduan Utama pada Perakitan Tangan: Sn63Pb37 (183 °C, eutektik), Sn60Pb40 (183–190 °C, non-eutektik), SAC305 (217–220 °C, near-eutektik); Sn99.3Cu0.7 (227 °C, eutektik), dan Sn42Bi58 (138 °C, eutektik suhu rendah); Perbandingan keuletan mekanis, kemudahan inspeksi visual, dan sensitivitas terhadap oksidasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rentang titik lebur dari Sn42Bi58 (138 °C) ke Sn99.3Cu0.7 (227 °C) membentang ΔT = 89 °C. Untuk prototipe non-komersial dengan komponen sensitif, Sn63Pb37 menurunkan suhu operasi 34–37 °C dibanding SAC305. Latihan: (1) Urutkan kelima paduan dari titik liquidus terendah ke tertinggi [Jawaban: Sn42Bi58, Sn63Pb37, Sn60Pb40, SAC305, Sn99.3Cu0.7]. (2) Paduan mana yang non-eutektik terlebar? [Jawaban: Sn60Pb40, 7 °C].</p>

  <h4>Batas Cakupan</h4>
  <p>Data suhu berlaku pada paduan komersial standar tanpa pengotor berlebih. Sumber: NetRay Reference Table, JLCPCB Guide (2026), dan Array Solders TDS.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan data dari Bab 2 dan Bab 3 ke dalam satu alat bantu keputusan. Mempersiapkan analisis keandalan siklus termal di Bab 4.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih satu jenis solder termurah untuk seluruh proyek mulai dari sensor fleksibel hingga terminal aki.</p>

  </details>


  <details>
  <summary><h3>B. Keandalan Mekanis: Siklus Termal, Getaran, dan Creep</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan ketahanan sambungan solder terhadap siklus panas-dingin, getaran mekanis, dan beban mulur (creep).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan perbedaan ketahanan sambungan solder terhadap siklus panas-dingin, getaran mekanis, dan beban mulur (creep).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Creep adalah deformasi plastis lambat di bawah beban konstan karena suhu ruang dekat dengan 0,5·T_lebur (dalam Kelvin).</li>
    <li>Rasio suhu homolog T_hom = T_operasi(K) / T_lebur(K) untuk Sn63Pb37 vs SAC305 pada 25 °C (298,15 K).</li>
    <li>Keunggulan SAC305 terhadap creep jangka panjang pada suhu tinggi dibanding Sn63Pb37.</li>
    <li>Kelemahan kerapuhan Sn42Bi58 terhadap uji jatuh mendadak (high strain-rate impact).</li>
    <li>Rujukan: Array Solders TDS SAC305 (kuat tarik 40–50 MPa) dan literatur keandalan solder.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suhu homolog (homologous temperature) adalah rasio T_operasi/T_lebur dalam Kelvin. Logam mengalami creep signifikan ketika T_hom > 0,4–0,5.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Keandalan Mekanis: Siklus Termal, Getaran, dan Creep: Creep adalah deformasi plastis lambat di bawah beban konstan karena suhu ruang dekat dengan 0,5·T_lebur (dalam Kelvin); Rasio suhu homolog T_hom = T_operasi(K) / T_lebur(K) untuk Sn63Pb37 vs SAC305 pada 25 °C (298,15 K); Keunggulan SAC305 terhadap creep jangka panjang pada suhu tinggi dibanding Sn63Pb37.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 25 °C (298,15 K), Sn63Pb37 (T_m = 456,15 K) memiliki T_hom = 298,15/456,15 = 0,654, sedangkan SAC305 (T_m = 493,15 K) memiliki T_hom = 298,15/493,15 = 0,605 — keduanya berada di atas ambang 0,5! Latihan: (1) Hitung T_hom untuk Sn42Bi58 (411,15 K) pada 25 °C [Jawaban: 0,725]. (2) Hitung T_hom untuk SAC305 pada suhu mesin 85 °C (358,15 K) [Jawaban: 0,726].</p>

  <h4>Batas Cakupan</h4>
  <p>Umur lelah sangat dipengaruhi ketidaksesuaian CTE antara paket komponen (mis. keramik) dan papan FR-4. Sumber: Array Solders TDS SAC305 (kuat tarik 40–50 MPa) dan literatur keandalan solder.</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam aspek fisik matriks Bab 4.A bagi perangkat yang bekerja di lingkungan berat. Berlanjut ke perhitungan kompensasi biaya perakitan pada Bab 4.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap solder adalah material kaku permanen seperti baja padahal berada di atas 60% titik leburnya di suhu kamar.</p>

  </details>


  <details>
  <summary><h3>C. Kesesuaian Paduan dengan Pelapisan Akhir PCB (HASL, ENIG, OSP)</h3></summary>
  <p><strong>Catatan:</strong> Memilih kompatibilitas paduan solder terhadap surface finish papan sirkuit untuk menghindari pembasahan buruk dan cacat hitam.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih kompatibilitas paduan solder terhadap surface finish papan sirkuit untuk menghindari pembasahan buruk dan cacat hitam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>HASL bertimbal vs Lead-Free HASL: kompatibilitas paduan dan kerataan permukaan pad untuk pitch halus.</li>
    <li>ENIG (Electroless Nickel Immersion Gold): pelarutan emas sangat cepat dan pembentukan IMC Ni3Sn4 yang lebih lambat.</li>
    <li>Risiko black pad pada ENIG akibat korosi berlebih nikel saat proses pelapisan pabrik.</li>
    <li>OSP (Organic Solderability Preservative): umur simpan pendek dan sensitivitas terhadap panas berulang.</li>
    <li>Rujukan: IPC-A-610J dan standar J-STD-001.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Surface finish PCB melindungi tembaga dari oksidasi sebelum penyolderan. Lapisan emas ENIG sangat tipis (0,05–0,1 µm) sehingga larut ke dalam solder dan menyisakan nikel sebagai tempat terbentuknya IMC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Kesesuaian Paduan dengan Pelapisan Akhir PCB (HASL, ENIG, OSP): HASL bertimbal vs Lead-Free HASL: kompatibilitas paduan dan kerataan permukaan pad untuk pitch halus; ENIG (Electroless Nickel Immersion Gold): pelarutan emas sangat cepat dan pembentukan IMC Ni3Sn4 yang lebih lambat; Risiko black pad pada ENIG akibat korosi berlebih nikel saat proses pelapisan pabrik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pad ENIG 1 mm², jika lapisan emas setebal 0,05 µm larut ke dalam 0,1 mm³ solder cair, konsentrasi Au hanya ≈0,05% (aman, jauh di bawah ambang kerapuhan AuSn4 ~3%). Latihan: (1) Jika tebal emas 0,1 µm dan volume solder 0,05 mm³ pada pad 1 mm², berapa % volume Au? [Jawaban: 0,2%]. (2) Mengapa finish HASL bertimbal tidak boleh dipakai pada produk RoHS? [Jawaban: mengandung timbal >0,1%].</p>

  <h4>Batas Cakupan</h4>
  <p>Kegagalan black pad umumnya merupakan cacat pabrikasi PCB, bukan kesalahan teknik penyolderan tangan. Sumber: IPC-A-610J dan standar J-STD-001.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan paduan di Bab 4.A dengan kondisi kimia pad tembaga yang disolder. Mengarah pada strategi pemilihan stasiun dan suhu di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira warna emas pada pad ENIG ikut bertahan sebagai logam penghubung utama di bawah fillet.</p>

  </details>


  <details>
  <summary><h3>D. Analisis Biaya Total per Sambungan dan Tingkat Cacat</h3></summary>
  <p><strong>Catatan:</strong> Menghitung biaya material aktual per 100 sambungan dan memahami mengapa waktu rework jauh lebih mahal daripada harga kawat solder.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung biaya material aktual per 100 sambungan dan memahami mengapa waktu rework jauh lebih mahal daripada harga kawat solder.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Massa kawat solder rata-rata per sambungan through-hole (~10–25 mg) dan SMD (~1–5 mg).</li>
    <li>Perbandingan harga gulungan 500 g antara Sn60Pb40, Sn99.3Cu0.7, dan SAC305.</li>
    <li>Biaya tersembunyi rework: waktu teknisi, risiko kerusakan pad, dan pemborosan komponen mahal.</li>
    <li>Nilai ekonomi penggunaan fluks berkualitas untuk menekan tingkat bridging dan pengulangan.</li>
    <li>Rujukan: Kalkulasi manufaktur perakitan tangan standar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya total per sambungan mencakup biaya kawat solder, fluks, keausan tip, listrik stasiun, dan yang terbesar adalah biaya tenaga kerja serta rework akibat cacat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Analisis Biaya Total per Sambungan dan Tingkat Cacat: Massa kawat solder rata-rata per sambungan through-hole (~10–25 mg) dan SMD (~1–5 mg); Perbandingan harga gulungan 500 g antara Sn60Pb40, Sn99.3Cu0.7, dan SAC305; Biaya tersembunyi rework: waktu teknisi, risiko kerusakan pad, dan pemborosan komponen mahal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 1 sambungan through-hole memakai 20 mg SAC305, maka 100 sambungan hanya menghabiskan 2 g kawat (0,4% dari gulungan 500 g). Bila harga gulungan 500 g Rp600.000, biaya timah per 100 sambungan hanya Rp2.400. Latihan: (1) Hitung jumlah sambungan teoritis dari 1 roll 500 g bila rata-rata 15 mg/sambungan [Jawaban: 33.333 sambungan]. (2) Berapa biaya solder per sambungan bila 1 roll Rp450.000? [Jawaban: Rp13,50].</p>

  <h4>Batas Cakupan</h4>
  <p>Estimasi massa per sambungan berubah drastis untuk konektor arus besar atau ground lug. Sumber: Kalkulasi manufaktur perakitan tangan standar.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan sudut pandang teknik industri pada pemilihan material Bab 4. Berlanjut ke tinjauan kasus khusus perbaikan barang lama di Bab 4.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhemat dengan membeli kawat solder tanpa merek yang penuh pengotor lalu menghabiskan berjam-jam memperbaiki cold joint.</p>

  </details>


  <details>
  <summary><h3>E. Protokol Identifikasi dan Rework Papan Lama (Legacy vs Modern)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan secara cepat apakah papan bekas yang diperbaiki memakai solder bertimbal atau bebas timbal sebelum menyentuhkan tip.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan secara cepat apakah papan bekas yang diperbaiki memakai solder bertimbal atau bebas timbal sebelum menyentuhkan tip.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penandaan simbol Pb-Free / RoHS pada silkscreen PCB dan kode tanggal produksi pasca-2006.</li>
    <li>Uji leleh terkontrol menggunakan ujung solder pada suhu 200 °C untuk membedakan Sn-Pb dari SAC305.</li>
    <li>Tampilan warna dan pola retakan mikro sebagai petunjuk awal namun bukan bukti mutlak.</li>
    <li>Pilihan paduan pengisi untuk perbaikan darurat serta pelabelan riwayat servis pada papan.</li>
    <li>Rujukan: IPC-7711/7721 prinsip rework perakitan elektronika.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Identifikasi paduan awal wajib dilakukan sebelum proses desoldering agar suhu tidak disetel terlalu rendah (merobek pad) atau terlalu tinggi (melelehkan komponen).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Protokol Identifikasi dan Rework Papan Lama (Legacy vs Modern): Penandaan simbol Pb-Free / RoHS pada silkscreen PCB dan kode tanggal produksi pasca-2006; Uji leleh terkontrol menggunakan ujung solder pada suhu 200 °C untuk membedakan Sn-Pb dari SAC305; Tampilan warna dan pola retakan mikro sebagai petunjuk awal namun bukan bukti mutlak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika solder mulai melunak dan membentuk genangan cair pada tip bersetel 205–210 °C, paduan hampir pasti Sn-Pb (183–190 °C), bukan SAC305 (217–220 °C). Latihan: (1) Bila PCB bertahun produksi 2022 tanpa simbol Pb dan solder baru mencair saat tip dinaikkan melewati 230 °C, paduan apa yang paling mungkin? [Jawaban: bebas timbal seperti SAC305/SnCu]. (2) Apa risiko memakai tip 300 °C yang kurang daya pada ground plane bebas timbal? [Jawaban: panas tersedot, pad terangkat].</p>

  <h4>Batas Cakupan</h4>
  <p>Uji leleh dilakukan hanya pada titik ground atau sambungan mekanis yang aman, bukan kaki IC sensitif. Sumber: IPC-7711/7721 prinsip rework perakitan elektronika.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dengan panduan keputusan lapangan sebelum memasuki manajemen suhu pada Bab 5. Menuju Bab 5 yang membedah kontrol suhu 300–350 °C dan dinamika perpindahan panas.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menarik IC dengan hot-air atau solder wick sebelum memastikan jenis timah aslinya.</p>

  </details>


</details>


<details>
<summary><h2>Bab 5: Kontrol Suhu Soldering Iron 300–350 °C dan Transfer Termal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah mengapa rentang 300–350 °C menjadi standar perakitan tangan, peran gradien termal antara ujung solder dan pad, kapasitas daya stasiun, serta pengaruh massa termal PCB.</p>


  <details>
  <summary><h3>A. Mengapa Suhu Ujung 300–350 °C Jauh di Atas Titik Lebur Timah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan rantai hambatan termal antara elemen pemanas, ujung besi solder, lapisan timah basah, pad tembaga, dan substrat PCB.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan rantai hambatan termal antara elemen pemanas, ujung besi solder, lapisan timah basah, pad tembaga, dan substrat PCB.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Resistansi termal kontak ujung kering vs ujung berjembatan timah tipis (thermal bridge).</li>
    <li>Penurunan suhu ujung (temperature drop) sesaat ketika menyentuh pad ground besar.</li>
    <li>Rentang operasi praktis: 300–320 °C untuk Sn63Pb37 dan 330–350 °C untuk SAC305/Sn99.3Cu0.7.</li>
    <li>Keseimbangan antara kecepatan pemanasan (mencegah kerusakan termal kumulatif) dan risiko hangus resin epoksi.</li>
    <li>Rujukan: Prinsip transfer panas konduktif dan rentang cakupan 300–350 °C.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suhu setelan (setpoint) adalah suhu elemen/ujung dalam keadaan menganggur, bukan suhu aktual permukaan pad tembaga yang menerima perpindahan panas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Mengapa Suhu Ujung 300–350 °C Jauh di Atas Titik Lebur Timah: Resistansi termal kontak ujung kering vs ujung berjembatan timah tipis (thermal bridge); Penurunan suhu ujung (temperature drop) sesaat ketika menyentuh pad ground besar; Rentang operasi praktis: 300–320 °C untuk Sn63Pb37 dan 330–350 °C untuk SAC305/Sn99.3Cu0.7.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan laju perpindahan panas Q = ΔT / R_th, bila pad butuh Q = 15 W untuk melelehkan timah pada 220 °C dalam 2 s dan hambatan termal kontak basah R_th = 6 K/W, maka suhu ujung harus sekitar 220 + (15 × 6) = 310 °C. Bila ujung kering menaikkan R_th jadi 15 K/W, ΔT yang dibutuhkan melonjak ke 225 °C! Latihan: (1) Hitung ΔT bila Q = 12 W dan R_th = 8 K/W [Jawaban: 96 °C]. (2) Berapa setpoint minimum untuk liquidus 220 °C pada kondisi tersebut? [Jawaban: 316 °C].</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada kondisi penyolderan titik-demi-titik (dwell time 2–4 s) dengan ujung yang dilapisi tipis timah (tinned). Sumber: Prinsip transfer panas konduktif dan rentang cakupan 300–350 °C.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan data titik lebur Bab 2–4 dengan setelan aktual pada panel stasiun solder. Dilanjutkan dengan strategi pemilihan setpoint berdasarkan paduan pada Bab 5.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menempelkan ujung solder kering bersuhu 350 °C langsung ke kaki IC menyalurkan panas sama cepatnya dengan ujung bertimah.</p>

  </details>


  <details>
  <summary><h3>B. Penyetelan Setpoint untuk Sn-Pb, SAC305, dan Ground Plane Besar</h3></summary>
  <p><strong>Catatan:</strong> Menentukan suhu kerja awal yang tepat berdasarkan kombinasi jenis solder, jumlah lapisan PCB, dan ukuran jalur tembaga.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan suhu kerja awal yang tepat berdasarkan kombinasi jenis solder, jumlah lapisan PCB, dan ukuran jalur tembaga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sn63Pb37 pada jalur sinyal normal: 300–315 °C; pada ground plane lebar: 325–335 °C.</li>
    <li>SAC305 pada jalur sinyal normal: 330–345 °C; pada ground plane tebal atau konektor besar: 345–350 °C (dengan tip lebih lebar).</li>
    <li>Sn42Bi58 untuk rework sensitif panas: 240–270 °C agar tidak menguapkan fluks terlalu dini.</li>
    <li>Mengutamakan pembesaran bidang kontak tip daripada menaikkan suhu di atas 380 °C.</li>
    <li>Rujukan: JLCPCB Solder Melting Point Guide dan pedoman stasiun solder profesional.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan suhu berlebih (>380 °C) mempercepat oksidasi timah, memperpendek umur lapisan besi tip, dan merusak perekat tembaga PCB jauh sebelum menyelesaikan masalah daya rendah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Penyetelan Setpoint untuk Sn-Pb, SAC305, dan Ground Plane Besar: Sn63Pb37 pada jalur sinyal normal: 300–315 °C; pada ground plane lebar: 325–335 °C; SAC305 pada jalur sinyal normal: 330–345 °C; pada ground plane tebal atau konektor besar: 345–350 °C (dengan tip lebih lebar); Sn42Bi58 untuk rework sensitif panas: 240–270 °C agar tidak menguapkan fluks terlalu dini.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ground plane tembaga 2 oz (70 µm) yang terhubung tanpa thermal relief, menaikkan suhu dari 330 °C ke 400 °C hanya menambah ΔT sekitar 1,6×, namun mengganti tip jarum 0,2 mm ke chisel 2,4 mm menurunkan hambatan termal hingga 4×. Latihan: (1) Hitung persentase kenaikan ΔT di atas 220 °C saat setpoint naik dari 330 °C ke 400 °C [Jawaban: 63,6%]. (2) Berapa waktu kontak target untuk mencegah delaminasi pad? [Jawaban: 2–4 detik].</p>

  <h4>Batas Cakupan</h4>
  <p>Pengukuran setpoint wajib dikalibrasi secara berkala karena sensor berada sedikit di belakang ujung fisik tip. Sumber: JLCPCB Solder Melting Point Guide dan pedoman stasiun solder profesional.</p>

  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan rumus gradien termal Bab 5.A ke dalam tabel kerja teknisi. Mengarah ke konsep kapasitas termal dan pemulihan daya stasiun pada Bab 5.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyolder konektor baterai besar dengan tip runcing 0,5 mm disetel 450 °C.</p>

  </details>


  <details>
  <summary><h3>C. Pemulihan Termal (Thermal Recovery) dan Daya Watt Stasiun</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis perbedaan stasiun 25 W tanpa kendali suhu, stasiun 60 W pemanas keramik, dan tip cartridge terpadu 80–120 W.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis perbedaan stasiun 25 W tanpa kendali suhu, stasiun 60 W pemanas keramik, dan tip cartridge terpadu 80–120 W.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh jarak fisik sensor termokopel terhadap ujung kerja dalam keterlambatan respons PID.</li>
    <li>Energi panas yang diserap sambungan Q = m·c·ΔT pada konektor kuningan besar.</li>
    <li>Pemulihan suhu cepat pada tip cartridge (pemanas+sensor menyatu dekat ujung) dibanding desain sleeve lama.</li>
    <li>Gejala daya kurang: solder membeku seketika ketika kaki komponen disentuh dan menempel erat.</li>
    <li>Rujukan: Spesifikasi dasar stasiun solder terkontrol PID industri.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Thermal recovery adalah kemampuan stasiun solder untuk menyalurkan daya tambahan dan mengembalikan suhu ujung ke setpoint segera setelah bersentuhan dengan massa dingin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Pemulihan Termal (Thermal Recovery) dan Daya Watt Stasiun: Pengaruh jarak fisik sensor termokopel terhadap ujung kerja dalam keterlambatan respons PID; Energi panas yang diserap sambungan Q = m·c·ΔT pada konektor kuningan besar; Pemulihan suhu cepat pada tip cartridge (pemanas+sensor menyatu dekat ujung) dibanding desain sleeve lama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk memanaskan lug kuningan m = 1,5 g (kalor jenis c = 0,38 J/g·K) dari 25 °C ke 235 °C (ΔT = 210 K), energi minimum yang dibutuhkan adalah Q = 1,5 × 0,38 × 210 = 119,7 J. Pada daya efektif 40 W, pemanasan ideal butuh 119,7/40 ≈ 3,0 detik (belum termasuk rugi panas ke udara). Latihan: (1) Hitung energi Q untuk lug 2,0 g dengan c = 0,38 J/g·K dan ΔT = 200 K [Jawaban: 152 J]. (2) Bila daya efektif 60 W, berapa waktu pemanasan idealnya? [Jawaban: 2,53 detik].</p>

  <h4>Batas Cakupan</h4>
  <p>Daya listrik di label stasiun (mis. 70 W) tidak seluruhnya sampai ke sambungan karena ada rugi radiasi dan konveksi. Sumber: Spesifikasi dasar stasiun solder terkontrol PID industri.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pengaturan suhu Bab 5.B dengan kemampuan perangkat keras mempertahankan suhu di bawah beban. Berkaitan erat dengan desain geometri ujung solder pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai mutu stasiun solder semata-mata dari angka suhu maksimum di layar LCD (mis. 480 °C).</p>

  </details>


  <details>
  <summary><h3>D. Dwell Time Optimal dan Kurva Pemanasan Titik Kontak</h3></summary>
  <p><strong>Catatan:</strong> Mengatur urutan detik-per-detik sentuhan tip, pengumpanan kawat solder, pencabutan kawat, dan pelepasan tip.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatur urutan detik-per-detik sentuhan tip, pengumpanan kawat solder, pencabutan kawat, dan pelepasan tip.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 0–1 s: ujung bertimah menyentuh serentak pad dan kaki untuk membangun jembatan termal.</li>
    <li>Tahap 1–2,5 s: kawat solder diumpankan dari sisi berlawanan (bukan langsung ke tip) agar meleleh oleh panas pad.</li>
    <li>Tahap 2,5–3,5 s: kawat ditarik lebih dulu, biarkan solder membentuk meniskus cekung dan fluks mengalir keluar.</li>
    <li>Tahap 3,5–4 s: tip diangkat halus searah sumbu kaki tanpa menggoyang komponen saat pendinginan.</li>
    <li>Rujukan: Standar pelatihan perakitan tangan IPC J-STD-001.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dwell time adalah total waktu ujung besi solder bersentuhan langsung dengan pad dan kaki komponen. Untuk perakitan tangan normal, dwell time optimal berada di rentang 2–4 detik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Dwell Time Optimal dan Kurva Pemanasan Titik Kontak: Tahap 0–1 s: ujung bertimah menyentuh serentak pad dan kaki untuk membangun jembatan termal; Tahap 1–2,5 s: kawat solder diumpankan dari sisi berlawanan (bukan langsung ke tip) agar meleleh oleh panas pad; Tahap 2,5–3,5 s: kawat ditarik lebih dulu, biarkan solder membentuk meniskus cekung dan fluks mengalir keluar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila fluks rosin aktif penuh selama ~3–5 detik pada 250 °C sebelum teroksidasi dan hangus, penyelesaian siklus dalam 3 detik memastikan fluks masih aktif saat tip diangkat. Latihan: (1) Berapa jumlah sambungan teoritis per menit bila 1 siklus penuh (kontak + pindah) butuh 6 detik? [Jawaban: 10 sambungan/menit]. (2) Mengapa kawat solder tidak boleh ditempel langsung di tip untuk mengisi sambungan? [Jawaban: fluks habis sebelum membasahi pad, berisiko cold joint].</p>

  <h4>Batas Cakupan</h4>
  <p>Dwell time >5 detik hanya boleh terjadi pada ground plane masif bila suhu permukaan pad belum mencapai liquidus. Sumber: Standar pelatihan perakitan tangan IPC J-STD-001.</p>

  <h4>Keterkaitan</h4>
  <p>Menerjemahkan prinsip daya Bab 5.C ke dalam ritme tangan nyata teknisi. Menjadi dasar pencegahan cacat dingin dan panas berlebih pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencairkan bola timah di ujung tip lalu membawanya ke pad seperti kuas cat.</p>

  </details>


  <details>
  <summary><h3>E. Kalibrasi Suhu Tip Menggunakan Termometer Khusus Solder</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan prosedur verifikasi suhu ujung solder secara berkala agar tampilan layar tidak menyesatkan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan prosedur verifikasi suhu ujung solder secara berkala agar tampilan layar tidak menyesatkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih bacaan sensor internal terhadap ujung fisik tip dapat mencapai ±15–30 °C saat tip aus atau berbeda bentuk.</li>
    <li>Penggunaan termokopel tipe-K khusus tip (kawat halus bersilang) dengan sedikit lapisan timah sebagai penghubung termal.</li>
    <li>Prosedur stabilisasi 20–30 detik setelah tip menyentuh titik sensor sebelum mencatat angka.</li>
    <li>Jadwal kalibrasi: harian pada lini Kelas 3, mingguan/bulanan pada laboratorium servis.</li>
    <li>Rujukan: Praktik verifikasi IPC J-STD-001 untuk peralatan solder.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Offset kalibrasi adalah selisih antara suhu terukur aktual di ujung tip dan nilai setpoint yang ditampilkan panel kontrol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Kalibrasi Suhu Tip Menggunakan Termometer Khusus Solder: Selisih bacaan sensor internal terhadap ujung fisik tip dapat mencapai ±15–30 °C saat tip aus atau berbeda bentuk; Penggunaan termokopel tipe-K khusus tip (kawat halus bersilang) dengan sedikit lapisan timah sebagai penghubung termal; Prosedur stabilisasi 20–30 detik setelah tip menyentuh titik sensor sebelum mencatat angka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika layar disetel 340 °C namun termometer tip hanya membaca 312 °C, offset adalah −28 °C. Pada SAC305 (liquidus 220 °C), ujung yang sebenarnya 312 °C akan terasa lambat meleleh di ground plane. Latihan: (1) Bila layar 320 °C terbaca 348 °C, berapa suhu sebenarnya yang mungkin merusak pad sensitif? [Jawaban: 348 °C, offset +28 °C]. (2) Berapa batas toleransi deviasi tip yang lazim dipakai di industri? [Jawaban: ±5 s.d. ±10 °C].</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan menekan sensor kawat halus terlalu keras karena akan mematahkan titik sambungan termokopel. Sumber: Praktik verifikasi IPC J-STD-001 untuk peralatan solder.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dengan kontrol mutu pengukuran sebelum masuk ke perangkat keras tip di Bab 6. Berlanjut ke pemilihan geometri, pelapisan, dan perawatan tip pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur suhu ujung tip dengan termometer inframerah (IR) biasa yang gagal membaca permukaan logam mengilap.</p>

  </details>


  <details>
  <summary><h3>F. Kompensasi Massa Termal pada Konektor Besar dan Papan Multi-Lapis</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pengaruh bidang tembaga luas (ground plane 2 oz) dan papan 4–6 lapis terhadap kebutuhan pra-pemanasan dan pemilihan tip.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pengaruh bidang tembaga luas (ground plane 2 oz) dan papan 4–6 lapis terhadap kebutuhan pra-pemanasan dan pemilihan tip.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Thermal relief spoke (4 jari tembaga tipis) vs sambungan solid langsung ke bidang ground plane.</li>
    <li>Perhitungan konduktivitas termal tembaga (~390 W/m·K) vs resin FR-4 (~0,3 W/m·K — rasio >1.000×).</li>
    <li>Penggunaan preheating meja udara hangat (80–120 °C) untuk menurunkan ΔT saat menyolder papan 6 lapis.</li>
    <li>Batas aman menaikkan suhu sementara ke 350 °C dengan tip chisel besar ketimbang memaksa di 420 °C.</li>
    <li>Rujukan: Prinsip perpindahan panas konduktif PCB dan IPC J-STD-001.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Massa termal tinggi pada ground plane tanpa thermal relief menarik panas menjauh dari pad hampir seketika karena konduktivitas tembaga jauh melampaui FR-4.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Kompensasi Massa Termal pada Konektor Besar dan Papan Multi-Lapis: Thermal relief spoke (4 jari tembaga tipis) vs sambungan solid langsung ke bidang ground plane; Perhitungan konduktivitas termal tembaga (~390 W/m·K) vs resin FR-4 (~0,3 W/m·K — rasio >1.000×); Penggunaan preheating meja udara hangat (80–120 °C) untuk menurunkan ΔT saat menyolder papan 6 lapis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menaikkan suhu papan secara merata dengan preheater dari 25 °C ke 100 °C mengurangi lonjakan panas ΔT yang harus dipasok ujung besi solder sebesar 75 °C, sehingga sambungan SAC305 (220 °C) selesai dalam 3 detik dengan setpoint hanya 335 °C. Latihan: (1) Hitung rasio konduktivitas termal Cu (390 W/m·K) dibanding FR-4 (0,3 W/m·K) [Jawaban: 1.300×]. (2) Apa keuntungan desain thermal relief pada pad ground through-hole? [Jawaban: membatasi pelarian panas ke plane sehingga solder cepat mencair].</p>

  <h4>Batas Cakupan</h4>
  <p>Suhu preheating papan FR-4 tidak boleh melampaui Tg (~130 °C untuk standar) agar papan tidak melengkung. Sumber: Prinsip perpindahan panas konduktif PCB dan IPC J-STD-001.</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam penerapan kontrol suhu 300–350 °C Bab 5.A–E pada kasus beban panas ekstrem. Berlanjut ke pemilihan geometri tip khusus beban tinggi pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempelkan dua besi solder sekaligus tanpa preheating pada komponen sensitif plastik atau menaikkan tip ke 450 °C.</p>

  </details>


</details>


<details>
<summary><h2>Bab 6: Geometri Tip, Pelapisan, dan Perawatan Ujung Solder</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas anatomi ujung besi solder (tip) berlapis besi-nikel-krom, pengaruh bentuk tip terhadap transfer panas, laju keausan akibat timah bebas timbal, serta pencegahan kerusakan pad.</p>


  <details>
  <summary><h3>A. Struktur Lapisan Tip: Inti Tembaga, Pelapis Besi, dan Lapisan Krom</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa tembaga murni tidak boleh terkena solder cair langsung dan fungsi setiap lapisan pelindung tip.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa tembaga murni tidak boleh terkena solder cair langsung dan fungsi setiap lapisan pelindung tip.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti tembaga (Cu) berfungsi menyalurkan panas cepat dari pemanas menuju ujung kerja.</li>
    <li>Pelapis besi (Fe) setebal 200–500 µm mencegah timah cair melarutkan inti tembaga.</li>
    <li>Lapisan krom (Cr) dan nikel (Ni) di bagian belakang menahan solder merambat naik (non-wetting back).</li>
    <li>Mengapa mengikir atau mengamplas tip berpelapis besi langsung menghancurkan umur pakai dalam hitungan menit.</li>
    <li>Rujukan: Dokumentasi konstruksi tip stasiun solder standar industri.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pelarutan tembaga dalam timah cair sangat cepat. Begitu lapisan besi (Fe) berlubang (pitting), timah langsung memakan inti tembaga hingga tip berongga di dalam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Struktur Lapisan Tip: Inti Tembaga, Pelapis Besi, dan Lapisan Krom: Inti tembaga (Cu) berfungsi menyalurkan panas cepat dari pemanas menuju ujung kerja; Pelapis besi (Fe) setebal 200–500 µm mencegah timah cair melarutkan inti tembaga; Lapisan krom (Cr) dan nikel (Ni) di bagian belakang menahan solder merambat naik (non-wetting back).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 350 °C, lapisan besi setebal 300 µm dapat bertahan ratusan jam untuk Sn-Pb, namun setelah tergores file/amplas hingga tembaga terbuka, rongga sedalam 1 mm dapat terbentuk dalam beberapa jam kerja. Latihan: (1) Jika tip habis setelah 200 jam pada 350 °C dan laju keausan berlipat 3× pada 420 °C, berapa umur perkiraannya pada 420 °C? [Jawaban: ≈67 jam]. (2) Lapisan mana yang wajib tetap bisa dibasahi timah? [Jawaban: hanya ujung pelapis besi bagian depan].</p>

  <h4>Batas Cakupan</h4>
  <p>Perawatan berlaku untuk tip standar berlapis besi; tip tembaga murni hanya dipakai pada alat kuno biaya rendah. Sumber: Dokumentasi konstruksi tip stasiun solder standar industri.</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam fisik ujung solder yang disebut pada Bab 5. Dilanjutkan dengan pemilihan bentuk tip pada Bab 6.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggosok tip hitam berkerak dengan amplas halus atau pisau cutter agar kembali mengilap.</p>

  </details>


  <details>
  <summary><h3>B. Memilih Geometri Tip: Chisel, Knife, Bevel, dan Conical</h3></summary>
  <p><strong>Catatan:</strong> Memasangkan bentuk ujung solder dengan tugas perakitan spesifik guna memaksimalkan luas kontak termal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memasangkan bentuk ujung solder dengan tugas perakitan spesifik guna memaksimalkan luas kontak termal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tip Chisel (pahat) 1,6–3,2 mm: transfer panas tertinggi untuk through-hole dan ground plane.</li>
    <li>Tip Bevel/Hoof (kuku miring) 2–3 mm: ideal untuk drag soldering IC QFP/SOP dengan menampung genangan kecil timah.</li>
    <li>Tip Knife (pisau): serbaguna untuk melepas jembatan timah dan menyolder pad konektor sejajar.</li>
    <li>Tip Conical halus (jarum): hanya untuk SMD sangat sempit (0402) karena transfer panas ke ujung sangat terbatas.</li>
    <li>Rujukan: Pedoman aplikasi geometri tip perakitan PCB.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan emas pemilihan tip: gunakan tip selebar mungkin yang masih muat pada pad target tanpa menyentuh kaki tetangga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Memilih Geometri Tip: Chisel, Knife, Bevel, dan Conical: Tip Chisel (pahat) 1,6–3,2 mm: transfer panas tertinggi untuk through-hole dan ground plane; Tip Bevel/Hoof (kuku miring) 2–3 mm: ideal untuk drag soldering IC QFP/SOP dengan menampung genangan kecil timah; Tip Knife (pisau): serbaguna untuk melepas jembatan timah dan menyolder pad konektor sejajar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menyolder pad through-hole diameter 1,8 mm, tip chisel lebar 1,6 mm memberi bidang kontak ≈2×–3× lebih besar dibanding conical 0,5 mm, sehingga hambatan termal kontak turun drastis. Latihan: (1) Tip apa yang paling tepat untuk drag soldering TQFP-64 pitch 0,5 mm? [Jawaban: bevel/hoof cekung atau knife]. (2) Mengapa tip jarum sering memaksa teknisi menaikkan suhu terlalu tinggi? [Jawaban: luas kontak kecil dan kapasitas panas rendah].</p>

  <h4>Batas Cakupan</h4>
  <p>Selalu pilih ukuran tip yang tidak menyebabkan bridging atau melelehkan bodi plastik komponen tetangga. Sumber: Pedoman aplikasi geometri tip perakitan PCB.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti kesimpulan Bab 5.B bahwa ukuran kontak lebih berpengaruh daripada menaikkan suhu. Berlanjut ke teknik pembersihan spons basah vs serabut kuningan pada Bab 6.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiasakan diri memakai satu tip runcing untuk semua ukuran pad di seluruh papan.</p>

  </details>


  <details>
  <summary><h3>C. Pembersihan Tip: Brass Wool vs Spons Selulosa Lembap</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efek kejut termal dan oksidasi antara serabut kuningan kering dengan spons selulosa basah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan efek kejut termal dan oksidasi antara serabut kuningan kering dengan spons selulosa basah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Spons selulosa wajib lembap (bukan menetes air) menggunakan air deionisasi/suling guna mencegah penumpukan mineral.</li>
    <li>Brass wool (serabut kuningan) membersihkan oksida tanpa menurunkan suhu ujung solder secara tajam.</li>
    <li>Bahaya spons terlalu dingin: kejut termal (thermal shock) memicu retak mikro pada lapisan besi.</li>
    <li>Pentingnya melapisi ulang timah (re-tinning) sesaat sebelum meletakkan besi ke dudukan (stand).</li>
    <li>Rujukan: Panduan pemeliharaan tip stasiun solder bebas timbal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Re-tinning adalah tindakan menutup ujung tip dengan lapisan tipis solder segar sebelum istirahat agar oksigen udara tidak langsung mengoksidasi permukaan besi panas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Pembersihan Tip: Brass Wool vs Spons Selulosa Lembap: Spons selulosa wajib lembap (bukan menetes air) menggunakan air deionisasi/suling guna mencegah penumpukan mineral; Brass wool (serabut kuningan) membersihkan oksida tanpa menurunkan suhu ujung solder secara tajam; Bahaya spons terlalu dingin: kejut termal (thermal shock) memicu retak mikro pada lapisan besi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penurunan suhu tip akibat kontak spons yang terlalu basah bisa mencapai 40–60 °C sesaat, sedangkan brass wool biasanya hanya menurunkan suhu <10 °C. Latihan: (1) Mengapa air keran berkalsium buruk untuk spons solder? [Jawaban: meninggalkan kerak mineral yang mempercepat oksidasi]. (2) Apa yang dilakukan pada tip tepat sebelum mematikan stasiun? [Jawaban: lapisi timah segar tanpa dibersihkan habis].</p>

  <h4>Batas Cakupan</h4>
  <p>Gunakan brass wool khusus kuningan lunak, bukan steel wool baja yang lebih keras dan menggores lapisan besi. Sumber: Panduan pemeliharaan tip stasiun solder bebas timbal.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perawatan lapisan besi Bab 6.A di meja kerja. Menuju analisis keausan tinggi akibat paduan bebas timbal pada Bab 6.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Membersihkan tip hingga benar-benar kering mengkilap lalu membiarkannya menganggur 10 menit di suhu 350 °C.</p>

  </details>


  <details>
  <summary><h3>D. Oksidasi Ujung (De-wetting) dan Pemulihan Tip Tiner</h3></summary>
  <p><strong>Catatan:</strong> Menangani tip yang tidak lagi mau menempel timah (bola timah selalu meluncur jatuh) menggunakan tip tinner/activator.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani tip yang tidak lagi mau menempel timah (bola timah selalu meluncur jatuh) menggunakan tip tinner/activator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri tip de-wetted/teroksidasi: lapisan kerak hitam keras yang menolak solder baru dan menghambat aliran panas.</li>
    <li>Penggunaan kimia tip tinner (amonium fosfat/asam organik ringan + bubuk timah) hanya saat tip tidak bisa diselamatkan brass wool.</li>
    <li>Langkah pemulihan singkat pada 300 °C lalu bilas tuntas di spons lembap dan lapisi ulang kawat solder biasa.</li>
    <li>Pencegahan dengan fitur auto-sleep/standby (menurunkan suhu ke 150–200 °C saat tidak dipakai).</li>
    <li>Rujukan: Panduan keselamatan kimia tip tinner dan pemeliharaan stasiun.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tip tinner adalah campuran reaktif abrasif-kimia untuk melarutkan oksida besi membandel pada ujung tip; tidak boleh dipakai rutin sebagai pengganti fluks harian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Oksidasi Ujung (De-wetting) dan Pemulihan Tip Tiner: Ciri tip de-wetted/teroksidasi: lapisan kerak hitam keras yang menolak solder baru dan menghambat aliran panas; Penggunaan kimia tip tinner (amonium fosfat/asam organik ringan + bubuk timah) hanya saat tip tidak bisa diselamatkan brass wool; Langkah pemulihan singkat pada 300 °C lalu bilas tuntas di spons lembap dan lapisi ulang kawat solder biasa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membiarkan stasiun di mode sleep 180 °C dibanding siaga 350 °C menekan laju oksidasi secara eksponensial selama jeda kerja 15 menit. Latihan: (1) Kapan tip wajib dibuang dan diganti baru meskipun sudah dibersihkan tip tinner? [Jawaban: saat terlihat lubang/kawah hingga tembaga di tengah ujung]. (2) Mengapa residu tip tinner harus segera dibersihkan? [Jawaban: bersifat korosif terhadap lapisan besi bila dibiarkan panas lama].</p>

  <h4>Batas Cakupan</h4>
  <p>Hindari menghirup uap tip tinner karena lebih tajam daripada asap rosin biasa. Sumber: Panduan keselamatan kimia tip tinner dan pemeliharaan stasiun.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan masalah paling umum pada perawatan tip Bab 6. Berkaitan dengan perlindungan pad tembaga dari kerusakan termal pada Bab 6.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencelupkan tip panas ke dalam pot tip tinner setiap beberapa menit hingga lapisan pelindung tipis terkikis habis.</p>

  </details>


  <details>
  <summary><h3>E. Pencegahan Pad Terangkat (Lifted Pad) dan Delaminasi Substrat</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi ambang kekuatan perekat foil tembaga PCB saat terkena panas dan gaya ungkit mekanis selama penyolderan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi ambang kekuatan perekat foil tembaga PCB saat terkena panas dan gaya ungkit mekanis selama penyolderan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Foil tembaga 1 oz (35 µm) direkatkan ke FR-4 oleh resin epoksi yang melunak drastis di atas Tg.</li>
    <li>Gaya geser atau ungkit dari tip solder (menekan keras pada pad) sebagai pemicu utama lifted pad.</li>
    <li>Mengurangi gaya tekan: gunakan jembatan timah cair untuk menghantarkan panas tanpa menggesek pad.</li>
    <li>Penggunaan metode perbaikan jumper kawat enamel tipis bila satu pad sudah terlanjur lepas.</li>
    <li>Rujukan: IPC-7711/7721 perbaikan pad dan jalur PCB.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pad terangkat (lifted pad) adalah pemisahan mekanis foil tembaga dari permukaan substrat FR-4 akibat kombinasi suhu di atas Tg dan tekanan/tarikan mekanis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Pencegahan Pad Terangkat (Lifted Pad) dan Delaminasi Substrat: Foil tembaga 1 oz (35 µm) direkatkan ke FR-4 oleh resin epoksi yang melunak drastis di atas Tg; Gaya geser atau ungkit dari tip solder (menekan keras pada pad) sebagai pemicu utama lifted pad; Mengurangi gaya tekan: gunakan jembatan timah cair untuk menghantarkan panas tanpa menggesek pad.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat mencabut kaki IC through-hole, mendorong solder dengan kekuatan vertikal berlebihan pada pad seluas 1,5 mm² mudah merobek lem epoksi panas. Panaskan sampai timah cair penuh, baru geser tanpa gaya tekan. Latihan: (1) Berapa ketebalan nominal foil tembaga 1 oz dan 2 oz? [Jawaban: 35 µm dan 70 µm]. (2) Mengapa menarik kaki komponen sebelum timah cair penuh merusak lubang via? [Jawaban: mencabut barrel tembaga keluar bersama kaki].</p>

  <h4>Batas Cakupan</h4>
  <p>Papan fenolik satu lapis (FR-1/FR-2) jauh lebih rentan pad terangkat dibanding papan FR-4 berlapis fiberglass. Sumber: IPC-7711/7721 perbaikan pad dan jalur PCB.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dengan menjaga keselamatan papan sirkuit selain keselamatan tip. Membuka transisi ke kimia dan fungsi flux pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menekan tip sekuat tenaga ke pad agar timah cepat mencair.</p>

  </details>


</details>


<details>
<summary><h2>Bab 7: Kimia Flux: Fungsi, Oksida, dan Klasifikasi J-STD-004</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan mengapa penyolderan praktis tidak mungkin berhasil tanpa flux, reaksi pembersihan oksida logam pada suhu aktif, serta sistem kode klasifikasi standar IPC J-STD-004.</p>


  <details>
  <summary><h3>A. Tiga Peran Utama Flux: Reduksi Oksida, Proteksi, dan Tegangan Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara kimia dan fisika ketiga mekanisme flux yang memungkinkan pembasahan logam murni.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara kimia dan fisika ketiga mekanisme flux yang memungkinkan pembasahan logam murni.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Reaksi asam organik dalam flux melarutkan lapisan oksida CuO dan Cu2O saat suhu mencapai jendela aktivasi.</li>
    <li>Pembentukan selimut cair penahan oksigen (O2) yang mencegah oksidasi ulang selama pemanasan.</li>
    <li>Penurunan tegangan permukaan solder cair untuk mempercepat aliran kapiler masuk ke lubang through-hole.</li>
    <li>Pengaruh suhu berlebih yang menghanguskan flux menjadi kerak karbon sebelum tugasnya selesai.</li>
    <li>Rujukan: Standar IPC J-STD-004 persyaratan flux penyolderan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Flux adalah zat kimia pembersih aktif yang menghilangkan oksida logam dari permukaan pad dan kaki, melindungi logam panas dari udara, serta menurunkan tegangan permukaan solder cair.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Tiga Peran Utama Flux: Reduksi Oksida, Proteksi, dan Tegangan Permukaan: Reaksi asam organik dalam flux melarutkan lapisan oksida CuO dan Cu2O saat suhu mencapai jendela aktivasi; Pembentukan selimut cair penahan oksigen (O2) yang mencegah oksidasi ulang selama pemanasan; Penurunan tegangan permukaan solder cair untuk mempercepat aliran kapiler masuk ke lubang through-hole.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Reaksi sederhana asam organik (R-COOH) dengan oksida tembaga menghasilkan garam tembaga terlarut dan uap air: 2R-COOH + CuO → Cu(R-COO)2 + H2O. Tanpa reaksi ini, solder membentuk bola di atas pad. Latihan: (1) Sebutkan 3 fungsi inti flux saat penyolderan tangan [Jawaban: hilangkan oksida, halangi O2/re-oksidasi, turunkan tegangan permukaan]. (2) Mengapa uap flux meningkat tajam bila tip >380 °C? [Jawaban: pirolisis/penguraian termal dini].</p>

  <h4>Batas Cakupan</h4>
  <p>Flux tidak mampu menghilangkan lapisan minyak, lem, atau cat solder mask tebal yang menutupi pad. Sumber: Standar IPC J-STD-004 persyaratan flux penyolderan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan syarat permukaan bersih Bab 1.A–B dengan agen kimia aktif. Berlanjut ke pengkodean kimia IPC J-STD-004 di Bab 7.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap flux hanya diperlukan saat memakai solder pasta, padahal penyolderan kawat dan rework juga membutuhkannya.</p>

  </details>


  <details>
  <summary><h3>B. Sistem Kode IPC J-STD-004 (ROL0, ROM1, ORL0, dan Lainnya)</h3></summary>
  <p><strong>Catatan:</strong> Membaca kode 4 karakter klasifikasi flux pada label kemasan untuk memilih tingkat aktivitas dan kebutuhan pembersihan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca kode 4 karakter klasifikasi flux pada label kemasan untuk memilih tingkat aktivitas dan kebutuhan pembersihan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Huruf ke-1 & ke-2 (bahan dasar): RO (Rosin), RE (Resin), OR (Organik larut air), IN (Anorganik).</li>
    <li>Huruf ke-3 (tingkat aktivitas): L (Low), M (Medium), H (High).</li>
    <li>Digit ke-4 (kandungan halida): 0 (<0,05% berat / halide-free) dan 1 (mengandung halida).</li>
    <li>Interpretasi praktis ROL0 (Rosin Low 0, no-clean paling aman) vs ORH1 (sangat korosif bila tidak dicuci).</li>
    <li>Rujukan: IPC J-STD-004B/C klasifikasi flux.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kode 4 karakter J-STD-004 merangkum keluarga resin/bahan dasar, tingkat korosivitas/aktivitas, dan keberadaan halida (seperti klorida/bromida) dalam satu label baku.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Sistem Kode IPC J-STD-004 (ROL0, ROM1, ORL0, dan Lainnya): Huruf ke-1 & ke-2 (bahan dasar): RO (Rosin), RE (Resin), OR (Organik larut air), IN (Anorganik); Huruf ke-3 (tingkat aktivitas): L (Low), M (Medium), H (High); Digit ke-4 (kandungan halida): 0 (<0,05% berat / halide-free) dan 1 (mengandung halida).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kawat solder dengan kode ROL0 mengandung Rosin sebagai basis, aktivitas Rendah (Low), dan bebas halida (0, yakni <0,05% berat). Kode ROM1 menunjukkan Rosin aktivitas Sedang dengan tambahan aktivator halida. Latihan: (1) Uraikan arti kode REL0 [Jawaban: Resin, aktivitas Low, bebas halida <0,05%]. (2) Mana yang aman dibiarkan tanpa cuci pada jalur impedansi tinggi: ROL0 atau ORH1? [Jawaban: ROL0].</p>

  <h4>Batas Cakupan</h4>
  <p>Klaim no-clean hanya berlaku apabila flux melewati suhu aktivasi penuh dan tidak meninggalkan aktivator mentah. Sumber: IPC J-STD-004B/C klasifikasi flux.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan standar industri baku atas peran flux yang dijelaskan di Bab 7.A. Menuju perbandingan jenis flux rosin, no-clean, dan water-soluble di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Membeli cairan flux pasta generik tanpa label J-STD-004 lalu meninggalkannya pada papan sensor sensitif kelembapan.</p>

  </details>


  <details>
  <summary><h3>C. Jendela Suhu Aktivasi dan Kinetika Degradasi Flux</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan rentang suhu kerja soldering iron dengan suhu mulai aktif dan suhu hangus flux.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelaraskan rentang suhu kerja soldering iron dengan suhu mulai aktif dan suhu hangus flux.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Suhu aktivasi rosin standar umumnya dimulai ~150–180 °C dan mencapai puncak dekat titik lebur solder.</li>
    <li>Penggunaan flux bebas timbal dengan kestabilan termal lebih tinggi agar tidak habis sebelum 220 °C.</li>
    <li>Fenomena residu hitam hangus (charred flux) yang sulit dicuci akibat terlalu lama menyentuh tip 380 °C.</li>
    <li>Pentingnya penambahan flux cair/gel segar saat melakukan penyolderan ulang (touch-up) sambungan lama.</li>
    <li>Rujukan: Lembar data teknis (TDS) pasta dan gel flux elektronik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jendela aktivasi adalah rentang suhu tempat asam organik dalam flux cukup reaktif melarutkan oksida namun belum mengalami dekomposisi karbonisasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Jendela Suhu Aktivasi dan Kinetika Degradasi Flux: Suhu aktivasi rosin standar umumnya dimulai ~150–180 °C dan mencapai puncak dekat titik lebur solder; Penggunaan flux bebas timbal dengan kestabilan termal lebih tinggi agar tidak habis sebelum 220 °C; Fenomena residu hitam hangus (charred flux) yang sulit dicuci akibat terlalu lama menyentuh tip 380 °C.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila flux memiliki jendela aktif 170–260 °C dan residu sudah dipakai habis saat solder pertama, melakukan touch-up ulang 10 detik tanpa menambahkan flux baru hanya memanaskan logam telanjang yang segera teroksidasi. Latihan: (1) Mengapa solder berbentuk kaku bertanduk (icicle/spike) sering muncul saat terlalu lama dipanaskan? [Jawaban: flux habis sehingga tegangan permukaan naik]. (2) Tindakan apa yang paling cepat memperbaiki sambungan spike? [Jawaban: oleskan sedikit flux segar dan sentuh singkat 1–2 detik].</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai pasti suhu aktivasi bervariasi per produsen; selalu periksa TDS botol atau syringe flux. Sumber: Lembar data teknis (TDS) pasta dan gel flux elektronik.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kontrol suhu Bab 5 dengan perilaku kimia flux Bab 7. Dilanjutkan ke bahaya residu korosif dan arus bocor pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Terus-menerus memanaskan satu titik berkerak berharap solder kembali rata tanpa menambahkan flux baru.</p>

  </details>


  <details>
  <summary><h3>D. Bentuk Fisik Flux: Pena, Gel Syringe, Pasta Rosin, dan Inti Kawat</h3></summary>
  <p><strong>Catatan:</strong> Memilih kemasan dan viskositas flux yang tepat untuk tugas through-hole, drag soldering SMD, dan perbaikan konektor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih kemasan dan viskositas flux yang tepat untuk tugas through-hole, drag soldering SMD, dan perbaikan konektor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Flux pen (cair berbasis alkohol): cepat menguap, praktis untuk touch-up ringan dan pad bersih.</li>
    <li>Gel flux dalam syringe (viskositas tinggi): ideal untuk drag soldering QFP dan tidak mudah lari.</li>
    <li>Pasta rosin padat dalam kaleng: cocok untuk tinning kabel tebal dan pekerjaan through-hole.</li>
    <li>Persentase inti flux dalam kawat (1,1%–3,3%) sebagai suplai primer penyolderan normal.</li>
    <li>Rujukan: Pedoman praktik perakitan tangan dan rework SMD.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Viskositas menentukan daya tahan flux di permukaan miring dan kemampuan menempel pada kaki IC pitch halus selama pemanasan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Bentuk Fisik Flux: Pena, Gel Syringe, Pasta Rosin, dan Inti Kawat: Flux pen (cair berbasis alkohol): cepat menguap, praktis untuk touch-up ringan dan pad bersih; Gel flux dalam syringe (viskositas tinggi): ideal untuk drag soldering QFP dan tidak mudah lari; Pasta rosin padat dalam kaleng: cocok untuk tinning kabel tebal dan pekerjaan through-hole.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk IC TQFP-100 pitch 0,5 mm, mengoleskan sebaris tipis gel flux ROL0 sepanjang sisi kaki mencegah bridging jauh lebih efektif daripada flux cair berbasis alkohol yang sudah menguap sebelum separuh kaki selesai. Latihan: (1) Bentuk flux apa yang paling efisien untuk melapisi ujung kabel serabut tebal? [Jawaban: pasta rosin atau inti kawat]. (2) Apa kelemahan utama flux pen bila disimpan tidak rapat? [Jawaban: pelarut alkohol menguap sehingga ujung pena mengering/mengeras].</p>

  <h4>Batas Cakupan</h4>
  <p>Sisa gel flux yang terlalu banyak dapat memerangkap udara atau meluap ke bawah konektor yang sulit dibersihkan. Sumber: Pedoman praktik perakitan tangan dan rework SMD.</p>

  <h4>Keterkaitan</h4>
  <p>Mengubah konsep kimia Bab 7.A–C menjadi pilihan alat di meja teknisi. Menuju kajian mendalam tiap keluarga flux pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai flux las pipa (asam kuat anorganik/zinc chloride) untuk menyolder papan elektronika.</p>

  </details>


  <details>
  <summary><h3>E. Interaksi Kimia Flux dengan Solder Mask dan Komponen Terbuka</h3></summary>
  <p><strong>Catatan:</strong> Mencegah masuknya flux cair ke dalam sakelar mikro, potensiometer, mikrofon MEMS, dan relai terbuka.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah masuknya flux cair ke dalam sakelar mikro, potensiometer, mikrofon MEMS, dan relai terbuka.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Risiko pelarut flux dan residu lengket masuk melalui celah kapiler ke kontak sakelar tekan (tact switch).</li>
    <li>Kerusakan akustik mikrofon MEMS atau sensor tekanan barometrik akibat uap dan cairan flux.</li>
    <li>Pemasangan komponen sensitif cuci (no-wash components) sebagai tahap perakitan paling akhir.</li>
    <li>Pita pelindung polyimide (Kapton tape) untuk menutup sensor sementara saat rework.</li>
    <li>Rujukan: Panduan pencucian dan perakitan komponen sensitif IPC.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Komponen terbuka (non-sealed) tidak tahan perendaman atau masuknya cairan flux/pembersih yang akan meninggalkan film isolator tipis pada permukaan kontak internalnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Interaksi Kimia Flux dengan Solder Mask dan Komponen Terbuka: Risiko pelarut flux dan residu lengket masuk melalui celah kapiler ke kontak sakelar tekan (tact switch); Kerusakan akustik mikrofon MEMS atau sensor tekanan barometrik akibat uap dan cairan flux; Pemasangan komponen sensitif cuci (no-wash components) sebagai tahap perakitan paling akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tetesan flux cair yang merembes ke dalam potensiometer geser mengubah resistansi kontak atau menimbulkan bunyi kresek permanen. Latihan: (1) Sebutkan 3 contoh komponen PCB yang tidak boleh kemasukan flux cair [Jawaban: mikrofon MEMS, tact switch terbuka, buzzer/potensiometer]. (2) Material pita tahan panas apa yang lazim dipakai melindungi area sekitar? [Jawaban: Kapton/polyimide tape].</p>

  <h4>Batas Cakupan</h4>
  <p>Komponen bersegel (sealed IP67) tetap harus diverifikasi lembar datanya sebelum disikat dengan pelarut kuat. Sumber: Panduan pencucian dan perakitan komponen sensitif IPC.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dengan batasan keamanan komponen mekanis di sekitar titik solder. Berlanjut ke perbandingan keluarga Rosin, No-Clean, dan Water-Soluble di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyemprotkan cairan pembersih flux ke seluruh papan termasuk konektor layar dan tombol yang tidak tersegel.</p>

  </details>


</details>


<details>
<summary><h2>Bab 8: Keluarga Flux: Rosin, No-Clean, dan Water-Soluble</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah karakteristik praktis tiga keluarga besar flux dalam perakitan elektronika modern, lengkap dengan keunggulan, batas aktivitas, dan syarat pembersihannya.</p>


  <details>
  <summary><h3>A. Flux Rosin (R, RMA, RA): Tradisi dan Kestabilan Dielektrik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tingkat aktivitas rosin murni (R), rosin mildly activated (RMA), dan rosin activated (RA).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan tingkat aktivitas rosin murni (R), rosin mildly activated (RMA), dan rosin activated (RA).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rosin berasal dari getah pinus alami yang bersifat isolator listrik saat dingin dan padat.</li>
    <li>R (Rosin murni): paling aman namun hanya mampu membersihkan permukaan logam sangat baru.</li>
    <li>RMA (ROL0/ROM0): keseimbangan terbaik untuk perakitan tangan dan prototipe umum.</li>
    <li>RA (ROM1/ROH1): lebih agresif berkat aktivator halida sehingga disarankan dibersihkan pasca-penyolderan.</li>
    <li>Rujukan: IPC J-STD-004 dan catatan teknis pabrikan solder.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rosin adalah resin alami yang saat memadat membungkus residu aktivator ringan sehingga menghambat kelembapan memicu korosi pada suhu kamar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Flux Rosin (R, RMA, RA): Tradisi dan Kestabilan Dielektrik: Rosin berasal dari getah pinus alami yang bersifat isolator listrik saat dingin dan padat; R (Rosin murni): paling aman namun hanya mampu membersihkan permukaan logam sangat baru; RMA (ROL0/ROM0): keseimbangan terbaik untuk perakitan tangan dan prototipe umum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kawat solder RMA 2,2% meninggalkan residu amber jernih di sekitar fillet yang tetap berresistansi tinggi pada suhu ruang normal, namun dapat dicuci bersih dengan isopropil alkohol (IPA) untuk estetika. Latihan: (1) Di antara R, RMA, dan RA, mana yang memiliki aktivitas pembersihan oksida tertinggi? [Jawaban: RA]. (2) Mengapa rosin padat aman pada rangkaian frekuensi rendah namun perlu dicuci pada rangkaian impedansi GΩ? [Jawaban: kelembapan+debu di residu tetap bisa menurunkan resistansi isolasi].</p>

  <h4>Batas Cakupan</h4>
  <p>Ketersediaan varian RA komersial di beberapa pasar mulai digantikan formulasi sintetik rendah halida. Sumber: IPC J-STD-004 dan catatan teknis pabrikan solder.</p>

  <h4>Keterkaitan</h4>
  <p>Menguraikan keluarga RO yang diperkenalkan pada sistem kode Bab 7.B. Membandingkan langsung dengan flux no-clean pada Bab 8.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua pasta rosin berwarna kuning selalu bebas asam halida.</p>

  </details>


  <details>
  <summary><h3>B. Flux No-Clean: Residu Rendah dan Syarat Aktivasi Penuh</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan residu no-clean benar-benar aman dibiarkan di PCB dan kapan justru wajib dibersihkan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kapan residu no-clean benar-benar aman dibiarkan di PCB dan kapan justru wajib dibersihkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kandungan padatan rendah (biasanya 2%–5% pada flux cair) menghasilkan sisa bening yang hampir tak terlihat.</li>
    <li>Persyaratan kritis: residu hanya inert jika telah dipanaskan melewati suhu dekomposisi aktivatornya.</li>
    <li>Bahaya residu no-clean mentah (tumpahan yang tidak kena panas tip) pada jalur tegangan tinggi atau sensor pA.</li>
    <li>Masalah kosmetik bercak putih (white residue) bila no-clean dicuci setengah-setengah dengan IPA.</li>
    <li>Rujukan: IPC-A-610J (toleransi residu Kelas 2 vs penolakan jalur terhalang Kelas 3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Flux no-clean dirancang agar sisa hasil pemanasan penuh bersifat non-konduktif dan non-korosif sehingga meniadakan tahap pencucian air/pelarut pada perakitan standar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Flux No-Clean: Residu Rendah dan Syarat Aktivasi Penuh: Kandungan padatan rendah (biasanya 2%–5% pada flux cair) menghasilkan sisa bening yang hampir tak terlihat; Persyaratan kritis: residu hanya inert jika telah dipanaskan melewati suhu dekomposisi aktivatornya; Bahaya residu no-clean mentah (tumpahan yang tidak kena panas tip) pada jalur tegangan tinggi atau sensor pA.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada inspeksi Kelas 3 IPC-A-610J, residu no-clean tebal yang mengaburkan bentuk fillet dianggap tidak dapat diverifikasi sehingga ditolak sampai dibersihkan, berbeda dengan Kelas 2 yang terkadang menoleransi residu kosmetik. Latihan: (1) Apa risiko bila Anda hanya mengoleskan no-clean cair ke pad lalu membiarkannya mengering tanpa dipanaskan? [Jawaban: aktivator asam tetap aktif dan berpotensi menimbulkan korosi/arus bocor]. (2) Mengapa pencucian IPA setengah-setengah kadang meninggalkan kerak putih? [Jawaban: resin tidak larut sempurna dan mengendap kembali saat alkohol menguap].</p>

  <h4>Batas Cakupan</h4>
  <p>Papan yang akan dilapisi conformal coating wajib dibersihkan residu no-clean-nya agar lapisan coating menempel merata. Sumber: IPC-A-610J (toleransi residu Kelas 2 vs penolakan jalur terhalang Kelas 3).</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti keluarga rosin dengan opsi standar produksi konsumen berkecepatan tinggi. Berlanjut ke flux larut air pada Bab 8.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengartikan label 'no-clean' sebagai 'bebas residu sama sekali' atau 'boleh dicuci seadanya'.</p>

  </details>


  <details>
  <summary><h3>C. Flux Water-Soluble (Organik/OA): Aktivitas Tinggi dan Pencucian Wajib</h3></summary>
  <p><strong>Catatan:</strong> Mengelola flux larut air yang sangat kuat membersihkan oksida namun wajib dicuci tuntas dengan air deionisasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelola flux larut air yang sangat kuat membersihkan oksida namun wajib dicuci tuntas dengan air deionisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daya bersih sangat tinggi terhadap kaki komponen lama atau pad HASL yang telah kusam.</li>
    <li>Residu bersifat hidroskopis (menyerap uap air udara) dan sangat korosif bila dibiarkan.</li>
    <li>Prosedur cuci wajib menggunakan air hangat deionisasi (DI water), bukan air keran bermineral.</li>
    <li>Larangan memakai flux OA di bawah komponen QFN/BGA tanpa mesin cuci tekanan tinggi yang teruji.</li>
    <li>Rujukan: IPC J-STD-004 kelompok OR (Organic) dan pedoman pencucian papan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Flux water-soluble (OA) memakai asam organik larut air yang sangat aktif. Karena bersifat polar dan mudah mengion saat lembap, sisa residunya akan memakan jalur tembaga dan menimbulkan kebocoran arus hebat jika tidak dicuci.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Flux Water-Soluble (Organik/OA): Aktivitas Tinggi dan Pencucian Wajib: Daya bersih sangat tinggi terhadap kaki komponen lama atau pad HASL yang telah kusam; Residu bersifat hidroskopis (menyerap uap air udara) dan sangat korosif bila dibiarkan; Prosedur cuci wajib menggunakan air hangat deionisasi (DI water), bukan air keran bermineral.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Meninggalkan jejak flux ORH1 di antara dua pin dengan jarak 0,5 mm pada kelembapan 70% RH dan tegangan 12 V dapat memicu pertumbuhan dendrit elektrokimia dalam hitungan jam hingga hari. Latihan: (1) Air jenis apa yang wajib digunakan membilas residu flux water-soluble? [Jawaban: air deionisasi/DI water]. (2) Mengapa flux OA berisiko tinggi pada komponen tersegel rendah? [Jawaban: sisa air dan flux terperangkap di celah bawah komponen].</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya gunakan apabila seluruh papan memiliki akses bilas dan proses pengeringan oven/angin tuntas. Sumber: IPC J-STD-004 kelompok OR (Organic) dan pedoman pencucian papan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi opsi ketika rosin dan no-clean tidak sanggup menembus permukaan teroksidasi berat. Menuju analisis keandalan SIR dan dendrit pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan flux water-soluble lalu hanya mengelapnya dengan tisu kering karena terlihat sudah rapi.</p>

  </details>


  <details>
  <summary><h3>D. Pembersihan Residu: Isopropil Alkohol (IPA), Sikat ESD, dan Pembersih Khusus</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan teknik pembersihan residu flux yang aman secara kimia dan bebas muatan elektrostatik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan teknik pembersihan residu flux yang aman secara kimia dan bebas muatan elektrostatik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>IPA kemurnian ≥99% (anhydrous) untuk melarutkan residu rosin tanpa meninggalkan air di bawah komponen.</li>
    <li>Pentingnya menyikat dengan sikat berbulu disipatif ESD (bukan sikat nilon biasa yang menghasilkan ribuan volt).</li>
    <li>Metode serap-menggunakan tisu bebas serat (lint-free wipe) atau kertas Kimwipe agar residu terangkat, bukan hanya diratakan.</li>
    <li>Pengeringan tuntas menggunakan udara tekan kering (dry air) sebelum papan dialiri listrik.</li>
    <li>Rujukan: Pedoman pembersihan PCB dan proteksi ESD ANSI/ESD S20.20.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembersihan dua tahap (pelarutan + pengangkatan dengan tisu bebas serat) jauh lebih bersih daripada menggosok berulang kali di tempat yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Pembersihan Residu: Isopropil Alkohol (IPA), Sikat ESD, dan Pembersih Khusus: IPA kemurnian ≥99% (anhydrous) untuk melarutkan residu rosin tanpa meninggalkan air di bawah komponen; Pentingnya menyikat dengan sikat berbulu disipatif ESD (bukan sikat nilon biasa yang menghasilkan ribuan volt); Metode serap-menggunakan tisu bebas serat (lint-free wipe) atau kertas Kimwipe agar residu terangkat, bukan hanya diratakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: IPA 70% mengandung 30% air yang lambat menguap di bawah kaki IC SMD dan dapat memicu korosi atau pendek listrik saat dihidupkan. Oleh sebab itu bengkel elektronika memakai IPA ≥99%. Latihan: (1) Hitung kadar air dalam 200 mL IPA 70% dibanding IPA 99,9% [Jawaban: 60 mL vs 0,2 mL]. (2) Mengapa sikat plastik biasa berbahaya saat menyikat papan? [Jawaban: gesekan bulu nilon memicu muatan triboelektrik/ESD].</p>

  <h4>Batas Cakupan</h4>
  <p>Hindari aseton pada papan yang memuat plastik ABS, tombol, atau label tinta karena melarutkan permukaan. Sumber: Pedoman pembersihan PCB dan proteksi ESD ANSI/ESD S20.20.</p>

  <h4>Keterkaitan</h4>
  <p>Menerjemahkan persyaratan cuci Bab 8.A–C ke dalam prosedur meja kerja praktis. Berlanjut ke manajemen asap dan ventilasi di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Meniup papan yang masih basah alkohol dengan mulut (menambah uap air dan ludah) lalu langsung menyalakan catu daya.</p>

  </details>


  <details>
  <summary><h3>E. Pengeringan, Pengujian Visual Residu, dan Verifikasi UV</h3></summary>
  <p><strong>Catatan:</strong> Memastikan papan benar-benar bebas sisa flux tersembunyi menggunakan inspeksi visual miring dan lampu ultraviolet.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan papan benar-benar bebas sisa flux tersembunyi menggunakan inspeksi visual miring dan lampu ultraviolet.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisa rosin tampak lengket atau berkilau seperti pernis tipis di bawah cahaya miring 45°.</li>
    <li>Banyak formulasi flux modern berpendar lemah (fluoresensi) di bawah lampu UV 365 nm untuk memudahkan inspeksi cepat.</li>
    <li>Pengeringan minimum setelah pembersihan IPA sebelum pengujian tegangan tinggi.</li>
    <li>Checklist inspeksi area tersembunyi: celah bawah IC SOIC, kaki konektor, dan belakang pin header.</li>
    <li>Rujukan: Praktik inspeksi kebersihan PCB IPC-A-610J.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan fluoresensi UV 365 nm membantu mendeteksi bercak tipis residu flux organik atau no-clean yang hampir tidak kasatmata di bawah lampu ruang putih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Pengeringan, Pengujian Visual Residu, dan Verifikasi UV: Sisa rosin tampak lengket atau berkilau seperti pernis tipis di bawah cahaya miring 45°; Banyak formulasi flux modern berpendar lemah (fluoresensi) di bawah lampu UV 365 nm untuk memudahkan inspeksi cepat; Pengeringan minimum setelah pembersihan IPA sebelum pengujian tegangan tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada papan sensor impedansi tinggi (arus input 10 pA), bercak flux yang tak terlihat mata dapat menurunkan hambatan permukaan dari 10¹² Ω ke 10⁹ Ω sehingga pada tegangan 5 V menimbulkan arus bocor 5 nA (500× lebih besar dari sinyal!). Latihan: (1) Hitung arus bocor pada 5 V bila resistansi permukaan turun ke 10⁸ Ω [Jawaban: 50 nA]. (2) Pada panjang gelombang berapa lampu inspeksi UV umumnya beroperasi? [Jawaban: sekitar 365 nm].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak semua residu bebas flux memancarkan fluoresensi kuat; uji awal terhadap sampel flux murni Anda. Sumber: Praktik inspeksi kebersihan PCB IPC-A-610J.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dengan langkah konfirmasi sebelum papan masuk uji kelistrikan. Transisi ke risiko asap fluks, korosi, dan dendrit pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyalakan modul bertegangan tinggi begitu permukaan tampak kering sesaat setelah disemprot IPA.</p>

  </details>


</details>


<details>
<summary><h2>Bab 9: Asap Flux, Ventilasi Meja, dan Kegagalan Akibat Residu</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas dua risiko nyata flux: dampak kesehatan pernapasan dari asap pirolisis rosin/aktivator serta kegagalan listrik elektrokimia (dendrit dan arus bocor) pada PCB.</p>


  <details>
  <summary><h3>A. Komposisi Asap Solder dan Risiko Sensitisasi Pernapasan</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahwa bahaya udara terbesar pada penyolderan tangan berasal dari asap fluks (colophony/rosin), bukan uap timah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bahwa bahaya udara terbesar pada penyolderan tangan berasal dari asap fluks (colophony/rosin), bukan uap timah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asap rosin mengandung aldehida, asam resinat (abietic acid), dan partikulat ultra-halus (<1 µm).</li>
    <li>Risiko asma kerja dan iritasi mata/hidung akibat paparan asap rosin berulang tanpa ekstraksi.</li>
    <li>Mengapa kipas angin meja yang hanya meniup asap ke samping tidak menghilangkan partikulat berbahaya dari ruangan.</li>
    <li>Menurunkan suhu berlebih (>350 °C) secara langsung menurunkan produksi asap pekat.</li>
    <li>Rujukan: Panduan higiene industri asap penyolderan (colophony fume safety).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Asap penyolderan sebagian besar adalah hasil pirolisis fluks rosin dan bahan organik pada 250–350 °C. Titik didih logam timah dan timbal berada di atas 1.700 °C sehingga penguapan logam praktis nihil pada solder tangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Komposisi Asap Solder dan Risiko Sensitisasi Pernapasan: Asap rosin mengandung aldehida, asam resinat (abietic acid), dan partikulat ultra-halus (<1 µm); Risiko asma kerja dan iritasi mata/hidung akibat paparan asap rosin berulang tanpa ekstraksi; Mengapa kipas angin meja yang hanya meniup asap ke samping tidak menghilangkan partikulat berbahaya dari ruangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada suhu tip 300 °C laju penguapan rosin jauh lebih landai dibanding 400 °C yang membakar resin menjadi asap gelap pekat dan iritan mata. Latihan: (1) Apa komponen utama penyebab asma kerja pada asap solder? [Jawaban: asam resinat/colophony dari fluks rosin]. (2) Mengapa suhu ujung solder dijaga ≤350 °C? [Jawaban: menekan pirolisis fluks dan menjaga umur tip].</p>

  <h4>Batas Cakupan</h4>
  <p>Gunakan ventilasi lokal saat menyolder lebih dari beberapa menit per sesi, terutama di ruang sempit tertutup. Sumber: Panduan higiene industri asap penyolderan (colophony fume safety).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi aspek K3 yang dimulai pada Bab 2.D dengan fokus spesifik pada reaksi termal fluks. Dilanjutkan ke desain fume extractor dan filter karbon/HEPA pada Bab 9.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira memakai solder bebas timbal berarti asapnya aman dihirup langsung tanpa alat penyedot.</p>

  </details>


  <details>
  <summary><h3>B. Fume Extractor: Jarak Tangkap, Filter Karbon Aktif, dan HEPA</h3></summary>
  <p><strong>Catatan:</strong> Menghitung efektivitas jarak tangkap corong penyedot asap dan memilih susunan filter yang benar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung efektivitas jarak tangkap corong penyedot asap dan memilih susunan filter yang benar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kecepatan tangkap udara turun drastis terhadap kuadrat jarak dari mulut corong (v ∝ 1/r²).</li>
    <li>Perbedaan busa karbon tipis berharga murah (hanya menangkap sebagian bau) dengan kombinasi pre-filter + HEPA + pelet karbon aktif.</li>
    <li>Posisi ideal corong: 10–15 cm di belakang/samping titik solder sehingga asap ditarik menjauh dari zona napas.</li>
    <li>Jadwal penggantian filter berdasarkan penurunan aliran udara atau kembalinya bau tajam.</li>
    <li>Rujukan: Prinsip ventilasi ekstraksi lokal (LEV) bengkel elektronika.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fume extractor bekerja optimal hanya bila zona tangkapnya meliputi titik munculnya asap sebelum kepulan naik melewati wajah teknisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Fume Extractor: Jarak Tangkap, Filter Karbon Aktif, dan HEPA: Kecepatan tangkap udara turun drastis terhadap kuadrat jarak dari mulut corong (v ∝ 1/r²); Perbedaan busa karbon tipis berharga murah (hanya menangkap sebagian bau) dengan kombinasi pre-filter + HEPA + pelet karbon aktif; Posisi ideal corong: 10–15 cm di belakang/samping titik solder sehingga asap ditarik menjauh dari zona napas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika kecepatan hisap di jarak 10 cm dari corong adalah 0,8 m/s, maka pada jarak 20 cm (2× lebih jauh) kecepatan efektifnya turun menjadi sekitar 0,8 / 2² = 0,2 m/s (mudah buyar oleh hembusan AC ruangan!). Latihan: (1) Hitung rasio kecepatan tangkap pada jarak 30 cm dibanding 10 cm [Jawaban: ≈1/9 kali]. (2) Filter mana yang menangkap partikulat ultra-halus vs gas bau? [Jawaban: HEPA untuk partikulat, karbon aktif untuk gas/bau].</p>

  <h4>Batas Cakupan</h4>
  <p>Ekstraktor benchtop menyaring udara lokal; untuk produksi padat gunakan sistem pipa pembuangan keluar (ducted exhaust). Sumber: Prinsip ventilasi ekstraksi lokal (LEV) bengkel elektronika.</p>

  <h4>Keterkaitan</h4>
  <p>Menerjemahkan risiko kesehatan Bab 9.A ke dalam konfigurasi meja kerja yang nyata. Menuju mekanisme kegagalan listrik papan akibat residu pada Bab 9.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Meletakkan penyedot asap di sudut belakang meja berjarak 40 cm lalu berharap seluruh asap tersedot.</p>

  </details>


  <details>
  <summary><h3>C. Migrasi Elektrokimia (ECM) dan Pertumbuhan Dendrit Logam</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan empat syarat terbentuknya dendrit logam di antara dua jalur tembaga dan cara mencegahnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan empat syarat terbentuknya dendrit logam di antara dua jalur tembaga dan cara mencegahnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat syarat ECM: logam terlarut (Sn/Cu/Ag), elektrolit/kelembapan, residu ionik (fluks), dan beda tegangan (bias).</li>
    <li>Dendrit tumbuh dari katoda ke anoda membentuk filamen tipis hingga memicu hubung singkat intermiten.</li>
    <li>Kerentanan meningkat tajam pada jarak jalur (clearance) halus <0,25 mm.</li>
    <li>Gejala khas: alat lolos uji di bengkel kering namun rusak setelah beberapa minggu di daerah lembap pesisir.</li>
    <li>Rujukan: IPC-TM-650 metode uji migrasi elektrokimia.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Migrasi elektrokimia (ECM) adalah pertumbuhan filamen logam dendritik melintasi celah isolator PCB akibat kombinasi tegangan bias, kelembapan, dan sisa ionik flux.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Migrasi Elektrokimia (ECM) dan Pertumbuhan Dendrit Logam: Empat syarat ECM: logam terlarut (Sn/Cu/Ag), elektrolit/kelembapan, residu ionik (fluks), dan beda tegangan (bias); Dendrit tumbuh dari katoda ke anoda membentuk filamen tipis hingga memicu hubung singkat intermiten; Kerentanan meningkat tajam pada jarak jalur (clearance) halus <0,25 mm.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika dua jalur berjarak d = 0,2 mm diberi bias 12 V, medan listrik lokal mencapai E = 12 / 0,0002 = 60.000 V/m (60 V/mm), cukup kuat mempercepat perpindahan ion logam pada film embun yang terkontaminasi flux. Latihan: (1) Hitung medan listrik E pada celah 0,5 mm dan tegangan 5 V [Jawaban: 10.000 V/m atau 10 V/mm]. (2) Sebutkan satu syarat ECM yang paling mudah diputus oleh teknisi [Jawaban: menghilangkan residu ionik melalui pencucian].</p>

  <h4>Batas Cakupan</h4>
  <p>Umumnya terjadi pada produk tanpa conformal coating yang beroperasi di kelembapan relatif tinggi (>60–70% RH). Sumber: IPC-TM-650 metode uji migrasi elektrokimia.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan kimia residu Bab 8 dengan kegagalan hubung singkat laten di lapangan. Melanjutkan ke pengukuran resistansi isolasi permukaan (SIR) pada Bab 9.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji papan hanya di ruang ber-AC lalu mengira semua sisa flux aman di luar ruangan.</p>

  </details>


  <details>
  <summary><h3>D. Resistansi Isolasi Permukaan (SIR) dan Kebocoran Arus Rangkaian Presisi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pengaruh penurunan resistansi permukaan papan terhadap keakuratan rangkaian analog berimpedansi tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pengaruh penurunan resistansi permukaan papan terhadap keakuratan rangkaian analog berimpedansi tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>SIR ideal papan FR-4 bersih berada di rentang 10¹⁰–10¹² Ω/□.</li>
    <li>Penurunan SIR hingga 10⁷–10⁸ Ω akibat residu flux lembap menyebabkan pergeseran offset op-amp dan alarm palsu.</li>
    <li>Penggunaan guard ring dan slot pemotong jalur kebocoran di sekitar pin input ADC/sensor.</li>
    <li>Mengapa pengukuran multimeter biasa (batas 20 MΩ) tidak selalu mampu mendeteksi kebocoran SIR orde GΩ.</li>
    <li>Rujukan: IPC-9201 panduan pengujian Surface Insulation Resistance.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Surface Insulation Resistance (SIR) mengukur seberapa baik permukaan PCB di antara dua konduktor menahan arus bocor pada kondisi suhu dan kelembapan terkontrol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Resistansi Isolasi Permukaan (SIR) dan Kebocoran Arus Rangkaian Presisi: SIR ideal papan FR-4 bersih berada di rentang 10¹⁰–10¹² Ω/□; Penurunan SIR hingga 10⁷–10⁸ Ω akibat residu flux lembap menyebabkan pergeseran offset op-amp dan alarm palsu; Penggunaan guard ring dan slot pemotong jalur kebocoran di sekitar pin input ADC/sensor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah penguat instrumentasi sensor pH memiliki impedansi sumber 100 MΩ. Jika residu flux di kaki input membentuk hambatan bocor paralel 1 GΩ menuju catu 5 V, kesalahan arus bocor sebesar 5 nA menghasilkan tegangan galat ΔV = 5 nA × 100 MΩ = 0,5 V! Latihan: (1) Hitung arus bocor pada tegangan 3,3 V bila SIR turun ke 33 MΩ [Jawaban: 100 nA]. (2) Berapa tegangan galat bila impedansi sumber 10 MΩ? [Jawaban: 1,0 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Rangkaian digital daya rendah TTL/CMOS biasa umumnya tidak terganggu oleh kebocoran di bawah 1 µA. Sumber: IPC-9201 panduan pengujian Surface Insulation Resistance.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambungkan efek residu Bab 9.C dengan gangguan fungsi non-hubung-singkat. Menutup Bab 9 dengan protokol pencatatan keamanan kimia meja kerja pada Bab 9.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengecek kebocoran papan sensor memakai mode continuity beep multimeter.</p>

  </details>


  <details>
  <summary><h3>E. Penanganan, Penyimpanan, dan Lembar Data Keselamatan (SDS) Bahan Kimia</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan penyimpanan aman IPA mudah terbakar, syringe gel flux, dan pencatatan SDS di area kerja.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan penyimpanan aman IPA mudah terbakar, syringe gel flux, dan pencatatan SDS di area kerja.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>IPA ≥99% memiliki titik nyala (flash point) sangat rendah (~12 °C) sehingga wajib dijauhkan dari solder panas.</li>
    <li>Penggunaan botol dispenser tekan anti-statik untuk IPA agar uap tidak memenuhi meja.</li>
    <li>Penyimpanan gel flux syringe dalam suhu sejuk (5–25 °C) tertutup rapat agar viskositas terjaga.</li>
    <li>Kewajiban memeriksa SDS untuk kandungan halida, alkohol, dan tindakan pertolongan pertama.</li>
    <li>Rujukan: Praktik standar keselamatan laboratorium elektronika.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Flash point (titik nyala) adalah suhu terendah saat uap cairan mudah terbakar cukup pekat untuk menyala bila terkena percikan api atau permukaan sangat panas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Penanganan, Penyimpanan, dan Lembar Data Keselamatan (SDS) Bahan Kimia: IPA ≥99% memiliki titik nyala (flash point) sangat rendah (~12 °C) sehingga wajib dijauhkan dari solder panas; Penggunaan botol dispenser tekan anti-statik untuk IPA agar uap tidak memenuhi meja; Penyimpanan gel flux syringe dalam suhu sejuk (5–25 °C) tertutup rapat agar viskositas terjaga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena flash point IPA berada sekitar 12 °C (di bawah suhu kamar 25 °C), uap di sekitar wadah IPA terbuka selalu siap terbakar. Jangan meletakkan botol IPA tepat di samping dudukan solder 350 °C. Latihan: (1) Jarak aman praktis antara botol alkohol terbuka dan pemanas solder [Jawaban: jauhkan minimal ≥30–50 cm dan selalu tutup rapat]. (2) Di dokumen mana batas paparan uap dan komposisi bahan tercantum? [Jawaban: SDS / Safety Data Sheet].</p>

  <h4>Batas Cakupan</h4>
  <p>Wadah IPA wajib kompatibel dan berlabel jelas, serta aman dari pelepasan statik. Sumber: Praktik standar keselamatan laboratorium elektronika.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok Flux (Bab 7–9) sebelum beralih ke blok ESD Protection (Bab 10–14). Transisi besar menuju dasar fisika ESD dan kerusakan semikonduktor di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuang IPA langsung di atas papan panas untuk mendinginkan komponen yang baru disolder.</p>

  </details>


</details>


<details>
<summary><h2>Bab 10: Dasar Muatan Elektrostatik (ESD) dan Kerusakan Komponen</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuka blok proteksi ESD dengan membahas pembentukan muatan triboelektrik, model uji HBM/CDM/MM, ambang kerusakan gerbang MOSFET modern, serta perbedaan cacat katastropik vs cacat laten.</p>


  <details>
  <summary><h3>A. Efek Triboelektrik dan Tegangan Tubuh Manusia di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana gesekan pakaian, lantai, dan plastik menghasilkan ribuan volt muatan statik tanpa disadari operator.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana gesekan pakaian, lantai, dan plastik menghasilkan ribuan volt muatan statik tanpa disadari operator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Deret triboelektrik: bahan cenderung positif (kulit, nilon, wol) vs cenderung negatif (PVC, akrilik, Teflon).</li>
    <li>Kenaikan tegangan berjalan di karpet kering (10.000–35.000 V) dibanding ruang lembap 50–60% RH (~1.500 V).</li>
    <li>Ambang persepsi manusia (~3.000 V untuk rasa tersengat, ~5.000 V untuk percikan terdengar) jauh di atas batas rusak IC.</li>
    <li>Rumus energi elektrostatik E = ½·C·V² dan tegangan V = Q / C pada tubuh operator (C ≈ 100 pF).</li>
    <li>Rujukan: Prinsip kontrol elektrostatik ANSI/ESD S20.20.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengosongan elektrostatik (ESD) adalah perpindahan muatan mendadak antar-dua objek berbeda potensial. Manusia baru merasakan percikan di atas ~3.000 V, sementara banyak IC CMOS rusak pada 100–500 V.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Efek Triboelektrik dan Tegangan Tubuh Manusia di Bengkel: Deret triboelektrik: bahan cenderung positif (kulit, nilon, wol) vs cenderung negatif (PVC, akrilik, Teflon); Kenaikan tegangan berjalan di karpet kering (10.000–35.000 V) dibanding ruang lembap 50–60% RH (~1.500 V); Ambang persepsi manusia (~3.000 V untuk rasa tersengat, ~5.000 V untuk percikan terdengar) jauh di atas batas rusak IC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tubuh dengan kapasitansi C = 100 pF terisi hingga V = 4.000 V menyimpan energi E = 0,5 × 100×10⁻¹² × (4000)² = 8,0×10⁻⁴ J (0,8 mJ). Muatannya Q = C·V = 400 nC. Latihan: (1) Hitung energi ESD tubuh 100 pF pada 2.000 V [Jawaban: 0,2 mJ]. (2) Berapa energi pada 100 V? [Jawaban: 0,5 µJ].</p>

  <h4>Batas Cakupan</h4>
  <p>Kelembapan tinggi menurunkan tegangan puncak tetapi tidak menggantikan grounding wrist strap dan matras. Sumber: Prinsip kontrol elektrostatik ANSI/ESD S20.20.</p>

  <h4>Keterkaitan</h4>
  <p>Memulai bagian ESD Protection (Bab 10–14) setelah tuntas membahas solder, suhu, dan flux (Bab 1–9). Dilanjutkan dengan model pelepasan standar HBM, CDM, dan MM pada Bab 10.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira tidak ada bahaya ESD selama Anda tidak pernah merasakan sengatan listrik kecil di ujung jari.</p>

  </details>


  <details>
  <summary><h3>B. Model Uji ESD: HBM, CDM, dan MM</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sirkuit ekuivalen, arus puncak, dan durasi pulsa dari Human Body Model, Charged Device Model, dan Machine Model.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan sirkuit ekuivalen, arus puncak, dan durasi pulsa dari Human Body Model, Charged Device Model, dan Machine Model.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>HBM (Human Body Model): C = 100 pF melalui R = 1.500 Ω, waktu naik ~2–10 ns, durasi ~150 ns.</li>
    <li>CDM (Charged Device Model): paket IC sendiri yang bermuatan lalu menyentuh logam ground (puncak arus >5–10 A dalam <1 ns).</li>
    <li>MM (Machine Model, historis): C = 200 pF tanpa resistor seri (R ≈ 0 Ω), lebih agresif dibanding HBM.</li>
    <li>Klasifikasi kelas sensitivitas HBM (Kelas 0 <250 V hingga Kelas 3B ≥8.000 V).</li>
    <li>Rujukan: Standar pengujian ANSI/ESDA/JEDEC JS-001 (HBM) dan JS-002 (CDM).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Human Body Model (HBM) memodelkan sentuhan jari bermuatan menggunakan kapasitor 100 pF seri resistor 1,5 kΩ. CDM memodelkan pelepasan cepat ketika IC bermuatan itu sendiri menyentuh landasan logam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Model Uji ESD: HBM, CDM, dan MM: HBM (Human Body Model): C = 100 pF melalui R = 1.500 Ω, waktu naik ~2–10 ns, durasi ~150 ns; CDM (Charged Device Model): paket IC sendiri yang bermuatan lalu menyentuh logam ground (puncak arus >5–10 A dalam <1 ns); MM (Machine Model, historis): C = 200 pF tanpa resistor seri (R ≈ 0 Ω), lebih agresif dibanding HBM.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada HBM V = 1.500 V, arus puncak perkiraan I_peak ≈ V / R = 1.500 / 1.500 = 1,0 A (berlangsung sangat singkat ~150 ns). Pada V = 3.000 V, arus puncak mendekati 2,0 A! Latihan: (1) Hitung I_peak HBM pada tegangan uji 750 V [Jawaban: 0,5 A]. (2) Model mana yang memiliki durasi pulsa terpendek (<1 ns) dan arus puncak tertinggi? [Jawaban: CDM].</p>

  <h4>Batas Cakupan</h4>
  <p>Dalam perakitan modern otomatis, kerusakan CDM sering melampaui kejadian HBM tradisional. Sumber: Standar pengujian ANSI/ESDA/JEDEC JS-001 (HBM) dan JS-002 (CDM).</p>

  <h4>Keterkaitan</h4>
  <p>Memformalkan peristiwa muatan Bab 10.A ke dalam standar uji pabrikan semikonduktor. Menuju analisis kerusakan gerbang oksida tipis MOSFET pada Bab 10.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka komponen yang lolos uji HBM 2 kV otomatis aman meluncur di atas plastik isolator dan jatuh ke meja logam.</p>

  </details>


  <details>
  <summary><h3>C. Kerusakan Katastropik vs Cacat Laten pada Semikonduktor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan komponen yang langsung mati di meja uji dengan komponen yang rusak sebagian lalu mati di tangan pelanggan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan perbedaan komponen yang langsung mati di meja uji dengan komponen yang rusak sebagian lalu mati di tangan pelanggan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cacat katastropik (~10% kasus): tembusan oksida gerbang (SiO2), pelelehan jalur aluminium, atau junction terbakar langsung.</li>
    <li>Cacat laten (~90% kasus): penurunan tipis kekuatan isolasi oksida atau naiknya arus bocor yang baru putus beberapa minggu kemudian.</li>
    <li>Mengapa cacat laten jauh lebih mahal karena melewati inspeksi QC awal dan merusak reputasi produk.</li>
    <li>Sensitivitas tinggi MOSFET diskrit, op-amp input CMOS, RF GaAs, dan IC gerbang logika cepat.</li>
    <li>Rujukan: Literatur keandalan ESD industri semikonduktor (ESDA Fundamentals).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cacat laten (latent defect) adalah kerusakan mikro akibat ESD yang tidak langsung menggagalkan fungsi saat pengujian awal tetapi menurunkan margin tegangan/keandalan komponen secara permanen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Kerusakan Katastropik vs Cacat Laten pada Semikonduktor: Cacat katastropik (~10% kasus): tembusan oksida gerbang (SiO2), pelelehan jalur aluminium, atau junction terbakar langsung; Cacat laten (~90% kasus): penurunan tipis kekuatan isolasi oksida atau naiknya arus bocor yang baru putus beberapa minggu kemudian; Mengapa cacat laten jauh lebih mahal karena melewati inspeksi QC awal dan merusak reputasi produk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketebalan oksida gerbang (SiO2) MOSFET modern bisa hanya 5 nm. Tegangan ESD sesaat sebesar 50 V menghasilkan medan listrik E = 50 / (5×10⁻⁹) = 10 × 10⁹ V/m (100 MV/cm), jauh melampaui kekuatan tembus SiO2 (~10 MV/cm). Latihan: (1) Hitung medan listrik bila tegangan 10 V mengenai oksida 10 nm [Jawaban: 10 MV/cm — tepat di ambang batas!]. (2) Mengapa cacat laten lebih berbahaya bagi produsen? [Jawaban: lolos uji pabrik lalu gagal di lapangan].</p>

  <h4>Batas Cakupan</h4>
  <p>Dioda proteksi ESD internal pada pin IC memiliki batas energi dan tidak selalu melindungi terhadap lonjakan CDM. Sumber: Literatur keandalan ESD industri semikonduktor (ESDA Fundamentals).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan besar arus puncak Bab 10.B dengan mekanisme gagal fisik di dalam chip silikon. Berlanjut ke peran grounding dan penyamaan potensial pada Bab 10.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Meyakini papan masih bekerja normal berarti tidak ada kerusakan ESD sama sekali selama perakitan tanpa gelang.</p>

  </details>


  <details>
  <summary><h3>D. Konsep Equipotential Bonding (Penyamaan Potensial)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa tujuan utama sistem ESD bukan sekadar 'membuang ke tanah', melainkan menjaga seluruh benda di potensial yang sama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa tujuan utama sistem ESD bukan sekadar 'membuang ke tanah', melainkan menjaga seluruh benda di potensial yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kerusakan ESD hanya terjadi jika ada beda potensial (ΔV ≠ 0) antara tangan, alat, meja, dan PCB.</li>
    <li>Menghubungkan operator, matras meja, dan ground stasiun solder ke satu titik referensi bersama (Common Point Ground).</li>
    <li>Mengapa benda isolator (cangkir plastik, kantong kresek) tidak dapat di-ground-kan karena muatannya tidak bergerak bebas.</li>
    <li>Peran konduktor melayang (isolated conductor) seperti pinset logam tergeletak di atas kertas biasa.</li>
    <li>Rujukan: ANSI/ESD S20.20 prinsip EPA (ESD Protected Area).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Equipotential bonding menyambungkan semua elemen konduktif dan disipatif dalam area kerja ESD (EPA) ke titik ground bersama agar beda potensial antar-benda tetap mendekati nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Konsep Equipotential Bonding (Penyamaan Potensial): Kerusakan ESD hanya terjadi jika ada beda potensial (ΔV ≠ 0) antara tangan, alat, meja, dan PCB; Menghubungkan operator, matras meja, dan ground stasiun solder ke satu titik referensi bersama (Common Point Ground); Mengapa benda isolator (cangkir plastik, kantong kresek) tidak dapat di-ground-kan karena muatannya tidak bergerak bebas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika PCB dan tangan operator sama-sama berada pada potensial 0 V (terikat ke ground bersama), ΔV = 0 V sehingga tidak mungkin ada arus pengosongan. Sebaliknya, jika operator 500 V menyentuh kaki PCB yang terground 0 V, ΔV = 500 V langsung mengalir lewat pin IC. Latihan: (1) Apakah menempelkan gelang ESD ke kaki meja kayu membantu penyamaan potensial? [Jawaban: tidak, kayu kering hampir isolator]. (2) Apa tujuan utama Common Point Ground? [Jawaban: menyamakan potensial operator, matras, dan alat].</p>

  <h4>Batas Cakupan</h4>
  <p>Benda isolator yang tidak esensial harus dijauhkan minimal 30 cm dari komponen ESDS. Sumber: ANSI/ESD S20.20 prinsip EPA (ESD Protected Area).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar teori sebelum membahas desain fisik ESD wrist strap (Bab 11) dan workbench (Bab 12). Memasuki pembahasan teknis mendalam tentang ESD wrist strap pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menyentuh benda logam tak terhubung (seperti casing kaleng) sudah menghilangkan muatan statik secara permanen.</p>

  </details>


  <details>
  <summary><h3>E. Mengenali Simbol dan Label Kemasan ESD Sensitive (ESDS)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan simbol peringatan ESD, kantong merah muda anti-statik, dan kantong metalized shielding.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan simbol peringatan ESD, kantong merah muda anti-statik, dan kantong metalized shielding.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simbol tangan tercoret di dalam segitiga kuning (tanda peringatan ESDS) vs tangan tidak tercoret (tanda area terlindung).</li>
    <li>Kantong pink anti-static (low-charging/dissipative): hanya tidak menghasilkan muatan, TIDAK melindungi dari medan listrik luar.</li>
    <li>Kantong silver metalized shielding: membentuk sangkar Faraday untuk memblokir sengatan listrik eksternal.</li>
    <li>Busa konduktif hitam untuk menyimpan IC through-hole (menyatukan potensial semua kaki pin).</li>
    <li>Rujukan: ANSI/ESD S541 standar kemasan ESD.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan kritis: bahan pink anti-static mencegah timbulnya muatan baru akibat gesekan, sedangkan bahan metalized shielding melindungi isi di dalamnya dari pelepasan statik eksternal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Mengenali Simbol dan Label Kemasan ESD Sensitive (ESDS): Simbol tangan tercoret di dalam segitiga kuning (tanda peringatan ESDS) vs tangan tidak tercoret (tanda area terlindung); Kantong pink anti-static (low-charging/dissipative): hanya tidak menghasilkan muatan, TIDAK melindungi dari medan listrik luar; Kantong silver metalized shielding: membentuk sangkar Faraday untuk memblokir sengatan listrik eksternal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menyimpan modul mikrokontroler sensitif di dalam kantong pink saat dibawa berpindah gedung berisiko terkena medan statik luar; gunakan kantong silver shielding tertutup rapat. Latihan: (1) Kemasan mana yang memberi efek sangkar Faraday? [Jawaban: kantong silver metalized shielding]. (2) Apa fungsi busa hitam konduktif di kaki IC DIP? [Jawaban: menyamakan potensial semua pin IC].</p>

  <h4>Batas Cakupan</h4>
  <p>Kantong shielding harus ditutup/dilipat rapat agar tidak ada celah masuk medan listrik. Sumber: ANSI/ESD S541 standar kemasan ESD.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dengan keterampilan identifikasi logistik komponen sebelum masuk ke perlengkapan pribadi. Berlanjut langsung ke pembahasan gelang anti-statik (ESD wrist strap) pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan bungkus bubble wrap bening biasa atau styrofoam untuk membungkus PCB telanjang.</p>

  </details>


</details>


<details>
<summary><h2>Bab 11: ESD Wrist Strap: Resistor 1 MΩ, Keselamatan, dan Pengujian</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah secara menyeluruh konstruksi gelang anti-statik (wrist strap), alasan matematis dan keselamatan di balik resistor 1 MΩ ±20%, rentang batas ANSI/ESD S20.20, serta cara mengujinya.</p>


  <details>
  <summary><h3>A. Konstruksi Fisik Wrist Strap: Manset, Kabel Koil, dan Colokan Ground</h3></summary>
  <p><strong>Catatan:</strong> Memetakan jalur konduksi lengkap dari kulit pergelangan tangan melalui serat konduktif, resistor pengaman, hingga titik ground.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan jalur konduksi lengkap dari kulit pergelangan tangan melalui serat konduktif, resistor pengaman, hingga titik ground.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontak kulit dengan serat logam tahan karat atau polimer bermuatan karbon di bagian dalam manset.</li>
    <li>Lokasi wajib resistor pembatas arus 1 MΩ: di dekat sambungan kancing manset (bukan di ujung colokan tanah).</li>
    <li>Kabel koil fleksibel berinti tahan tekuk berulang (strain relief) dengan ujung banana plug atau snap 10 mm.</li>
    <li>Alasan posisi resistor di manset: melindungi operator seandainya kabel tersangkut atau menyentuh tegangan AC.</li>
    <li>Rujukan: ANSI/ESD S1.1 (Desco / ESD Association Answers Database).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem ESD wrist strap terdiri dari manset konduktif, resistor pengaman 1 MΩ terpasang dekat manset, kabel koil penghubung, dan konektor ke titik ground bersama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Konstruksi Fisik Wrist Strap: Manset, Kabel Koil, dan Colokan Ground: Kontak kulit dengan serat logam tahan karat atau polimer bermuatan karbon di bagian dalam manset; Lokasi wajib resistor pembatas arus 1 MΩ: di dekat sambungan kancing manset (bukan di ujung colokan tanah); Kabel koil fleksibel berinti tahan tekuk berulang (strain relief) dengan ujung banana plug atau snap 10 mm.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika tegangan listrik jala-jala 240 VAC secara tidak sengaja menyentuh kabel koil di bagian tengah, resistor 1 MΩ yang terletak tepat di dekat manset tetap membatasi arus ke tubuh operator. Latihan: (1) Di mana resistor pengaman 1 MΩ wajib ditempatkan pada desain standar? [Jawaban: di dekat sambungan kabel ke manset]. (2) Apa akibatnya bila kabel koil sudah putus sebagian di dalam selubung karet? [Jawaban: resistansi naik tinggi/terputus sehingga operator tidak terground].</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada gelang berkabel standar; gelang nirkabel ('wireless wrist strap') tidak memenuhi standar proteksi ANSI/ESD S20.20. Sumber: ANSI/ESD S1.1 (Desco / ESD Association Answers Database).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip equipotential bonding Bab 10.D ke perangkat pengaman utama operator. Dilanjutkan dengan perhitungan arus batas dan syarat resistor 1 MΩ pada Bab 11.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan gelang 'anti-statik nirkabel' murah yang tidak tersambung ke ground sama sekali.</p>

  </details>


  <details>
  <summary><h3>B. Alasan Keselamatan Resistor 1 MΩ ±20% dan Arus Batas <0,5 mA</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara matematis mengapa nilai 1 MΩ dipilih menurut ANSI/ESD S1.1 dan ANSI/ESD S20.20 Table 3.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara matematis mengapa nilai 1 MΩ dipilih menurut ANSI/ESD S1.1 dan ANSI/ESD S20.20 Table 3.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas keselamatan arus sengatan pada tegangan hingga 240 VAC: I < 0,0005 A (0,5 mA).</li>
    <li>Perhitungan nilai minimum: R = V / I = 240 V / 0,0005 A = 480 kΩ (nominal aman 800 kΩ untuk faktor keamanan).</li>
    <li>Pilihan resistor standar diskrit: 1,0 MΩ ±20% (rentang 0,8–1,2 × 10⁶ Ω menurut ANSI/ESD S20.20 Table 3).</li>
    <li>Aturan identifikasi warna merah (ANSI/ESD S1.1 §5.9) khusus bagi wrist strap dengan resistansi non-standar.</li>
    <li>Rujukan: ANSI/ESD S1.1 Annex B & §5.9 dan ANSI/ESD S20.20 Table 3 (Desco).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistor 1 MΩ bukan untuk memperlambat pelepasan statik secara merugikan, melainkan resistor pembatas arus pengaman agar tubuh operator tidak tersengat arus fatal bila tak sengaja menyentuh tegangan listrik jala-jala.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Alasan Keselamatan Resistor 1 MΩ ±20% dan Arus Batas <0,5 mA: Batas keselamatan arus sengatan pada tegangan hingga 240 VAC: I < 0,0005 A (0,5 mA); Perhitungan nilai minimum: R = V / I = 240 V / 0,0005 A = 480 kΩ (nominal aman 800 kΩ untuk faktor keamanan); Pilihan resistor standar diskrit: 1,0 MΩ ±20% (rentang 0,8–1,2 × 10⁶ Ω menurut ANSI/ESD S20.20 Table 3).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tegangan 240 VAC, resistor 1 MΩ membatasi arus I = 240 / 10⁶ = 0,24 mA (jauh di bawah ambang 0,5 mA dan ambang bahaya fibrilasi jantung). Bahkan di batas bawah toleransi 0,8 MΩ, arus I = 240 / 800.000 = 0,30 mA (masih aman!). Latihan: (1) Hitung arus maksimum pada 220 VAC jika R = 1,0 MΩ [Jawaban: 0,22 mA]. (2) Berapa waktu konstan pengosongan RC bila C_tubuh = 100 pF dan R = 1 MΩ? [Jawaban: 100 µs — sangat cepat!].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak boleh dipakai bekerja pada instalasi listrik bertegangan tinggi terbuka (>240 VAC) tanpa prosedur isolasi khusus. Sumber: ANSI/ESD S1.1 Annex B & §5.9 dan ANSI/ESD S20.20 Table 3 (Desco).</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan pembuktian kuantitatif atas komponen terpenting gelang Bab 11.A. Menuju rentang uji sistem total dan interpretasi High/Low Fail di Bab 11.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semakin kecil resistansi gelang (mis. 0 Ω kabel tembaga telanjang ke ground) maka proteksi ESD semakin baik.</p>

  </details>


  <details>
  <summary><h3>C. Batas Sistem Total 750 kΩ–35 MΩ dan Uji Harian (High vs Low Fail)</h3></summary>
  <p><strong>Catatan:</strong> Mengoperasikan penguji wrist strap (ESD tester) dan mendiagnosis penyebab alarm High Fail maupun Low Fail.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengoperasikan penguji wrist strap (ESD tester) dan mendiagnosis penyebab alarm High Fail maupun Low Fail.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas sistem total (operator + kulit + manset + kabel + resistor): 750 kΩ hingga 35 MΩ (ANSI/ESD S20.20 & SP9.1).</li>
    <li>Penyebab High Fail (>35 MΩ): kulit terlalu kering, manset longgar/kotor, atau kabel koil putus.</li>
    <li>Penyebab Low Fail (<750 kΩ): resistor 1 MΩ hubung singkat, atau operator menyentuh logam ground paralel saat uji.</li>
    <li>Solusi kulit kering: penggunaan losion disetujui ESD (tanpa silikon yang merusak adhesi solder/cat).</li>
    <li>Rujukan: Transforming Technologies ESD Wrist Strap Testing & ANSI/ESD S20.20.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengujian harian (setiap shift atau sebelum mulai bekerja) memverifikasi bahwa jalur dari kulit operator hingga titik ground benar-benar berada dalam jendela aman 0,75–35 MΩ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Batas Sistem Total 750 kΩ–35 MΩ dan Uji Harian (High vs Low Fail): Batas sistem total (operator + kulit + manset + kabel + resistor): 750 kΩ hingga 35 MΩ (ANSI/ESD S20.20 & SP9.1); Penyebab High Fail (>35 MΩ): kulit terlalu kering, manset longgar/kotor, atau kabel koil putus; Penyebab Low Fail (<750 kΩ): resistor 1 MΩ hubung singkat, atau operator menyentuh logam ground paralel saat uji.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengukuran gelang menghasilkan R = 0,15 MΩ (Low Fail!). Ini berarti resistor pengaman 1 MΩ kemungkinan besar ter-bypass/korslet sehingga membahayakan keselamatan operator terhadap listrik AC — kabel wajib segera diganti. Latihan: (1) Jika alat uji menunjukkan 48 MΩ, status apa yang muncul dan apa langkah perbaikan pertama? [Jawaban: High Fail; kencangkan manset, bersihkan kulit/gunakan losion ESD, atau cek kontinuitas kabel]. (2) Berapa batas atas standar ANSI/ESD S20.20 untuk sistem wrist strap? [Jawaban: 35 MΩ].</p>

  <h4>Batas Cakupan</h4>
  <p>Pada stasiun produksi kritis, uji diskrit harian dapat digantikan continuous monitor real-time. Sumber: Transforming Technologies ESD Wrist Strap Testing & ANSI/ESD S20.20.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti spesifikasi komponen 1 MΩ Bab 11.B dengan verifikasi fungsi nyata saat dipakai operator. Melanjutkan ke aturan pemakaian praktis dan alternatif heel grounder pada Bab 11.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan alarm Low Fail dan tetap memakai gelang yang resistornya rusak.</p>

  </details>


  <details>
  <summary><h3>D. Cara Pemakaian Benar, Pengujian Berkala, dan Kesalahan Umum</h3></summary>
  <p><strong>Catatan:</strong> Menjamin kontak listrik kontinu antara manset dengan kulit operator dan menghindari gangguan kabel di sekitar solder panas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjamin kontak listrik kontinu antara manset dengan kulit operator dan menghindari gangguan kabel di sekitar solder panas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Manset wajib menempel langsung pada kulit pergelangan tangan (bukan di atas lengan baju atau jam tangan).</li>
    <li>Aturan jalur kabel: arahkan kabel di bawah lengan dominan atau sisi non-dominan agar tidak menyentuh tip 350 °C.</li>
    <li>Memakai heel grounder + lantai disipatif saat operator sering berdiri/berjalan (tidak duduk di satu meja).</li>
    <li>Pengukuran resistansi berkala pada kabel cadangan memakai multimeter ohmmeter.</li>
    <li>Rujukan: Praktik audit rutin ESD TR53.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Wrist strap hanya melindungi selama kancing manset terhubung ke kabel, kabel terpasang ke titik ground aktif, dan bagian konduktif dalam manset menyentuh kulit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Cara Pemakaian Benar, Pengujian Berkala, dan Kesalahan Umum: Manset wajib menempel langsung pada kulit pergelangan tangan (bukan di atas lengan baju atau jam tangan); Aturan jalur kabel: arahkan kabel di bawah lengan dominan atau sisi non-dominan agar tidak menyentuh tip 350 °C; Memakai heel grounder + lantai disipatif saat operator sering berdiri/berjalan (tidak duduk di satu meja).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memakai manset longgar di atas kemeja katun menambah hambatan seri >100 MΩ sehingga tidak ada pelepasan muatan sama sekali meski kabel sudah tertancap di matras. Latihan: (1) Mengapa gelang yang hanya dicolok ke matras disipatif yang belum ter-ground tidak melindungi penuh? [Jawaban: tidak terhubung ke referensi tanah sehingga hanya menyamakan potensial sebagian]. (2) Berapa perkiraan resistansi yang terbaca multimeter biasa antara kancing manset dan ujung banana plug gelang sehat? [Jawaban: sekitar 0,8–1,2 MΩ].</p>

  <h4>Batas Cakupan</h4>
  <p>Kabel koil tidak boleh meregang terus-menerus hingga putus di pangkal konektor. Sumber: Praktik audit rutin ESD TR53.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan spesifikasi uji Bab 11.C dengan kebiasaan kerja operator. Berlanjut ke proteksi seluruh area kerja pada workbench anti-statik di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Melepas kancing kabel gelang saat meraih komponen di ujung meja lalu lupa memasangnya kembali.</p>

  </details>


  <details>
  <summary><h3>E. Perbandingan Gelang Tali Kain, Logam Elastis, dan Dual-Wire Continuous Monitor</h3></summary>
  <p><strong>Catatan:</strong> Memilih konstruksi manset gelang ESD berdasarkan kenyamanan pemakaian panjang, keandalan kontak kulit, dan kebutuhan pemantauan waktu nyata.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih konstruksi manset gelang ESD berdasarkan kenyamanan pemakaian panjang, keandalan kontak kulit, dan kebutuhan pemantauan waktu nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Manset tali kain berulir perak/karbon: ringan dan nyaman namun serat dapat putus setelah puluhan kali cuci.</li>
    <li>Manset logam ekspansi tahan karat: sangat awet dan tahan panas, tetapi wajib hati-hati terhadap kontak benda bertegangan di luar area aman.</li>
    <li>Sistem dual-wire dengan monitor kontinu: memantau resistansi operator terus-menerus tanpa menunggu uji shift harian.</li>
    <li>Faktor alergi nikel kulit operator dan opsi manset hipoalergenik.</li>
    <li>Rujukan: ANSI/ESD S1.1 dan ANSI/ESD S20.20 panduan continuous monitoring.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dual-wire wrist strap memakai dua konduktor independen di dalam satu kabel koil sehingga monitor kontinu dapat mengukur loop seri tubuh–kulit–ground secara real-time.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Perbandingan Gelang Tali Kain, Logam Elastis, dan Dual-Wire Continuous Monitor: Manset tali kain berulir perak/karbon: ringan dan nyaman namun serat dapat putus setelah puluhan kali cuci; Manset logam ekspansi tahan karat: sangat awet dan tahan panas, tetapi wajib hati-hati terhadap kontak benda bertegangan di luar area aman; Sistem dual-wire dengan monitor kontinu: memantau resistansi operator terus-menerus tanpa menunggu uji shift harian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada lini perakitan Kelas 3 yang memproses papan senilai Rp15.000.000 per unit, satu kabel gelang tunggal yang putus di jam ke-2 shift baru ketahuan besok pagi. Monitor dual-wire langsung membunyikan alarm dalam <1 detik. Latihan: (1) Keunggulan utama sistem dual-wire dibanding single-wire [Jawaban: deteksi putus kabel seketika/real-time]. (2) Apa risiko memakai manset logam murni di dekat stopkontak terbuka? [Jawaban: permukaan luarnya konduktif sehingga mudah tersentuh tegangan AC].</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pemilihan perangkat keras gelang ESD sesuai anggaran dan kekritisan produksi. Sumber: ANSI/ESD S1.1 dan ANSI/ESD S20.20 panduan continuous monitoring.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi opsi teknis manset dan uji harian Bab 11.A–D. Mengarah ke integrasi sistem monitor meja kerja pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap manset logam yang mahal otomatis lebih aman bila dipasang pada kabel tanpa resistor 1 MΩ.</p>

  </details>


</details>


<details>
<summary><h2>Bab 12: Workbench Anti-Statik: Matras Disipatif, Grounding, dan EPA</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas desain meja kerja terlindung ESD (ESD Protected Area/EPA), perbedaan bahan konduktif vs disipatif vs isolator, tata letak matras meja dan lantai, serta sambungan titik ground bersama.</p>


  <details>
  <summary><h3>A. Tiga Kelas Bahan ESD: Konduktif, Disipatif, dan Insulatif</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan rentang resistansi permukaan/titik-ke-titik (Ω) tiap kelas material untuk pemilihan alas meja yang aman.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengklasifikasikan rentang resistansi permukaan/titik-ke-titik (Ω) tiap kelas material untuk pemilihan alas meja yang aman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bahan konduktif (<1 × 10⁴ Ω atau 10⁴ Ω/□): pelepasan muatan sangat cepat (berisiko percikan pada CDM).</li>
    <li>Bahan disipatif statik (1 × 10⁴ Ω hingga <1 × 10⁹ Ω atau 10⁴–10¹¹ Ω sesuai kategori S20.20): pilihan ideal permukaan matras meja.</li>
    <li>Bahan insulatif/isolator (≥1 × 10¹¹ Ω atau 10¹² Ω): menahan muatan dan berbahaya bagi ESDS.</li>
    <li>Mengapa permukaan logam telanjang (konduktif penuh) dapat memicu lonjakan arus merusak saat IC bermuatan diletakkan di atasnya.</li>
    <li>Rujukan: Standar ANSI/ESD S20.20 dan metode uji ANSI/ESD S4.1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matras meja kerja ESD ideal menggunakan bahan karet dua lapis disipatif (lapisan atas 10⁶–10⁸ Ω, lapisan bawah konduktif hitam 10³–10⁵ Ω) agar muatan mengalir terkendali tanpa percikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Tiga Kelas Bahan ESD: Konduktif, Disipatif, dan Insulatif: Bahan konduktif (<1 × 10⁴ Ω atau 10⁴ Ω/□): pelepasan muatan sangat cepat (berisiko percikan pada CDM); Bahan disipatif statik (1 × 10⁴ Ω hingga <1 × 10⁹ Ω atau 10⁴–10¹¹ Ω sesuai kategori S20.20): pilihan ideal permukaan matras meja; Bahan insulatif/isolator (≥1 × 10¹¹ Ω atau 10¹² Ω): menahan muatan dan berbahaya bagi ESDS.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika IC bermuatan 500 V diletakkan di atas logam 0 Ω, pelepasan CDM berlangsung sub-nanodetik dengan arus puncak beberapa ampere. Di atas matras disipatif 10⁷ Ω, arus dibatasi ke orde mikroampere (500 / 10⁷ = 50 µA) sehingga aman! Latihan: (1) Hitung arus puncak sesaat jika potensial 1.000 V menyentuh permukaan 10⁶ Ω [Jawaban: 1 mA]. (2) Kelas bahan mana yang dipakai sebagai permukaan atas matras solder tahan panas? [Jawaban: disipatif statik].</p>

  <h4>Batas Cakupan</h4>
  <p>Pastikan matras meja solder memiliki rating tahan panas (biasanya karet silikon/nitril tahan percikan 300–400 °C). Sumber: Standar ANSI/ESD S20.20 dan metode uji ANSI/ESD S4.1.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas proteksi dari tubuh operator (Bab 11) menuju seluruh permukaan kerja meja. Dilanjutkan dengan instalasi Common Point Ground pada Bab 12.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Membeli matras silikon biru reparasi ponsel biasa (isolator!) dengan asumsi semua matras silikon bersifat anti-statik.</p>

  </details>


  <details>
  <summary><h3>B. Arsitektur Grounding: Common Point Ground dan Ground Stasiun Solder</h3></summary>
  <p><strong>Catatan:</strong> Merancang pengkabelan grounding meja kerja tunggal tanpa menimbulkan bahaya loop tanah atau arus bocor berbahaya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang pengkabelan grounding meja kerja tunggal tanpa menimbulkan bahaya loop tanah atau arus bocor berbahaya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Common Point Ground (CPG): blok konektor pusat tempat kabel matras meja, wrist strap, dan rak alat bertemu.</li>
    <li>Jalur dari CPG menuju Equipment Ground (PE / kawat kuning-hijau stopkontak listrik terverifikasi).</li>
    <li>Resistor pengaman 1 MΩ yang sering dipasang seri pada kabel grounding matras meja.</li>
    <li>Pentingnya memverifikasi terminal ground stopkontak benar-benar terhubung ke tanah (bukan mengambang/terbalik fasa).</li>
    <li>Rujukan: ANSI/ESD S6.1 (Grounding) dan ANSI/ESD S20.20.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Common Point Ground (CPG) menyatukan semua jalur pembuangan statik meja kerja ke satu baut referensi sebelum menuju ground listrik gedung (Equipment Ground).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Arsitektur Grounding: Common Point Ground dan Ground Stasiun Solder: Common Point Ground (CPG): blok konektor pusat tempat kabel matras meja, wrist strap, dan rak alat bertemu; Jalur dari CPG menuju Equipment Ground (PE / kawat kuning-hijau stopkontak listrik terverifikasi); Resistor pengaman 1 MΩ yang sering dipasang seri pada kabel grounding matras meja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada soket ganda CPG di depan meja, kabel matras meja terpasang ke terminal bawah dan gelang operator dicolokkan ke soket banana di sampingnya. Resistansi jalur CPG ke ground listrik (R_g) wajib diverifikasi rendah (umumnya <1 Ω untuk kabel langsung, atau ≈1 MΩ bila melalui resistor seri). Latihan: (1) Mengapa tidak boleh menancapkan kabel wrist strap ke pin fasa atau netral stopkontak? [Jawaban: bahaya sengatan listrik fatal]. (2) Alat sederhana apa yang dipakai memverifikasi grounding stopkontak sebelum instalasi? [Jawaban: socket/outlet polarity tester].</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya gunakan Equipment Ground gedung yang telah diuji kontinu; jangan mengandalkan pipa air plastik atau paku lantai sembarangan. Sumber: ANSI/ESD S6.1 (Grounding) dan ANSI/ESD S20.20.</p>

  <h4>Keterkaitan</h4>
  <p>Mewujudkan prinsip equipotential bonding Bab 10.D secara fisik di meja perakitan. Menuju perlindungan lantai, kursi, dan pakaian kerja di Bab 12.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Membangun dua titik ground terpisah yang berjauhan untuk stasiun solder dan matras meja.</p>

  </details>


  <details>
  <summary><h3>C. Perlindungan Pendukung: Kursi, Lantai Disipatif, dan Jas Lab ESD</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan meja kerja rumahan cukup memakai matras+gelang, dan kapan ruang produksi membutuhkan sistem lantai+jas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kapan meja kerja rumahan cukup memakai matras+gelang, dan kapan ruang produksi membutuhkan sistem lantai+jas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pakaian wol/poliester biasa dapat menghasilkan medan statik lokal >5.000 V meskipun operator memakai wrist strap.</li>
    <li>Jas lab (smock) ESD disipatif dengan rajutan benang karbon untuk menyelimuti pakaian luar operator.</li>
    <li>Roda kursi dan lantai disipatif (rentang resistansi ke ground <1 × 10⁹ Ω) untuk area perakitan bergerak.</li>
    <li>Kapan ruang bengkel kecil cukup mengandalkan wrist strap + matras ter-ground yang rapi.</li>
    <li>Rujukan: ANSI/ESD S20.20 pengendalian personel dan garmen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jas lab ESD meminimalkan efek medan listrik dari pakaian sintetis di lengan dan dada yang tidak dapat di-ground-kan oleh gelang pergelangan tangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Perlindungan Pendukung: Kursi, Lantai Disipatif, dan Jas Lab ESD: Pakaian wol/poliester biasa dapat menghasilkan medan statik lokal >5.000 V meskipun operator memakai wrist strap; Jas lab (smock) ESD disipatif dengan rajutan benang karbon untuk menyelimuti pakaian luar operator; Roda kursi dan lantai disipatif (rentang resistansi ke ground <1 × 10⁹ Ω) untuk area perakitan bergerak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika seorang teknisi memakai jaket bulu/sweater wol lalu memegang papan di dekat dadanya, medan elektrostatik jaket dapat menginduksi tegangan ke papan meski pergelangannya ter-ground. Jas ESD memutus medan tersebut. Latihan: (1) Mengapa tidak disarankan memakai jaket sintetis tebal di atas meja solder PCB? [Jawaban: sumber kuat muatan triboelektrik/induksi]. (2) Untuk bengkel 1 meja duduk, apa dua perangkat wajib paling minimum? [Jawaban: ESD wrist strap dan matras disipatif ter-ground].</p>

  <h4>Batas Cakupan</h4>
  <p>Keefektifan jas ESD menurun setelah pencucian berulang jika serat karbon rusak; uji berkala sesuai panduan pabrikan. Sumber: ANSI/ESD S20.20 pengendalian personel dan garmen.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi ekosistem EPA di sekeliling operator. Berlanjut ke peran ionizer untuk menetralkan isolator yang wajib ada di meja pada Bab 12.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira gelang ESD otomatis menetralkan muatan pada sweater poliester yang bergesekan.</p>

  </details>


  <details>
  <summary><h3>D. Ionisasi Udara untuk Benda Isolator yang Tidak Terhindarkan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip kerja ionizer meja (benchtop air ionizer) untuk menetralkan wadah plastik, pita Kapton, dan bodi LCD.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip kerja ionizer meja (benchtop air ionizer) untuk menetralkan wadah plastik, pita Kapton, dan bodi LCD.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ionizer membangkitkan ion positif (+) dan negatif (−) seimbang melalui pelepasan korona pada jarum tegangan tinggi.</li>
    <li>Aliran udara menarik ion menuju permukaan isolator sehingga muatan berlebih ternetralkan dalam beberapa detik.</li>
    <li>Parameter kunci: discharge/decay time (<2 s dari ±1.000 V ke ±100 V) dan offset voltage (keseimbangan <±35 V).</li>
    <li>Risiko penumpukan debu di ujung jarum korona yang mengganggu keseimbangan ion.</li>
    <li>Rujukan: ANSI/ESD STM3.1 pengujian ionisasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Grounding tidak bekerja pada bahan isolator. Air ionizer adalah satu-satunya cara aktif menetralkan muatan statik pada isolator esensial seperti bodi layar plastik, selotip, atau kaca sensor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Ionisasi Udara untuk Benda Isolator yang Tidak Terhindarkan: Ionizer membangkitkan ion positif (+) dan negatif (−) seimbang melalui pelepasan korona pada jarum tegangan tinggi; Aliran udara menarik ion menuju permukaan isolator sehingga muatan berlebih ternetralkan dalam beberapa detik; Parameter kunci: discharge/decay time (<2 s dari ±1.000 V ke ±100 V) dan offset voltage (keseimbangan <±35 V).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pita perekat Kapton yang ditarik dari gulungan bisa menimbulkan tegangan >3.000 V. Di depan aliran ionizer berimbang (decay time 1,5 s), muatan tersebut turun di bawah 100 V sebelum menempel pada PCB. Latihan: (1) Berapa batas offset tegangan keseimbangan ion yang lazim ditargetkan? [Jawaban: <±35 V]. (2) Mengapa jarum emiter ionizer harus dibersihkan berkala? [Jawaban: kerak debu menyebabkan ketidakseimbangan ion positif/negatif].</p>

  <h4>Batas Cakupan</h4>
  <p>Posisikan ionizer menghadap area kerja agar tidak terhalang monitor atau dudukan lampu meja. Sumber: ANSI/ESD STM3.1 pengujian ionisasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup celah proteksi yang tersisa setelah seluruh konduktor ter-ground di Bab 12.A–C. Menuju penataan alat tangan dan pemeriksaan kebocoran tip solder pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan pengering rambut biasa atau kipas meja untuk menggantikan ionizer.</p>

  </details>


  <details>
  <summary><h3>E. Tata Letak Meja Kerja Ergonomis dan Zona Simpan Aman ESD</h3></summary>
  <p><strong>Catatan:</strong> Merancang penempatan stasiun solder, rak komponen disipatif, fume extractor, dan zona bebas isolator di atas workbench 120×60 cm.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang penempatan stasiun solder, rak komponen disipatif, fume extractor, dan zona bebas isolator di atas workbench 120×60 cm.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian zona kerja: zona aktif solder (tengah), zona alat tangan (sisi tangan dominan), zona komponen ESDS (baki hitam ter-ground).</li>
    <li>Penempatan kabel stasiun solder dan power strip 3-kaki terverifikasi di belakang/bawah tepi meja agar tidak menyilang kabel gelang.</li>
    <li>Penetapan garis batas kuning/hitam 'ESD Protected Area' pada tepi depan meja atau lantai.</li>
    <li>Penyediaan ruang pendinginan PCB panas beralas disipatif tahan suhu tinggi.</li>
    <li>Rujukan: ANSI/ESD S20.20 tata kelola EPA dan praktik ergonomi perakitan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tata letak meja EPA yang baik meminimalkan jarak jangkauan ke alat panas sekaligus memisahkan total barang pribadi (botol minum, ponsel, bungkus makanan) keluar dari zona matras.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Tata Letak Meja Kerja Ergonomis dan Zona Simpan Aman ESD: Pembagian zona kerja: zona aktif solder (tengah), zona alat tangan (sisi tangan dominan), zona komponen ESDS (baki hitam ter-ground); Penempatan kabel stasiun solder dan power strip 3-kaki terverifikasi di belakang/bawah tepi meja agar tidak menyilang kabel gelang; Penetapan garis batas kuning/hitam 'ESD Protected Area' pada tepi depan meja atau lantai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada meja 120×60 cm dengan matras 90×60 cm, sisi 30 cm di tepi luar didedikasikan sebagai zona bebas ESD untuk buku catatan atau botol air, sementara ponsel tidak pernah diletakkan di atas matras komponen. Latihan: (1) Di sisi mana stasiun solder paling aman diletakkan untuk teknisi bertangan kanan? [Jawaban: sisi kanan belakang agar kabel besi solder tidak melintasi PCB/tangan kiri]. (2) Di mana posisi konektor CPG gelang paling nyaman? [Jawaban: tepi depan meja sisi tangan non-dominan].</p>

  <h4>Batas Cakupan</h4>
  <p>Jarak pemisahan minimum barang isolator non-esensial dari papan sensitif tetap ≥30 cm. Sumber: ANSI/ESD S20.20 tata kelola EPA dan praktik ergonomi perakitan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan komponen fisik EPA Bab 12.A–D menjadi tata letak nyata. Berlanjut ke audit perkakas tangan langsung di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh ponsel pintar atau kertas catatan kerja langsung di atas matras tepat di sebelah IC CMOS terbuka.</p>

  </details>


</details>


<details>
<summary><h2>Bab 13: Keamanan ESD pada Stasiun Solder, Pinset, dan Alat Bantu</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaudit peralatan langsung yang menyentuh kaki IC selama perakitan: resistansi ujung solder ke ground, kebocoran AC/DC pemanas, pinset disipatif, pompa timah, dan solder wick.</p>


  <details>
  <summary><h3>A. Verifikasi Resistansi Ujung Solder ke Ground dan Tegangan Bocor AC</h3></summary>
  <p><strong>Catatan:</strong> Mengukur apakah ujung besi solder yang menyentuh langsung pin IC benar-benar ter-ground tanpa kebocoran tegangan pemanas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur apakah ujung besi solder yang menyentuh langsung pin IC benar-benar ter-ground tanpa kebocoran tegangan pemanas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas standar resistansi tip-to-ground: biasanya <2 Ω (IPC J-STD-001 untuk solder besi listrik).</li>
    <li>Batas tegangan bocor ujung ke ground: <2 mV (RMS) agar tidak merusak gerbang CMOS tipis.</li>
    <li>Bahaya solder colok langsung 220 VAC murah tanpa kabel ground 3-kaki yang bisa membocorkan arus kapasitif puluhan volt.</li>
    <li>Langkah pengukuran memakai multimeter (mode Ω dan mode mV AC/DC terhadap pin ground).</li>
    <li>Rujukan: IPC J-STD-001 persyaratan perkakas solder terlindung ESD.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ujung solder yang aman untuk ESD wajib memiliki resistansi tip-to-ground <2 Ω dan tegangan bocor ke ground <2 mV sehingga tidak menginjeksi arus gangguan ke kaki semikonduktor sensitif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Verifikasi Resistansi Ujung Solder ke Ground dan Tegangan Bocor AC: Batas standar resistansi tip-to-ground: biasanya <2 Ω (IPC J-STD-001 untuk solder besi listrik); Batas tegangan bocor ujung ke ground: <2 mV (RMS) agar tidak merusak gerbang CMOS tipis; Bahaya solder colok langsung 220 VAC murah tanpa kabel ground 3-kaki yang bisa membocorkan arus kapasitif puluhan volt.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Solder tangan non-ESD murah terukur bocor 18 VAC ke ujung logamnya terhadap ground. Saat menyentuh kaki gate MOSFET bertoleransi maksimum ±15 V, ujung solder tersebut langsung menembus isolasi gerbang! Latihan: (1) Berapa batas standar tip-to-ground untuk stasiun solder? [Jawaban: <2 Ω]. (2) Kapan pengecekan kebocoran tegangan tip wajib dilakukan? [Jawaban: saat stasiun baru, habis mengganti elemen pemanas, atau sesuai jadwal QC].</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan pernah menghubungkan tip yang rusak bocor AC langsung ke ground tanpa memperbaiki elemen pemanasnya. Sumber: IPC J-STD-001 persyaratan perkakas solder terlindung ESD.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan stasiun solder Bab 5 dengan sistem grounding EPA Bab 12. Dilanjutkan dengan alat genggam seperti pinset dan penyedot timah di Bab 13.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai solder listrik 2-pin tanpa ground untuk memperbaiki papan IC digital sensitif.</p>

  </details>


  <details>
  <summary><h3>B. Pinset, Tang Potong, dan Wadah Komponen Aman ESD</h3></summary>
  <p><strong>Catatan:</strong> Memilih pinset logam atau ujung keramik/karbon-PEEK agar tidak menginduksi muatan maupun menyebabkan hubung singkat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih pinset logam atau ujung keramik/karbon-PEEK agar tidak menginduksi muatan maupun menyebabkan hubung singkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pinset baja tahan karat (stainless steel) bersifat konduktif: aman jika operator memakai wrist strap karena langsung ter-ground lewat tangan.</li>
    <li>Pinset berlapis karet/silikon isolator di gagang berisiko memutus penyamaan potensial ke ujung logam.</li>
    <li>Pinset ujung PEEK/keramik disipatif untuk memegang baterai koin atau rangkaian bertegangan tanpa korslet.</li>
    <li>Wadah komponen (parts bin) hitam konduktif/disipatif dibandingkan kotak obat plastik bening biasa.</li>
    <li>Rujukan: ANSI/ESD S20.20 pengelolaan perkakas tangan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Alat tangan logam yang digenggam operator ter-ground otomatis ikut ter-ground asalkan pegangannya tidak dilapisi isolator penuh yang memutus jalur listrik kulit ke logam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Pinset, Tang Potong, dan Wadah Komponen Aman ESD: Pinset baja tahan karat (stainless steel) bersifat konduktif: aman jika operator memakai wrist strap karena langsung ter-ground lewat tangan; Pinset berlapis karet/silikon isolator di gagang berisiko memutus penyamaan potensial ke ujung logam; Pinset ujung PEEK/keramik disipatif untuk memegang baterai koin atau rangkaian bertegangan tanpa korslet.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kotak bening akrilik biasa yang digeser-geser di atas meja dapat menyimpan ribuan volt. Ganti dengan baki disipatif hitam berlabel ESD untuk menempatkan IC sebelum disolder. Latihan: (1) Mengapa gagang tang berlapis karet tebal kadang memerlukan kehati-hatian ekstra? [Jawaban: ujung logamnya terisolasi dari tangan operator sehingga bisa jadi isolated conductor]. (2) Jenis pinset apa yang aman menyentuh dua kutub kapasitor bermuatan? [Jawaban: ujung keramik/non-konduktif].</p>

  <h4>Batas Cakupan</h4>
  <p>Selalu periksa ujung pinset dari sisa timah atau oksida agar tidak menggores solder mask PCB. Sumber: ANSI/ESD S20.20 pengelolaan perkakas tangan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi inventaris alat logam yang berinteraksi dengan papan setelah besi solder. Menuju evaluasi pompa timah (desoldering pump) dan hot air pada Bab 13.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh papan PCB aktif langsung di atas plastik bening wadah makanan saat merakit.</p>

  </details>


  <details>
  <summary><h3>C. Bahaya ESD pada Desoldering Pump (Penyedot Timah) dan Hot Air</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi lonjakan muatan statik akibat gesekan udara cepat dan piston plastik pada alat pelepasan komponen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi lonjakan muatan statik akibat gesekan udara cepat dan piston plastik pada alat pelepasan komponen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Desoldering pump plastik murah berpotensi menghasilkan tegangan gesekan piston >10.000 V tepat di dekat kaki IC.</li>
    <li>Penggunaan nozzle anti-statik/disipatif dan bodi aluminium ter-ground pada solder sucker profesional.</li>
    <li>Bahaya gesekan aliran udara panas kering pada stasiun hot-air rework murah yang tidak ter-ground.</li>
    <li>Prosedur pengosongan muatan dan inspeksi selang silikon konduktif pada pompa listrik.</li>
    <li>Rujukan: Praktik kontrol ESD pada meja rework IPC-7711/7721.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aliran udara kering berkecepatan tinggi maupun gerakan piston plastik di dalam tabung silinder adalah pembangkit muatan triboelektrik yang kuat tepat beberapa milimeter dari pin komponen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Bahaya ESD pada Desoldering Pump (Penyedot Timah) dan Hot Air: Desoldering pump plastik murah berpotensi menghasilkan tegangan gesekan piston >10.000 V tepat di dekat kaki IC; Penggunaan nozzle anti-statik/disipatif dan bodi aluminium ter-ground pada solder sucker profesional; Bahaya gesekan aliran udara panas kering pada stasiun hot-air rework murah yang tidak ter-ground.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengukuran di depan moncong pompa timah plastik non-ESD sering menembus beberapa kilovolt saat pelatuk dilepas. Pompa berujung PTFE/karbon disipatif menekan lonjakan ini ke batas aman. Latihan: (1) Apa pemicu tegangan tinggi pada desoldering pump biasa? [Jawaban: gesekan cepat piston dan aliran udara di tabung isolator]. (2) Bagaimana cara paling aman menyedot timah tanpa mengganti pompa di situasi darurat? [Jawaban: pakai solder wick/braid tembaga yang digenggam tangan ter-ground].</p>

  <h4>Batas Cakupan</h4>
  <p>Ujung solder wick harus digenggam bagian gulungannya atau dengan pinset ter-ground agar tidak panas dan tidak mengambang. Sumber: Praktik kontrol ESD pada meja rework IPC-7711/7721.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi audit alat rework setelah besi solder dan pinset. Berlanjut ke pemeriksaan keandalan solder wick dan sikat pembersih pada Bab 13.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira udara panas dari hot-air gun selalu bebas muatan karena suhunya tinggi.</p>

  </details>


  <details>
  <summary><h3>D. Audit Meja Kerja Lengkap Sebelum Sesi Perakitan Dimulai</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan checklist 5 menit sebelum menyalakan stasiun solder untuk memastikan seluruh ekosistem aman.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan checklist 5 menit sebelum menyalakan stasiun solder untuk memastikan seluruh ekosistem aman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1) Bersihkan benda isolator non-esensial (gelas plastik, tisu sintetis, tas vinil) ≥30 cm dari matras.</li>
    <li>2) Uji gelang ESD di tester harian (hasil PASS 750 kΩ–35 MΩ) dan pastikan kabel tercolok ke CPG.</li>
    <li>3) Cek suhu setelan tip (300–350 °C sesuai paduan) dan bersihkan dengan brass wool.</li>
    <li>4) Siapkan fume extractor (jarak 10–15 cm) dan pastikan dispenser IPA tertutup jauh dari panas.</li>
    <li>Rujukan: ANSI/ESD S20.20 checklist kepatuhan area EPA.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit pra-sesi mencegah 90% kesalahan dasar karena kegagalan grounding, salah setelan suhu, dan benda isolator nyasar di atas matras.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Audit Meja Kerja Lengkap Sebelum Sesi Perakitan Dimulai: 1) Bersihkan benda isolator non-esensial (gelas plastik, tisu sintetis, tas vinil) ≥30 cm dari matras; 2) Uji gelang ESD di tester harian (hasil PASS 750 kΩ–35 MΩ) dan pastikan kabel tercolok ke CPG; 3) Cek suhu setelan tip (300–350 °C sesuai paduan) dan bersihkan dengan brass wool.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu menit untuk menekan tombol ESD tester dan memindahkan botol minum plastik dari matras jauh lebih cepat daripada 3 jam melacak penyebab mikrokontroler mati mendadak setelah perakitan. Latihan: (1) Sebutkan 3 item wajib di atas matras sebelum menyolder papan CMOS [Jawaban: PCB, alat tangan aman ESD, wadah disipatif/kawat solder]. (2) Berapa jarak aman minimum benda isolator non-esensial dari ESDS? [Jawaban: ≥30 cm].</p>

  <h4>Batas Cakupan</h4>
  <p>Lakukan audit ulang setiap kali berganti jenis paduan (Sn-Pb vs SAC305) atau mengganti kabel wrist strap. Sumber: ANSI/ESD S20.20 checklist kepatuhan area EPA.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh materi Bab 10–13 ke dalam kebiasaan rutin harian. Berlanjut ke pendeteksian dan audit lanjutan ESD pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyalakan solder lalu mengerjakan papan mahal tanpa memeriksa kabel matras yang ternyata terlepas.</p>

  </details>


  <details>
  <summary><h3>E. Perawatan Kabel Ground, Konektor Banana, dan Deteksi Putus Intermiten</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi kerusakan kabel koil gelang atau kabel matras yang terlihat utuh di luar namun putus serabut di dalamnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi kerusakan kabel koil gelang atau kabel matras yang terlihat utuh di luar namun putus serabut di dalamnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik putus paling umum: pangkal tekukan tepat di belakang steker banana plug atau kancing snap 10 mm.</li>
    <li>Uji goyang (wiggle test) sambil membaca ohmmeter: lonjakan dari 1 MΩ ke OL menandakan kabel koil putus intermiten.</li>
    <li>Korosi atau kelonggaran pegas soket snap yang menaikkan resistansi kontak mendadak.</li>
    <li>Jadwal penggantian kabel koil murah secara proaktif sebelum gagal total di tengah proyek.</li>
    <li>Rujukan: ANSI/ESD TR53 prosedur inspeksi kabel grounding.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kegagalan kabel grounding ESD umumnya bersifat intermiten akibat kelelahan tekuk tembaga halus di dekat cetakan plastik konektor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Perawatan Kabel Ground, Konektor Banana, dan Deteksi Putus Intermiten: Titik putus paling umum: pangkal tekukan tepat di belakang steker banana plug atau kancing snap 10 mm; Uji goyang (wiggle test) sambil membaca ohmmeter: lonjakan dari 1 MΩ ke OL menandakan kabel koil putus intermiten; Korosi atau kelonggaran pegas soket snap yang menaikkan resistansi kontak mendadak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat kabel gelang diukur diam terbaca 1,02 MΩ (lulus), namun ketika ditekuk ringan di pangkal steker terbaca OL (>40 MΩ). Kabel semacam ini wajib langsung dipensiunkan. Latihan: (1) Apa arti hasil ukur yang berubah-ubah antara 1 MΩ dan OL saat kabel digoyangkan? [Jawaban: putus intermiten serabut dalam, segera ganti kabel]. (2) Bagian kabel mana yang paling cepat aus akibat tekukan harian? [Jawaban: pangkal konektor/strain relief].</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan menambal kabel gelang ESD dengan isolasi listrik biasa atau sambungan puntir tanpa verifikasi 1 MΩ. Sumber: ANSI/ESD TR53 prosedur inspeksi kabel grounding.</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam inspeksi perangkat keras ESD setelah stasiun solder, pinset, dan pompa timah di Bab 13.A–C. Berlanjut ke checklist pra-sesi dan audit berkala Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan tampilan luar jaket kabel yang mulus sebagai bukti kabel masih tersambung ke ground.</p>

  </details>


</details>


<details>
<summary><h2>Bab 14: Pengukuran, Dokumentasi, dan Pemeliharaan Sistem ESD</h2></summary>

<p><strong>Catatan:</strong> Bab ini melengkapi blok ESD dengan metode verifikasi berkala (sesuai ESD TR53), perawatan matras dari penumpukan fluks, serta pencatatan log kalibrasi untuk laboratorium dan lini kecil.</p>


  <details>
  <summary><h3>A. Mengukur Resistansi Point-to-Point (Rtt) dan Point-to-Ground (Rtg)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan prosedur uji Rtt (antar-dua titik di atas matras) dan Rtg (titik matras ke ground bersama).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan prosedur uji Rtt (antar-dua titik di atas matras) dan Rtg (titik matras ke ground bersama).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rtt (Resistance point-to-point): mengukur kerataan sifat disipatif permukaan matras (elektroda 2,27 kg berjarak 25 cm).</li>
    <li>Rtg (Resistance to ground): memverifikasi jalur utuh dari permukaan atas matras menuju CPG/ground.</li>
    <li>Penggunaan tegangan uji 10 V (untuk <10⁶ Ω) atau 100 V (untuk ≥10⁶ Ω) pada ohmmeter permukaan.</li>
    <li>Batas standar penerimaan matras kerja ANSI/ESD S20.20: Rtg <1 × 10⁹ Ω.</li>
    <li>Rujukan: Metode uji ANSI/ESD S4.1 dan ANSI/ESD TR53.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengukuran Rtt mengecek apakah seluruh permukaan matras masih disipatif, sedangkan Rtg mengecek apakah kabel/kancing grounding matras masih tersambung benar ke titik tanah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Mengukur Resistansi Point-to-Point (Rtt) dan Point-to-Ground (Rtg): Rtt (Resistance point-to-point): mengukur kerataan sifat disipatif permukaan matras (elektroda 2,27 kg berjarak 25 cm); Rtg (Resistance to ground): memverifikasi jalur utuh dari permukaan atas matras menuju CPG/ground; Penggunaan tegangan uji 10 V (untuk <10⁶ Ω) atau 100 V (untuk ≥10⁶ Ω) pada ohmmeter permukaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengukuran Rtt matras baru menunjukkan 2 × 10⁷ Ω (lulus), namun Rtg terbaca ∞ (terputus!). Ternyata kancing snap grounding berkarat dan terlepas dari jalur bawah matras. Latihan: (1) Jika batas Rtg <1 × 10⁹ Ω dan hasil ukur 5 × 10⁸ Ω, apakah lulus? [Jawaban: ya, lulus]. (2) Apa akibat pemakaian tegangan 100 V pada komponen PCB? [Jawaban: merusak IC — uji Rtt/Rtg hanya dilakukan pada matras kosong tanpa komponen].</p>

  <h4>Batas Cakupan</h4>
  <p>Multimeter genggam biasa (tegangan uji rendah ~0,5–3 V) tidak akurat untuk resistansi di atas 10–20 MΩ; gunakan megohmmeter ESD. Sumber: Metode uji ANSI/ESD S4.1 dan ANSI/ESD TR53.</p>

  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan batas kelas material Bab 12.A menjadi prosedur audit terukur. Dilanjutkan ke pembersihan matras dan pencegahan lapisan isolator di Bab 14.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengecek matras memakai mode buzzer continuity multimeter biasa lalu panik karena tidak berbunyi.</p>

  </details>


  <details>
  <summary><h3>B. Pembersihan dan Perawatan Matras ESD dari Residu Flux dan Minyak</h3></summary>
  <p><strong>Catatan:</strong> Menjaga sifat disipatif matras agar tidak tertutup lapisan isolator dari flux lengket, debu, atau pembersih berbasis silikon.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga sifat disipatif matras agar tidak tertutup lapisan isolator dari flux lengket, debu, atau pembersih berbasis silikon.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Larangan menggunakan pembersih kaca rumah tangga atau semprotan pengilap berbasis silikon pada matras.</li>
    <li>Pembersihan rutin memakai cairan ESD mat cleaner atau campuran air + sedikit detergen netral lembut.</li>
    <li>Pembersihan kerak flux bandel dengan sedikit IPA dan pengelapan tuntas.</li>
    <li>Kapan matras wajib diganti: permukaan terbakar/melepuh berat hingga lapisan bawah terbuka atau nilai Rtt melampaui 10⁹ Ω.</li>
    <li>Rujukan: Pedoman pemeliharaan ANSI/ESD TR53.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lapisan tipis silikon dari losion tangan atau pembersih rumah tangga membentuk film isolator transparan di atas matras disipatif yang membuat matras kehilangan fungsi pembuangan muatan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Pembersihan dan Perawatan Matras ESD dari Residu Flux dan Minyak: Larangan menggunakan pembersih kaca rumah tangga atau semprotan pengilap berbasis silikon pada matras; Pembersihan rutin memakai cairan ESD mat cleaner atau campuran air + sedikit detergen netral lembut; Pembersihan kerak flux bandel dengan sedikit IPA dan pengelapan tuntas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah 6 bulan dibersihkan dengan semprotan pembersih furnitur, nilai Rtt matras naik dari 10⁷ Ω menjadi >10¹¹ Ω (berubah menjadi isolator!). Latihan: (1) Mengapa losion tangan berbahan silikon dilarang di area solder? [Jawaban: meninggalkan film isolator dan merusak pembasahan solder/adhesi coating]. (2) Apa dampak utama membiarkan tumpahan flux mengering di matras? [Jawaban: menangkap debu dan mengisolasi area kontak PCB].</p>

  <h4>Batas Cakupan</h4>
  <p>Selalu uji ulang Rtt dan Rtg setelah mengganti bahan pembersih atau membersihkan noda berat. Sumber: Pedoman pemeliharaan ANSI/ESD TR53.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan perawatan permukaan Bab 12.A dengan kontaminan kimia Bab 8. Berlanjut ke pencatatan dan audit tahunan ESD pada Bab 14.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggosok matras silikon/karet disipatif memakai cairan tinner kuat yang mengikis lapisan atasnya.</p>

  </details>


  <details>
  <summary><h3>C. Pengaruh Kelembapan Udara (RH) terhadap Risiko ESD</h3></summary>
  <p><strong>Catatan:</strong> Memantau kelembapan relatif ruangan sebagai lapisan pertahanan pasif dan mengetahui batas aman ruang solder.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memantau kelembapan relatif ruangan sebagai lapisan pertahanan pasif dan mengetahui batas aman ruang solder.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang ideal kenyamanan dan proteksi ESD: 40%–60% RH.</li>
    <li>Di bawah 30% RH (ruang AC sangat dingin/musim kering), muatan triboelektrik melonjak tajam hingga belasan kilovolt.</li>
    <li>Di atas 70% RH, muatan statik turun tetapi risiko korosi komponen, oksidasi pad, dan ECM/dendrit (Bab 9.C) meningkat!</li>
    <li>Pencatatan thermo-hygrometer harian di meja kerja utama.</li>
    <li>Rujukan: ANSI/ESD S20.20 panduan faktor lingkungan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelembapan relatif (RH) merupakan keseimbangan antara dua risiko: terlalu kering memicu ESD ekstrem, sedangkan terlalu lembap memicu korosi dan migrasi elektrokimia PCB.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Pengaruh Kelembapan Udara (RH) terhadap Risiko ESD: Rentang ideal kenyamanan dan proteksi ESD: 40%–60% RH; Di bawah 30% RH (ruang AC sangat dingin/musim kering), muatan triboelektrik melonjak tajam hingga belasan kilovolt; Di atas 70% RH, muatan statik turun tetapi risiko korosi komponen, oksidasi pad, dan ECM/dendrit (Bab 9.C) meningkat!.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di ruangan ber-AC pada suhu 20 °C tanpa pengatur lembap, kelembapan bisa turun di bawah 30% RH sehingga berjalan melintasi lantai vinil langsung menumpuk >5.000 V di tubuh. Latihan: (1) Rentang RH ideal yang menyeimbangkan ESD dan pencegahan korosi [Jawaban: 40%–60% RH]. (2) Risiko kimia apa yang meningkat bila ruangan dibiarkan >70% RH? [Jawaban: korosi, penyerapan air komponen MSD, dan dendrit flux].</p>

  <h4>Batas Cakupan</h4>
  <p>Kelembapan tidak pernah menggantikan kewajiban grounding wrist strap dan matras. Sumber: ANSI/ESD S20.20 panduan faktor lingkungan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan faktor lingkungan Bab 10.A dengan pemeliharaan ruangan di Bab 14. Menuju dokumentasi dan pelacakan uji di Bab 14.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mematikan gelang ESD saat musim hujan karena menganggap udara lembap sudah pasti aman.</p>

  </details>


  <details>
  <summary><h3>D. Sistem Log Kalibrasi dan Kepatuhan Sederhana untuk Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Menyusun buku catatan ringkas berisi hasil uji suhu tip, tester gelang ESD, dan pemeriksaan Rtg matras.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun buku catatan ringkas berisi hasil uji suhu tip, tester gelang ESD, dan pemeriksaan Rtg matras.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom wajib log: Tanggal, ID Meja/Stasiun, Uji Wrist Strap (Pass/Fail/MΩ), Suhu Tip (Set vs Aktual), Inisial Operator.</li>
    <li>Identifikasi alat tidak lulus (tag merah / karantina segera) agar tidak terpakai oleh teknisi shift berikutnya.</li>
    <li>Tinjauan bulanan tren penurunan kinerja kabel gelang atau drift suhu pemanas.</li>
    <li>Kesesuaian format sederhana dengan prinsip keterlacakan audit ANSI/ESD S20.20.</li>
    <li>Rujukan: ANSI/ESD S20.20 persyaratan catatan kepatuhan dan TR53.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dokumentasi berkala mengubah proteksi ESD dan kalibrasi suhu dari sekadar kepercayaan lisan menjadi data objektif yang dapat ditelusuri saat terjadi cacat produksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Sistem Log Kalibrasi dan Kepatuhan Sederhana untuk Bengkel: Kolom wajib log: Tanggal, ID Meja/Stasiun, Uji Wrist Strap (Pass/Fail/MΩ), Suhu Tip (Set vs Aktual), Inisial Operator; Identifikasi alat tidak lulus (tag merah / karantina segera) agar tidak terpakai oleh teknisi shift berikutnya; Tinjauan bulanan tren penurunan kinerja kabel gelang atau drift suhu pemanas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam satu lembar log meja A, tercatat bahwa dalam 3 hari berturut-turut suhu tip aktual turun dari 340 °C ke 318 °C dan gelang cadangan #2 mengalami High Fail. Tim segera mengganti kabel dan elemen pemanas sebelum menghasilkan satu batch PCB dingin. Latihan: (1) Sebutkan 4 parameter minimum yang dicatat pada log meja solder harian [Jawaban: tanggal, status uji wrist strap, suhu set vs ukur, inisial operator]. (2) Apa tindakan pertama bila kabel gelang gagal uji? [Jawaban: beri label rusak/pisahkan dari meja dan ganti baru].</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk hobi pribadi cukup cek visual/tester ringkas; untuk pesanan industri simpan catatan minimal 1 tahun. Sumber: ANSI/ESD S20.20 persyaratan catatan kepatuhan dan TR53.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok ESD (Bab 10–14) dengan praktik dokumentasi audit yang ringan namun efektif. Transisi ke pengenalan cacat sambungan dan inspeksi IPC-A-610J di Bab 15–16.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan kabel gelang gagal uji tetap tergantung di meja kerja bersama kabel yang bagus.</p>

  </details>


  <details>
  <summary><h3>E. Pola Pelatihan Singkat Operator dan Budaya Disiplin ESD</h3></summary>
  <p><strong>Catatan:</strong> Menyusun materi pengenalan 15 menit agar setiap asisten atau teknisi baru memahami alasan nyata di balik suhu 300–350 °C dan gelang 1 MΩ.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun materi pengenalan 15 menit agar setiap asisten atau teknisi baru memahami alasan nyata di balik suhu 300–350 °C dan gelang 1 MΩ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa aturan ESD gagal bila hanya ditulis sebagai larangan tanpa menunjukkan angka energi/ambang rusak IC (100–500 V).</li>
    <li>Demonstrasi praktis sederhana: mengukur tegangan statik tubuh saat memakai gelang vs melepas gelang.</li>
    <li>Peninjauan ulang aturan dasar saat pergantian musim kering atau masuknya staf/mahasiswa baru.</li>
    <li>Pengingat visual ringkas di dinding depan meja (poster 1 halaman uji gelang & suhu paduan).</li>
    <li>Rujukan: ANSI/ESD S20.20 klausul pelatihan personel (ESD Training Plan).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pelatihan ESD efektif menekankan hubungan langsung antara kebiasaan kecil (memakai gelang di kulit, tidak menaruh plastik di matras) dan pencegahan cacat laten yang merugikan pelanggan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Pola Pelatihan Singkat Operator dan Budaya Disiplin ESD: Mengapa aturan ESD gagal bila hanya ditulis sebagai larangan tanpa menunjukkan angka energi/ambang rusak IC (100–500 V); Demonstrasi praktis sederhana: mengukur tegangan statik tubuh saat memakai gelang vs melepas gelang; Peninjauan ulang aturan dasar saat pergantian musim kering atau masuknya staf/mahasiswa baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat operator baru melihat langsung bahwa berjalan 3 langkah di lantai ubin kering dapat menaikkan tegangan tubuh melampaui 2.000 V lalu turun ke <10 V begitu menyentuh gelang, tingkat kepatuhan naik drastis. Latihan: (1) Sebutkan 3 poin wajib dalam briefing 5 menit bagi teknisi magang baru [Jawaban: cara pakai/uji gelang 1 MΩ, larangan isolator di matras, suhu aman paduan & fume extractor]. (2) Seberapa sering pelatihan penyegaran ESD lazim diulang pada lini industri? [Jawaban: minimal tahunan].</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk bengkel mandiri 1 orang, budaya disiplin dibangun melalui checklist pra-sesi visual. Sumber: ANSI/ESD S20.20 klausul pelatihan personel (ESD Training Plan).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok ESD dengan memastikan manusia sebagai pengguna sistem menjalankan prosedur Bab 10–14 secara konsisten. Menyiapkan transisi menuju diagnosis cacat solder di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap teknisi senior berpengalaman sudah kebal dari kesalahan lupa memasang gelang ESD.</p>

  </details>


</details>


<details>
<summary><h2>Bab 15: Cacat Sambungan Solder: Diagnosis, Penyebab, dan Perbaikan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membongkar 10+ mode cacat sambungan solder paling sering di perakitan tangan (cold joint, bridging, non-wetting, tombstoning, dll.) berdasarkan akar masalah panas, timah, dan flux.</p>


  <details>
  <summary><h3>A. Cold Joint, Disturbed Joint, dan Sambungan Berlubang (Pinhole)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan akar masalah panas kurang, guncangan mekanis saat pembekuan, serta uap air/gas terjebak pada lubang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan akar masalah panas kurang, guncangan mekanis saat pembekuan, serta uap air/gas terjebak pada lubang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cold joint: panas tidak cukup untuk melelehkan pad+kaki merata; bentuk kusam kasar dengan sudut kontak ≥90°.</li>
    <li>Disturbed joint: pergeseran kaki saat berada di daerah pasta (khususnya Sn60Pb40 pada 183–190 °C); muncul garis retak mikro.</li>
    <li>Pinhole/blowhole: rongga akibat uap air terjebak di dinding via PCB atau kontaminasi lubang.</li>
    <li>Perbaikan tepat: tambah sedikit flux segar, panaskan kembali hingga mengalir penuh (reflow lokal), tahan diam hingga beku.</li>
    <li>Rujukan: IPC-A-610J klasifikasi cacat sambungan dan JLCPCB Guide (2026).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cold joint menandakan kegagalan ikatan metalurgi akibat panas kurang/waktu terlalu singkat, sedangkan disturbed joint akibat gerakan mekanis saat solder sedang membeku.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Cold Joint, Disturbed Joint, dan Sambungan Berlubang (Pinhole): Cold joint: panas tidak cukup untuk melelehkan pad+kaki merata; bentuk kusam kasar dengan sudut kontak ≥90°; Disturbed joint: pergeseran kaki saat berada di daerah pasta (khususnya Sn60Pb40 pada 183–190 °C); muncul garis retak mikro; Pinhole/blowhole: rongga akibat uap air terjebak di dinding via PCB atau kontaminasi lubang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Sn60Pb40, menggoyang kaki kapasitor saat suhu meluncur dari 190 °C ke 183 °C mematahkan kristal yang baru terbentuk. Pada SAC305, tampilan agak buram merata namun sudut kontak <90° adalah normal, BUKAN cold joint! Latihan: (1) Apa pembeda visual utama sambungan SAC305 sehat vs cold joint? [Jawaban: sudut pembasahan <90° dan fillet cekung kontinu vs menggumpal ≥90°]. (2) Langkah pertama sebelum memanaskan ulang cold joint? [Jawaban: beri flux segar].</p>

  <h4>Batas Cakupan</h4>
  <p>Pada pinhole berulang di satu batch PCB, akar masalahnya sering kelembapan substrat PCB yang perlu pemanggangan ringan. Sumber: IPC-A-610J klasifikasi cacat sambungan dan JLCPCB Guide (2026).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan pemahaman diagram fasa Bab 2 dan dwell time Bab 5 ke diagnosis kerusakan visual. Berlanjut ke cacat jembatan timah (bridging) dan kelebihan solder di Bab 15.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambah timah baru terus-menerus di atas cold joint tanpa memanaskan pad dasarnya.</p>

  </details>


  <details>
  <summary><h3>B. Solder Bridging, Icicle, dan Kelebihan Timah (Excess Solder)</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi penyebab hubung singkat antar-pin halus serta teknik cepat menarik kelebihan timah tanpa merusak pad.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyebab hubung singkat antar-pin halus serta teknik cepat menarik kelebihan timah tanpa merusak pad.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bridging: hubung singkat timah di antara dua kaki berdekatan (pitch 0,5–0,65 mm) akibat kelebihan volume atau habisnya flux.</li>
    <li>Icicle/spike: ujung runcing seperti duri akibat tip diangkat lurus terlalu lambat saat flux sudah mengering.</li>
    <li>Excess solder: fillet cembung menggembung sehingga menyembunyikan kaki komponen dan sulit diverifikasi pembasahannya.</li>
    <li>Perbaikan: oleskan gel flux ROL0 baru lalu tarik menggunakan tip bevel/knife bersih atau serap dengan solder wick.</li>
    <li>Rujukan: IPC-A-610J kriteria bridging dan kelebihan solder.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Solder bridging adalah jembatan logam tak diinginkan yang menghubungkan dua konduktor berlainan sehingga menimbulkan hubung singkat (defect pada semua kelas IPC).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Solder Bridging, Icicle, dan Kelebihan Timah (Excess Solder): Bridging: hubung singkat timah di antara dua kaki berdekatan (pitch 0,5–0,65 mm) akibat kelebihan volume atau habisnya flux; Icicle/spike: ujung runcing seperti duri akibat tip diangkat lurus terlalu lambat saat flux sudah mengering; Excess solder: fillet cembung menggembung sehingga menyembunyikan kaki komponen dan sulit diverifikasi pembasahannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika kawat diameter 1,0 mm diumpankan 3 mm ke kaki IC pitch 0,5 mm, volume timah ≈2,36 mm³ jauh melebihi kapasitas pad (≈0,1–0,2 mm³) sehingga pasti menjembatani kaki tetangga. Latihan: (1) Mengapa menambahkan flux segar sering menghilangkan bridging hanya dengan satu usapan tip? [Jawaban: flux menurunkan tegangan permukaan sehingga timah terbelah dan tertarik ke tiap pad]. (2) Berapa diameter kawat yang lebih aman untuk IC pitch 0,5 mm? [Jawaban: 0,3–0,5 mm].</p>

  <h4>Batas Cakupan</h4>
  <p>Bridging selalu berstatus Defect pada Kelas 1, 2, dan 3 IPC-A-610J dan wajib diperbaiki sebelum uji daya. Sumber: IPC-A-610J kriteria bridging dan kelebihan solder.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan ukuran kawat (Bab 2.E) dan aktivitas flux (Bab 7) dengan cacat hubung singkat. Menuju cacat non-wetting, de-wetting, dan kekurangan timah pada Bab 15.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba memotong jembatan solder antar-pin halus dengan ujung pisau cutter.</p>

  </details>


  <details>
  <summary><h3>C. Non-Wetting, De-Wetting, dan Solder Insufficient</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis kegagalan adhesi logam dasar akibat oksidasi berat, kontaminasi minyak, atau kurangnya jumlah logam pengisi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendiagnosis kegagalan adhesi logam dasar akibat oksidasi berat, kontaminasi minyak, atau kurangnya jumlah logam pengisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Non-wetting: solder cair sama sekali tidak menempel pada sebagian atau seluruh pad tembaga (sudut kontak ≥90°).</li>
    <li>De-wetting: solder sempat membasahi namun kemudian menarik diri meninggalkan lapisan tipis berkabut dengan gumpalan bulat.</li>
    <li>Insufficient solder: kaki komponen tampak kering/tipis dan tidak membentuk meniskus pengikat mekanis memadai.</li>
    <li>Penyebab umum: sidik jari berminyak, pad lama teroksidasi, flux kurang aktif, atau suhu ujung terlalu rendah.</li>
    <li>Rujukan: IPC-A-610J kriteria pembasahan dan 7PCB.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada non-wetting permukaan logam dasar masih terlihat telanjang atau teroksidasi; pada de-wetting permukaan tertutup film timah sangat tipis namun logam cair mundur membentuk bola-bola terpisah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Non-Wetting, De-Wetting, dan Solder Insufficient: Non-wetting: solder cair sama sekali tidak menempel pada sebagian atau seluruh pad tembaga (sudut kontak ≥90°); De-wetting: solder sempat membasahi namun kemudian menarik diri meninggalkan lapisan tipis berkabut dengan gumpalan bulat; Insufficient solder: kaki komponen tampak kering/tipis dan tidak membentuk meniskus pengikat mekanis memadai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pad tembaga yang tersentuh jari berminyak, sudut kontak dapat melonjak melampaui 110° sehingga timah meluncur menuju kaki komponen saja. Pembersihan IPA + olesan flux RMA segar memulihkan pembasahan normal. Latihan: (1) Apa perbedaan visual utama antara non-wetting dan de-wetting? [Jawaban: non-wetting memperlihatkan logam dasar terbuka, de-wetting menyisakan lapisan tipis solder yang ditarik balik]. (2) Bagaimana cara menangani pad ENIG yang tetap non-wetting meski sudah diberi flux kuat? [Jawaban: curigai cacat pabrik black pad].</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan menggosok pad dengan penghapus karet kasar berbahan abrasif berat hingga lapisan pelindung HASL/ENIG hilang. Sumber: IPC-A-610J kriteria pembasahan dan 7PCB.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambungkan teori sudut pembasahan Bab 1.B langsung ke kasus penolakan solder di meja kerja. Berlanjut ke cacat komponen chip (tombstoning & shift) di Bab 15.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menutupi pad non-wetting dengan gumpalan timah yang lebih besar agar tampak penuh dari atas.</p>

  </details>


  <details>
  <summary><h3>D. Tombstoning, Pergeseran Komponen, dan Retak Keramik MLCC</h3></summary>
  <p><strong>Catatan:</strong> Mencegah komponen SMD kecil berdiri satu kaki maupun retak mikro pada kapasitor keramik akibat kejut termal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah komponen SMD kecil berdiri satu kaki maupun retak mikro pada kapasitor keramik akibat kejut termal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tombstoning (efek Manhattan): salah satu pad mencair lebih dulu sehingga tarikan tegangan permukaan menegakkan chip.</li>
    <li>Pada penyolderan tangan: memanaskan kedua sisi bergantian atau menahan pin dengan pinset hingga pad pertama beku rapi.</li>
    <li>Thermal shock crack pada MLCC: menempelkan ujung solder 350 °C langsung ke bodi keramik kapasitor (bukan pad).</li>
    <li>Risiko hubung singkat tersembunyi akibat retak 45° internal pada MLCC beberapa hari setelah dinyalakan.</li>
    <li>Rujukan: IPC-A-610J dan panduan penanganan kapasitor keramik MLCC.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitor keramik berlapis (MLCC) bersifat sangat getas terhadap perubahan suhu mendadak; kontak langsung ujung besi solder ke badan keramik dapat memicu retak mikro internal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Tombstoning, Pergeseran Komponen, dan Retak Keramik MLCC: Tombstoning (efek Manhattan): salah satu pad mencair lebih dulu sehingga tarikan tegangan permukaan menegakkan chip; Pada penyolderan tangan: memanaskan kedua sisi bergantian atau menahan pin dengan pinset hingga pad pertama beku rapi; Thermal shock crack pada MLCC: menempelkan ujung solder 350 °C langsung ke bodi keramik kapasitor (bukan pad).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menyolder resistor 0603 dengan tangan, beri sedikit timah di satu pad terlebih dahulu (tack one side), letakkan dan ratakan resistor dengan pinset, lalu solder pad kedua. Jangan menyentuh bagian keramik putih/cokelat MLCC dengan tip panas. Latihan: (1) Di mana titik kontak tip solder yang benar saat menyolder MLCC? [Jawaban: pada pad tembaga PCB dan ujung terminasi logam, bukan bodi keramik]. (2) Bagaimana cara mencegah resistor chip berdiri miring saat solder tangan? [Jawaban: tacking satu pad terlebih dahulu sambil ditekan rata pinset].</p>

  <h4>Batas Cakupan</h4>
  <p>MLCC berukuran besar (1206, 1210) jauh lebih rentan thermal shock daripada ukuran kecil (0402). Sumber: IPC-A-610J dan panduan penanganan kapasitor keramik MLCC.</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam sensitivitas termal komponen terhadap panas lokal Bab 5. Menuju cacat bola timah (solder ball) dan kerusakan kosmetik solder mask di Bab 15.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengungkit komponen SMD dengan ujung tip panas untuk menggesernya ke posisi tengah.</p>

  </details>


  <details>
  <summary><h3>E. Solder Balling, Flux Spatter, dan Kerusakan Mekanis Solder Mask</h3></summary>
  <p><strong>Catatan:</strong> Menangani percikan bola timah mikro yang berkeliaran di antara kaki IC serta mencegah goresan pada lapisan pelindung hijau.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani percikan bola timah mikro yang berkeliaran di antara kaki IC serta mencegah goresan pada lapisan pelindung hijau.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Solder ball: bola logam kecil lepas yang dapat bergerak bebas dan memicu hubung singkat bila bergetar.</li>
    <li>Penyebab percikan (spatter): fluks inti kawat meletup karena pemanasan terlalu cepat atau lembap di atas 350 °C.</li>
    <li>Bahaya solder ball menempel di dekat kaki QFP/SOIC tanpa tersapu saat pembersihan.</li>
    <li>Inspeksi akhir menggunakan sikat ESD lembut dan pembesar untuk memastikan tidak ada bola timah tertinggal.</li>
    <li>Rujukan: IPC-A-610J kriteria benda asing konduktif (FOD) dan solder ball.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bola timah lepas (loose solder ball) termasuk kontaminan benda asing konduktif yang dapat menyebabkan kegagalan pendek listrik sewaktu-waktu akibat getaran mekanis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Solder Balling, Flux Spatter, dan Kerusakan Mekanis Solder Mask: Solder ball: bola logam kecil lepas yang dapat bergerak bebas dan memicu hubung singkat bila bergetar; Penyebab percikan (spatter): fluks inti kawat meletup karena pemanasan terlalu cepat atau lembap di atas 350 °C; Bahaya solder ball menempel di dekat kaki QFP/SOIC tanpa tersapu saat pembersihan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat ujung tip 380 °C langsung menyentuh kawat solder berinti flux tinggi, uap pelarut mengembang mendadak dan melontarkan puluhan bola timah berdiameter 0,1–0,3 mm ke seluruh PCB. Latihan: (1) Bagaimana cara menekan percikan spatter kawat solder? [Jawaban: turunkan suhu ujung ke rentang 300–350 °C dan umpankan kawat ke pad, bukan langsung meledakkannya di tip]. (2) Apakah solder ball lepas di atas papan boleh dibiarkan? [Jawaban: tidak, harus dibersihkan seluruhnya].</p>

  <h4>Batas Cakupan</h4>
  <p>Papan yang akan dikirim atau diuji tegangan tinggi wajib bebas dari semua serpihan logam lepas. Sumber: IPC-A-610J kriteria benda asing konduktif (FOD) dan solder ball.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dengan pencegahan cacat sampingan sebelum memasuki standar inspeksi Bab 16. Berlanjut ke kriteria penerimaan resmi IPC-A-610J Kelas 1, 2, dan 3 pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan bola timah kecil yang menempel di permukaan hijau solder mask dekat jalur daya.</p>

  </details>


</details>


<details>
<summary><h2>Bab 16: Standar Inspeksi Visual dan Kriteria IPC-A-610J</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan kerangka inspeksi kualitas profesional mengacu pada IPC-A-610J (Maret 2024): klasifikasi Kelas 1/2/3, penghapusan kategori Target, perbesaran lensa, serta daftar periksa verifikasi.</p>


  <details>
  <summary><h3>A. Klasifikasi Produk IPC-A-610J: Kelas 1, Kelas 2, dan Kelas 3</h3></summary>
  <p><strong>Catatan:</strong> Memilih tingkat keketatan standar inspeksi sesuai risiko kegagalan produk akhir (mainan, industri, hingga keselamatan kritis).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih tingkat keketatan standar inspeksi sesuai risiko kegagalan produk akhir (mainan, industri, hingga keselamatan kritis).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelas 1 (General Electronic): fungsi utama menjadi syarat; cacat kosmetik umumnya dapat diterima.</li>
    <li>Kelas 2 (Dedicated Service): umur pakai panjang, gangguan sesekali masih bisa ditoleransi (default peralatan industri umum).</li>
    <li>Kelas 3 (High Reliability): operasi kontinu kritis tanpa toleransi kegagalan (kontrol keselamatan, medis, alat uji semikonduktor).</li>
    <li>Perubahan utama Rev J (Maret 2024): penghapusan kategori 'Target' menjadi hanya Acceptable, Process Indicator, dan Defect.</li>
    <li>Rujukan: IPC-A-610J (Maret 2024) panduan inspeksi Kelas 3 (PCBCart, 2026).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>IPC-A-610J (revisi Maret 2024) mengelompokkan hasil inspeksi sambungan solder ke dalam 3 status keputusan: Acceptable (lulus), Process Indicator (perlu dipantau), dan Defect (ditolak/wajib rework).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Klasifikasi Produk IPC-A-610J: Kelas 1, Kelas 2, dan Kelas 3: Kelas 1 (General Electronic): fungsi utama menjadi syarat; cacat kosmetik umumnya dapat diterima; Kelas 2 (Dedicated Service): umur pakai panjang, gangguan sesekali masih bisa ditoleransi (default peralatan industri umum); Kelas 3 (High Reliability): operasi kontinu kritis tanpa toleransi kegagalan (kontrol keselamatan, medis, alat uji semikonduktor).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Residu no-clean tipis yang sedikit menutupi ujung fillet chip dapat diterima secara kosmetik pada Kelas 2, namun pada Kelas 3 dianggap tidak dapat diverifikasi sehingga berstatus ditolak sampai dibersihkan. Latihan: (1) Revisi IPC-A-610J menghapus satu kategori lama — kategori apa? [Jawaban: Target]. (2) Produk monitor medis non-implan kritis masuk kategori Kelas berapa? [Jawaban: Kelas 3].</p>

  <h4>Batas Cakupan</h4>
  <p>Angka persentase batas toleransi dimensi spesifik selalu wajib diverifikasi langsung dari tabel revisi IPC-A-610J yang berlaku pada kontrak. Sumber: IPC-A-610J (Maret 2024) panduan inspeksi Kelas 3 (PCBCart, 2026).</p>

  <h4>Keterkaitan</h4>
  <p>Mengorganisasikan semua temuan cacat Bab 15 ke dalam sistem standar industri resmi. Dilanjutkan dengan prosedur inspeksi through-hole dan gull-wing pada Bab 16.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan standar Kelas 3 untuk mainan LED murah (pemborosan biaya) atau Kelas 1 untuk papan kontrol lift (berbahaya).</p>

  </details>


  <details>
  <summary><h3>B. Kriteria Inspeksi Through-Hole: Pengisian Vertikal dan Wicking</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi pembasahan 360°, tinggi naik solder (vertical fill), dan wicking pada kaki komponen lubang tembus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi pembasahan 360°, tinggi naik solder (vertical fill), dan wicking pada kaki komponen lubang tembus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembasahan melingkar (circumferential wetting) di sekeliling kaki dan pad pada kedua sisi papan.</li>
    <li>Pengisian vertikal barrel (vertical hole fill): Kelas 3 menuntut persentase pengisian minimum jauh lebih tinggi dibanding Kelas 2.</li>
    <li>Bukti wicking: solder harus tampak merambat naik membasahi kaki komponen di sisi sekunder, bukan hanya mengisi lubang.</li>
    <li>Larangan memotong kaki komponen terlalu pendek hingga memotong puncak fillet solder.</li>
    <li>Rujukan: IPC-A-610J Rev J kriteria vertical hole fill dan wicking.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Wicking adalah naiknya solder cair ke atas permukaan kaki komponen melalui gaya kapiler yang membuktikan ikatan metalurgi aktif antara timah dan logam kaki.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Kriteria Inspeksi Through-Hole: Pengisian Vertikal dan Wicking: Pembasahan melingkar (circumferential wetting) di sekeliling kaki dan pad pada kedua sisi papan; Pengisian vertikal barrel (vertical hole fill): Kelas 3 menuntut persentase pengisian minimum jauh lebih tinggi dibanding Kelas 2; Bukti wicking: solder harus tampak merambat naik membasahi kaki komponen di sisi sekunder, bukan hanya mengisi lubang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada lubang through-hole PCB setebal 1,6 mm, jika sisi atas hanya terlihat lubang penuh tapi timah tidak menempel ke kaki logam (celah gelap melingkar), sambungan tersebut gagal pembasahan meskipun tampak terisi penuh. Latihan: (1) Kapan sebaiknya kaki komponen through-hole dipotong: sebelum atau sesudah disolder? [Jawaban: umumnya sebelum atau setelah solder tanpa menekan fillet, dan tidak boleh memotong puncak fillet/meretakkan sambungan]. (2) Apa arti sudut pembasahan <90° pada tepi pad through-hole? [Jawaban: pembasahan baik sesuai standar IPC].</p>

  <h4>Batas Cakupan</h4>
  <p>Selalu periksa kedua sisi papan (primary dan secondary side) untuk konektor beban mekanis. Sumber: IPC-A-610J Rev J kriteria vertical hole fill dan wicking.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan klasifikasi Kelas 2 vs Kelas 3 Bab 16.A ke sambungan through-hole nyata. Berlanjut ke inspeksi SMD chip dan gull-wing di Bab 16.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyolder kaki konektor dari satu sisi saja sampai menggunung tanpa membiarkan panas cukup menarik timah menembus ke sisi atas.</p>

  </details>


  <details>
  <summary><h3>C. Kriteria Inspeksi SMD: Chip 0402–1206 dan Kaki Gull-Wing (QFP/SOP)</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa heel/toe fillet, pergeseran samping (side overhang), serta batas kecacatan visual pada paket kaki halus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa heel/toe fillet, pergeseran samping (side overhang), serta batas kecacatan visual pada paket kaki halus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen chip (resistor/MLCC): fillet jelas di kedua terminasi; pergeseran samping dan ujung mengikuti tabel Kelas 2/3.</li>
    <li>Kaki gull-wing (QFP/SOP): heel fillet dan toe fillet wajib terbasahi penuh selebar kaki.</li>
    <li>Toleransi offset kaki-ke-pad pada Kelas 3 lebih ketat dibanding Kelas 2.</li>
    <li>Peringatan khusus paket BGA/QFN: bola solder tersembunyi di bawah bodi memerlukan 3D AOI / X-ray, bukan sekadar mata telanjang.</li>
    <li>Rujukan: IPC-A-610J panduan Kelas 3 (PCBCart, 2026).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Heel fillet (bagian tumit tekukan belakang kaki gull-wing) menahan porsi terbesar beban tegangan mekanis dan siklus termal pada paket IC QFP/SOP.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Kriteria Inspeksi SMD: Chip 0402–1206 dan Kaki Gull-Wing (QFP/SOP): Komponen chip (resistor/MLCC): fillet jelas di kedua terminasi; pergeseran samping dan ujung mengikuti tabel Kelas 2/3; Kaki gull-wing (QFP/SOP): heel fillet dan toe fillet wajib terbasahi penuh selebar kaki; Toleransi offset kaki-ke-pad pada Kelas 3 lebih ketat dibanding Kelas 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada IC SOP-8, sebuah kaki tampak tersambung rapi di ujung depan (toe) namun bagian tumit belakang (heel) kosong dan kering. Pada inspeksi ketat hal ini menandakan kurangnya panas di pad belakang dan menjadi titik lemah retak. Latihan: (1) Bagian fillet mana pada kaki gull-wing yang paling krusial untuk kekuatan jangka panjang? [Jawaban: heel fillet]. (2) Mengapa inspeksi mata telanjang tidak cukup memverifikasi void pada paket BGA/QFN? [Jawaban: sambungan tersembunyi di bawah bodi paket; butuh AOI/X-ray].</p>

  <h4>Batas Cakupan</h4>
  <p>Pada perakitan tangan prototipe tanpa X-ray, verifikasi kontinuitas listrik pin QFN wajib dikombinasikan pemeriksaan perimeter tepi. Sumber: IPC-A-610J panduan Kelas 3 (PCBCart, 2026).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi inspeksi through-hole dengan geometri pemasangan permukaan yang dominan di papan modern. Menuju peralatan optik dan pencahayaan inspeksi di Bab 16.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua kaki gull-wing yang menyentuh ujung pad otomatis kuat menahan getaran.</p>

  </details>


  <details>
  <summary><h3>D. Peralatan Optik, Pencahayaan Bebas Bayangan, dan Uji Kelistrikan</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan kaca pembesar lampu, mikroskop stereo, dan uji multimeter (continuity/diode) untuk mendeteksi cacat tersembunyi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyiapkan kaca pembesar lampu, mikroskop stereo, dan uji multimeter (continuity/diode) untuk mendeteksi cacat tersembunyi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembesaran standar inspeksi IPC: mulai 1,5×–4× untuk pitch normal hingga 10×–20× untuk pitch halus ≤0,5 mm.</li>
    <li>Penggunaan pencahayaan miring LED ring agar sudut cekung/cembung dan retak mikro terlihat kontras.</li>
    <li>Uji kontinuitas dan mode dioda (dengan daya OFF!) untuk menangkap jembatan solder atau kaki mengambang sebelum menyalakan daya.</li>
    <li>Catatan keamanan: selalu cek hubungan pendek antara rel VCC dan GND sebelum menghubungkan catu daya pertama kali.</li>
    <li>Rujukan: Praktik verifikasi optik dan QC perakitan PCB.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengukuran hambatan rel daya VCC–GND pada papan mati sebelum uji nyala (power-up check) melindungi IC mahal dari kerusakan instan akibat bridging tak terlihat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Peralatan Optik, Pencahayaan Bebas Bayangan, dan Uji Kelistrikan: Pembesaran standar inspeksi IPC: mulai 1,5×–4× untuk pitch normal hingga 10×–20× untuk pitch halus ≤0,5 mm; Penggunaan pencahayaan miring LED ring agar sudut cekung/cembung dan retak mikro terlihat kontras; Uji kontinuitas dan mode dioda (dengan daya OFF!) untuk menangkap jembatan solder atau kaki mengambang sebelum menyalakan daya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah menyolder IC QFP-64, inspeksi optik 10× tampak bersih, namun uji mode buzzer antara VCC 3,3 V dan GND berbunyi pendek! Pemeriksaan ulang mikroskop sudut 45° menemukan seutas jembatan timah 0,1 mm tersembunyi di balik pin 14–15. Latihan: (1) Pada posisi apa sakelar catu daya papan harus berada saat mengecek jembatan solder dengan multimeter? [Jawaban: OFF / tidak berdaya]. (2) Pembesaran berapa yang umum dipakai untuk memeriksa kaki IC pitch 0,5 mm? [Jawaban: 10×–20×].</p>

  <h4>Batas Cakupan</h4>
  <p>Mikroskop USB digital murah kadang memiliki latensi layar yang menyulitkan penyolderan langsung; mikroskop stereo optik lebih responsif. Sumber: Praktik verifikasi optik dan QC perakitan PCB.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan sarana fisik untuk menjalankan kriteria inspeksi Bab 16.A–C secara konsisten. Transisi ke proyek praktis perakitan dan desoldering menyeluruh di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mencolokkan adaptor 12 V ke papan yang baru selesai disolder untuk 'melihat apakah menyala'.</p>

  </details>


  <details>
  <summary><h3>E. Dokumentasi Foto Cacat, Kriteria Rework, dan Keputusan Pass/Reject</h3></summary>
  <p><strong>Catatan:</strong> Mencatat bukti foto mikroskop sebelum dan sesudah rework guna melacak tren cacat berulang dan memutuskan apakah papan layak kirim.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat bukti foto mikroskop sebelum dan sesudah rework guna melacak tren cacat berulang dan memutuskan apakah papan layak kirim.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengambilan foto makro/mikroskop berlabel ID papan, nomor referensi komponen (mis. U3 pin 14), dan tanggal.</li>
    <li>Pencatatan kode kategori IPC: Acceptable, Process Indicator, atau Defect (mis. bridging/non-wetting).</li>
    <li>Batas jumlah siklus rework lokal per pad (umumnya maks. 2–3 kali) sebelum risiko delaminasi FR-4 meningkat.</li>
    <li>Pemisahan fisik kotak 'LULUS INSPEKSI' dan kotak 'REWORK / KARANTINA' agar papan tidak tertukar.</li>
    <li>Rujukan: IPC-A-610J (2024) dan praktik pengendalian ketidaksesuaian kualitas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dokumentasi rework mencegah satu papan diperbaiki berulang kali tanpa batas hingga perekat pad rusak sekaligus memberi umpan balik apakah suhu/flux stasiun sedang bermasalah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Dokumentasi Foto Cacat, Kriteria Rework, dan Keputusan Pass/Reject: Pengambilan foto makro/mikroskop berlabel ID papan, nomor referensi komponen (mis. U3 pin 14), dan tanggal; Pencatatan kode kategori IPC: Acceptable, Process Indicator, atau Defect (mis. bridging/non-wetting); Batas jumlah siklus rework lokal per pad (umumnya maks. 2–3 kali) sebelum risiko delaminasi FR-4 meningkat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila 4 dari 10 papan menunjukkan non-wetting di pad Q2, foto dan log menunjukkan masalah bukan acak melainkan batch PCB kotor atau suhu tip bergeser turun. Latihan: (1) Berapa batas praktis pengulangan panas lokal pada satu pad FR-4 biasa sebelum risiko lifted pad tinggi? [Jawaban: sekitar 2–3 siklus]. (2) Mengapa papan gagal inspeksi wajib dipisah ke wadah berbeda? [Jawaban: mencegah papan cacat terkirim/tercampur dengan unit lulus].</p>

  <h4>Batas Cakupan</h4>
  <p>Setiap papan Kelas 3 umumnya mensyaratkan catatan inspeksi penuh yang tertaut ke nomor seri unit. Sumber: IPC-A-610J (2024) dan praktik pengendalian ketidaksesuaian kualitas.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi alat optik dan standar kelas IPC-A-610J pada Bab 16.A–D. Berlanjut ke alur proyek perakitan terpadu di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperbaiki cacat diam-diam tanpa mencatat lokasi komponen atau tanpa mengecek ulang kontinuitas sesudah rework.</p>

  </details>


</details>


<details>
<summary><h2>Bab 17: Praktik Terpadu: Perakitan, Drag Soldering, dan Desoldering</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan seluruh teknik material, suhu, flux, dan ESD ke dalam alur kerja nyata: persiapan papan, penyolderan through-hole, drag soldering SMD, serta desoldering aman.</p>


  <details>
  <summary><h3>A. Tahap Persiapan, Tata Letak Komponen, dan Urutan Perakitan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan pemasangan komponen dari yang terendah profilnya ke tertinggi agar papan tetap rata dan mudah dijangkau.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun urutan pemasangan komponen dari yang terendah profilnya ke tertinggi agar papan tetap rata dan mudah dijangkau.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan tinggi profil: SMD kecil / resistor → soket IC & dioda → kapasitor keramik → konektor & header → kapasitor elektrolit besar.</li>
    <li>Pembersihan awal pad PCB tua dengan IPA ≥99% sebelum pemasangan komponen baru.</li>
    <li>Penjepitan papan pada PCB holder disipatif (bukan dipegang langsung jari tangan di bawah titik panas).</li>
    <li>Pemasangan komponen sensitif cuci (mikrofon, switch terbuka) di tahap akhir setelah pembersihan flux.</li>
    <li>Rujukan: Standar alur kerja perakitan tangan IPC J-STD-001.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memasang komponen berprofil rendah terlebih dahulu memungkinkan papan ditumpu rata di atas meja atau pemegang ketika menyolder sisi sebaliknya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Tahap Persiapan, Tata Letak Komponen, dan Urutan Perakitan: Urutan tinggi profil: SMD kecil / resistor → soket IC & dioda → kapasitor keramik → konektor & header → kapasitor elektrolit besar; Pembersihan awal pad PCB tua dengan IPA ≥99% sebelum pemasangan komponen baru; Penjepitan papan pada PCB holder disipatif (bukan dipegang langsung jari tangan di bawah titik panas).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila terminal blok tinggi (15 mm) dipasang paling awal, papan akan miring sehingga seluruh resistor 0,25 W yang dipasang berikutnya meluncur jatuh dari lubangnya saat papan dibalik. Latihan: (1) Urutkan dari pertama ke terakhir: konektor USB tinggi, resistor SMD 0805, switch terbuka [Jawaban: resistor SMD 0805, konektor USB, switch terbuka]. (2) Mengapa papan tidak boleh ditahan dengan telapak tangan langsung di bawah pad panas? [Jawaban: risiko luka bakar dan kontaminasi minyak/ESD].</p>

  <h4>Batas Cakupan</h4>
  <p>Pada papan satu sisi sederhana, gunakan bantuan isolasi ringan seperti Kapton tape untuk menahan komponen agar tidak jatuh. Sumber: Standar alur kerja perakitan tangan IPC J-STD-001.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan audit meja Bab 13.D dengan langkah awal proyek nyata. Dilanjutkan dengan teknik penyolderan through-hole berkecepatan konsisten pada Bab 17.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang kapasitor elektrolit besar terlebih dahulu lalu kesulitan menyelipkan tip di antara badannya untuk menyolder resistor kecil.</p>

  </details>


  <details>
  <summary><h3>B. Prosedur Penyolderan Through-Hole dan Header Pin</h3></summary>
  <p><strong>Catatan:</strong> Menghasilkan fillet cekung 360° yang seragam dalam waktu 2–4 detik per titik tanpa merusak selubung plastik header.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghasilkan fillet cekung 360° yang seragam dalam waktu 2–4 detik per titik tanpa merusak selubung plastik header.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyolder 1 pin ujung terlebih dahulu (tacking) lalu memeriksa kerataan posisi header sebelum menyolder seluruh baris.</li>
    <li>Gunakan tip chisel 1,6–2,4 mm pada 315 °C (Sn63Pb37) atau 340 °C (SAC305).</li>
    <li>Menempelkan tip serentak pada pin dan pad, mengumpankan kawat 0,8 mm di sisi berlawanan.</li>
    <li>Pola lompat (skip pattern) pada header panjang agar panas tidak menumpuk di satu bagian plastik.</li>
    <li>Rujukan: Panduan perakitan tangan through-hole IPC J-STD-001.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pola lompat (alternating pin soldering) menyebarkan input panas ke area berbeda sepanjang konektor sehingga mencegah selubung plastik meleleh dan pin bergeser miring.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Prosedur Penyolderan Through-Hole dan Header Pin: Menyolder 1 pin ujung terlebih dahulu (tacking) lalu memeriksa kerataan posisi header sebelum menyolder seluruh baris; Gunakan tip chisel 1,6–2,4 mm pada 315 °C (Sn63Pb37) atau 340 °C (SAC305); Menempelkan tip serentak pada pin dan pad, mengumpankan kawat 0,8 mm di sisi berlawanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat menyolder pin header 40-pin berjarak 2,54 mm, menyolder pin 1–40 berurutan dengan cepat akan membuat plastik hitam melunak. Solder pin 1 dan 40 untuk mengunci kelurusan, lalu lompati beberapa pin per siklus (1, 10, 20, 30, dst.). Latihan: (1) Berapa waktu kontak target untuk satu pin through-hole normal? [Jawaban: 2–4 detik]. (2) Apa risiko memiringkan tip terlalu keras saat menyolder pin yang menempel pada ground plane? [Jawaban: menggeser/mengangkat pad tembaga].</p>

  <h4>Batas Cakupan</h4>
  <p>Pada pin ground yang tersambung ke bidang tembaga luas, tambah dwell time singkat atau ganti tip chisel lebih lebar. Sumber: Panduan perakitan tangan through-hole IPC J-STD-001.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan ritme dwell time Bab 5.D secara langsung pada baris pin konektor. Berlanjut ke teknik drag soldering IC pitch halus di Bab 17.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memegang ujung pin header yang baru disolder dengan jari untuk meluruskan posisinya.</p>

  </details>


  <details>
  <summary><h3>C. Teknik Drag Soldering pada IC QFP dan SOP Pitch Halus</h3></summary>
  <p><strong>Catatan:</strong> Menyolder 48–100 kaki IC SMD dalam waktu singkat dan rapi memanfaatkan gel flux dan tip bevel/hoof.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyolder 48–100 kaki IC SMD dalam waktu singkat dan rapi memanfaatkan gel flux dan tip bevel/hoof.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penguncian diagonal dua kaki sudut berlawanan (corner tacking) sambil memverifikasi kelurusan seluruh kaki di atas pad.</li>
    <li>Olesan merata satu jalur tipis gel flux ROL0 di sepanjang barisan kaki.</li>
    <li>Pergerakan tarik halus (drag) ujung tip bevel bermuatan timah tipis tanpa menekan kaki bengkok.</li>
    <li>Penyerapan kelebihan timah / bridging di pin terakhir memakai solder wick berflux segar.</li>
    <li>Rujukan: Pedoman teknik perakitan SMD QFP/SOP.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Drag soldering memanfaatkan tegangan permukaan solder cair dan kelimpahan flux untuk menarik timah menyebar rata ke setiap kaki logam secara terpisah sekaligus mencegah jembatan antar-pin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Teknik Drag Soldering pada IC QFP dan SOP Pitch Halus: Penguncian diagonal dua kaki sudut berlawanan (corner tacking) sambil memverifikasi kelurusan seluruh kaki di atas pad; Olesan merata satu jalur tipis gel flux ROL0 di sepanjang barisan kaki; Pergerakan tarik halus (drag) ujung tip bevel bermuatan timah tipis tanpa menekan kaki bengkok.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: IC TQFP-64 pitch 0,5 mm dapat disolder seluruh 4 sisinya dalam <2 menit bila gel flux dioleskan cukup, dibandingkan >15 menit menyolder satu per satu dengan risiko bridging tinggi. Latihan: (1) Apa fungsi utama gel flux berlimpah saat drag soldering? [Jawaban: menjaga oksida nol dan membantu tegangan permukaan membelah timah per kaki]. (2) Kaki mana yang wajib disolder duluan untuk mengunci posisi IC? [Jawaban: dua kaki di sudut diagonal berlawanan].</p>

  <h4>Batas Cakupan</h4>
  <p>Selalu periksa dengan lensa 10× setelah selesai untuk memastikan tidak ada bridging tersembunyi atau kaki terangkat (bent lead). Sumber: Pedoman teknik perakitan SMD QFP/SOP.</p>

  <h4>Keterkaitan</h4>
  <p>Mempraktikkan peran viskositas flux Bab 7.D dan geometri tip Bab 6.B. Menuju teknik pelepasan komponen aman (desoldering) pada Bab 17.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyeret tip keras-keras menyamping melintasi kaki QFP hingga puluhan kaki membengkok dan saling menempel.</p>

  </details>


  <details>
  <summary><h3>D. Desoldering Aman: Solder Wick (Braid) dan Pompa Timah</h3></summary>
  <p><strong>Catatan:</strong> Melepaskan solder lama dari lubang through-hole dan pad SMD tanpa mencabut jalur tembaga PCB.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melepaskan solder lama dari lubang through-hole dan pad SMD tanpa mencabut jalur tembaga PCB.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Solder wick tembaga beranyam: selalu potong segmen pendek (~5–10 cm) agar panas tip tidak terhisap habis ke seluruh gulungan.</li>
    <li>Oleskan sedikit flux segar pada wick agar aksi kapiler mengisap timah cair seketika.</li>
    <li>Aturan emas wick: angkat tip DAN wick secara serentak — jangan menarik wick saat timah sudah membeku (merobek pad!).</li>
    <li>Menambahkan sedikit solder segar bertimbal (atau Sn42Bi58 khusus) pada sambungan tua bebas timbal untuk mempermudah pelepasan.</li>
    <li>Rujukan: IPC-7711/7721 prosedur desoldering komponen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip kapiler pada solder wick mengandalkan kawat tembaga bersih berflux yang memiliki afinitas lebih tinggi terhadap solder cair daripada pad datar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Desoldering Aman: Solder Wick (Braid) dan Pompa Timah: Solder wick tembaga beranyam: selalu potong segmen pendek (~5–10 cm) agar panas tip tidak terhisap habis ke seluruh gulungan; Oleskan sedikit flux segar pada wick agar aksi kapiler mengisap timah cair seketika; Aturan emas wick: angkat tip DAN wick secara serentak — jangan menarik wick saat timah sudah membeku (merobek pad!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggunakan wick sepanjang 100 mm yang masih tergulung di spool membuat kalor tip langsung hilang ke massa gulungan tembaga. Memotong segmen 30–50 mm atau menjepit dekat ujungnya meningkatkan laju hisap hingga beberapa kali lipat. Latihan: (1) Mengapa menarik wick yang sudah dingin sangat berbahaya? [Jawaban: menempel kuat pada pad sehingga merobek foil tembaga]. (2) Mengapa meneteskan sedikit timah segar ke sambungan lama yang bandel justru mempercepat desoldering? [Jawaban: membangun jembatan termal dan menyegarkan flux].</p>

  <h4>Batas Cakupan</h4>
  <p>Pada lubang through-hole berlapis ganda, lebih aman memotong kaki komponen rusak terlebih dulu baru mencabut satu per satu. Sumber: IPC-7711/7721 prosedur desoldering komponen.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan pencegahan lifted pad Bab 6.E dengan kesadaran ESD Bab 13.C. Menuju pembersihan akhir dan uji terima produk di Bab 17.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggesek-gesekkan solder wick kering dengan tenaga penuh di atas pad tembaga panas.</p>

  </details>


  <details>
  <summary><h3>E. Pembersihan Akhir, Uji Visual, dan Protokol Uji Nyala Bertahap</h3></summary>
  <p><strong>Catatan:</strong> Menuntaskan proyek dengan pembersihan residu flux, pemeriksaan optik, uji kontinuitas, dan penyalaan terbatas arus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuntaskan proyek dengan pembersihan residu flux, pemeriksaan optik, uji kontinuitas, dan penyalaan terbatas arus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembersihan residu flux menggunakan IPA ≥99%, sikat ESD, dan tisu bebas serat.</li>
    <li>Inspeksi visual miring (sudut 45°) dan lampu UV 365 nm untuk memastikan tidak ada residu lengket.</li>
    <li>Uji dingin multimeter: cek resistansi VCC–GND dan setiap rel daya terhadap ground.</li>
    <li>Penyalaan awal (first power-up) menggunakan catu daya laboratorium dengan batas arus (current limit) aman.</li>
    <li>Rujukan: Praktik pengujian awal perakitan prototipe elektronika.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Current-limiting power supply melindungi PCB baru dari kebakaran jalur atau kerusakan IC berantai seandainya masih terselip satu hubung singkat yang lolos dari inspeksi visual.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Pembersihan Akhir, Uji Visual, dan Protokol Uji Nyala Bertahap: Pembersihan residu flux menggunakan IPA ≥99%, sikat ESD, dan tisu bebas serat; Inspeksi visual miring (sudut 45°) dan lampu UV 365 nm untuk memastikan tidak ada residu lengket; Uji dingin multimeter: cek resistansi VCC–GND dan setiap rel daya terhadap ground.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika papan mikrokontroler diperkirakan menarik 80 mA pada 5 V, setel batas arus PSU ke 150 mA saat pertama kali dinyalakan. Jika arus langsung menabrak batas dan tegangan jatuh, segera matikan dan cari jembatan timah tersembunyi. Latihan: (1) Berapa batas arus aman awal untuk papan yang beban normalnya 50 mA? [Jawaban: sekitar 100–120 mA]. (2) Sebutkan urutan pengujian sebelum menyalakan daya penuh [Jawaban: bersih flux → inspeksi visual → uji multimeter VCC-GND → PSU batas arus].</p>

  <h4>Batas Cakupan</h4>
  <p>Lepaskan baterai cadangan koin sebelum melakukan uji kontinuitas atau pembersihan cairan. Sumber: Praktik pengujian awal perakitan prototipe elektronika.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup alur proyek praktis Bab 17 dengan menggabungkan Bab 8, 9, dan 16. Menuju sintesis perawatan bengkel, manajemen limbah, dan rencana kerja di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji papan baru langsung menggunakan adaptor dinding 5 V / 5 A tanpa pembatas arus.</p>

  </details>


</details>


<details>
<summary><h2>Bab 18: Sintesis, Tata Kelola Limbah, dan Peta Pengembangan Bengkel</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh rantai kualitas penyolderan tangan dan proteksi ESD ke dalam standar operasional bengkel, pemilahan limbah berbahaya (timah/flux/IPA), serta batas perkembangan lanjutan.</p>


  <details>
  <summary><h3>A. Checklist Terpadu 5 Pilar: Timah, Suhu, Flux, Gelang, dan Meja</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan kelima topik inti buku ke dalam satu standar operasi baku (SOP) satu halaman siap tempel di meja kerja.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan kelima topik inti buku ke dalam satu standar operasi baku (SOP) satu halaman siap tempel di meja kerja.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1) Timah: teridentifikasi jelas (Sn63Pb37 vs SAC305 vs Sn42Bi58), tip terdedikasi terpisah.</li>
    <li>2) Suhu: dikalibrasi 300–350 °C sesuai paduan/massa termal, dwell time 2–4 s, sleep mode aktif.</li>
    <li>3) Flux: kode J-STD-004 sesuai kebutuhan (ROL0 untuk umum), fume extractor 10–15 cm, residu dicuci bila perlu.</li>
    <li>4) Wrist strap: resistor 1 MΩ ±20%, lolos uji 750 kΩ–35 MΩ tiap sesi, menempel di kulit.</li>
    <li>5) Workbench: matras disipatif Rtg <10⁹ Ω, Common Point Ground terverifikasi, nol isolator nyasar ≥30 cm.</li>
    <li>Rujukan: Ringkasan terpadu IPC J-STD-001, IPC-A-610J, dan ANSI/ESD S20.20.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keandalan perakitan elektronika bergantung pada kendali serentak kelima pilar; menguasai satu pilar (mis. solder mahal) sambil mengabaikan grounding ESD tetap menghasilkan cacat laten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Checklist Terpadu 5 Pilar: Timah, Suhu, Flux, Gelang, dan Meja: 1) Timah: teridentifikasi jelas (Sn63Pb37 vs SAC305 vs Sn42Bi58), tip terdedikasi terpisah; 2) Suhu: dikalibrasi 300–350 °C sesuai paduan/massa termal, dwell time 2–4 s, sleep mode aktif; 3) Flux: kode J-STD-004 sesuai kebutuhan (ROL0 untuk umum), fume extractor 10–15 cm, residu dicuci bila perlu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Operator yang memakai SAC305 mahal tetapi menyetel tip 280 °C, tanpa fume extractor, dan tanpa wrist strap memicu tiga risiko serentak: cold joint, iritasi napas, dan kerusakan laten CMOS. Latihan: (1) Susun audit mandiri cepat skor 0–5 atas kelima pilar pada meja kerja Anda saat ini [Jawaban: 1 poin per pilar yang terverifikasi nyata]. (2) Pilar mana yang paling sering terabaikan di bengkel hobi pemula? [Jawaban: umumnya grounding ESD/tester dan fume extractor].</p>

  <h4>Batas Cakupan</h4>
  <p>SOP wajib disesuaikan jika meja kerja beralih menangani perakitan Kelas 3 atau komponen daya tinggi. Sumber: Ringkasan terpadu IPC J-STD-001, IPC-A-610J, dan ANSI/ESD S20.20.</p>

  <h4>Keterkaitan</h4>
  <p>Menarik benang merah seluruh materi dari Bab 1 sampai Bab 17. Dilanjutkan dengan pengelolaan limbah terak solder dan bahan kimia pada Bab 18.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap membaca teori sekali sudah cukup menggantikan disiplin uji harian.</p>

  </details>


  <details>
  <summary><h3>B. Pengelolaan Limbah Dros Timah, Spons Bekas, dan Wadah Kimia</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan limbah berbahaya logam berat dan tisu alkohol agar tidak tercampur ke sampah domestik biasa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan limbah berbahaya logam berat dan tisu alkohol agar tidak tercampur ke sampah domestik biasa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan wadah tertutup untuk terak timah (dross), potongan kaki bertimbal, dan solder wick bekas.</li>
    <li>Pengumpulan tisu pembersih IPA dan kaleng flux habis sebagai limbah B3 mudah terbakar.</li>
    <li>Penanganan baterai koin/kapasitor rusak secara terpisah dari limbah logam solder.</li>
    <li>Larangan membuang sisa flux water-soluble pekat langsung ke saluran air rumah tangga.</li>
    <li>Rujukan: Prinsip pengelolaan limbah elektronik (e-waste) dan keselamatan bahan kimia.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Terak (dross) solder bertimbal merupakan konsentrat oksida logam berat yang tidak boleh dibuang ke tempat sampah rumah tangga atau saluran air karena berisiko mencemari tanah dan air tanah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Pengelolaan Limbah Dros Timah, Spons Bekas, dan Wadah Kimia: Pemisahan wadah tertutup untuk terak timah (dross), potongan kaki bertimbal, dan solder wick bekas; Pengumpulan tisu pembersih IPA dan kaleng flux habis sebagai limbah B3 mudah terbakar; Penanganan baterai koin/kapasitor rusak secara terpisah dari limbah logam solder.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam 1 tahun operasional laboratorium kecil, potongan wick bekas dan dros bertimbal dapat dikumpulkan dalam satu jeriken plastik bermulut lebar berlabel 'Limbah Logam Timbal/Solder' lalu diserahkan ke pengelola e-waste resmi. Latihan: (1) Mengapa tisu bekas IPA ≥99% harus dibuang di tempat tertutup tahan api atau dianginkan aman di luar ruangan? [Jawaban: uap alkohol sangat mudah terbakar]. (2) Bolehkah sisa timah bertimbal digabung dengan sampah dapur? [Jawaban: tidak].</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur pembuangan limbah industri tunduk pada peraturan lingkungan daerah dan nasional setempat. Sumber: Prinsip pengelolaan limbah elektronik (e-waste) dan keselamatan bahan kimia.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi aspek K3 lingkungan yang dimulai pada Bab 2.D dan Bab 9.E. Berlanjut ke perbandingan investasi peralatan bertahap di Bab 18.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyapu serpihan timah jatuh langsung ke tong sampah kertas di bawah meja.</p>

  </details>


  <details>
  <summary><h3>C. Peta Investasi Peralatan: Tingkat Pemula, Teknisi, dan Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Merencanakan pengadaan peralatan solder dan ESD secara bertahap dengan urutan prioritas keselamatan dan kualitas tertinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merencanakan pengadaan peralatan solder dan ESD secara bertahap dengan urutan prioritas keselamatan dan kualitas tertinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tier 1 (Pemula aman): stasiun kendali suhu 60 W berground, kawat Sn63Pb37/SAC305 bermerek, brass wool, gelang ESD 1 MΩ, matras disipatif + kabel CPG.</li>
    <li>Tier 2 (Teknisi serius): stasiun cartridge PID 80–120 W, fume extractor HEPA+karbon, gel flux ROL0, tester wrist strap, mikroskop stereo/lensa LED.</li>
    <li>Tier 3 (Lab/Kelas 3): termometer kalibrasi tip, megohmmeter Rtt/Rtg, ionizer meja, PSU current-limit presisi, log kepatuhan TR53.</li>
    <li>Prioritas pertama yang tidak boleh dipangkas: grounding aman dan kontrol suhu terverifikasi.</li>
    <li>Rujukan: Prinsip pengadaan laboratorium perakitan elektronika.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Investasi awal paling berdampak tinggi adalah kontrol suhu yang stabil dan grounding terverifikasi — bukan aksesori kosmetik mahal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Peta Investasi Peralatan: Tingkat Pemula, Teknisi, dan Laboratorium: Tier 1 (Pemula aman): stasiun kendali suhu 60 W berground, kawat Sn63Pb37/SAC305 bermerek, brass wool, gelang ESD 1 MΩ, matras disipatif + kabel CPG; Tier 2 (Teknisi serius): stasiun cartridge PID 80–120 W, fume extractor HEPA+karbon, gel flux ROL0, tester wrist strap, mikroskop stereo/lensa LED; Tier 3 (Lab/Kelas 3): termometer kalibrasi tip, megohmmeter Rtt/Rtg, ionizer meja, PSU current-limit presisi, log kepatuhan TR53.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan anggaran terbatas, memilih stasiun solder PID ter-ground + gelang 1 MΩ + matras disipatif + gel flux berkualitas menghasilkan kualitas sambungan jauh melampaui solder 480 °C murah disertai aksesori tampilan LCD mencolok. Latihan: (1) Urutkan prioritas pembelian pertama dari 3 alat: ionizer meja, gelang ESD 1 MΩ, mikroskop digital 4K [Jawaban: gelang ESD 1 MΩ → mikroskop/lensa → ionizer]. (2) Kapan sebuah laboratorium mulai wajib memiliki megohmmeter permukaan? [Jawaban: saat mengelola audit berkala ANSI/ESD S20.20].</p>

  <h4>Batas Cakupan</h4>
  <p>Sesuaikan pilihan stasiun dengan kompatibilitas tip pengganti lokal agar biaya pemeliharaan tetap rendah. Sumber: Prinsip pengadaan laboratorium perakitan elektronika.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu pembaca mengalokasikan anggaran meja kerja secara rasional berdasarkan Bab 5–14. Menuju panduan pemecahan masalah cepat (troubleshooting) di Bab 18.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan seluruh anggaran untuk satu stasiun premium sambil melupakan fume extractor dan alat ukur suhu.</p>

  </details>


  <details>
  <summary><h3>D. Panduan Troubleshooting Cepat: Gejala, Akar Masalah, dan Tindakan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan 6 gejala kegagalan meja kerja paling umum ke akar masalah spesifik dan langkah koreksi instan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan 6 gejala kegagalan meja kerja paling umum ke akar masalah spesifik dan langkah koreksi instan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Timah menggumpal tidak mau menempel pada pad → oksida/minyak → bersihkan IPA & tambah flux segar.</li>
    <li>Solder lama sekali mencair di ground plane → tip terlalu kecil/suhu turun → ganti tip chisel lebar, cek setpoint 340–350 °C.</li>
    <li>Tip berubah hitam & menolak timah → oksidasi suhu tinggi/kering → bersihkan brass wool, pulihkan singkat tip tinner, aktifkan sleep.</li>
    <li>Muncul bridging antar-pin IC → kawat terlalu besar/flux habis → tambah gel flux ROL0, serap wick pendek.</li>
    <li>Alarm High Fail di tester ESD → kulit kering/kabel putus → kencangkan manset, losion ESD, ganti kabel koil.</li>
    <li>Alarm Low Fail di tester ESD → resistor 1 MΩ korslet → segera ganti kabel gelang baru (risiko kejut listrik!).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Troubleshooting sistematis memperbaiki akar penyebab termal, kimia, atau kelistrikan alih-alih sekadar menambah suhu atau menekan alat lebih keras.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Panduan Troubleshooting Cepat: Gejala, Akar Masalah, dan Tindakan: Timah menggumpal tidak mau menempel pada pad → oksida/minyak → bersihkan IPA & tambah flux segar; Solder lama sekali mencair di ground plane → tip terlalu kecil/suhu turun → ganti tip chisel lebar, cek setpoint 340–350 °C; Tip berubah hitam & menolak timah → oksidasi suhu tinggi/kering → bersihkan brass wool, pulihkan singkat tip tinner, aktifkan sleep.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat solder gagal mengalir di pad baterai ground, kesalahan pemula adalah menaikkan suhu dari 330 °C ke 420 °C. Solusi benar: tetap 340–350 °C, ganti tip runcing ke chisel 2,4 mm, tambahkan flux, dan buat jembatan timah basah. Latihan: (1) Apa langkah pertama jika tester gelang tiba-tiba menunjukkan Low Fail? [Jawaban: hentikan pemakaian dan ganti kabel gelang karena risiko bypass resistor 1 MΩ]. (2) Apa penyebab utama ujung tip hitam dan kering dalam 10 menit menganggur? [Jawaban: lupa me-retin timah dan suhu standby terlalu tinggi].</p>

  <h4>Batas Cakupan</h4>
  <p>Jika masalah tetap muncul meski seluruh langkah dasar sudah benar, cek kualitas PCB (black pad) atau keaslian gulungan solder. Sumber: IPC J-STD-001, IPC-A-610J (2024), dan ANSI/ESD S20.20.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadikan bagian akhir buku referensi meja yang cepat dibuka saat bekerja. Menutup buku dengan transisi menuju topik lanjutan di luar cakupan pada Bab 18.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung membuang gulungan solder baru sebelum memeriksa suhu tip dan kebersihan permukaan pad.</p>

  </details>


  <details>
  <summary><h3>E. Pertanyaan Terbuka dan Jembatan ke Perakitan SMT Reflow Industri</h3></summary>
  <p><strong>Catatan:</strong> Mengenali batasan perakitan tangan saat beralih ke komponen BGA/LGA kepadatan tinggi dan kapan proyek memerlukan lini SMT reflow oven.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali batasan perakitan tangan saat beralih ke komponen BGA/LGA kepadatan tinggi dan kapan proyek memerlukan lini SMT reflow oven.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan alami solder tangan pada BGA ratusan bola, paket micro-QFN, dan produksi massal >100 papan/minggu.</li>
    <li>Topik lanjutan yang sengaja berada DI LUAR cakupan buku ini: profil multi-zona SMT reflow oven, stencil printing pasta solder, dan inspeksi X-ray 3D.</li>
    <li>Kesiapan membaca buku lanjutan mengenai desain PCB (DFM/thermal relief) dan pengukuran alat uji (multimeter/osiloskop/logic analyzer).</li>
    <li>Ringkasan akhir capaian keterampilan lulusan Buku 34: aman secara termal, kimia, dan ESD.</li>
    <li>Rujukan: Peta kurikulum Stepping-Stone Bidang 04 (Kelompok Elektronika Praktis dan Perakitan).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyolderan tangan tetap tak tergantikan untuk prototipe cepat, rework, konektor arus tinggi, dan perbaikan komponen khusus — namun tidak dirancang menggantikan reflow oven untuk produksi SMT skala penuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dan hubungan kunci pada Pertanyaan Terbuka dan Jembatan ke Perakitan SMT Reflow Industri: Keterbatasan alami solder tangan pada BGA ratusan bola, paket micro-QFN, dan produksi massal >100 papan/minggu; Topik lanjutan yang sengaja berada DI LUAR cakupan buku ini: profil multi-zona SMT reflow oven, stencil printing pasta solder, dan inspeksi X-ray 3D; Kesiapan membaca buku lanjutan mengenai desain PCB (DFM/thermal relief) dan pengukuran alat uji (multimeter/osiloskop/logic analyzer).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Merakit 5 papan prototipe berisi 40 komponen SMD/through-hole masih sangat efisien secara tangan (±2 jam total). Merakit 500 papan yang sama secara manual memakan >200 jam kerja dan rentan variasi manusia, sehingga wajib berpindah ke stencil + reflow oven. Latihan: (1) Sebutkan dua jenis paket IC yang secara teknis tidak dapat diverifikasi visual tanpa mesin AOI/X-ray [Jawaban: BGA dan QFN/BTC]. (2) Topik apa yang berada di luar cakupan Buku 34 dan menjadi kandidat buku tersendiri? [Jawaban: SMT reflow oven].</p>

  <h4>Batas Cakupan</h4>
  <p>Setiap rekomendasi peralihan ke manufaktur otomatis wajib memperhitungkan biaya setup stencil dan jadwal produksi. Sumber: Peta kurikulum Stepping-Stone Bidang 04 (Kelompok Elektronika Praktis dan Perakitan).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian Buku 34 sekaligus menepati batas cakupan di awal dokumen. Selesai — menjadi prasyarat praktis untuk buku lanjutan instrumentasi dan perakitan PCB di Bidang 04.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan teknik ujung solder tangan biasa pada papan BGA pitch 0,4 mm produksi massal.</p>

  </details>


</details>


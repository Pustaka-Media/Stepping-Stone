<h1>Motor Linear: Maglev dan High-Speed Rail</h1>

<h2>Daftar Bab Buku 20</h2>

<p><strong>Batas Cakupan:</strong> Linear induction motor (LIM); linear synchronous motor (LSM); maglev train (Shanghai); aplikasi transportasi; propulsion. TIDAK membahas rel konvensional (dibahas di bidang 04 KELISTRIKAN, rumpun Sistem Proteksi dan Relai).</p>

<details>
<summary><h2>Bab 1: Konsep Dasar Motor Linear dan Transformasi dari Mesin Putar</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan cara membentangkan stator-rotor mesin listrik putar menjadi aktuator gerak lurus tanpa roda gigi maupun transmisi gesek.</p>
  <details>
  <summary><h3>A. Pembentangan Geometri Stator-Rotor ke Bidang Datar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan analogi topologi pemotongan radial mesin putar menjadi motor linear primer dan sekunder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perubahan besaran sudut (torsi, ω) menjadi besaran linier (gaya dorong, v).</p>
  <h4>Poin bahasan</h4><p>Analogi pemotongan dan pembentangan mesin putar [S1][S2]; peran primer (stator berbelitan) dan sekunder (pelat reaksi atau magnet) [S1]; hilangnya kebutuhan konversi mekanis sekrup/sabuk [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Primer = bagian aktif berbelitan 3-fasa; Sekunder = pelat reaksi/rel magnet; F = gaya dorong (N); v = kecepatan linear (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Analoginya: T (N·m) → F (N); ω (rad/s) → v (m/s); keliling kutub → pitch kutub τ (m).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor putar 4 kutub berdiameter celah udara D = 0,20 m memiliki keliling π·D = 0,628 m sehingga bila dibentangkan memiliki pitch kutub τ = 0,628 / 4 = 0,157 m. Latihan: Hitung pitch kutub τ jika stator berdiameter 0,30 m dengan 6 kutub dibentangkan mendatar (hasil: 0,157 m).</p>
  <h4>Batas Cakupan</h4><p>Pengantar konseptual; persamaan medan terperinci ada pada Bab 3 dan Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rumpun mesin putar (Buku 15–19) menuju motor linear transportasi.</p>
  <h4>Kesalahan umum</h4><p>Mengira motor linear harus selalu memiliki rel magnet sepanjang lintasan penuh (pada LIM cukup pelat aluminium/baja).</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi Motor Linear: LIM, LSM, dan DC Linear</h3></summary>
  <p><strong>Catatan:</strong> Memetakan keluarga utama mesin linear beserta pasangan teknologi levitasi dan propulsinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan LIM (induksi) dari LSM (sinkron) dan memilih domain kecepatan masing-masing.</p>
  <h4>Poin bahasan</h4><p>LIM (Linear Induction Motor) bekerja dengan slip dan cocok untuk angkutan perkotaan 50–120 km/jam [S1]; LSM (Linear Synchronous Motor) bekerja sinkron tanpa slip untuk maglev kecepatan tinggi 300–500 km/jam [S4]; perbandingan primer pendek (on-board) vs primer panjang (guideway) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>LIM = Linear Induction Motor; LSM = Linear Synchronous Motor; v_s = kecepatan medan jalan (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria cepat: efisiensi tinggi + kecepatan sangat tinggi → LSM stator panjang; biaya infrastruktur rendah + kecepatan menengah → LIM primer pendek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kereta Transrapid SMT Shanghai memakai LSM stator panjang untuk menembus 431 km/jam historis [S4], sedangkan sistem metro otomatis (SkyTrain) umum memakai LIM primer pendek dengan pelat reaksi aluminium. Latihan: Sebutkan dua keunggulan primer pendek dibanding primer panjang untuk jalur sepanjang 40 km.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aktuator kumparan suara (voice coil) skala milimeter.</p>
  <h4>Keterkaitan</h4><p>Peta klasifikasi yang memandu Bab 3–6 (LIM) dan Bab 7–9 (LSM).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kecepatan linear medan jalan LIM dengan kecepatan kereta tanpa memasukkan faktor slip.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Maglev Menghilangkan Kontak Roda-Rel</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis batas fisika adhesi roda baja-rel di atas 350 km/jam dan keuntungan propulsi nirkontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan batas koefisien gesek roda-rel serta alasan dipilihnya levitasi magnetik pada kecepatan sangat tinggi.</p>
  <h4>Poin bahasan</h4><p>Keterbatasan adhesi gesek roda-rel yang menurun terhadap kecepatan [S4]; keausan roda, rem mekanis, dan derau rolling pada kereta cepat konvensional [S4]; keunggulan kemampuan tanjakan lebih curam dan akselerasi nirkontak maglev [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>μ = koefisien adhesi statis; F_adhesi = μ · m · g (N).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada kereta beroda, gaya dorong dibatasi F_max ≤ μ · m · g (tipikal μ ≈ 0,10–0,15 saat basah). Motor linear nirkontak melepaskan batas ini.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kereta bermassa 300 ton di atas rel basah (μ = 0,12) hanya sanggup menyalurkan gaya traksi 0,12 × 300.000 × 9,81 = 353,2 kN sebelum roda selip; maglev menghasilkan dorongan elektromagnetik langsung tanpa bergantung berat gandar. Latihan: Hitung akselerasi maksimum kereta beroda pada μ = 0,10 (hasil: 0,981 m/s²).</p>
  <h4>Batas Cakupan</h4><p>Hanya perbandingan prinsip propulsi; rel konvensional tidak dibahas sesuai Batas Cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjadi justifikasi rekayasa untuk seluruh sistem Maglev Bab 10–15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap maglev tidak mengalami hambatan apa pun saat melaju cepat (padahal gaya aerodinamika mendominasi di atas 250 km/jam).</p>
  </details>
  <details>
  <summary><h3>D. Kecepatan Medan Jalan (v_s) dan Pitch Kutub (τ)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus universal kecepatan sinkron motor linear dari frekuensi catu inverter dan jarak antar kutub.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kecepatan sinkron v_s dari frekuensi f dan pitch kutub τ serta sebaliknya.</p>
  <h4>Poin bahasan</h4><p>Independensi kecepatan sinkron terhadap jumlah total kutub pada motor linear (hanya bergantung pada f dan τ) [S2]; hubungan panjang gelombang listrik λ = 2τ [S1]; rentang frekuensi VVVF untuk akselerasi halus [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>τ = pitch kutub (m); f = frekuensi listrik (Hz); v_s = kecepatan medan jalan (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>v_s = 2 · τ · f (m/s) atau v_s = 7,2 · τ · f (km/jam).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah LSM memiliki pitch kutub τ = 0,258 m; untuk mencapai kecepatan jelajah v_s = 430 km/jam (119,44 m/s), inverter wajib menyuplai f = 119,44 / (2 × 0,258) = 231,5 Hz. Latihan: Hitung v_s (dalam km/jam) bagi LIM ber-pitch kutub τ = 0,20 m saat dicatu f = 60 Hz (hasil: 86,4 km/jam).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan perbedaan kecepatan kereta terhadap v_s akibat slip pada LIM.</p>
  <h4>Keterkaitan</h4><p>Rumus paling mendasar yang dipakai di Bab 3–15.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai jumlah kutub ke dalam rumus v_s = 2·τ·f atau salah menukar satuan m/s dengan km/jam.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan Buku 20 dan Peta Keterkaitan Rumpun</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan fokus buku pada LIM, LSM, Maglev Shanghai, transportasi, dan propulsi tanpa memasuki rel konvensional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan urutan belajar Bab 2–19 dan mengenali pemisahan topik dengan rumpun lain.</p>
  <h4>Poin bahasan</h4><p>Fokus resmi: LIM, LSM, Maglev Shanghai (Transrapid SMT), aplikasi transportasi, dan propulsi [S4][S5]; pengecualian tegas sistem persinyalan/proteksi rel konvensional (rumpun Sistem Proteksi dan Relai) [S4]; hubungan ke Buku 19 (BLDC) dan Buku 21 (Synchro/Resolver).</p>
  <h4>Definisi &amp; notasi</h4><p>Transrapid SMT = Shanghai Maglev Train berbasis TR-08 Jerman.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur belajar: Teori LIM (Bab 3–6) → Teori LSM (Bab 7–9) → Levitasi & Pandu Maglev (Bab 10–12) → Studi Kasus Shanghai & EDS (Bab 13–15) → Daya, Keselamatan & Integrasi (Bab 16–19).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Analisis perancangan proteksi arus lebih gardu traksi rel konvensional 25 kV AC dikecualikan ke rumpun Sistem Proteksi dan Relai, sedangkan analisis pitch kutub dan gaya dorong LSM 431 km/jam berada tepat di Buku 20. Latihan: Sebutkan dua perbedaan utama antara Buku 20 dan Buku 21 dalam rumpun yang sama.</p>
  <h4>Batas Cakupan</h4><p>Demarkasi resmi seluruh bab Buku 20.</p>
  <h4>Keterkaitan</h4><p>Panduan navigasi sebelum memasuki fisika gaya elektromagnetik di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan istilah jalur layang maglev dengan jalur rel listrik pantograf biasa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Medan Magnet Jalan dan Gaya Elektromagnetik Linier</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun dasar fisika medan berjalan, gaya Lorentz, gaya tarik normal Maxwell, serta efisiensi ruang celah udara besar.</p>
  <details>
  <summary><h3>A. Pembentukan Gelombang Fluks Berjalan Tiga Fasa</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana arus tiga fasa simetris pada slot lurus menciptakan gelombang fluks yang merambat searah sumbu x.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan ekspresi gelombang fluks B(x,t) dan menentukan arah rambatannya.</p>
  <h4>Poin bahasan</h4><p>Superposisi tiga fasa seimbang menghasilkan gelombang sinusoidal berjalan [S1]; pembalikan urutan dua fasa langsung membalik arah dorong kereta [S2]; peran pitch kutub τ sebagai setengah panjang gelombang spasial [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>B(x,t) = B_m · cos(ωt − πx/τ); k = π/τ = bilangan gelombang spasial (rad/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kecepatan fasa diperoleh dari d(ωt − πx/τ)/dt = 0 → v_s = ωτ/π = 2τf.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gelombang fluks dengan B_m = 0,8 T, f = 50 Hz (ω = 314,16 rad/s), dan τ = 0,25 m merambat pada v_s = 2 × 0,25 × 50 = 25,0 m/s (90 km/jam). Latihan: Tentukan bilangan gelombang k bila pitch kutub τ = 0,314 m (hasil: 10,0 rad/m).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada gelombang fundamental ruang tanpa harmonik slot.</p>
  <h4>Keterkaitan</h4><p>Landasan matematis induksi arus eddy sekunder LIM (Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Mengira arah gerak medan tidak dapat dibalik tanpa memutar fisik stator.</p>
  </details>
  <details>
  <summary><h3>B. Gaya Dorong Lorentz (F_x) vs Gaya Tarik Normal (F_z)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan komponen gaya tangensial pendorong kereta dari gaya tarik tegak lurus terhadap celah udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gaya tarik normal Maxwell dan menjelaskan dampaknya terhadap suspensi mekanis atau levitasi.</p>
  <h4>Poin bahasan</h4><p>Pada motor linear satu sisi, gaya normal F_z sering 5–10× lebih besar dari gaya dorong F_x [S1]; pemanfaatan gaya normal untuk mengangkat beban pada Maglev EMS [S4]; kebutuhan kekakuan bogie atau double-sided LIM untuk menyeimbangkan F_z [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>F_x = gaya dorong/propulsi (N); F_z = gaya normal tarik/tolak (N); A = luas kutub aktif (m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tekanan magnetik normal Maxwell: p_n = B_g² / (2 · μ_0) dengan μ_0 = 4π × 10⁻⁷ H/m; F_z = p_n · A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kerapatan fluks celah udara B_g = 0,7 T, tekanan tarik normal p_n = 0,49 / (2 × 1,2566e-6) = 194.960 Pa (≈ 19,5 ton gaya/m²!). Untuk luas kutub 0,5 m², F_z = 97,48 kN. Latihan: Hitung tekanan magnetik normal jika B_g dinaikkan menjadi 1,0 T (hasil: 397,9 kPa).</p>
  <h4>Batas Cakupan</h4><p>Asumsi fluks seragam tegak lurus tanpa fringing tepi kutub.</p>
  <h4>Keterkaitan</h4><p>Kritis bagi desain suspensi EMS Maglev pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Hanya menghitung gaya dorong F_x lalu mengabaikan beban tarik vertikal F_z yang jauh lebih besar pada struktur rangka.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Celah Udara Besar terhadap Arus Magnetisasi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan celah udara motor putar (0,5–2 mm) dengan motor linear transportasi (10–15 mm atau hingga 100 mm).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kebutuhan ampere-lilit (MMF) akibat tingginya reluktansi udara.</p>
  <h4>Poin bahasan</h4><p>Celah udara LIM/Maglev umumnya 8–15 mm untuk toleransi rel dan getaran kendaraan [S1][S4]; pada EDS superkonduktor mencapai ~100 mm [S5]; reluktansi udara naik linear sehingga menurunkan faktor daya alami LIM [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>g = panjang celah udara (m); MMF = N · I = H · g (A-lilit); μ_0 = 4π × 10⁻⁷ H/m.</p>
  <h4>Rumus &amp; prosedur</h4><p>MMF_gap = (B_g / μ_0) · g (mengabaikan reluktansi inti besi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk mempertahankan B_g = 0,6 T melintasi celah udara g = 12 mm (0,012 m), dibutuhkan MMF = (0,6 / 1,2566e-6) × 0,012 = 5.730 A-lilit (pada motor putar g = 1 mm cukup 477 A-lilit!). Latihan: Hitung MMF celah udara g = 10 mm jika target B_g = 0,8 T (hasil: 6.366 A-lilit).</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan faktor Carter akibat bukaan slot stator.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa LSM memakai magnet kuat/superkonduktor dan mengapa LIM memiliki cos φ rendah.</p>
  <h4>Kesalahan umum</h4><p>Menganggap celah udara 10 mm dapat ditangani dengan arus eksitasi sekecil motor induksi industri 1 mm.</p>
  </details>
  <details>
  <summary><h3>D. Goodness Factor (G) Laithwaite</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan angka tak berdimensi penentu kualitas konversi energi pada mesin induksi linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung goodness factor G dan menafsirkan pengaruh frekuensi, celah udara, dan konduktivitas.</p>
  <h4>Poin bahasan</h4><p>Formulasi klasik Eric Laithwaite untuk menilai kelayakan motor induksi linear [S2][S3]; G tinggi berarti arus magnetisasi relatif kecil dan efisiensi tinggi [S2]; hubungan G sebanding dengan f · τ² / (ρ_s · g) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>G = Goodness Factor (tanpa satuan); σ = konduktivitas pelat reaksi (S/m); d = tebal pelat reaksi (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>G = (2 · μ_0 · f · τ²) / (π · g · ρ_s), dengan resistansi permukaan ρ_s = 1 / (σ · d).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: LIM memiliki f = 50 Hz, τ = 0,25 m, g = 0,012 m, dan pelat aluminium σ = 3,5e7 S/m setebal 5 mm (ρ_s = 5,71e-6 Ω): G = (2×1,2566e-6×50×0,0625) / (π×0,012×5,71e-6) = 36,5. Latihan: Apa dampak memperlebar celah udara dari 10 mm ke 20 mm terhadap nilai G (hasil: turun separuh)?</p>
  <h4>Batas Cakupan</h4><p>Bentuk 1D ideal sebelum dikoreksi efek tepi transversal.</p>
  <h4>Keterkaitan</h4><p>Parameter desain inti pada optimasi LIM di Bab 3–5.</p>
  <h4>Kesalahan umum</h4><p>Memilih pelat baja karbon tipis murni sebagai konduktor utama tanpa lapisan aluminium sehingga G jatuh drastis.</p>
  </details>
  <details>
  <summary><h3>E. Neraca Daya Elektromagnetik Linier</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan daya celah udara P_ag terhadap gaya dorong dan kecepatan medan jalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung daya mekanik, daya rugi slip, dan daya masukan elektrik.</p>
  <h4>Poin bahasan</h4><p>Hubungan fundamental P_ag = F_x · v_s [S1]; daya mekanik P_mech = F_x · v = (1 − s) · P_ag [S2]; daya panas yang terbuang di pelat reaksi sekunder P_r = s · P_ag [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>P_ag = daya celah udara (W); s = slip; P_mech = daya dorong poros/kereta (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Efisiensi ideal pelat sekunder LIM: η_sec = 1 − s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: LIM menghasilkan gaya dorong F_x = 25 kN dengan v_s = 30 m/s dan kecepatan kereta v = 27 m/s (s = 0,10): P_ag = 25.000 × 30 = 750 kW, P_mech = 675 kW, dan panas di pelat reaksi P_r = 75 kW. Latihan: Hitung panas yang dibuang ke pelat reaksi jika kereta ditahan macet (v = 0, s = 1) dengan gaya dorong 25 kN pada v_s = 30 m/s (hasil: 750 kW penuh!).</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan rugi tembaga primer dan rugi inti besi.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk perhitungan efisiensi energi di Bab 5 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pemanasan pelat reaksi lintasan saat kereta sering melakukan start-stop di stasiun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Konstruksi Motor Induksi Linear (LIM)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bentuk fisik LIM satu sisi vs dua sisi, konstruksi pelat reaksi aluminium-baja, serta susunan lilitan primer.</p>
  <details>
  <summary><h3>A. Single-Sided LIM (SLIM) vs Double-Sided LIM (DLIM)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan konfigurasi satu stator datar terhadap dua stator mengapit pelat reaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih SLIM atau DLIM berdasarkan ruang bawah kendaraan dan keseimbangan gaya normal.</p>
  <h4>Poin bahasan</h4><p>SLIM (Single-Sided) lebih sederhana untuk jalur lintas kota dan bebas celah lintasan rumit [S1]; DLIM (Double-Sided) meniadakan gaya tarik normal neto karena dua gaya tarik saling meniadakan [S2]; DLIM butuh pelat reaksi vertikal sehingga rumit di percabangan rel (wesel) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>SLIM = Single-Sided LIM; DLIM = Double-Sided LIM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada DLIM simetris di tengah celah: F_z,net = F_z1 − F_z2 = 0 N.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kereta transit otomatis perkotaan memilih SLIM di bawah gerbong dan memasang pelat reaksi datar di antara rel agar mudah melewati percabangan rel tanpa benturan. Latihan: Mengapa ketidaksimetrisan posisi 1 mm pada DLIM dapat menimbulkan gaya lateral berbahaya?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aplikasi transportasi berat; conveyor pabrik kecil hanya disinggung singkat.</p>
  <h4>Keterkaitan</h4><p>Dasar pemodelan pelat reaksi pada Subbab 3B.</p>
  <h4>Kesalahan umum</h4><p>Memasang SLIM pada rangka aluminium tipis tanpa memperhitungkan gaya tarik F_z ke bawah yang menarik gerbong.</p>
  </details>
  <details>
  <summary><h3>B. Pelat Reaksi Sekunder: Lapisan Aluminium dan Back-Iron</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa sekunder SLIM wajib menggabungkan lembaran konduktif (Al/Cu) dengan pelat baja belakang (back-iron).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi ganda lapisan aluminium (arus eddy) dan baja (jalur fluks balik).</p>
  <h4>Poin bahasan</h4><p>Aluminium (tebal 4–8 mm) menyediakan jalur resistansi rendah untuk arus induksi penghasil gaya dorong [S1]; baja karbon laminasi atau padat di bawahnya menurunkan reluktansi fluks magnetik [S1]; efek gaya tolak levitasi kecil akibat eddy current pada frekuensi tinggi [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>d_Al = tebal aluminium (mm); d_Fe = tebal pelat baja belakang (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Celah udara magnetik efektif = g_fisik + d_Al (karena permeabilitas relatif aluminium μ_r ≈ 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika jarak fisik dari permukaan primer ke atas pelat aluminium adalah 10 mm dan tebal aluminium 5 mm, maka celah udara magnetik efektif yang ditembus fluks hingga baja adalah 15 mm! Latihan: Mengapa pelat aluminium umumnya dipilih dibanding tembaga untuk lintasan transportasi sepanjang puluhan kilometer?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses pengelasan/ekstrusi industri pelat reaksi.</p>
  <h4>Keterkaitan</h4><p>Memengaruhi resistansi sekunder ekuivalen R_2 pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mempertebal aluminium secara ekstrem tanpa memperhitungkan bertambahnya celah udara magnetik efektif.</p>
  </details>
  <details>
  <summary><h3>C. Primer Pendek (Short Primary) vs Sekunder Pendek</h3></summary>
  <p><strong>Catatan:</strong> Menentukan lokasi penempatan belitan aktif 3-fasa antara diletakkan di kereta atau diletakkan di lintasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan analisis trade-off biaya modal infrastruktur vs berat dan daya kendaraan.</p>
  <h4>Poin bahasan</h4><p>Short primary (primer di kereta, pelat aluminium di rel) sangat hemat biaya untuk lintasan panjang seperti metro/airport shuttle [S1]; short secondary (stator di rel, magnet/pelat di kereta) cocok untuk peluncur jarak pendek atau lift/roller coaster [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>CAPEX = belanja modal jalur; On-board = peralatan terpasang di kereta.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio panjang aktif: L_primary / L_route jauh di bawah 1 untuk sistem metro short-primary.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jalur metro sepanjang 20 km menggunakan short primary cukup membawa unit LIM sepanjang ~2,5 m di setiap gerbong (total di bawah 15 m lilitan aktif per kereta) dibandingkan melilit tembaga sepanjang 20.000 m lintasan. Latihan: Sebutkan satu keuntungan utama sistem short secondary pada wahana peluncur magnetik jarak 100 m.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan catu daya pihak ketiga (third rail) dirujuk ke Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjadi titik awal pemahaman perbedaan LIM metro dan LSM Maglev Shanghai.</p>
  <h4>Kesalahan umum</h4><p>Memilih short primary namun lupa bahwa kendaraan tetap membutuhkan kolektor arus listrik eksternal atau baterai besar.</p>
  </details>
  <details>
  <summary><h3>D. Belitan Setengah Terisi (Half-Filled End Slots)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan masalah ujung inti primer yang terbuka dan ketidakseimbangan impedansi ketiga fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi penyebab static end effect pada ujung masuk dan keluar motor linear.</p>
  <h4>Poin bahasan</h4><p>Pada motor putar, slot bersambung melingkar tanpa ujung; pada LIM, kedua ujung memiliki kopling magnetik tidak simetris (static end effect) [S1]; penggunaan belitan dua lapis dengan slot ujung setengah terisi menekan ketidakseimbangan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Z_U ≠ Z_V ≠ Z_W = ketidakseimbangan impedansi fasa statis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penyusunan urutan slot: jumlah kutub genap dan lilitan bertingkat membantu meratakan arus tiga fasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran impedansi pada LIM 6-kutub menunjukkan selisih 8–12% antara fasa ujung dan fasa tengah saat diam (static end effect) sebelum diputar atau dicatu frekuensi tinggi [S1]. Latihan: Mengapa static end effect tidak pernah muncul pada motor induksi putar konvensional?</p>
  <h4>Batas Cakupan</h4><p>Rincian diagram slot belitan penuh tidak digambarkan.</p>
  <h4>Keterkaitan</h4><p>Mengantarkan pembaca ke dynamic end effect saat kereta bergerak cepat di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menyangka ketidakseimbangan arus fasa 5–10% pada LIM statis pasti menandakan kerusakan isolasi belitan.</p>
  </details>
  <details>
  <summary><h3>E. Pendinginan Primer LIM di Bawah Rangka Kereta</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pembuangan panas lilitan tembaga dan laminasi primer di ruang sempit bawah lantai kendaraan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih antara pendinginan udara paksa (forced air) atau pendinginan cair sesuai siklus akselerasi.</p>
  <h4>Poin bahasan</h4><p>Kerapatan arus slot tinggi saat start menghasilkan rugi I²R signifikan [S1]; aliran udara alami dari kecepatan kereta (ram-air) tidak membantu saat kereta berhenti di stasiun [S5]; proteksi suhu belitan memakai sensor PT100/RTD [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>PT100 = sensor suhu resistansi platina; Kelas H = batas isolasi 180 °C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kenaikan suhu tunak: ΔT = P_loss / (h · A_surface).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika rugi tembaga dan besi satu unit LIM adalah 18 kW dan batas kenaikan suhu ΔT = 90 K, koefisien pembuangan panas efektif h·A harus minimal 18.000 / 90 = 200 W/K agar suhu aman. Latihan: Sebutkan satu alasan mengapa motor bawah lantai rentan terhadap debu logam dan air hujan.</p>
  <h4>Batas Cakupan</h4><p>Simulasi aerodinamika kolong kereta berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi termal operasional Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan pendinginan angin pasif untuk kereta metro yang berhenti setiap 90 detik di stasiun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Efek Ujung (End Effects) dan Efek Tepi Transversal pada LIM</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas fenomena elektromagnetik khas motor linear yang menurunkan gaya dorong dan efisiensi pada kecepatan tinggi.</p>
  <details>
  <summary><h3>A. Mekanisme Dynamic End Effect (Arus Eddy Masuk dan Keluar)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan timbulnya arus induksi penolak saat pelat reaksi baru memasuki tepi depan (entry) primer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa LIM kehilangan daya dorong bahkan saat beroperasi mendekati kecepatan sinkron.</p>
  <h4>Poin bahasan</h4><p>Menurut hukum Lenz, pelat reaksi dingin yang masuk ke bawah primer menolak perubahan fluks mendadak (dynamic end effect) [S1]; terbentuk gelombang arus peredam yang memperlemah fluks celah udara di tepi masuk [S1][S2]; efek ini memburuk drastis seiring naiknya kecepatan kendaraan [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>L_p = panjang inti primer (m); τ_e = konstanta waktu peluruhan arus sekunder (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Indikator keparahan efek ujung: rasio jarak tempuh peluruhan v · τ_e dibandingkan panjang primer L_p.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kecepatan rendah 10 m/s, arus transien masuk cepat luruh di ujung awal primer; namun pada 100 m/s (360 km/jam), waktu lintas pelat melewati primer sepanjang 3 m hanya 30 ms sehingga hampir seluruh panjang primer terganggu efek ujung! Latihan: Mengapa jumlah kutub yang lebih banyak (primer lebih panjang) membantu meredam persentase rugi efek ujung?</p>
  <h4>Batas Cakupan</h4><p>Solusi persamaan diferensial medan 2D/3D penuh dirujuk ke literatur Boldea/Pai [S3].</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batas efisiensi LIM yang berada di bawah LSM pada kecepatan di atas 250 km/jam.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus motor induksi putar murni untuk memprediksi gaya LIM kecepatan tinggi tanpa faktor koreksi efek ujung.</p>
  </details>
  <details>
  <summary><h3>B. Rangkaian Ekuivalen LIM dengan Faktor Koreksi Duncan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara memodifikasi model rangkaian ekuivalen motor induksi putar dengan koefisien tak berdimensi Q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor pelemahan arus magnetisasi akibat efek ujung dinamis.</p>
  <h4>Poin bahasan</h4><p>Model klasik Duncan memperkenalkan faktor Q = D · R_2 / (L_2 · v) [S2]; penurunan reaktansi magnetisasi efektif X_m menjadi X_m · [1 − (1 − e⁻Q)/Q] [S2]; peningkatan resistansi sekunder efektif dan arus primer [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Q = faktor non-dimensi Duncan; D = panjang primer (m); R_2/L_2 = rasio peluruhan sekunder.</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktor koreksi fluks Duncan: f(Q) = (1 − e⁻Q) / Q; X_m,eff = X_m · (1 − f(Q)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika Q = 2,0, maka f(Q) = (1 − e⁻²)/2 = 0,432, sehingga reaktansi magnetisasi efektif turun menjadi 56,8% dari nilai ideal tanpa efek ujung (penurunan gaya dorong sangat nyata!). Latihan: Hitung f(Q) ketika kereta makin cepat dan Q turun menjadi 1,0 (hasil: 0,632 — rugi makin berat!).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi rekayasa faktor Q tanpa derivasi panjang.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan analisis kurva gaya-kecepatan pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan penurunan X_m saat merancang rating arus puncak inverter VVVF.</p>
  </details>
  <details>
  <summary><h3>C. Efek Tepi Transversal (Transverse Edge Effect)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis jalur balik arus eddy di sisi kiri dan kanan pelat reaksi yang memperbesar resistansi efektif sekunder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan lebar pelat reaksi (overhang) optimum agar arus balik mudah mengalir.</p>
  <h4>Poin bahasan</h4><p>Arus sekunder tidak hanya mengalir lurus ke samping melainkan melengkung kembali di tepi lebar pelat [S1][S2]; pelat yang terlalu sempit menaikkan resistansi R_2 dan menurunkan gaya dorong [S2]; praktik umum memberi lebar lebih (overhang) sekitar 0,2–0,4 kali pitch kutub di tiap sisi [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>w_p = lebar inti primer (m); w_s = lebar pelat reaksi sekunder (m); c = overhang = (w_s − w_p)/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekomendasi praktis overhang: c ≈ 0,25 · τ di sisi kiri dan kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Primer LIM selebar w_p = 0,30 m dengan pitch kutub τ = 0,24 m sebaiknya dipasangi pelat aluminium selebar w_s ≈ 0,30 + 2 × (0,25 × 0,24) = 0,42 m. Latihan: Mengapa overhang berlebihan (misal 1,0 m tiap sisi) tidak ekonomis secara rekayasa?</p>
  <h4>Batas Cakupan</h4><p>Distribusi arus eddy tepi 3D dirujuk ke metode numerik elemen hingga.</p>
  <h4>Keterkaitan</h4><p>Melengkapi desain dimensi pelat reaksi Bab 3B.</p>
  <h4>Kesalahan umum</h4><p>Memotong pelat aluminium tepat sama lebar dengan inti besi primer sehingga memicu rugi panas tepi ekstrem.</p>
  </details>
  <details>
  <summary><h3>D. Efek Kulit (Skin Effect) pada Pelat Reaksi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kedalaman penetrasi arus bolak-balik pada pelat aluminium dan baja belakang saat frekuensi slip naik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung skin depth δ dan menghindari ketebalan aluminium yang sia-sia.</p>
  <h4>Poin bahasan</h4><p>Frekuensi slip f_2 = s · f menentukan seberapa dalam arus induksi menembus pelat konduktif [S2]; kedalaman penetrasi mengecil saat start (s = 1) sehingga resistansi sekunder efektif meningkat [S1]; pada pelat baja belakang, skin depth jauh lebih tipis akibat permeabilitas μ_r besar [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>δ = √(ρ / (π · f_2 · μ_0 · μ_r)); ρ_Al ≈ 2,82 × 10⁻⁸ Ω·m.</p>
  <h4>Rumus &amp; prosedur</h4><p>δ_Al (mm) ≈ 84,6 / √(f_2 [Hz]).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat kereta mulai bergerak (s = 1) dengan f = 10 Hz, f_2 = 10 Hz sehingga skin depth aluminium δ_Al ≈ 84,6 / √10 = 26,8 mm (arus merata di pelat 5 mm). Bila f_2 naik menjadi 100 Hz, δ_Al menyusut menjadi 8,46 mm. Latihan: Hitung skin depth aluminium pada frekuensi slip 50 Hz (hasil: 11,96 mm).</p>
  <h4>Batas Cakupan</h4><p>Asumsi pelat homogen isotropik pada suhu ruang.</p>
  <h4>Keterkaitan</h4><p>Memengaruhi pemilihan ketebalan d_Al pada Bab 3B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai frekuensi catu f alih-alih frekuensi slip f_2 = s·f saat menghitung skin depth sekunder.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Desain untuk Menekan Rugi Efek Ujung</h3></summary>
  <p><strong>Catatan:</strong> Merangkum langkah praktis meminimalkan rugi efek ujung pada kereta transit perkotaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun spesifikasi jumlah kutub, frekuensi operasi, dan celah udara untuk menekan efek ujung.</p>
  <h4>Poin bahasan</h4><p>Memilih jumlah kutub ≥ 6–8 agar porsi ujung terhadap panjang total mengecil [S1]; menjaga kecepatan operasi pada kelas 60–120 km/jam untuk LIM [S1]; penggunaan belitan kompensasi tepi atau transisi ke LSM bila target melampaui 200 km/jam [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>p_min = jumlah kutub minimum rekomendasi (6–8 kutub).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria peralihan teknologi: bila v_cruise di atas 180–200 km/jam, evaluasi LSM karena efek ujung LIM makin dominan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kereta bandara yang melaju 100 km/jam memilih LIM 8 kutub (panjang 2,4 m) agar efisiensi terjaga ~70–75%; proyek antar kota 400 km/jam beralih sepenuhnya ke LSM tanpa slip. Latihan: Sebutkan dua cara mekanis dan satu cara elektris untuk mengurangi kerugian tepi pada LIM.</p>
  <h4>Batas Cakupan</h4><p>Rangkuman praktis sebelum masuk ke kurva kinerja LIM di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis fenomena khas LIM.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan desain LIM 4 kutub pendek pada kereta berkecepatan 250 km/jam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Slip, Karakteristik Gaya–Kecepatan, dan Efisiensi LIM</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis definisi slip linear, kurva gaya dorong terhadap kecepatan, faktor daya rendah, dan kendali V/f untuk LIM.</p>
  <details>
  <summary><h3>A. Definisi Slip Linear dan Frekuensi Arus Sekunder</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus slip s terhadap kecepatan medan jalan v_s dan kecepatan aktual kendaraan v.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kecepatan aktual, slip optimum, dan frekuensi arus eddy di pelat reaksi.</p>
  <h4>Poin bahasan</h4><p>Slip s = (v_s − v) / v_s bernilai 1 saat diam (v = 0) dan 0 saat kecepatan sinkron [S1][S2]; pada mode pengereman regeneratif slip bernilai negatif (s di bawah 0) [S2]; frekuensi slip f_2 = s · f menentukan besar gaya dorong [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>s = slip (tanpa satuan atau %); v_s = 2τf; v = kecepatan kendaraan (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>v = v_s · (1 − s); f_2 = s · f.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: LIM ber-pitch kutub τ = 0,25 m dicatu 40 Hz (v_s = 20 m/s = 72 km/jam) menggerakkan kereta pada 64,8 km/jam (18 m/s); maka slip s = (20 − 18)/20 = 0,10 (10%) dan f_2 = 0,10 × 40 = 4,0 Hz. Latihan: Hitung slip dan frekuensi sekunder jika kereta melambat saat pengereman listrik sementara v_s diturunkan menjadi 16 m/s (v tetap 18 m/s → s = −0,125, mode generator!).</p>
  <h4>Batas Cakupan</h4><p>Slip tidak boleh dibiarkan nol saat menghasilkan dorongan pada LIM.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung perancangan kendali slip konstan pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira slip LIM sama kecilnya (1–3%) dengan motor induksi putar pabrik (pada LIM tipikal 8–15%).</p>
  </details>
  <details>
  <summary><h3>B. Kurva Gaya Dorong–Kecepatan dan Gaya Puncak</h3></summary>
  <p><strong>Catatan:</strong> Memetakan hubungan non-linear antara gaya dorong F_x terhadap slip dari start hingga sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca titik kerja stabil dan gaya dorong puncak untuk akselerasi tanjakan.</p>
  <h4>Poin bahasan</h4><p>Bentuk kurva mirip mesin induksi putar namun lebih landai akibat resistansi sekunder besar dan efek ujung [S1]; gaya dorong maksimum terjadi pada slip kritis s_m yang tinggi (sering 0,15–0,30) [S2]; gaya dorong turun ke nol (atau negatif tipis akibat efek ujung!) di v = v_s [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>s_m = slip saat gaya dorong puncak; F_max = gaya dorong puncak (N).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan Kloss: F_x(s) / F_max ≈ 2 / (s/s_m + s_m/s).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: LIM memiliki F_max = 30 kN pada s_m = 0,20; pada titik kerja s = 0,10, gaya dorongnya F_x = 30 × 2 / (0,5 + 2) = 24,0 kN. Latihan: Hitung gaya dorong LIM tersebut saat start penuh (s = 1,0 → 2 / (5 + 0,2) = 38,5% dari F_max = 11,54 kN).</p>
  <h4>Batas Cakupan</h4><p>Formula Kloss adalah pendekatan klasik tanpa efek ujung dinamis kuat.</p>
  <h4>Keterkaitan</h4><p>Menentukan strategi akselerasi inverter VVVF Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan kereta secara kontinu di daerah tidak stabil (s di atas s_m) sehingga arus besar tetapi dorongan kecil.</p>
  </details>
  <details>
  <summary><h3>C. Faktor Daya Rendah dan Pengaruh terhadap Rating kVA Inverter</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa faktor daya LIM umumnya hanya 0,45–0,65 dibandingkan motor putar 0,85+.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kapasitas daya semu (kVA) inverter yang dibutuhkan untuk beban LIM.</p>
  <h4>Poin bahasan</h4><p>Celah udara besar dan kebocoran fluks tepi menyebabkan arus magnetisasi reaktif tinggi [S1]; konsekuensinya rating kVA inverter VVVF jauh melampaui daya mekanik poros [S4]; perbandingan faktor daya terhadap efisiensi keseluruhan [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>cos φ = faktor daya; S = daya semu (kVA) = P_in / cos φ.</p>
  <h4>Rumus &amp; prosedur</h4><p>S_inv = P_mech / (η · cos φ).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk menghasilkan daya mekanik P_mech = 200 kW dengan efisiensi LIM η = 0,72 dan faktor daya cos φ = 0,55, daya input aktif P_in = 277,8 kW dan kapasitas inverter wajib minimal S_inv = 277,8 / 0,55 = 505 kVA! Latihan: Hitung penurunan kebutuhan kVA inverter jika desain baru berhasil menaikkan cos φ dari 0,55 ke 0,68 (hasil: 408,5 kVA).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompensasi bank kapasitor tetap (karena frekuensi inverter variabel).</p>
  <h4>Keterkaitan</h4><p>Kritis dalam menentukan biaya elektronika daya gerbong Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Membeli inverter ber-rating kVA tepat sama dengan angka daya kW mekanis motor.</p>
  </details>
  <details>
  <summary><h3>D. Efisiensi LIM vs Motor Induksi Putar</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan perbandingan jujur antara efisiensi LIM (65–80%) terhadap motor induksi putar (90–95%).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan kehilangan efisiensi LIM dan situasi kapan keunggulannya tetap sepadan.</p>
  <h4>Poin bahasan</h4><p>Rugi utama berasal dari slip tinggi (8–15%), arus magnetisasi besar, dan efek ujung dinamis [S1]; pada sistem metro, hilangnya rugi girboks dan penurunan biaya perawatan roda menutupi selisih efisiensi listrik [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>η_LIM = P_mech / P_elec_in.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas atas teoretis efisiensi sekunder = (1 − s); misal s = 0,12 → η_sec maks 88% (sebelum rugi primer dan efek ujung).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika η_sec = 0,88 (s = 12%), rugi primer dan efek ujung memangkas faktor 0,85 lagi, sehingga efisiensi listrik bersih LIM sekitar 0,88 × 0,85 = 74,8%. Latihan: Sebutkan dua keunggulan operasional kereta LIM di kota berbukit bersalju yang membuatnya dipilih meski efisiensi motor lebih rendah.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi biaya siklus hidup (LCC) lengkap dirujuk ke Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menjadi perbandingan langsung terhadap efisiensi tinggi LSM pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan efisiensi LIM mencapai 94% seperti motor induksi pabrik ber-celah udara 0,8 mm.</p>
  </details>
  <details>
  <summary><h3>E. Pengereman Listrik pada LIM (Plugging vs Regeneratif)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara memperlambat kereta tanpa kampas rem melalui pembalikan urutan fasa atau slip negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan pengereman regeneratif (s negatif) dari plugging (arus besar berlawanan).</p>
  <h4>Poin bahasan</h4><p>Regeneratif terjadi saat frekuensi inverter diturunkan sedikit di bawah kecepatan kereta (v_s di bawah v) sehingga daya mengalir kembali ke catu/resistor [S2]; plugging membalik arah medan mendadak (panas ekstrem di pelat reaksi) [S1]; pengereman darurat tetap memakai bantalan rem mekanis cadangan [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>v_s di bawah v → mode generator (regeneratif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan aman: jaga slip negatif pada rentang −0,08 hingga −0,15 saat pengereman regeneratif terkendali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kereta melaju 20 m/s dengan τ = 0,25 m; untuk rem regeneratif slip −0,10, atur v_s = 20 / (1 − (−0,10)) = 18,18 m/s (frekuensi inverter f = 36,36 Hz). Latihan: Mengapa rem mekanis tetap wajib terpasang sebagai cadangan pada kereta LIM?</p>
  <h4>Batas Cakupan</h4><p>Detail rangkaian chopper resistor rem tidak diulas mendalam.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan sistem kendali daya Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan mode plugging terus-menerus di kecepatan tinggi yang memanaskan pelat reaksi aluminium melewati batas aman.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pengendalian Inverter dan Aplikasi Transportasi LIM</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi kendali VVVF untuk menjaga slip konstan pada LIM serta penerapannya di metro otomatis dan peluncur industri.</p>
  <details>
  <summary><h3>A. Kendali Frekuensi Slip Konstan pada Inverter VVVF</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana kontroler membaca kecepatan kereta lalu menambahkan offset frekuensi slip tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang persamaan pengaturan frekuensi inverter f_cmd = (v / 2τ) + f_slip.</p>
  <h4>Poin bahasan</h4><p>Dengan menjaga frekuensi slip f_2 optimal (umumnya 3–8 Hz), LIM selalu menghasilkan gaya dorong maksimum per ampere di segala kecepatan [S2]; menghindari lonjakan arus saat start 0 km/jam [S1]; integrasi umpan balik sensor kecepatan [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>f_cmd = frekuensi perintah inverter (Hz); f_slip = frekuensi slip target (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mode traksi: f_cmd = (v / 2τ) + f_slip; Mode rem: f_cmd = (v / 2τ) − f_slip.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kereta LIM (τ = 0,25 m) melaju 15 m/s dengan target f_slip = 5 Hz; frekuensi dasar v/(2τ) = 30 Hz, sehingga inverter disetel f_cmd = 35 Hz (slip = 5/35 = 14,3%). Latihan: Tentukan frekuensi perintah saat kecepatan kereta masih 0 m/s (start) dengan target f_slip = 6 Hz (hasil: 6 Hz).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kendali skalar slip konstan; detail observer FOC LIM dirujuk ke penelitian lanjutan [S3].</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung rumus slip Bab 5A.</p>
  <h4>Kesalahan umum</h4><p>Menyuplai frekuensi tetap 50 Hz dari diam sehingga arus start melonjak tanpa menghasilkan torsi optimal.</p>
  </details>
  <details>
  <summary><h3>B. Kompensasi Variasi Celah Udara akibat Beban Penumpang</h3></summary>
  <p><strong>Catatan:</strong> Menangani penurunan pegas suspensi ketika kereta penuh penumpang yang mengubah jarak celah udara g.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan pengaruh perubahan g sebesar ±3 mm terhadap arus dan gaya tarik normal.</p>
  <h4>Poin bahasan</h4><p>Ketika gerbong penuh, pegas suspensi tertekan sehingga celah udara mengecil (gaya dorong dan gaya tarik F_z sama-sama naik!) [S1]; pemantauan jarak celah udara dengan sensor jarak induktif [S4]; penyesuaian tegangan V/f adaptif [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>g_nom = celah nominal (mm); Δg = simpangan suspensi akibat beban.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perubahan gaya normal mendekati kebalikan kuadrat jarak (F_z ~ 1/g²) bila arus tetap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila arus dijaga konstan dan celah udara menyempit dari 12 mm ke 9 mm (rasio 0,75), reluktansi turun 25% sehingga fluks meningkat dan gaya tarik F_z dapat melonjak hingga ~77% bila tidak dikompensasi! Latihan: Mengapa bogie LIM dilengkapi roda penyeimbang kaku (steerable bogie)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain suspensi udara (air-spring) mekanis.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan dinamika suspensi ke kendali inverter.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas celah udara minimum sehingga pelat primer menyentuh dan menggores pelat aluminium saat melewati lengkungan rel.</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi Metro Otomatis Perkotaan (SkyTrain & MRT)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis profil operasional kereta LIM untuk jarak antar-stasiun pendek dan rute berbukit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai kecocokan LIM untuk koridor transit perkotaan berkecepatan 60–100 km/jam.</p>
  <h4>Poin bahasan</h4><p>Kemampuan menanjak curam hingga 6% (dibanding ~3% rel konvensional) [S5]; radius tikungan tajam dan profil terowongan lebih rendah karena motor tipis datar [S1]; contoh operasional metro otomatis tanpa masinis (Vancouver SkyTrain, Kelana Jaya LRT) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Grade = kemiringan tanjakan (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya tanjakan ekstra: F_grade = m · g · (Grade/100).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kereta bermassa 60 ton mendaki tanjakan 6% membutuhkan gaya tambahan F_grade = 60.000 × 9,81 × 0,06 = 35,32 kN (dipenuhi mulus oleh LIM meski lintasan basah atau bersalju!). Latihan: Hitung daya mekanis tambahan yang dibutuhkan untuk mendaki tanjakan 6% tersebut pada kecepatan 15 m/s (hasil: 529,8 kW).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi sistem persinyalan CBTC berada di luar lingkup buku motor.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan implementasi nyata seluruh Bab 3–5.</p>
  <h4>Kesalahan umum</h4><p>Memasang LIM pada jalur antar-kota sangat panjang berkecepatan tinggi yang lebih efisien memakai LSM.</p>
  </details>
  <details>
  <summary><h3>D. Aplikasi Peluncur Industri dan Sistem Konveyor Cepat</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan penggunaan stator LIM stasioner untuk akselerasi tinggi jarak pendek (launching).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gaya dorong dan panjang lintasan yang dibutuhkan untuk mencapai kecepatan target.</p>
  <h4>Poin bahasan</h4><p>Penerapan kinematika lurus v² = 2 · a · s [S4]; keuntungan tidak ada tali/katrol putus untuk peluncuran berulang [S2]; disipasi panas di antara interval peluncuran [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>a = percepatan (m/s²); L_launch = panjang lintasan aktif (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>F_req = m · v_target² / (2 · L_launch) + F_drag.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kereta uji/wahana bermassa 2.000 kg harus dipercepat dari 0 ke 30 m/s (108 km/jam) dalam lintasan L = 45 m; dibutuhkan percepatan a = 900 / 90 = 10 m/s² (~1 g) dan gaya dorong F = 20.000 N (20 kN). Latihan: Hitung waktu tempuh akselerasi tersebut (hasil: 3,0 detik).</p>
  <h4>Batas Cakupan</h4><p>Peluncur elektromagnetik militer (EMALS) hanya disinggung sebagai konsep prinsip.</p>
  <h4>Keterkaitan</h4><p>Penerapan tipe short secondary Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Merancang catu daya peluncur tanpa kapasitor/flywheel penyangga sehingga daya puncak menjatuhkan jaringan PLN lokal.</p>
  </details>
  <details>
  <summary><h3>E. Komparasi Sistem Traksi LIM vs Rel Baja Konvensional</h3></summary>
  <p><strong>Catatan:</strong> Menyusun perbandingan objektif parameter teknik antara kereta transit LIM dan EMU putar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan kapan biaya ekstra pelat reaksi sebanding dengan penghematan terowongan dan perawatan.</p>
  <h4>Poin bahasan</h4><p>LIM memiliki tinggi lantai lebih rendah sehingga memangkas biaya galian terowongan metro [S1]; lebih senyap di tikungan tajam [S5]; konsumsi listrik traksi sedikit lebih tinggi karena faktor daya dan celah udara [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>EMU = Electric Multiple Unit; LCC = Life-Cycle Cost.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi keputusan: bandingkan penghematan CAPEX terowongan + OPEX perawatan vs kenaikan OPEX listrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di kota padat dengan ruang bawah tanah terbatas, pengurangan diameter terowongan sebesar 0,5 m berkat profil tipis LIM mampu menghemat biaya konstruksi sipil secara signifikan dibanding selisih daya listrik tahunan. Latihan: Sebutkan dua parameter kondisi cuaca/geografi yang paling menguntungkan LIM.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan biaya sipil terowongan rinci.</p>
  <h4>Keterkaitan</h4><p>Penutup bagian LIM sebelum beralih ke bagian LSM di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menilai LIM semata-mata dari angka efisiensi motor tanpa melihat sistem terowongan dan adhesi secara keseluruhan.</p>
  </details>
  <details>
  <summary><h3>F. Transisi Teknis dari LIM ke LSM untuk Kecepatan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan batas fisik mengapa di atas ~200 km/jam arsitektur beralih dari induksi berslip ke sinkron tanpa slip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum tiga pemicu teknis perpindahan teknologi menuju LSM Maglev.</p>
  <h4>Poin bahasan</h4><p>Efek ujung dinamis LIM menggerus gaya dorong di atas 150–200 km/jam [S1]; rugi panas slip di pelat aluminium makin besar [S2]; LSM menghilangkan arus sekunder dan slip sehingga efisiensi di atas 85% dapat dicapai pada 400+ km/jam [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>v_cross = kecepatan batas ekonomis peralihan LIM → LSM (~150–200 km/jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan: LIM (s ≈ 10%, η ≈ 70%) vs LSM (s = 0%, η ≈ 85–90%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada daya propulsi 10 MW di 400 km/jam, efisiensi LIM 65% akan membuang rugi panas 5,38 MW, sedangkan LSM 88% hanya membuang 1,36 MW (hemat 4,02 MW panas dan daya!). Latihan: Jelaskan mengapa LSM tidak mengalami dynamic end effect seperti LIM pada pelat aluminium.</p>
  <h4>Batas Cakupan</h4><p>Jembatan analitis menuju Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bagian LIM (Bab 3–6) ke Bagian LSM (Bab 7–9).</p>
  <h4>Kesalahan umum</h4><p>Menganggap menaikkan tegangan baterai pada LIM saja sudah cukup untuk menembus 430 km/jam secara efisien.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Konstruksi dan Prinsip Motor Sinkron Linear (LSM)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas arsitektur motor sinkron linear stator panjang yang menggerakkan kereta Maglev kecepatan tinggi.</p>
  <details>
  <summary><h3>A. Arsitektur Stator Panjang (Long Stator) di Guideway</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep penempatan lilitan 3-fasa aktif di sepanjang lintasan sementara magnet/elektromagnet berada di kereta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keuntungan efisiensi serta konsekuensi beban infrastruktur stator panjang.</p>
  <h4>Poin bahasan</h4><p>Pada LSM stator panjang (seperti Transrapid Shanghai), tenaga penggerak disuplai dari gardu darat langsung ke lintasan [S4]; kendaraan tidak perlu membawa trafo berat atau inverter traksi megawatt di atas kereta [S5]; lilitan dibagi dalam segmen-segmen (sections) untuk menjaga efisiensi [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Long Stator = lilitan 3-fasa tertanam pada guideway; Section = segmen aktif lintasan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kecepatan kereta selalu tepat sama dengan kecepatan medan jalan: v = v_s = 2 · τ · f (slip s = 0!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Transrapid SMT Shanghai berpanjang rute ~30 km, hanya segmen lintasan tempat kereta berada saja yang diaktifkan oleh gardu traksi sehingga rugi kabel panjang tetap terkendali [S4]. Latihan: Sebutkan dua keuntungan berat kereta yang jauh lebih ringan akibat inverter diletakkan di darat.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan gardu konverter darat dirinci di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Fondasi sistem propulsi Shanghai Maglev (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh panjang 30 km lintasan LSM dinyalakan penuh serentak sepanjang waktu.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi Lilitan Kabel Tiga Fasa Bergelombang (Meander/Cable Winding)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana kabel berisolasi tegangan menengah dirangkai membentuk kutub-kutub stator sepanjang rel layang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung panjang lintasan per segmen dan kebutuhan panjang kabel.</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan paket laminasi stator di sisi bawah lintasan T-beam guideway [S4]; kabel daya tegangan menengah diletakkan bergantian membentuk pitch kutub τ seragam [S4]; keandalan isolasi terhadap hujan, salju, dan petir [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>L_sec = panjang satu segmen sakelar lintasan (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah kutub per segmen = L_sec / τ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu segmen stator sepanjang 1.000 m dengan pitch kutub τ = 0,258 m memiliki sekitar 3.876 kutub magnet berurutan. Latihan: Jika panjang kereta adalah 153,6 m [S5], berapa persen panjang segmen 1.000 m yang tertutup oleh badan kereta (hasil: 15,36%)?</p>
  <h4>Batas Cakupan</h4><p>Rincian fabrikasi isolasi XLPE tegangan menengah dikecualikan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tata letak guideway Maglev Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Membuat satu segmen stator terlalu panjang (misal 15 km) sehingga rugi tembaga I²R melonjak jauh melebihi beban kereta.</p>
  </details>
  <details>
  <summary><h3>C. Medan Eksitasi Kendaraan: Elektromagnet EMS vs Superkonduktor EDS</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua sumber medan magnet bergerak pada badan kereta Maglev.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan magnet normal terkendali (EMS) dari koil superkonduktor (EDS).</p>
  <h4>Poin bahasan</h4><p>EMS (Transrapid Shanghai) memakai elektromagnet berinti besi yang menarik ke atas menuju stator [S4][S5]; EDS (JR Central L0) memakai magnet superkonduktor niobium-titanium (NbTi) bersuhu kriogenik [S5]; medan superkonduktor sangat kuat memungkinkan celah udara ~100 mm [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>EMS = Electromagnetic Suspension; EDS = Electrodynamic Suspension.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan celah udara: EMS ≈ 8–10 mm [S5] vs EDS ≈ 80–100 mm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Shanghai Transrapid, elektromagnet on-board menahan kereta mengambang tepat sekitar 1 cm (~10 mm) di bawah guideway bahkan saat kereta berhenti diam [S5]. Latihan: Mengapa EDS memerlukan sistem pendingin helium cair sedangkan EMS cukup memakai catu daya DC biasa?</p>
  <h4>Batas Cakupan</h4><p>Fisika kuanta superkonduktivitas dirujuk ke bidang Fisika.</p>
  <h4>Keterkaitan</h4><p>Dasar perbandingan studi kasus Shanghai (Bab 13) dan Jepang (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Mengira magnet permanen biasa tanpa kontrol arus mampu mempertahankan levitasi stabil menurut teorema Earnshaw.</p>
  </details>
  <details>
  <summary><h3>D. Sudut Daya (Load Angle δ) dan Gaya Dorong LSM</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan sinusoidal antara gaya dorong kereta terhadap sudut fasa antara fluks stator dan magnet kendaraan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gaya dorong LSM serta risiko kehilangan sinkronisasi (pull-out).</p>
  <h4>Poin bahasan</h4><p>Persamaan gaya dorong LSM sebanding dengan sin(δ) [S4]; dorongan maksimum per ampere terjadi pada δ = 90° listrik [S4]; pengendali gardu wajib mengetahui posisi presisi kereta (sentimeter) agar δ tidak melampaui 90° [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>δ = sudut beban/daya listrik (°); F_max = gaya dorong pull-out (N).</p>
  <h4>Rumus &amp; prosedur</h4><p>F_x = F_max · sin(δ).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika gaya puncak LSM adalah 300 kN pada δ = 90°, operasi stabil pada sudut δ = 60° menghasilkan gaya dorong F_x = 300 × sin(60°) = 259,8 kN (margin sinkronisasi aman!). Latihan: Apa yang terjadi jika beban angin membuat δ melonjak melewati 90° dan tidak dikoreksi inverter?</p>
  <h4>Batas Cakupan</h4><p>Pengaruh reluktansi kecil diabaikan pada model dasar.</p>
  <h4>Keterkaitan</h4><p>Analog dengan sudut 90° pada BLDC (Buku 19), diperbesar ke skala kereta.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan LSM secara open-loop tanpa sensor posisi presisi sehingga kereta kehilangan sinkronisasi mendadak.</p>
  </details>
  <details>
  <summary><h3>E. Efisiensi dan Faktor Daya Tinggi pada LSM</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan fundamental LSM terhadap LIM dari sisi ketiadaan slip dan rugi pelat sekunder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan peningkatan efisiensi propulsi LSM dibanding LIM.</p>
  <h4>Poin bahasan</h4><p>Ketiadaan arus eddy sekunder dan slip nol menaikkan efisiensi mesin mendekati 85–92% [S4]; faktor daya dapat dikendalikan mendekati 1,0 dengan mengatur sudut fasa arus stator [S4]; rugi dominan berpindah ke kabel segmen lintasan [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>η_LSM = P_mech / (P_mech + P_cu,sec + P_fe + P_inv).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rugi utama segmen: P_cu,sec = 3 · I² · R_segmen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila gardu menyalurkan daya listrik 12 MW dengan rugi kabel segmen 1,1 MW dan rugi inverter 0,5 MW, daya mekanik kereta mencapai 10,4 MW (η_total = 10,4 / 12 = 86,67%). Latihan: Mengapa memperpendek panjang satu segmen stator dari 2 km ke 1 km dapat memangkas rugi tembaga hampir separuh?</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan konsumsi daya levitasi/HVAC on-board.</p>
  <h4>Keterkaitan</h4><p>Melengkapi neraca energi studi kasus Bab 13 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan efisiensi mesin LSM murni dengan efisiensi total seluruh jalur yang juga menyalakan stasiun dan HVAC.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Sinkronisasi, Posisi Kendaraan, dan Perpindahan Segmen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara gardu darat melacak posisi kereta secara presisi milimeter–sentimeter dan memindahkan daya antar segmen stator.</p>
  <details>
  <summary><h3>A. Pelacakan Posisi Absolut Kereta Tanpa Roda</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan teknologi penginderaan posisi presisi untuk mengunci sudut daya δ = 90°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan cara sistem menghitung posisi x(t) dan sudut listrik θ_e(t).</p>
  <h4>Poin bahasan</h4><p>Sensor gelombang mikro/slotted waveguide atau sensor induktif sepanjang guideway [S4]; pemrosesan sinyal ganda untuk keselamatan tinggi [S4]; konversi posisi x ke sudut listrik θ_e = (π/τ) · x [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>x = posisi linear kereta (m); Δx = resolusi pembacaan posisi (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Galat sudut listrik: Δθ_e = (180° / τ) · Δx.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada LSM ber-pitch kutub τ = 0,258 m, galat posisi Δx = 0,01 m (1 cm) hanya menghasilkan galat sudut listrik Δθ_e = (180 / 0,258) × 0,01 = 6,98° listrik (pengaruh torsi cos 6,98° = 0,9926 → rugi di bawah 1%!). Latihan: Hitung galat sudut listrik jika galat posisi membesar menjadi 5 cm (hasil: 34,9°).</p>
  <h4>Batas Cakupan</h4><p>Detail protokol komunikasi radio tertutup tidak diulas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat mutlak beroperasinya kendali sudut δ Bab 7D.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan pembacaan GPS satelit biasa di dalam terowongan untuk menjaga sinkronisasi sudut fasa LSM.</p>
  </details>
  <details>
  <summary><h3>B. Switching Antar-Segmen (Leapfrog / Block Switching)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan metode perpindahan halus arus propulsi dari segmen stator aktif ke segmen berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan cara dua inverter (A dan B) bekerja bergantian tanpa sentakan gaya dorong.</p>
  <h4>Poin bahasan</h4><p>Arsitektur dua saluran daya (leapfrog): Inverter A melayani segmen ganjil, Inverter B melayani segmen genap [S4]; perpindahan arus dilakukan mulus saat arus mendekati nol atau bertahap (overlap switching) [S4]; pencegahan busur api pada sakelar pemisah mekanis [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Overlap = periode singkat saat dua segmen berdampingan teraliri arus sinkron.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan leapfrog: Segmen 1 (Inv A) → Segmen 2 (Inv B) → Segmen 3 (Inv A) dan seterusnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kereta melaju 120 m/s (432 km/jam) melewati segmen sepanjang 1.200 m hanya dalam 10,0 detik; sistem switching wajib melakukan sinkronisasi dan transfer segmen setiap 10 detik tanpa penumpang merasakan sentakan. Latihan: Mengapa sakelar segmen hanya boleh membuka/menutup saat arus segmen terkait diatur nol?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip blok; detail sekring dan switchgear tegangan tinggi dibahas ringkas.</p>
  <h4>Keterkaitan</h4><p>Mendukung keandalan jalur panjang Bab 13 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memutus arus segmen beban penuh secara mendadak yang menimbulkan lonjakan tegangan induktif perusak kabel.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi Gangguan Sinkronisasi dan Pengamanan Kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Mengulas lapisan proteksi apabila komunikasi posisi antara kereta dan gardu terputus sesaat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang aksi fail-safe ketika galat sudut δ melebihi batas aman.</p>
  <h4>Poin bahasan</h4><p>Jika sinyal posisi hilang, gardu memotong arus propulsi agar tidak memicu gaya dorong acak [S4]; sistem pengereman eddy-current darurat on-board tetap bekerja mandiri memakai baterai gerbong [S4]; konsep kecepatan aman berhenti di stasiun berikutnya [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Fail-Safe = kondisi kegagalan yang tetap menjamin keselamatan penumpang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambang pemutusan darurat: bila |Δδ| melampaui 30° listrik secara terus-menerus selama t > batas toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 430 km/jam, sistem pengawas memeriksa validitas paket posisi setiap beberapa milidetik; dua kali kehilangan sinyal berturut-turut memicu prosedur deselerasi terkendali. Latihan: Mengapa energi baterai di atas kereta sangat krusial untuk fitur fail-safe Maglev?</p>
  <h4>Batas Cakupan</h4><p>Standar sertifikasi perkeretaapian EN 50126/50129 hanya disinggung sebagai rujukan.</p>
  <h4>Keterkaitan</h4><p>Terhubung erat dengan prosedur keselamatan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan inverter terus mendorong tanpa verifikasi posisi valid saat terjadi gangguan sinyal.</p>
  </details>
  <details>
  <summary><h3>D. Dual-Inverter Redundancy untuk Keandalan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana LSM kanan dan kiri pada satu kereta disuplai dua sistem daya independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung sisa gaya dorong apabila salah satu sisi penggerak mengalami kegagalan.</p>
  <h4>Poin bahasan</h4><p>Penempatan stator di kedua sisi guideway (kiri dan kanan) memberikan redundansi 2× [S4]; jika satu sisi mati, sisi lainnya tetap sanggup menyuplai minimal 50% gaya dorong untuk membawa kereta ke stasiun [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>N+1 Redundancy = operasi tetap aman meski 1 modul gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya sisa saat 1 sisi gagal = 50% gaya total (cukup untuk kecepatan jelajah rendah hingga stasiun).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kereta bermassa 300 ton yang kehilangan 1 sisi dorong (tersisa 150 kN dari 300 kN) tetap sanggup menghasilkan percepatan 0,5 m/s² atau menahan kecepatan jelajah darurat. Latihan: Mengapa kegagalan satu sisi memicu sedikit momen putar (yaw) yang harus diredam sistem pemandu lateral?</p>
  <h4>Batas Cakupan</h4><p>Hanya tingkat arsitektur keandalan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan keselamatan perjalanan komersial Shanghai Maglev (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan kedua sisi stator pada satu sekring utama tunggal sehingga satu gangguan mematikan seluruh dorongan.</p>
  </details>
  <details>
  <summary><h3>E. Komunikasi Daya-Sinyal dan Pengiriman Energi ke Kereta</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana kereta Maglev memperoleh listrik untuk lampu, AC, dan koil levitasi tanpa pantograf gesek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan prinsip transfer daya induktif harmonik (linear generator) pada kecepatan tinggi.</p>
  <h4>Poin bahasan</h4><p>Pada kecepatan di atas ~100 km/jam, kumparan di kaki magnet kereta memanen daya induksi dari harmonik gigi stator (linear generator) [S4]; di bawah 100 km/jam atau saat berhenti, baterai on-board menyuplai sistem levitasi dan AC [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Linear Generator = koil pemanen energi induktif di badan kereta tanpa kontak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengisian baterai terjadi otomatis selama kecepatan jelajah melampaui kecepatan potong (cut-in speed).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kereta yang menempuh 30 km dalam 8 menit [S4] menarik daya dari baterai saat start 0–100 km/jam (~60 detik), lalu baterai diisi ulang lewat linear generator selama sisa perjalanan 300–430 km/jam. Latihan: Mengapa pantograf kontak mekanis tidak cocok dipakai pada kecepatan 430–500 km/jam?</p>
  <h4>Batas Cakupan</h4><p>Perancangan pengisian daya baterai nirkabel (WPT) statis stasiun dikecualikan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi arsitektur catu daya Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh energi magnet levitasi 500 ton diambil dari baterai sekali pakai tanpa generator linear.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Perbandingan Kinerja LIM vs LSM dan Pemilihan Teknologi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menutup bagian propulsi dengan membandingkan kedua motor linear utama secara kuantitatif sebelum memasuki teknologi levitasi.</p>
  <details>
  <summary><h3>A. Matriks Perbandingan Teknis LIM vs LSM</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan slip, celah udara, efisiensi, faktor daya, biaya infrastruktur, dan kecepatan puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan trade-off kedua teknologi berdasarkan data numerik.</p>
  <h4>Poin bahasan</h4><p>LIM: slip 8–15%, η 65–80%, cos φ 0,45–0,65, cocok 50–120 km/jam, CAPEX jalur rendah [S1]; LSM: slip 0%, η 85–92%, cos φ ≈ 1,0, cocok 200–600 km/jam, CAPEX jalur tinggi [S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>KPI = Key Performance Indicator pemilihan propulsi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skor kecocokan proyek dihitung dari bobot: kecepatan target, panjang rute, anggaran jalur, dan biaya energi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk rute dalam kota 12 km dengan 10 stasiun dan kecepatan maks 80 km/jam, LIM jauh lebih ekonomis; untuk koridor bandara/antar-kota 30–300 km berkecepatan 300–431 km/jam, LSM unggul mutlak. Latihan: Tentukan jenis motor linear paling rasional untuk wahana shuttle terminal bandara jarak 2 km.</p>
  <h4>Batas Cakupan</h4><p>Rincian harga konstruksi aktual bergantung negara dan tahun.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan evaluasi biaya siklus hidup pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan hanya harga per unit motor tanpa memasukkan biaya instalasi sepanjang lintasan.</p>
  </details>
  <details>
  <summary><h3>B. Profil Daya dan Energi pada Siklus Perjalanan Stasiun-ke-Stasiun</h3></summary>
  <p><strong>Catatan:</strong> Menghitung energi yang dihabiskan pada fase akselerasi, jelajah (cruising), meluncur (coasting), dan pengereman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan kurva daya traksi terhadap waktu perjalanan.</p>
  <h4>Poin bahasan</h4><p>Empat fase perjalanan standar kereta [S4]; pengaruh dominan energi kinetik ½·m·v² pada jarak pendek vs gaya aerodinamika ½·ρ·C_d·A·v³ pada jarak jauh [S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>E_kin = ½ · m · v²; P_aero = ½ · ρ · C_d · A · v³.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya aerodinamika naik 8× lipat saat kecepatan naik 2× lipat!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menaikkan kecepatan jelajah Shanghai Maglev dari 300 km/jam ke 430 km/jam (rasio 1,433×) menaikkan daya hambat aerodinamika sebesar 1,433³ = 2,94× (hampir 3 kali lipat!). Itulah alasan utama pembatasan kecepatan operasional ke 300 km/jam sejak Mei 2021 untuk menghemat energi [S4]!</p>
  <h4>Batas Cakupan</h4><p>Fokus pada neraca daya traksi dasar tanpa angin lintang ekstrem.</p>
  <h4>Keterkaitan</h4><p>Langsung menjelaskan fakta operasional Shanghai Maglev di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyangka kenaikan kecepatan 43% hanya menaikkan konsumsi daya sebesar 43%.</p>
  </details>
  <details>
  <summary><h3>C. Batas Kecepatan Kritis Akibat Efek Ujung dan Aerodinamika</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan batasan elektromagnetik LIM terhadap batas ekonomi aerodinamika kereta kecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kecepatan optimal antara waktu tempuh dan biaya listrik.</p>
  <h4>Poin bahasan</h4><p>Di atas 300 km/jam, hambatan udara menyumbang di atas 75–85% total daya traksi kereta [S4]; kebutuhan terowongan vakum parsial (konsep hyperloop) untuk melampaui 600 km/jam secara ekonomis [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>C_d = koefisien seret aerodinamika; A = luas penampang depan (m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_aero = 0,5 · ρ · C_d · A · v³ (ρ = 1,225 kg/m³ pada tekanan laut).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk kereta ber-luas penampang A = 12 m² dan C_d = 0,22 pada 300 km/jam (83,33 m/s), P_aero = 0,5 × 1,225 × 0,22 × 12 × 83,33³ = 936 kW; pada 430 km/jam (119,44 m/s) melonjak menjadi 2.755 kW! Latihan: Hitung P_aero jika kecepatan diturunkan ke 200 km/jam (55,56 m/s → hasil: 277 kW).</p>
  <h4>Batas Cakupan</h4><p>Efek gelombang kejut sonic boom saat memasuki terowongan tidak dihitung.</p>
  <h4>Keterkaitan</h4><p>Pengantar langsung optimasi energi Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan luas penampang depan kereta saat mengestimasi daya gardu traksi kecepatan tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Kebutuhan Presisi Manufaktur Rel Guideway</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan toleransi kerataan permukaan lintasan untuk LIM, LSM EMS, dan LSM EDS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan kaitan ukuran celah udara terhadap biaya konstruksi beton/baja.</p>
  <h4>Poin bahasan</h4><p>EMS (celah 10 mm) menuntut toleransi guideway sangat ketat (±1–2 mm) [S4][S5]; EDS (celah 100 mm) jauh lebih toleran terhadap pergeseran tanah/gempa [S5]; pengaruh ekspansi termal rel baja panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Δg_tol = toleransi kerataan guideway (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio kelonggaran relatif = g_nom / Δg_tol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada EMS dengan g_nom = 10 mm dan batas goyangan ±2 mm, guideway hanya mentoleransi 20% variasi; di Jepang yang rawan gempa, EDS ber-celah 100 mm memberi margin keamanan seismik jauh lebih besar. Latihan: Mengapa sambungan ekspansi termal pada lintasan beton panjang 30 km harus diperhitungkan?</p>
  <h4>Batas Cakupan</h4><p>Struktur geoteknik pondasi tiang pancang berada di bidang Teknik Sipil.</p>
  <h4>Keterkaitan</h4><p>Mendukung Bab 12 (dinamika guideway) dan Bab 14 (EDS Jepang).</p>
  <h4>Kesalahan umum</h4><p>Merancang anggaran guideway EMS tanpa memasukkan biaya pemeliharaan penyetelan presisi tahunan.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Arsitektur Sistem Propulsi Terpilih</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pohon keputusan pemilihan LIM vs LSM sebelum memasuki fisika levitasi magnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun rekomendasi arsitektur motor linear untuk proyek baru lengkap dengan alasan terukur.</p>
  <h4>Poin bahasan</h4><p>Checklist 4 variabel: kecepatan jelajah, panjang jalur, kebutuhan kemiringan tanjakan, dan batas anggaran infrastruktur [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Trade-off Matrix = rangkuman perbandingan terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur: v ≤ 120 km/jam → LIM; v ≥ 250 km/jam → LSM (EMS untuk efisiensi energi menengah, EDS untuk rekor kecepatan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk menghubungkan pelabuhan ke pusat logistik 15 km pada 90 km/jam dengan anggaran terbatas, rekomendasi utama adalah SLIM short-primary; untuk kereta antar-kota 500 km pada 500 km/jam, rekomendasi utama adalah LSM EDS. Latihan: Buat satu paragraf alasan teknis untuk memilih LSM EMS dibanding LIM pada jalur Shanghai.</p>
  <h4>Batas Cakupan</h4><p>Menutup bagian murni propulsi sebelum levitasi dan pemandu (Bab 10–12).</p>
  <h4>Keterkaitan</h4><p>Transisi menuju Bab 10 (Levitasi Elektromagnetik EMS).</p>
  <h4>Kesalahan umum</h4><p>Menganggap ada satu tipe motor linear terbaik yang cocok untuk seluruh jenis angkutan darat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Sistem Levitasi Elektromagnetik (EMS)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan mekanisme gaya tarik elektromagnetik terkendali pada Maglev tipe EMS (Transrapid Shanghai) serta tantangan stabilitasnya.</p>
  <details>
  <summary><h3>A. Prinsip Tarik-Atas (Attractive Levitation) dan Teorema Earnshaw</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa magnet tarik statis secara intrinsik tidak stabil dan wajib dilengkapi loop kendali aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan makna fisis ketidakstabilan celah udara dan syarat kestabilannya.</p>
  <h4>Poin bahasan</h4><p>Gaya tarik magnet F_z ~ I² / g² makin kuat saat jarak mengecil, sehingga tanpa kendali kereta akan langsung menempel ke rel atau jatuh [S4][S5]; teorema Earnshaw melarang kesetimbangan magnetostatik stabil pasif [S5]; kendali arus aktif ribuan kali per detik menjaga g = 10 mm konstan [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>F_z = k_m · (I / g)²; k_m = konstanta geometri magnet (N·m²/A²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Linearisasi gaya di sekitar titik kerja (I_0, g_0): ΔF_z ≈ k_i · ΔI − k_g · Δg (dengan k_g bernilai positif = kekakuan negatif!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada titik kerja kesetimbangan gaya berat m·g = F_z0, jika g menyusut 10% tanpa perubahan arus, gaya tarik melonjak 1 / 0,9² = 1,235× (+23,5%) sehingga magnet makin tertarik menempel! Latihan: Mengapa sifat kekakuan negatif (−k_g) menuntut sensor jarak celah udara berkecepatan tinggi?</p>
  <h4>Batas Cakupan</h4><p>Teori kontrol ruang keadaan penuh disederhanakan pada Subbab 10B.</p>
  <h4>Keterkaitan</h4><p>Menjadi prinsip inti melayangnya Transrapid SMT di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua magnet listrik DC yang diberi arus tetap sudah cukup untuk melayangkan kereta secara stabil.</p>
  </details>
  <details>
  <summary><h3>B. Loop Kendali Aktif PID untuk Celah Udara 10 mm</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan peran sensor celah induktif, akselerometer vertikal, dan pengendali arus cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi suku P, I, dan D dalam menstabilkan suspensi EMS.</p>
  <h4>Poin bahasan</h4><p>Suku P melawan perubahan jarak celah; suku D (memakai sinyal kecepatan/akselerasi vertikal) memberi redaman getaran penting; suku I menghilangkan selisih akibat perubahan berat penumpang [S4]; frekuensi pembaruan loop kendali mencapai beberapa kHz [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>e_g(t) = g_ref − g_meas (mm); g_ref ≈ 10 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔI = K_p · e_g + K_i · ∫e_g dt + K_d · (de_g/dt).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika 50 penumpang tambahan (~3.500 kg) masuk ke satu gerbong, celah udara sempat melebar sesaat hingga suku integral menaikkan arus rata-rata I_0 sehingga celah kembali tepat ke 10,0 mm. Latihan: Jelaskan gejala osilasi vertikal kereta bila suku derivatif (K_d) dibuat terlalu kecil atau nol.</p>
  <h4>Batas Cakupan</h4><p>Sintesis matriks LQR tingkat lanjut berada di luar lingkup buku dasar.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep PID (serupa Buku 19 Bab 10) pada sistem mekanik tidak stabil.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan hanya sensor posisi lambat (misal 10 Hz) untuk mengendalikan sistem levitasi ber-konstanta waktu milidetik.</p>
  </details>
  <details>
  <summary><h3>C. Konsumsi Daya Levitasi dan Pengaruh Panas Koil</h3></summary>
  <p><strong>Catatan:</strong> Menghitung daya listrik yang dibutuhkan hanya untuk menahan kereta mengambang diam di stasiun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengestimasi daya levitasi per ton berat kereta pada teknologi EMS.</p>
  <h4>Poin bahasan</h4><p>Keunggulan EMS: mampu melayang sejak kecepatan 0 km/jam (bahkan diam di stasiun) [S5]; konsumsi daya levitasi EMS tipikal hanya sekitar 1–2 kW per ton berat kereta (relatif kecil dibanding daya aerodinamika kecepatan tinggi!) [S4]; rugi panas koil I²R terus-menerus.</p>
  <h4>Definisi &amp; notasi</h4><p>P_lev = N_mag · I_0² · R_coil (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya spesifik levitasi ≈ P_lev / m_total (kW/ton).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kereta Maglev 6-gerbong bermassa 300 ton membutuhkan daya levitasi ~1,2 kW/ton → total P_lev ≈ 360 kW (pada 430 km/jam daya aerodinamika melampaui 2.500 kW!). Latihan: Hitung kapasitas baterai minimum agar kereta dapat tetap melayang darurat selama 10 menit bila daya luar putus (hasil: 60 kWh).</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan beban AC kabin dan pencahayaan.</p>
  <h4>Keterkaitan</h4><p>Digunakan dalam perhitungan neraca daya total Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira daya levitasi EMS jauh lebih besar daripada hambatan angin pada kecepatan 400 km/jam.</p>
  </details>
  <details>
  <summary><h3>D. Magnet Pemandu Lateral (Guidance Magnets)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana gaya magnetik samping menjaga kereta tetap di tengah guideway saat melewati tikungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gaya sentrifugal pada tikungan berkecepatan tinggi dan peran kemiringan (banking).</p>
  <h4>Poin bahasan</h4><p>Sisi vertikal balok guideway dilengkapi rel baja samping untuk magnet pemandu [S4]; kemiringan lintasan (superelevation/banking) hingga 12° membantu mengimbangi gaya sentrifugal [S5]; batas percepatan lateral nyaman bagi penumpang (di bawah 0,1 g).</p>
  <h4>Definisi &amp; notasi</h4><p>F_lat = m · v² / R_curve − m · g · sin(θ_bank).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya sentrifugal murni: a_c = v² / R_curve (m/s²).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kereta melaju 300 km/jam (83,33 m/s) melewati tikungan beradius R = 3.000 m tanpa kemiringan mengalami percepatan lateral a_c = 83,33² / 3.000 = 2,31 m/s² (0,236 g — kurang nyaman!). Dengan kemiringan lintasan θ_bank = 12° (g·sin 12° = 2,04 m/s²), percepatan sisa yang dirasakan penumpang turun menjadi hanya 0,27 m/s² (0,028 g!). Latihan: Hitung radius tikungan minimum agar a_c tanpa kemiringan tetap di bawah 1,0 m/s² pada 100 m/s (hasil: 10.000 m).</p>
  <h4>Batas Cakupan</h4><p>Rancangan mekanis balok T guideway dirujuk ke Teknik Sipil.</p>
  <h4>Keterkaitan</h4><p>Melengkapi dinamika 3D kereta Maglev pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan tikungan tajam beradius ratusan meter di rute kereta 430 km/jam.</p>
  </details>
  <details>
  <summary><h3>E. Lapisan Keselamatan Gagal Daya (Skid & Landing Wheels)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan apa yang terjadi bila catu daya darurat dan baterai levitasi habis total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan desain sepatu luncur (landing skids) yang mencegah kerusakan magnet.</p>
  <h4>Poin bahasan</h4><p>Desain pelukan bentuk 'C' (wrap-around) pada bogie EMS secara fisik mencegah kereta keluar/terguling dari guideway [S5]; saat daya mati total, kereta turun perlahan di atas bantalan luncur tahan aus di permukaan atas balok [S4]; ketahanan panas gesekan darurat.</p>
  <h4>Definisi &amp; notasi</h4><p>Wrap-around = mekanisme pengunci geometris anti-anjlok.</p>
  <h4>Rumus &amp; prosedur</h4><p>Toleransi gerak vertikal maksimum sebelum menyentuh landing skid diatur beberapa milimeter lebih besar dari g_nom.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Celah udara normal dijaga 10 mm; apabila terjadi kegagalan total baterai di kecepatan jelajah, sepatu luncur menyentuh guideway secara terkendali sementara rem arus eddy menurunkan kecepatan hingga berhenti aman. Latihan: Mengapa desain pelukan bentuk 'C' dianggap keunggulan keselamatan utama Transrapid terhadap kereta roda biasa?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip proteksi fisik.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan EMS sebelum membandingkannya dengan EDS di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira padamnya listrik PLN seketika membuat kereta Maglev jatuh terguling keluar lintasan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Sistem Levitasi Elektrodinamik (EDS)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas levitasi tolak pasif stabil berbasis induksi arus eddy dan magnet superkonduktor pada kecepatan tinggi.</p>
  <details>
  <summary><h3>A. Prinsip Levitasi Tolak Pasif (Hukum Lenz)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana magnet kuat yang melaju cepat di atas koil konduktif menciptakan gaya tolak ke atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan mengapa EDS stabil secara alami tanpa loop kendali aktif.</p>
  <h4>Poin bahasan</h4><p>Arus induksi pada koil figure-eight di dinding samping menghasilkan kutub penolak di bawah dan penarik di atas [S5]; makin dekat ke rel, gaya tolak makin besar (kekakuan positif stabil!) [S5]; tidak membutuhkan sensor celah udara aktif [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>F_lift = gaya angkat elektrodinamik (N); v_lift = kecepatan lepas landas (km/jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya angkat naik tajam seiring kecepatan lalu mendekati nilai jenuh pada kecepatan tinggi (model induktansi-resistansi koil).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kereta seri L0 Jepang mulai terangkat dari roda bantunya pada kecepatan sekitar 150 km/jam lalu melayang mulus hingga rekor 603 km/jam [S5]. Latihan: Jelaskan perbedaan stabilitas alami antara EMS (tarik) dan EDS (tolak).</p>
  <h4>Batas Cakupan</h4><p>Persamaan kopling magnetik 3D koil figure-eight dirujuk ke jurnal spesialis.</p>
  <h4>Keterkaitan</h4><p>Dasar teknis studi kasus JR Central L0 Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira kereta EDS dapat melayang saat berhenti diam di peron stasiun.</p>
  </details>
  <details>
  <summary><h3>B. Kecepatan Lepas Landas (Lift-off) dan Roda Bantu</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kebutuhan roda karet pesawat saat akselerasi rendah dan fenomena puncak hambatan magnetik (magnetic drag peak).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan kurva perbandingan Lift-to-Drag Ratio terhadap kecepatan pada EDS.</p>
  <h4>Poin bahasan</h4><p>Di bawah 100–150 km/jam, gaya angkat belum cukup sehingga kereta berjalan di atas roda bantu [S5]; di kecepatan transisi timbul hambatan magnetik akibat rugi arus eddy (magnetic drag) yang puncaknya berada di kecepatan rendah [S5]; pada 400+ km/jam, rasio angkat/hambat (L/D) sangat tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>L/D = rasio gaya angkat (Lift) terhadap hambatan magnetik (Drag).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya rugi hambatan magnetik P_drag = F_drag · v.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kecepatan sangat tinggi, hambatan magnetik justru menurun relatif dibanding gaya angkat sehingga efisiensi EDS unggul jauh di atas 500 km/jam. Latihan: Apa fungsi roda bantu karet pada bagian bawah bogie EDS saat kereta memasuki stasiun?</p>
  <h4>Batas Cakupan</h4><p>Sistem hidrolik penarik roda pendarat tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan profil awal akselerasi di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira hambatan magnetik EDS selalu membesar tanpa batas seperti hambatan udara.</p>
  </details>
  <details>
  <summary><h3>C. Koil Superkonduktor NbTi dan Sistem Kriogenik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana kawat superkonduktor membawa arus ratusan kiloampere-lilit tanpa hambatan listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan peran helium cair (4,2 K) dan batas suhu kritis (quench).</p>
  <h4>Poin bahasan</h4><p>Koil NbTi didinginkan mendekati 4,2 K memakai helium cair dalam tabung cryostat berinsulasi vakum [S5]; rapat fluks magnet sangat tinggi memungkinkan celah udara ~100 mm [S5]; risiko quench (hilangnya sifat superkonduktor mendadak) yang memicu penguapan helium [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>T_c = suhu kritis superkonduktor (K); Quench = transisi cepat ke keadaan resistif normal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada kondisi superkonduktif (R = 0 Ω), rugi DC I²R = 0 W sehingga koil bekerja dalam mode arus persisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah diisi arus persisten, koil superkonduktor mampu mempertahankan medan magnet kuat terus-menerus selama perjalanan tanpa pasokan daya listrik DC besar (daya hanya dipakai untuk kompresor pendingin kriogenik). Latihan: Sebutkan satu alasan mengapa celah udara 100 mm sangat bernilai bagi infrastruktur di daerah rawan gempa.</p>
  <h4>Batas Cakupan</h4><p>Fisika material superkonduktor suhu tinggi (HTS) dibahas singkat sebagai tren Bab 19.</p>
  <h4>Keterkaitan</h4><p>Melengkapi arsitektur medan LSM Bab 7C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan sistem pendingin superkonduktor dengan sistem kipas radiator biasa.</p>
  </details>
  <details>
  <summary><h3>D. Null-Flux Coils (Koil Angka Delapan / Figure-Eight)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan desain jenius koil berbentuk angka 8 yang menekan rugi drag saat kereta berada tepat di tengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan bagaimana kesimetrisan fluks membatalkan arus induksi saat kereta tepat seimbang.</p>
  <h4>Poin bahasan</h4><p>Saat magnet kendaraan berada tepat sejajar di tengah koil angka 8, GGL induksi loop atas dan bawah saling meniadakan (arus nol, rugi drag minimal!) [S5]; begitu kereta sedikit turun akibat gravitasi, ketidakseimbangan memicu arus besar yang otomatis mendorong kereta kembali naik [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Null-Flux = fluks bersih nol saat posisi keseimbangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>e_net = e_bawah − e_atas (bernilai 0 jika z = 0, naik proporsional saat z turun).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam desain null-flux, hambatan magnetik saat jelajah datar dapat dipangkas lebih dari 50% dibanding pelat aluminium datar kontinu, menaikkan rasio L/D secara drastis. Latihan: Mengapa desain koil angka 8 sekaligus juga menghasilkan gaya pemandu lateral?</p>
  <h4>Batas Cakupan</h4><p>Rincian manufaktur cetakan epoksi koil dinding samping dikecualikan.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan konsep levitasi pasif Subbab 11A.</p>
  <h4>Kesalahan umum</h4><p>Mengira jalur EDS menggunakan pelat aluminium datar kontinu seperti LIM untuk kereta 500 km/jam.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Langsung EMS vs EDS untuk Perencanaan Proyek</h3></summary>
  <p><strong>Catatan:</strong> Menyusun matriks pemilihan kedua teknologi suspensi magnetik dari sisi kecepatan, celah udara, daya, dan biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memberikan rekomendasi EMS atau EDS sesuai karakteristik koridor geografis.</p>
  <h4>Poin bahasan</h4><p>EMS: melayang sejak 0 km/jam, celah 10 mm, tanpa kriogenik, kecepatan komersial 300–431 km/jam [S4][S5]; EDS: perlu roda bantu di bawah 150 km/jam, celah ~100 mm, butuh kriogenik, rekor 603 km/jam [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>EMS vs EDS = dua paradigma besar Maglev dunia.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keputusan: rute bandara/komuter tanpa risiko gempa ekstrem → EMS; rute koridor nasional ultra-cepat rawan gempa → EDS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rute Tokyo–Nagoya (Chuo Shinkansen) memilih EDS untuk efisiensi tinggi di 500 km/jam dan ketahanan seismik celah 100 mm [S5]; Shanghai Airport Express memilih EMS yang sudah matang secara komersial sejak 2002 [S4]. Latihan: Sebutkan satu tantangan kesehatan/perisai medan magnet kabin yang lebih menuntut pada EDS.</p>
  <h4>Batas Cakupan</h4><p>Perisai medan magnetik penumpang dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menutup teori suspensi sebelum dinamika guideway Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kebutuhan perisai magnetik kabin ketika merancang koil superkonduktor ber-fluks sangat tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Dinamika Guideway, Redaman, dan Kenyamanan Penumpang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan interaksi getaran balok layang (guideway) terhadap kontrol suspensi magnetik dan standar kenyamanan percepatan.</p>
  <details>
  <summary><h3>A. Interaksi Balok Guideway Lentur dan Gerbong Melayang</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis defleksi balok beton/baja sepanjang 25–30 m saat dilalui kereta ratusan ton berkecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung lendutan statis batas agar celah udara 10 mm tetap terjaga aman.</p>
  <h4>Poin bahasan</h4><p>Batas lendutan balok layanan biasanya dijaga sangat kecil (L/4.000 hingga L/6.000) agar tidak mengganggu loop levitasi EMS [S4]; fenomena resonansi ketika kecepatan kereta mendekati kecepatan kritis bentang balok [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>δ_beam = lendutan tengah bentang (mm); L_span = panjang satu balok guideway (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas lendutan contoh: pada L_span = 25 m (25.000 mm) dan batas L/4.000, δ_beam maks = 6,25 mm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Apabila satu balok 25 m melendut 6 mm saat dilintasi kereta 300 ton, sensor celah EMS wajib mengkompensasi variasi posisi permukaan rel seketika agar jarak 10 mm tidak menyempit menjadi 4 mm. Latihan: Hitung batas lendutan maksimum bila digunakan kriteria L/5.000 pada bentang 30 m (hasil: 6,0 mm).</p>
  <h4>Batas Cakupan</h4><p>Analisis elemen hingga struktur beton prategang berada di ranah Teknik Sipil.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 9D dengan kontrol levitasi Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Merancang balok guideway dengan standar lendutan jembatan jalan raya biasa yang terlalu lentur.</p>
  </details>
  <details>
  <summary><h3>B. Suspensi Sekunder (Pegas Udara) untuk Kenyamanan Kabin</h3></summary>
  <p><strong>Catatan:</strong> Membedakan peran suspensi primer (magnetik, kaku) dan suspensi sekunder (pegas udara, lembut).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan frekuensi alami suspensi sekunder agar perjalanan terasa sangat mulus.</p>
  <h4>Poin bahasan</h4><p>Suspensi primer menjaga celah magnetik ketat (frekuensi alami ~8–15 Hz) [S4]; suspensi sekunder (air spring) mengisolasi kabin penumpang pada frekuensi rendah (~1–1,5 Hz) [S4]; peredam kejut semi-aktif meredam guncangan.</p>
  <h4>Definisi &amp; notasi</h4><p>f_n = (1 / 2π) · √(k / m) (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Agar isolasi getaran efektif, frekuensi alami suspensi sekunder harus jauh lebih rendah dari eksitasi balok guideway.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk rasio kekakuan k terhadap massa kabin m sebesar 40 s⁻², frekuensi alami suspensi sekunder f_n = √40 / (2π) = 1,01 Hz (sangat nyaman bagi manusia). Latihan: Sebutkan akibat pada penumpang bila kabin dipasang kaku langsung pada bogie EMS tanpa pegas udara.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip frekuensi isolasi mekanik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi dinamika gerbong Maglev Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kelembutan pegas suspensi sekunder dengan pegas primer magnetik.</p>
  </details>
  <details>
  <summary><h3>C. Gelombang Aerodinamika, Angin Samping, dan Persilangan Kereta</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis gaya kejut tekanan saat dua kereta 430 km/jam berpapasan atau masuk/keluar mulut terowongan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan gaya lateral sementara dari hembusan angin silang kuat.</p>
  <h4>Poin bahasan</h4><p>Gaya angin samping mendorong gerbong secara lateral sehingga menambah beban magnet pemandu [S5]; saat berpapasan pada kecepatan relatif 860 km/jam timbul pulsa tekanan tinggi pada bodi gerbong [S4]; profil hidung panjang aerodinamis menekan micro-pressure wave terowongan [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>v_rel = v_1 + v_2 (kecepatan relatif papasan); ΔP = pulsa tekanan (Pa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tekanan dinamis q = ½ · ρ · v².</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kecepatan jelajah 430 km/jam (119,44 m/s), tekanan dinamis stagnasi udara di hidung kereta mencapai q = 0,5 × 1,225 × 119,44² = 8.738 Pa (≈ 890 kgf/m²!). Latihan: Hitung tekanan dinamis jika kecepatan diturunkan ke 300 km/jam (hasil: 4.253 Pa).</p>
  <h4>Batas Cakupan</h4><p>Simulasi CFD 3D tidak diulas.</p>
  <h4>Keterkaitan</h4><p>Memperkuat data aerodinamika Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tekanan balik saat kereta memasuki terowongan sempit pada kecepatan di atas 300 km/jam.</p>
  </details>
  <details>
  <summary><h3>D. Kebisingan Eksterior dan Perbandingan dengan Kereta Cepat Roda</h3></summary>
  <p><strong>Catatan:</strong> Memetakan sumber bunyi utama Maglev pada kecepatan rendah vs kecepatan sangat tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa di atas 300 km/jam suara utama Maglev berasal dari udara, bukan mesin.</p>
  <h4>Poin bahasan</h4><p>Di bawah 200 km/jam, Maglev jauh lebih senyap daripada kereta rel biasa karena tidak ada derau rolling baja-ke-baja [S4]; di atas 300 km/jam, derau aerodinamika mendominasi sebanding v⁶ [S5]; dampak terhadap zona pemukiman dekat stasiun [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>dBA = tingkat tekanan bunyi terbobot-A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pertambahan derau aerodinamika ≈ 60 · log10(v_2 / v_1) dB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat kecepatan kereta dinaikkan dari 300 km/jam ke 430 km/jam (rasio 1,433), peningkatan derau aerodinamika mendekati 60 × log10(1,433) = +9,4 dB (terasa hampir dua kali lebih bising di tepi rel!). Latihan: Hitung penurunan teoretis derau aerodinamika bila kecepatan diturunkan dari 400 ke 300 km/jam (hasil: −7,5 dB).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran akustik lapangan ISO 3095 dikecualikan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan kecepatan operasional Shanghai Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira Maglev benar-benar bisu total tanpa suara angin pada kecepatan 430 km/jam.</p>
  </details>
  <details>
  <summary><h3>E. Standar Kenyamanan Akselerasi dan Jerk Penumpang</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas laju percepatan (a) dan perubahan percepatan (jerk) untuk akselerasi dan pengereman otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu tempuh akselerasi minimum tanpa membuat penumpang terhuyung.</p>
  <h4>Poin bahasan</h4><p>Percepatan longitudinal nyaman untuk penumpang berdiri/duduk ≈ 0,8–1,2 m/s² [S4]; batas jerk umumnya dijaga di bawah 0,5–0,8 m/s³ [S4]; verifikasi profil Shanghai Maglev (mencapai 300 km/jam dalam 2 menit 15 detik, dan 431 km/jam dalam 4 menit) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>a = dv/dt (m/s²); j = da/dt = jerk (m/s³).</p>
  <h4>Rumus &amp; prosedur</h4><p>Percepatan rata-rata: a_avg = Δv / Δt.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Shanghai Maglev mencapai 300 km/jam (83,33 m/s) dalam 135 detik (2 menit 15 detik) [S4], sehingga percepatan rata-ratanya a_avg = 83,33 / 135 = 0,617 m/s² (sangat halus dan nyaman!). Latihan: Hitung percepatan rata-rata untuk fase mencapai 431 km/jam (119,7 m/s) dalam 240 detik (hasil: 0,499 m/s²).</p>
  <h4>Batas Cakupan</h4><p>Standar detail ISO 2631-1 hanya disebut sebagai referensi.</p>
  <h4>Keterkaitan</h4><p>Mencocokkan angka teori langsung dengan studi kasus Shanghai di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Merancang profil start dengan percepatan langkah instan yang menyebabkan nilai jerk tak terhingga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Studi Kasus 1: Shanghai Maglev Train (Transrapid SMT)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah sistem maglev komersial kecepatan tinggi pertama di dunia yang menghubungkan Jalan Longyang ke Bandara Internasional Pudong.</p>
  <details>
  <summary><h3>A. Profil Koridor, Jarak, Waktu Tempuh, dan Sejarah Operasi</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan data operasional terverifikasi rute Bandara Pudong–Longyang Road sejak peresmian Desember 2002.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis kinerja kecepatan rata-rata vs kecepatan jelajah maksimum pada rute 30 km.</p>
  <h4>Poin bahasan</h4><p>Panjang jalur 29,86 km (~30,5 km total sistem) [S4][S5]; mulai operasi komersial reguler Oktober 2003 [S4]; sebelum Mei 2021 kecepatan jelajah 431 km/jam (waktu 7 menit 20 detik, rata-rata 249,5 km/jam) [S4]; setelah Mei 2021 dibatasi 300 km/jam (waktu 8 menit 10 detik, rata-rata 224 km/jam) [S4]; rekor uji 501 km/jam [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>SMT = Shanghai Maglev Train (berbasis Transrapid TR-08 Jerman).</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu tambahan akibat penurunan kecepatan dari 431 ke 300 km/jam = 490 s − 440 s = 50 detik saja!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengurangan kecepatan puncak sebesar 30,4% (dari 431 menjadi 300 km/jam) hanya menambah waktu tempuh 50 detik pada rute 30 km, namun memangkas gaya hambat aerodinamika lebih dari separuh [S4]. Latihan: Hitung kecepatan rata-rata perjalanan 29,86 km jika ditempuh dalam waktu 8 menit 10 detik (490 s → 219,4 km/jam).</p>
  <h4>Batas Cakupan</h4><p>Data tarif dan kebijakan bisnis lokal hanya disebut sebagai konteks operasional.</p>
  <h4>Keterkaitan</h4><p>Menerapkan angka kinetika Bab 9B pada kasus komersial nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengira kecepatan jelajah 431 km/jam berarti kereta menempuh 30 km hanya dalam 4,2 menit (lupa fase akselerasi dan pengereman).</p>
  </details>
  <details>
  <summary><h3>B. Spesifikasi Kereta, Dimensi, dan Kapasitas Penumpang</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa dimensi fisik rangkaian Transrapid SMT sepanjang 153 m dan konfigurasi tiga kelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaitkan dimensi gerbong dengan luas penampang depan aerodinamis dan kapasitas angkut.</p>
  <h4>Poin bahasan</h4><p>Panjang total rangkaian 153 m (153,6 m, 6 gerbong), lebar 3,7 m, tinggi 4,2 m [S4][S5]; kapasitas 574 penumpang [S4][S5]; lebar bodi 3,7 m lebih lega dibanding kereta cepat konvensional untuk kenyamanan dan stabilitas angin [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>ES = End Section; MS = Middle Section.</p>
  <h4>Rumus &amp; prosedur</h4><p>Luas penampang bruto ≈ lebar × tinggi = 3,7 × 4,2 = 15,54 m² (dikurangi pembulatan sudut aerodinamis).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan luas penampang efektif sekitar 12,5 m² dan kapasitas 574 kursi, rasio ruang melintang sangat besar dibandingkan kereta komuter sempit. Latihan: Jika seluruh 574 penumpang terisi dengan berat rata-rata 75 kg, hitung tambahan massa penumpang (hasil: 43,05 ton).</p>
  <h4>Batas Cakupan</h4><p>Data interior kabin penumpang dibatasi pada parameter teknik utama.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan dimensi geometris dengan perhitungan P_aero Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai lebar kereta rel standar (2,9 m) saat menghitung gaya angin samping Transrapid.</p>
  </details>
  <details>
  <summary><h3>C. Arsitektur LSM, EMS, dan Celah Udara 1 cm</h3></summary>
  <p><strong>Catatan:</strong> Meninjau integrasi praktis motor sinkron stator panjang, suspensi elektromagnetik, dan celah udara pada SMT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum bagaimana tiga subsistem (levitasi, pemandu, propulsi) bekerja terpadu di atas guideway layang.</p>
  <h4>Poin bahasan</h4><p>Sistem memakai EMS dengan celah udara nominal ~1 cm (~10 mm) [S5]; tetap melayang stabil saat berhenti di peron Stasiun Longyang dan Pudong [S5]; propulsi LSM dual-track layang sepanjang 29,86 km [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Dual-track = dua jalur terpisah untuk perjalanan bolak-balik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jarak aman henti: kedua arah dipisahkan oleh balok layang independen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat kereta berhenti di peron, seluruh sistem magnet angkat tetap menyala mempertahankan celah ~1 cm sehingga penumpang tidak pernah merasakan roda menyentuh aspal maupun rel [S5]. Latihan: Sebutkan satu alasan utama mengapa jalur Shanghai dibangun seluruhnya layang (elevated).</p>
  <h4>Batas Cakupan</h4><p>Skema internal kabinet inverter gardu tertutup tidak direproduksi.</p>
  <h4>Keterkaitan</h4><p>Pembuktian lapangan dari seluruh Bab 7, 8, dan 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira Shanghai Maglev menggunakan magnet superkonduktor berpendingin helium cair (itu milik seri L0 Jepang!).</p>
  </details>
  <details>
  <summary><h3>D. Analisis Konsumsi Energi dan Biaya Operasi</h3></summary>
  <p><strong>Catatan:</strong> Mengulas pelajaran ekonomi-teknik mengapa kecepatan operasional Shanghai akhirnya disesuaikan ke 300 km/jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi keseimbangan antara prestise kecepatan tinggi, konsumsi energi, dan arus penumpang.</p>
  <h4>Poin bahasan</h4><p>Biaya modal pembangunan jalur sekitar USD 1,33 miliar untuk 30,5 km (~USD 43,6 juta/km) [S5]; tingginya porsi biaya listrik pada akselerasi cepat rute pendek 30 km [S4]; penurunan biaya energi drastis melalui pembatasan kecepatan 300 km/jam [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>USD/km = indikator biaya modal infrastruktur per kilometer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan: biaya kapital per km = 1.330 juta / 30,5 = USD 43,6 juta/km [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rute pendek 30 km memaksa kereta menghabiskan hampir separuh durasi perjalanan untuk akselerasi dan pengereman, sehingga rasio energi terhadap jumlah penumpang jauh lebih efisien bila kecepatan jelajah dijaga 300 km/jam [S4]. Latihan: Mengapa jalur Maglev jauh lebih ekonomis secara energi jika menghubungkan jarak 200–400 km dibanding hanya 30 km?</p>
  <h4>Batas Cakupan</h4><p>Analisis laporan keuangan korporasi tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan teknik Bab 9B dengan kelayakan ekonomi Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menilai kelayakan sistem transportasi berteknologi tinggi hanya dari rekor kecepatan puncaknya saja.</p>
  </details>
  <details>
  <summary><h3>E. Rekam Jejak Keselamatan dan Insiden Penting</h3></summary>
  <p><strong>Catatan:</strong> Meninjau catatan keandalan lebih dari 20 tahun operasi serta pelajaran teknis dari insiden 2006 dan 2011.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengambil pelajaran desain proteksi elektrik dari sejarah operasional nyata.</p>
  <h4>Poin bahasan</h4><p>Lebih dari dua dekade beroperasi tanpa cedera penumpang [S5]; insiden kebakaran kompartemen elektrik tahun 2006 (tidak ada korban luka) [S4][S5]; gangguan peralatan 2011 yang memicu penundaan sekitar 1 jam [S5]; pentingnya deteksi dini gangguan kabel/baterai on-board.</p>
  <h4>Definisi &amp; notasi</h4><p>MTTR = Mean Time To Repair; Availability = ketersediaan operasi layanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pembelajaran teknik: isolasi kompartemen baterai, sensor asap/suhu dini, dan jalur evakuasi samping layang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada insiden 2006, konstruksi kompartemen tahan api dan deteksi dini memungkinkan kereta dievakuasi tanpa satu pun korban luka [S4][S5]. Latihan: Sebutkan dua fitur keselamatan kebakaran yang wajib ada pada gerbong Maglev tanpa kontak.</p>
  <h4>Batas Cakupan</h4><p>Laporan investigasi internal resmi tidak dipublikasikan penuh di sini.</p>
  <h4>Keterkaitan</h4><p>Dasar penerapan standar keselamatan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sistem nirkontak bebas risiko kegagalan kelistrikan dan tidak membutuhkan proteksi kebakaran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Kasus 2: Maglev Superkonduktor EDS (JR Central L0)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan pendekatan Jepang yang menembus rekor 603 km/jam pada jalur uji Yamanashi menuju Chuo Shinkansen.</p>
  <details>
  <summary><h3>A. Profil Jalur Chuo Shinkansen dan Rekor 603 km/jam</h3></summary>
  <p><strong>Catatan:</strong> Memetakan proyek jalur Tokyo–Nagoya berbasis EDS superkonduktor dan target operasional 500 km/jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan kecepatan desain dan profil koridor Chuo Shinkansen terhadap Shanghai Maglev.</p>
  <h4>Poin bahasan</h4><p>Rekor dunia kecepatan kereta 603 km/jam dicapai pada pengujian tahun 2015 [S5]; jalur komersial menghubungkan Tokyo–Nagoya (dan rencana perpanjangan Osaka) dengan pemangkasan waktu tempuh sekitar 50% dibanding Shinkansen konvensional [S5]; celah udara ~100 mm.</p>
  <h4>Definisi &amp; notasi</h4><p>L0 Series = bakal pelanting generasi komersial EDS Jepang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan kecepatan rekor: L0 (603 km/jam) vs Shanghai SMT (501 km/jam).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kecepatan jelajah target 500 km/jam (138,9 m/s), perjalanan lurus 286 km Tokyo–Nagoya hanya memakan waktu sekitar 40 menit (termasuk akselerasi-pengereman). Latihan: Sebutkan dua perbedaan mendasar antara teknologi Chuo Shinkansen (EDS) dan Shanghai (EMS).</p>
  <h4>Batas Cakupan</h4><p>Jadwal peresmian komersial dapat bergeser sesuai perkembangan konstruksi lapangan.</p>
  <h4>Keterkaitan</h4><p>Penerapan penuh prinsip Bab 11 (EDS) dalam skala nasional.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan angka rekor 603 km/jam (uji Yamanashi) sebagai kecepatan layanan penumpang Shanghai.</p>
  </details>
  <details>
  <summary><h3>B. Rancangan U-Shaped Guideway dan Keamanan Terowongan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa EDS memilih jalur berbentuk palung 'U' (dinding samping) dibanding balok 'T' EMS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi perlindungan mekanis dan stabilitas lateral pada dinding samping jalur U.</p>
  <h4>Poin bahasan</h4><p>Koil levitasi null-flux dan stator LSM dipasang vertikal pada kedua dinding samping jalur U [S5]; gerbong meluncur aman di dalam saluran beton tanpa risiko terguling keluar jalur [S5]; sebagian besar rute berada di terowongan bawah tanah.</p>
  <h4>Definisi &amp; notasi</h4><p>U-shaped guideway = saluran beton berbentuk huruf U.</p>
  <h4>Rumus &amp; prosedur</h4><p>Toleransi geser lateral diperluas karena kereta terkurung secara fisik di antara dua dinding kuat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di wilayah pegunungan Jepang, desain jalur U dalam terowongan memudahkan perlindungan dari angin topan, salju tebal, serta puing gempa bumi. Latihan: Mengapa desain jalur U lebih tahan terhadap hambatan salju dibanding balok T terbuka?</p>
  <h4>Batas Cakupan</h4><p>Struktur konstruksi bor terowongan berada di ranah Teknik Sipil.</p>
  <h4>Keterkaitan</h4><p>Pembanding langsung guideway T-beam Bab 13C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sistem suspensi samping EDS membutuhkan sensor jarak elektronik berkecepatan tinggi di tiap roda.</p>
  </details>
  <details>
  <summary><h3>C. Desain Hidung Panjang Aerodinamis untuk Tekanan Terowongan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bentuk hidung sepanjang 15 m pada seri L0 untuk meredam gelombang tekan micro-pressure wave.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaitkan koefisien seret C_d rendah terhadap penghematan daya pada 500 km/jam.</p>
  <h4>Poin bahasan</h4><p>Pada 500 km/jam, kereta melewati udara padat terowongan sehingga memicu ledakan bunyi kecil (tunnel boom) di mulut keluar [S5]; bentuk hidung memanjang menguraikan gradien kenaikan tekanan [S5]; pengujian terowongan angin untuk efisiensi drag [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>L_nose = panjang hidung aerodinamis (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya aerodinamika pada 500 km/jam (138,9 m/s) adalah (500/300)³ = 4,63× lebih besar dibanding 300 km/jam!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Karena rasio daya aerodinamika naik 4,63× dari 300 ke 500 km/jam, pemangkasan koefisien drag C_d sebesar 10% saja pada seri L0 menghemat ratusan kilowatt daya traksi terus-menerus. Latihan: Mengapa gerbong ujung depan seri L0 memiliki kursi penumpang lebih sedikit dibanding gerbong tengah?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan dinamika fluida terkomputasi berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Memperdalam bahasan aerodinamika Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan fenomena tunnel boom ketika merancang kereta di atas 350 km/jam melewati terowongan panjang.</p>
  </details>
  <details>
  <summary><h3>D. Inductive Power Collection untuk Sistem Kabin</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sistem panen daya nirkontak untuk pendingin kriogenik, lampu, dan AC tanpa baterai berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan pengambilan daya induktif EDS terhadap linear generator EMS.</p>
  <h4>Poin bahasan</h4><p>Koil penerima daya di gerbong menangkap energi induksi dari koil rel sepanjang jalur [S5]; meniadakan gesekan pantograf di 500 km/jam [S5]; menjaga suhu koil superkonduktor tetap di bawah suhu kritis sepanjang perjalanan [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>IPC = Inductive Power Collection (pengumpulan daya induktif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kontinuitas daya menjamin pendingin kriogenik tetap beroperasi tanpa bergantung kapasitas baterai besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem IPC memasok listrik terus-menerus sehingga kereta jarak jauh 500 km tidak membutuhkan tangki baterai traksi masif untuk beban kabin dan sistem pendingin. Latihan: Mengapa pantograf biasa akan langsung rusak/memercik hebat jika dipaksakan pada 500 km/jam?</p>
  <h4>Batas Cakupan</h4><p>Rangkaian penyearah frekuensi tinggi dibahas umum di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan daya on-board Bab 8E.</p>
  <h4>Kesalahan umum</h4><p>Mengira baterai lithium-ion biasa mampu menanggung beban kriogenik dan AC ratusan penumpang berjam-jam tanpa pengisian.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pelajaran Rekayasa dari Shanghai vs Yamanashi</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan kedua studi kasus besar Maglev dunia dalam satu tabel evaluasi strategis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah teknologi berbasis EMS atau EDS paling cocok untuk koridor baru.</p>
  <h4>Poin bahasan</h4><p>Sintesis dua raksasa Maglev: kematangan komersial cepat (EMS Shanghai) vs kecepatan tertinggi dan ketahanan gempa (EDS Jepang) [S4][S5]; faktor penentu: jarak rute, topografi, risiko seismik, dan kepadatan penumpang.</p>
  <h4>Definisi &amp; notasi</h4><p>Benchmarking = evaluasi silang dua desain dunia nyata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekomendasi: jarak 30–150 km kecepatan 300–400 km/jam → EMS; jarak 250–600 km kecepatan 500 km/jam → EDS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Negara kepulauan dengan aktivitas seismik tinggi dan kepadatan komuter nasional seperti Jepang memperoleh manfaat lebih besar dari EDS, sedangkan jalur penghubung bandara cepat perkotaan cocok memakai EMS. Latihan: Susun tiga argumen mengapa belum ada jaringan Maglev global masif meski rekor 603 km/jam sudah dicapai sejak 2015.</p>
  <h4>Batas Cakupan</h4><p>Penutup dua studi kasus utama sebelum aplikasi urban Bab 15.</p>
  <h4>Keterkaitan</h4><p>Jembatan menuju kajian ekonomi dan integrasi daya Bab 16–18.</p>
  <h4>Kesalahan umum</h4><p>Menghakimi salah satu teknologi lebih buruk secara mutlak tanpa memperhatikan konteks geografis dan jarak rute.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Aplikasi Transportasi Lain: SkyTrain, APM, dan Urban Maglev</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas implementasi motor linear kecepatan rendah-menengah (60–110 km/jam) yang paling banyak beroperasi secara komersial.</p>
  <details>
  <summary><h3>A. Automated People Mover (APM) Bandara</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pemakaian LIM primer pendek pada angkutan antar-terminal bandara jarak 1–5 km.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keunggulan akselerasi mulus, bebas polusi, dan profil lantai rendah untuk penumpang berkoper.</p>
  <h4>Poin bahasan</h4><p>Operasi otomatis tanpa masinis (GoA4) dengan jadwal setiap 2–4 menit [S1]; kemampuan mendaki tanjakan terowongan landas pacu dengan aman [S5]; kemudahan akses penumpang membawa bagasi.</p>
  <h4>Definisi &amp; notasi</h4><p>APM = Automated People Mover; GoA4 = Grade of Automation level 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jarak henti pendek membuat akselerasi dan pengereman listrik presisi menjadi prioritas utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jalur APM bandara sepanjang 1,8 km pada kecepatan puncak 60 km/jam (16,67 m/s) dengan percepatan rata-rata 1,0 m/s² membutuhkan waktu tempuh sekitar 125 detik antar terminal terjauh. Latihan: Sebutkan dua alasan mengapa bandara lebih memilih motor linear dibanding bus diesel untuk terowongan bawah landas pacu.</p>
  <h4>Batas Cakupan</h4><p>Sistem kontrol persinyalan radio CBTC tidak diulas.</p>
  <h4>Keterkaitan</h4><p>Menurunkan skala sistem metro Bab 6C ke jarak terminal bandara.</p>
  <h4>Kesalahan umum</h4><p>Mengira teknologi motor linear hanya relevan untuk kereta peluru ratusan km/jam.</p>
  </details>
  <details>
  <summary><h3>B. Urban Maglev Kecepatan Rendah (Linimo, Incheon, Changsha)</h3></summary>
  <p><strong>Catatan:</strong> Mengulas kereta Maglev EMS perkotaan (kecepatan 80–110 km/jam) yang lebih hemat biaya dibanding Transrapid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan arsitektur Urban Maglev (stator pendek LIM + EMS) dari High-Speed Maglev (LSM + EMS).</p>
  <h4>Poin bahasan</h4><p>Kombinasi unik: levitasi memakai EMS tetapi propulsi memakai LIM stator pendek agar biaya jalur layang jauh lebih murah [S1][S5]; cocok untuk jalur pengumpan (feeder) di daerah berbukit padat [S4]; tingkat kebisingan lingkungan sangat rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Urban Maglev = sistem EMS + SLIM untuk kecepatan 80–110 km/jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penghematan biaya: tidak perlu melilit tembaga 3-fasa di sepanjang puluhan kilometer balok layang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan mengganti LSM stator panjang menjadi SLIM stator pendek dan pelat aluminium, biaya modal per kilometer urban maglev dapat ditekan drastis dibanding Transrapid 430 km/jam sambil tetap melayang tanpa suara roda. Latihan: Mengapa kombinasi EMS + SLIM tidak cocok dinaikkan ke kecepatan 400 km/jam?</p>
  <h4>Batas Cakupan</h4><p>Rincian proyek spesifik tiap kota disinggung secara ringkas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan SLIM (Bab 3) dan EMS (Bab 10) menjadi satu varian hibrida.</p>
  <h4>Kesalahan umum</h4><p>Menyangka semua kereta bernama 'Maglev' selalu memakai propulsi LSM stator panjang.</p>
  </details>
  <details>
  <summary><h3>C. Konsep Peluncuran Kereta Berkecepatan Tinggi di Tabung Vakum</h3></summary>
  <p><strong>Catatan:</strong> Meninjau prinsip dasar pengurangan tekanan udara untuk menekan hambatan aerodinamika kubik pada konsep Hyperloop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penurunan daya aerodinamika pada tekanan udara 1% atmosfer.</p>
  <h4>Poin bahasan</h4><p>Karena P_aero sebanding dengan kerapatan udara ρ, menurunkan tekanan menjadi 0,001–0,01 atm memangkas drag 100–1.000× [S5]; propulsi wajib memakai LSM/LIM nirkontak karena tidak ada oksigen/roda di kecepatan suara [S4]; tantangan teknis: kebocoran vakum, ekspansi termal pipa, dan evakuasi darurat.</p>
  <h4>Definisi &amp; notasi</h4><p>ρ_vac = kerapatan udara pada tabung tekanan rendah (kg/m³).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_aero,vac = (P_tube / P_atm) · P_aero,atm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kecepatan 1.000 km/jam (277,8 m/s), daya hambat udara terbuka mencapai puluhan megawatt; jika tekanan tabung diturunkan ke 0,01 atm (1.013 Pa), ρ menjadi 0,01225 kg/m³ sehingga drag turun tepat 100× lipat! Latihan: Sebutkan dua tantangan keselamatan non-propulsi terbesar pada transportasi tabung vakum.</p>
  <h4>Batas Cakupan</h4><p>Konsep ini masih tahap riset/purwarupa, bukan operasi komersial mapan.</p>
  <h4>Keterkaitan</h4><p>Ekstensi konseptual dari analisis hambatan udara Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penghilangan udara dalam tabung otomatis meniadakan rugi tembaga dan panas pada koil LSM.</p>
  </details>
  <details>
  <summary><h3>D. Sistem Angkut Barang dan Pelabuhan Otomatis</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pemakaian LIM pada jalur transfer kontainer atau tambang ber-tanjakan curam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai keuntungan tanpa gesekan roda pada lingkungan debu, minyak, atau air hujan.</p>
  <h4>Poin bahasan</h4><p>Keandalan tinggi tanpa keausan kampas rem dan ban karet [S1]; kemampuan beroperasi otomatis di area pelabuhan terbuka [S2]; penghematan perawatan mekanis jangka panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Throughput = jumlah kontainer/ton barang per jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>F_req = m_cargo · (a + g · sin θ) + F_friction.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gerobak kontainer 40 ton bergerak mulus pada kecepatan 12 m/s di jalur menanjak 4% menggunakan dorongan LIM 18 kN tanpa selip meski dermaga basah oleh air laut. Latihan: Mengapa pelapisan anti-korosi khusus wajib pada pelat reaksi aluminium di area pelabuhan laut?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada propulsi linear; crane pengangkat vertikal berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Memperluas cakupan transportasi penumpang ke logistik berat.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pelat reaksi aluminium terbuka di area korosif garam tanpa proteksi anodisasi/pelapisan.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Spektrum Kecepatan Angkutan Motor Linear</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh kelas aplikasi (APM, Urban Maglev, Metro LIM, High-Speed EMS, EDS, Vakum) dalam satu peta utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menempatkan setiap solusi motor linear pada pita kecepatan dan jarak optimalnya.</p>
  <h4>Poin bahasan</h4><p>Spektrum kecepatan: 0–100 km/jam (APM/Metro/Urban Maglev) → 250–431 km/jam (EMS LSM Shanghai) → 500–600 km/jam (EDS LSM Jepang) → 800+ km/jam (konsep vakum) [S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Band = pita kecepatan dan panjang koridor ideal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta keputusan: pilih kombinasi suspensi + motor paling sederhana yang memenuhi kebutuhan kecepatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menggabungkan jalur layang pendek 4 km dengan teknologi EDS superkonduktor 600 km/jam adalah pemborosan ekstrem karena kereta tidak pernah mencapai kecepatan lepas landas 150 km/jam! Latihan: Tentukan pasangan motor linear dan suspensi terbaik untuk rute 180 km dengan target kecepatan 350 km/jam.</p>
  <h4>Batas Cakupan</h4><p>Penutup seluruh bab aplikasi sebelum infrastruktur daya (Bab 16).</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 13–15 menuju perancangan catu daya gardu Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan kelas kecepatan tanpa memverifikasi jarak antar-stasiun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Elektronika Daya, Gardu Traksi, dan Catu Daya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas infrastruktur kelistrikan berdaya megawatt yang mengubah listrik jaringan PLN menjadi arus VVVF bagi LIM dan LSM.</p>
  <details>
  <summary><h3>A. Gardu Traksi dan Konverter AC–DC–AC (VVVF) Daya Besar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan arsitektur gardu penyearah dan inverter IGBT/IGCT untuk memasok tegangan dan frekuensi variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan alur daya dari jaringan transmisi 110–220 kV hingga kabel stator LSM.</p>
  <h4>Poin bahasan</h4><p>Transformator penurun tegangan gardu → penyearah (rectifier) 12/24-pulsa penekan harmonik → DC link → inverter VVVF frekuensi variabel (0–250+ Hz) [S4]; penggunaan IGBT/IGCT tegangan tinggi untuk daya belasan megawatt [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>VVVF = Variable Voltage Variable Frequency; IGBT = Insulated-Gate Bipolar Transistor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kapasitas gardu traksi: S_sub = P_max / (η_conv · cos φ).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gardu traksi LSM untuk satu kereta percepatan puncak 14 MW dengan efisiensi konverter 97% dan faktor daya 0,95 membutuhkan daya suplai jaringan 14 / (0,97 × 0,95) = 15,19 MVA. Latihan: Mengapa penyearah 12-pulsa jauh lebih disukai dibanding penyearah 6-pulsa pada gardu traksi besar?</p>
  <h4>Batas Cakupan</h4><p>Topologi lengkap multilevel inverter MMC dirujuk ke buku Elektronika Daya.</p>
  <h4>Keterkaitan</h4><p>Menyediakan daya listrik bagi segmen LSM Bab 7–8.</p>
  <h4>Kesalahan umum</h4><p>Menyambung inverter frekuensi tinggi langsung ke jaringan listrik publik tanpa filter harmonik.</p>
  </details>
  <details>
  <summary><h3>B. Penyuplaian Daya On-Board (Third Rail vs Linear Generator)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pengambilan daya kontak untuk kereta LIM (750 V DC third rail) terhadap nirkontak LSM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan sistem suplai energi on-board berdasarkan kecepatan kendaraan.</p>
  <h4>Poin bahasan</h4><p>Pada kereta LIM 60–100 km/jam, third rail 750 V DC ekonomis dan andal [S1]; pada 300–500 km/jam, kontak mekanis tidak mungkin dipertahankan sehingga wajib memakai linear generator/IPC [S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Third Rail = rel konduktor ketiga samping lintasan (DC 600–1.500 V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Arus third rail: I_rail = P_train / V_rail.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kereta metro LIM menyerap daya akselerasi 1,5 MW dari rel ketiga 750 V DC sehingga arus sepatu kolektor mencapai 1.500.000 / 750 = 2.000 A (memerlukan banyak sepatu paralel dan kabel tembaga tebal). Latihan: Hitung penurunan arus rel ketiga jika tegangan dinaikkan ke 1.500 V DC (hasil: 1.000 A).</p>
  <h4>Batas Cakupan</h4><p>Jaringan pantograf kabel atas AC 25 kV rel konvensional dikecualikan sesuai Batas Cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan efisiensi distribusi daya Bab 8E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan third rail 750 V DC untuk jarak antar-gardu 20 km tanpa memperhitungkan jatuh tegangan I·R besar.</p>
  </details>
  <details>
  <summary><h3>C. Manajemen Puncak Daya dengan Penyimpanan Energi (ESS)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan peran superkapasitor atau baterai stasioner untuk menyerap energi rem regeneratif dan memangkas tagihan daya puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung energi yang dapat disimpan dari satu kali pengereman kereta.</p>
  <h4>Poin bahasan</h4><p>Pengereman regeneratif mengembalikan energi kinetik ke jaringan DC atau bank ESS di stasiun [S4]; pelepasan kembali saat kereta berikutnya berakselerasi (peak shaving) memangkas tagihan beban puncak ke PLN [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>ESS = Energy Storage System (superkapasitor / baterai / flywheel).</p>
  <h4>Rumus &amp; prosedur</h4><p>E_brake = η_regen · ½ · m · v².</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kereta metro 60 ton mengerem dari 25 m/s (90 km/jam) menyimpan E_k = 0,5 × 60.000 × 625 = 18,75 MJ (5,21 kWh); pada efisiensi regenerasi 70%, 3,65 kWh dapat disimpan di superkapasitor stasiun untuk membantu start kereta berikutnya. Latihan: Mengapa superkapasitor sering dipilih dibanding baterai kimia untuk siklus rem-start setiap 2 menit?</p>
  <h4>Batas Cakupan</h4><p>Detail balancing sel ESS berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Penerapan konsep pengereman regeneratif Bab 5E.</p>
  <h4>Kesalahan umum</h4><p>Membuang seluruh energi rem menjadi panas resistor ketika kapasitas jaringan AC tidak mampu menyerap balik.</p>
  </details>
  <details>
  <summary><h3>D. Harmonik Jaringan dan Kompensasi Daya Reaktif</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis dampak switching inverter megawatt terhadap kualitas daya jaringan listrik kota.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi filter harmonik pasif/aktif untuk menjaga THD arus di bawah batas utilitas.</p>
  <h4>Poin bahasan</h4><p>Standar IEEE 519 membatasi THD arus yang disuntikkan beban besar ke jaringan [S4]; penggunaan active front-end (AFE) rectifier untuk mencapai faktor daya mendekati 1,0 dan mengembalikan daya regeneratif mulus [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>AFE = Active Front-End; IEEE 519 = standar batas harmonik jaringan.</p>
  <h4>Rumus &amp; prosedur</h4><p>THD_i = √(I_5² + I_7² + I_11² + ...) / I_1 × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gardu dengan Active Front-End menjaga THD arus di bawah 5% dan faktor daya 0,99 dibandingkan penyearah dioda 6-pulsa polos yang dapat menghasilkan THD mendekati 25–30%. Latihan: Sebutkan dua gangguan yang dapat timbul pada jaringan listrik kota jika harmonik gardu tidak ditekan.</p>
  <h4>Batas Cakupan</h4><p>Simulasi aliran daya jaringan distribusi publik tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kualitas daya infrastruktur Bab 16A.</p>
  <h4>Kesalahan umum</h4><p>Melupakan studi harmonik sebelum menyambungkan gardu traksi megawatt ke jaringan transmisi regional.</p>
  </details>
  <details>
  <summary><h3>E. Efisiensi Distribusi Energi End-to-End (Grid-to-Wheel)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung efisiensi gabungan mulai dari pembangkit/jaringan hingga gaya dorong nyata di atas guideway.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun rantai perkalian efisiensi dan menemukan rugi daya terbesar.</p>
  <h4>Poin bahasan</h4><p>Perkalian efisiensi berantai: trafo (98%) × inverter gardu (97%) × kabel segmen (95%) × motor LSM (90%) [S4]; perbandingan total rugi terhadap sistem beroda konvensional.</p>
  <h4>Definisi &amp; notasi</h4><p>η_total = η_trafo × η_inv × η_cable × η_motor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai tipikal: η_total = 0,98 × 0,97 × 0,95 × 0,90 ≈ 81,28%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika daya mekanik di kereta adalah 10,0 MW dan rantai efisiensi Grid-to-Thrust adalah 81,28%, daya listrik yang ditarik dari gardu induk jaringan mencapai 10,0 / 0,8128 = 12,30 MW (total rugi 2,30 MW!). Latihan: Hitung penghematan daya input jika efisiensi motor dinaikkan dari 80% ke 90% pada rantai lainnya tetap (hasil: turun dari 13,84 MW ke 12,30 MW — hemat 1,54 MW!).</p>
  <h4>Batas Cakupan</h4><p>Emisi karbon pembangkit listrik bergantung bauran energi masing-masing negara.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup neraca daya sebelum keselamatan dan ekonomi (Bab 17–18).</p>
  <h4>Kesalahan umum</h4><p>Mengutip efisiensi motor saja (90%) sebagai efisiensi energi total sistem dari gardu PLN.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Keselamatan, Proteksi Medan Magnet, dan Standar Regulasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perlindungan penumpang dari paparan medan magnet statis/dinamis, keselamatan darurat, dan standar internasional perkeretaapian.</p>
  <details>
  <summary><h3>A. Paparan Medan Magnet Kabin dan Standar ICNIRP</h3></summary>
  <p><strong>Catatan:</strong> Mengukur tingkat kerapatan fluks magnetik di dalam kabin penumpang serta teknik perisai (shielding).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan batas paparan aman medan magnet statis terhadap hasil pengukuran di dalam gerbong.</p>
  <h4>Poin bahasan</h4><p>Pedoman ICNIRP menetapkan batas aman paparan medan magnet statis umum (400 mT untuk publik) serta perhatian khusus bagi pengguna alat pacu jantung (pacemaker, biasanya di bawah 0,5 mT) [S5]; pemakaian pelat baja/feromagnetik di lantai kabin EDS untuk meredam bocoran fluks magnet superkonduktor [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>ICNIRP = International Commission on Non-Ionizing Radiation Protection; mT = militesla.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan keamanan: fluks bocor kabin penumpang wajib dijaga sangat jauh di bawah ambang 400 mT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lantai gerbong seri L0 memakai perisai magnetik berlapis agar medan bocor di area duduk penumpang tetap aman bagi perangkat elektronik maupun alat pacu jantung (jauh di bawah medan magnet mesin MRI rumah sakit 1.500–3.000 mT). Latihan: Mengapa risiko medan magnet kabin lebih rendah pada sistem EMS dibanding EDS superkonduktor?</p>
  <h4>Batas Cakupan</h4><p>Aspek medis klinis individu berada di bidang Kedokteran.</p>
  <h4>Keterkaitan</h4><p>Menjawab kekhawatiran keselamatan publik terkait Bab 11 (EDS).</p>
  <h4>Kesalahan umum</h4><p>Mengira penumpang Maglev terpapar medan magnet setara mesin MRI.</p>
  </details>
  <details>
  <summary><h3>B. Prosedur Evakuasi Darurat pada Jalur Layang (Elevated Guideway)</h3></summary>
  <p><strong>Catatan:</strong> Merancang skema keluarnya penumpang dengan aman jika kereta berhenti di tengah lintasan layang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan peran jalan darurat (walkway), jembatan antar-gerbong, dan pemutusan tegangan stator.</p>
  <h4>Poin bahasan</h4><p>Penyediaan jalur evakuasi tahan api di antara dua lintasan atau sisi luar balok [S4]; sistem penguncian agar daya stator dimatikan (LOTO) sebelum pintu darurat dibuka [S4]; jarak antar pintu darurat di terowongan panjang [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>LOTO = Lock-Out Tag-Out; Safe Haven = zona aman evakuasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip utama: hentikan kereta di stasiun terdekat bila masih memungkinkan (contoh mode darurat kebakaran).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Karena setiap gerbong Transrapid saling terhubung dengan koridor tahan api, penumpang dapat berjalan menjauhi titik asap sambil kereta melaju menuju peron stasiun atau titik evakuasi terdekat [S4]. Latihan: Sebutkan dua risiko bagi penumpang jika turun langsung ke permukaan balok guideway tanpa pemutusan tegangan stator terlebih dahulu.</p>
  <h4>Batas Cakupan</h4><p>Standar desain terowongan sipil rinci dirujuk ke bidang Teknik Sipil.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti pembelajaran insiden 2006 di Bab 13E.</p>
  <h4>Kesalahan umum</h4><p>Merancang jalur layang sepanjang 30 km tanpa akses tangga darurat berkala untuk tim pemadam.</p>
  </details>
  <details>
  <summary><h3>C. Proteksi Arus Lebih, Petir, dan Isolasi Tegangan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menangani sambaran petir pada lintasan layang terbuka serta perlindungan hubung singkat kabel stator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan pemasangan penangkal petir (surge arrester) dan sistem pembumian guideway.</p>
  <h4>Poin bahasan</h4><p>Jalur layang tinggi sangat rentan sambaran petir langsung [S4]; pemasangan surge arrester pada tiap titik sakelar segmen dan gardu traksi [S4]; proteksi arus bocor tanah (ground fault) pada kabel stator tegangan menengah.</p>
  <h4>Definisi &amp; notasi</h4><p>SPD = Surge Protection Device; BIL = Basic Impulse Insulation Level (kV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemutusan gangguan tanah harus cepat memisahkan segmen rusak tanpa mengganggu segmen lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Apabila satu segmen stator terkena sambaran petir dan memicu gangguan isolasi ke tanah, sakelar pemisah otomatis mengisolasi segmen terkait untuk inspeksi sementara kereta dapat dikendalikan berhenti mulus di segmen sebelumnya. Latihan: Mengapa pembumian rangka logam guideway harus terintegrasi dengan tulangan beton tiang pancang?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan detail tahanan pentanahan dirujuk ke rumpun Pembumian dan Proteksi Petir.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keamanan kelistrikan gardu Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Melupakan proteksi lonjakan petir pada kabel sinyal posisi yang membentang puluhan kilometer.</p>
  </details>
  <details>
  <summary><h3>D. Ketahanan Gempa Bumi dan Sistem Peringatan Dini</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan respons sistem peringatan dini gempa pada jalur kecepatan tinggi EMS dan EDS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan urutan penghentian otomatis saat gelombang P gempa terdeteksi.</p>
  <h4>Poin bahasan</h4><p>Gelombang primer (P-wave) gempa merambat lebih cepat daripada gelombang geser perusak (S-wave); jaringan seismometer mengaktifkan rem darurat otomatis sebelum guncangan utama tiba [S5]; celah udara 100 mm EDS memberi margin sangat besar terhadap geseran balok [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>P-wave = gelombang longitudinal cepat; S-wave = gelombang transversal perusak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selisih waktu peringatan: Δt = d / v_S − d / v_P (biasanya beberapa detik hingga belasan detik).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika pusat gempa berjarak d = 60 km dengan v_P = 6 km/s dan v_S = 3,5 km/s, selisih waktu peringatan = 60/3,5 − 60/6 = 17,14 − 10 = 7,14 detik waktu berharga untuk memotong daya dan mengaktifkan pengereman darurat! Latihan: Mengapa balok layang EDS relatif lebih tahan terhadap deformasi akibat gempa dibanding EMS?</p>
  <h4>Batas Cakupan</h4><p>Analisis struktur seismik berada di bidang Teknik Sipil.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan fakta geografis Jepang pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sistem kendali otomatis cukup mengandalkan sensor percepatan di dalam kereta saja tanpa seismometer jalur.</p>
  </details>
  <details>
  <summary><h3>E. Standar Keselamatan Perkeretaapian Internasional</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kerangka standar IEC/EN yang berlaku pada perancangan propulsi dan pengendali Maglev.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengutip standar IEC 61375, EN 50126/50128/50129, dan IEC 62236 (EMC).</p>
  <h4>Poin bahasan</h4><p>EN 50126 (RAMS: Reliability, Availability, Maintainability, Safety); EN 50128 (keamanan perangkat lunak kendali SIL 4); EN 50129 (persinyalan elektronik); IEC 62236 (kompatibilitas elektromagnetik kereta) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>RAMS = Reliability, Availability, Maintainability, Safety; SIL = Safety Integrity Level (1–4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tingkat kendali anti-anjlok dan proteksi kecepatan umumnya wajib memenuhi tingkat SIL 4 (keandalan tertinggi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Modul pengendali pemindahan segmen (leapfrog) pada LSM wajib melalui verifikasi independen keselamatan SIL 4 sesuai standar EN 50128/50129 sebelum diizinkan membawa penumpang komersial. Latihan: Jelaskan secara singkat mengapa perangkat lunak traksi darat harus dipisahkan dari perangkat lunak hiburan kabin.</p>
  <h4>Batas Cakupan</h4><p>Rincian audit sertifikasi resmi oleh asesor independen tidak dijabarkan.</p>
  <h4>Keterkaitan</h4><p>Penutup aspek keselamatan sebelum evaluasi ekonomi Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan mikrokontroler standar hobi tanpa sertifikasi keandalan/SIL untuk sistem pengendali transportasi publik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Analisis Ekonomi, CAPEX/OPEX, dan Kelayakan Proyek</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan struktur biaya konstruksi dan operasi Maglev terhadap kereta cepat konvensional untuk membantu pengambilan keputusan.</p>
  <details>
  <summary><h3>A. Struktur Biaya Modal (CAPEX) per Kilometer</h3></summary>
  <p><strong>Catatan:</strong> Memecah komponen biaya pembangunan jalur: struktur layang, stator/lilitan LSM, gardu traksi, dan bakal pelanting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengestimasi proporsi biaya infrastruktur dibanding biaya pengadaan kereta.</p>
  <h4>Poin bahasan</h4><p>Jalur Shanghai 30,5 km menghabiskan sekitar USD 1,33 miliar (~USD 43,6 juta/km) [S5]; sebagian besar biaya (70–80%) terserap pada struktur sipil layang, pembebasan lahan, dan lilitan stator panjang [S4]; keunggulan umur struktur beton yang panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>CAPEX = Capital Expenditure (belanja modal awal pembangunan).</p>
  <h4>Rumus &amp; prosedur</h4><p>CAPEX/km = Total Biaya Konstruksi / Panjang Rute.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan biaya rata-rata ~USD 43,6 juta/km, proyek koridor 30 km membutuhkan investasi awal USD 1,31–1,33 miliar [S5] (angka dapat berlipat pada rute yang memerlukan banyak terowongan dalam). Latihan: Sebutkan dua cara utama untuk menekan biaya modal per kilometer pada jalur urban Maglev.</p>
  <h4>Batas Cakupan</h4><p>Harga historis dapat berbeda oleh inflasi dan kondisi geografis tiap negara.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi bisnis Bab 13D.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan hanya harga satu rangkaian kereta tanpa menghitung biaya jalur stator sepanjang rute.</p>
  </details>
  <details>
  <summary><h3>B. Biaya Operasi dan Pemeliharaan (OPEX)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pengeluaran listrik tahunan terhadap penghematan biaya suku cadang mekanis (roda, rem, pantograf).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keunggulan perawatan nirkontak pada siklus hidup 30 tahun.</p>
  <h4>Poin bahasan</h4><p>Karena tidak ada gesekan roda-rel, kampas rem, dan pantograf, biaya perawatan mekanis Maglev jauh lebih rendah [S4]; sebaliknya, porsi biaya listrik cukup tinggi pada rute pendek kecepatan sangat tinggi [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>OPEX = Operational Expenditure (biaya operasi tahunan).</p>
  <h4>Rumus &amp; prosedur</h4><p>OPEX tahunan = Biaya Energi + Biaya Perawatan + Biaya Personel & Sistem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika penghilangan penggantian roda/bantalan/pantograf menghemat 40% biaya perawatan mekanis, penghematan itu akan terakumulasi sangat besar selama 30 tahun operasi pada frekuensi keberangkatan tinggi. Latihan: Mengapa jadwal keberangkatan setiap 10 menit (arus penumpang besar) memperbaiki kelayakan ekonomi Maglev?</p>
  <h4>Batas Cakupan</h4><p>Asumsi tarif listrik per kWh bervariasi per negara.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan keputusan kecepatan 300 km/jam Shanghai Bab 13A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sistem nirkontak sama sekali tidak memiliki biaya pemeliharaan elektronik dan inspeksi jalur.</p>
  </details>
  <details>
  <summary><h3>C. Kapasitas Angkut Penumpang dan Titik Impas (Break-Even)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung hubungan antara jumlah penumpang harian, frekuensi kereta, dan pengembalian investasi jalur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kapasitas angkut maksimum per jam per arah (pphpd).</p>
  <h4>Poin bahasan</h4><p>Rumus pphpd = (jumlah penumpang per kereta) × (jumlah keberangkatan per jam) [S4]; rute bandara pendek dengan penumpang terbatas cenderung sulit menutup biaya modal tinggi [S4]; koridor antar-kota padat (seperti Tokyo–Nagoya) lebih kuat secara finansial [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>pphpd = Passengers Per Hour Per Direction.</p>
  <h4>Rumus &amp; prosedur</h4><p>pphpd = Kapasitas_Kereta × (60 / Headway_menit).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Shanghai Maglev (574 penumpang/kereta) dengan headway 20 menit (3 kereta/jam) [S4], kapasitas teoretis adalah 574 × 3 = 1.722 pphpd; bila headway dipersingkat menjadi 10 menit, kapasitas naik menjadi 3.444 pphpd. Latihan: Hitung pphpd jika rangkaian 10 gerbong (1.000 kursi) diberangkatkan setiap 6 menit (hasil: 10.000 pphpd).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas subsidi pemerintah atau nilai tambah kenaikan harga properti (TOD).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kinerja teknis terhadap realitas transportasi publik.</p>
  <h4>Kesalahan umum</h4><p>Membangun jalur Maglev 430 km/jam pada rute dengan permintaan penumpang di bawah 500 orang per jam.</p>
  </details>
  <details>
  <summary><h3>D. Jejak Karbon dan Perbandingan Terhadap Penerbangan Jarak Pendek</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan konsumsi energi per penumpang-kilometer antara Maglev, kereta cepat, dan pesawat terbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan segmen jarak 200–600 km di mana Maglev paling kompetitif terhadap pesawat.</p>
  <h4>Poin bahasan</h4><p>Pesawat sangat boros bahan bakar saat lepas landas dan naik pada penerbangan jarak pendek di bawah 600 km [S5]; Maglev bertenaga listrik terbarukan menghasilkan emisi langsung nol dan tidak terhambat antrean bandara [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Wh / pkm = Watt-jam energi per penumpang-kilometer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konsumsi spesifik = Energi perjalanan total / (Jumlah penumpang × Jarak km).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila satu perjalanan 30 km mengonsumsi energi 1.200 kWh dengan tingkat keterisian 400 penumpang, konsumsi spesifiknya adalah 1.200.000 / (400 × 30) = 100 Wh/pkm (jauh di bawah mobil pribadi berpenumpang tunggal!). Latihan: Mengapa jarak 300–500 km sering disebut 'sweet spot' bagi kereta kecepatan tinggi dibanding pesawat terbang?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada energi operasional, belum mencakup emisi karbon beton selama konstruksi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi keberlanjutan transportasi Bab 16E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap energi spesifik per penumpang konstan terlepas dari tingkat keterisian kursi (load factor).</p>
  </details>
  <details>
  <summary><h3>E. Matriks Studi Kelayakan Awal Proyek Koridor Baru</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan lembar evaluasi 5 kriteria untuk menilai apakah proyek baru layak memakai motor linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun kesimpulan awal go/no-go sebelum tahap studi kelayakan rinci.</p>
  <h4>Poin bahasan</h4><p>Evaluasi 5 faktor: (1) jarak antar-stasiun; (2) target kecepatan; (3) volume penumpang puncak; (4) hambatan topografi/tanjakan; (5) ketersediaan daya jaringan lokal [S1][S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Feasibility = kelayakan teknik, operasional, dan finansial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skor kelayakan terpadu menentukan kandidat: Kereta Konvensional, LIM Metro, EMS Maglev, atau EDS Maglev.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Koridor pegunungan 18 km dengan tanjakan 5,5% dan target 90 km/jam untuk 15.000 penumpang/jam mendapat skor tertinggi pada LIM Metro otomatis. Latihan: Tentukan skor perbandingan singkat antara LIM dan LSM untuk koridor penghubung ibu kota–bandara sepanjang 45 km.</p>
  <h4>Batas Cakupan</h4><p>Menutup evaluasi ekonomi sebelum proyek desain penutup Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan pemilihan spesifikasi Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memilih teknologi termahal semata-mata karena faktor prestise tanpa menguji 5 kriteria kelayakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Tren Masa Depan dan Proyek Perancangan Konseptual Maglev</h2></summary>
<p><strong>Catatan:</strong> Bab penutup meninjau arah riset superkonduktor suhu tinggi (HTS), merangkum seluruh Buku 20, dan memandu satu proyek desain konseptual utuh.</p>
  <details>
  <summary><h3>A. Superkonduktor Suhu Tinggi (HTS) untuk Maglev Generasi Baru</h3></summary>
  <p><strong>Catatan:</strong> Mengulas potensi pengurangan biaya kriogenik dengan mengganti helium cair (4,2 K) menjadi nitrogen cair (77 K).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keuntungan ekonomis dan kemudahan pendinginan material HTS.</p>
  <h4>Poin bahasan</h4><p>Material HTS (seperti YBCO/ReBCO) bekerja pada suhu nitrogen cair yang jauh lebih murah dan melimpah dibanding helium cair [S5]; potensi penerapan flux pinning untuk levitasi pasif bahkan saat berhenti diam [S5]; tantangan utama masih pada harga pita kawat HTS dan keandalan mekanis [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>HTS = High-Temperature Superconductor; LN2 = Liquid Nitrogen (77 K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan titik didih pendingin: Nitrogen cair (77 K) vs Helium cair (4,2 K) — selisih 18× lebih hangat!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Nitrogen cair diproduksi massal langsung dari udara bebas (~78% atmosfer) dengan biaya fraksi kecil dibanding helium cair yang langka dan mahal. Latihan: Jelaskan satu keunggulan utama fenomena 'flux pinning' pada HTS dibanding EMS konvensional.</p>
  <h4>Batas Cakupan</h4><p>Riset HTS masih berkembang dan belum menggantikan EMS/EDS komersial sepenuhnya.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan pembaca pada masa depan setelah Bab 14 (EDS NbTi).</p>
  <h4>Kesalahan umum</h4><p>Mengira 'suhu tinggi' pada HTS berarti bekerja di suhu ruang biasa 25 °C.</p>
  </details>
  <details>
  <summary><h3>B. Spesifikasi Proyek Desain Konseptual: Shuttle Bandara 15 km</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan parameter lengkap proyek akhir buku: rute 15 km, kapasitas 300 penumpang, kecepatan 120 km/jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan seluruh kebutuhan propulsi, suspensi, dan daya satu koridor urban Maglev.</p>
  <h4>Poin bahasan</h4><p>Rute layang 15 km dengan 3 stasiun; kecepatan jelajah 120 km/jam (33,33 m/s); massa kereta penuh 80 ton (300 penumpang); pilihan arsitektur hibrida Urban Maglev (EMS + SLIM stator pendek) [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>m_total = 80.000 kg; v_cruise = 33,33 m/s; L_route = 15 km.</p>
  <h4>Rumus &amp; prosedur</h4><p>Target akselerasi nyaman a = 1,0 m/s² → gaya percepatan F_acc = m · a = 80.000 N (80 kN).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk mencapai 33,33 m/s pada a = 1,0 m/s², kereta butuh waktu akselerasi 33,33 detik sepanjang jarak 0,5 × 1,0 × 33,33² = 555,5 m sebelum memasuki fase jelajah. Latihan: Hitung daya mekanik puncak di akhir fase akselerasi bila gaya aerodinamika saat 33,33 m/s adalah 12 kN (hasil: (80 + 12) kN × 33,33 m/s = 3,07 MW!).</p>
  <h4>Batas Cakupan</h4><p>Desain konseptual tingkat sistem, bukan gambar kerja bengkel siap bangun.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan materi Bab 1–18 menjadi satu latihan perancangan terpadu.</p>
  <h4>Kesalahan umum</h4><p>Memilih LSM stator panjang 15 km berbiaya tinggi untuk shuttle 120 km/jam.</p>
  </details>
  <details>
  <summary><h3>C. Perancangan Parameter Inti SLIM dan Catu Daya Gardu</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pitch kutub, frekuensi inverter, slip operasi, dan kapasitas daya gardu traksi untuk proyek 80 ton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan gaya dorong target menjadi spesifikasi elektrik inverter VVVF.</p>
  <h4>Poin bahasan</h4><p>Pemilihan pitch kutub τ = 0,25 m; target kecepatan medan jalan v_s dengan slip 10% pada 33,33 m/s → v_s = 37,04 m/s [S1]; frekuensi inverter f = v_s / (2τ) = 74,07 Hz [S2]; evaluasi faktor daya dan rating MVA inverter [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>τ = 0,25 m; s = 0,10; f_cruise = 74,1 Hz.</p>
  <h4>Rumus &amp; prosedur</h4><p>v_s = v_cruise / (1 − s); f = v_s / (2 · τ); S_sub = P_elec / cos φ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan P_mech jelajah 12 kN × 33,33 m/s = 400 kW, η_LIM = 0,72, dan cos φ = 0,55, maka daya input aktif 555,6 kW dan kapasitas inverter puncak saat akselerasi 3,07 MW membutuhkan rating di kisaran 6–7,5 MVA (terbagi ke beberapa unit SLIM di bawah gerbong!). Latihan: Hitung frekuensi slip f_2 saat kecepatan jelajah 74,07 Hz (hasil: 7,41 Hz).</p>
  <h4>Batas Cakupan</h4><p>Belum mencakup simulasi distribusi suhu di pelat reaksi aluminium.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung rumus Bab 1D, Bab 5A–C, dan Bab 16A.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pembagian beban ke beberapa unit SLIM paralel sehingga menganggap satu unit harus menanggung seluruh 80 kN.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Daya Levitasi, Keselamatan, dan Margin Guideway</h3></summary>
  <p><strong>Catatan:</strong> Melakukan pemeriksaan akhir daya levitasi EMS, kapasitas baterai darurat, dan batas lendutan balok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memastikan rancangan konseptual memenuhi kriteria keselamatan gagal daya dan kenyamanan.</p>
  <h4>Poin bahasan</h4><p>Estimasi daya levitasi EMS pada 80 ton (~1,5 kW/ton → 120 kW) [S4]; baterai darurat untuk melayang 10 menit (20 kWh) [S4]; batas lendutan balok bentang 25 m (L/4.000 = 6,25 mm) [S4]; jalur evakuasi samping layang [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>P_lev = 120 kW; E_batt_emg = 20 kWh; δ_max = 6,25 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi daya total jelajah = P_propulsi_in + P_lev + P_HVAC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat kereta melaju 120 km/jam, total daya listrik = 555,6 kW (SLIM) + 120 kW (levitasi) + 60 kW (HVAC/lampu) = 735,6 kW. Pada efisiensi jaringan 95%, beban gardu jelajah hanya ~774 kW! Latihan: Berapa menit tambahan masa melayang darurat jika kapasitas baterai cadangan dinaikkan dari 20 kWh menjadi 30 kWh (hasil: 15 menit total)?</p>
  <h4>Batas Cakupan</h4><p>Evaluasi keselamatan awal tingkat sistem.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 10, Bab 12, dan Bab 17 pada satu rancangan proyek.</p>
  <h4>Kesalahan umum</h4><p>Melupakan beban daya HVAC dan penerangan kabin saat menghitung ukuran baterai darurat.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Penutup dan Jembatan ke Buku 21 (Synchro & Resolver)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kompetensi inti Buku 20 dan mengarahkan pembaca ke buku terakhir pada rumpun yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyimpulkan keunggulan, keterbatasan, dan aplikasi tepat LIM/LSM serta melangkah ke Buku 21.</p>
  <h4>Poin bahasan</h4><p>Rekapitulasi lima pilar: transformasi linear, efek ujung LIM, LSM stator panjang tanpa slip, levitasi EMS vs EDS, dan neraca daya kecepatan tinggi [S1][S4][S5]; pengantar transisi ke Buku 21 (*Mesin Listrik Khusus: Synchro dan Resolver*) sebagai sensor posisi sudut presisi tinggi pada radar dan CNC.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta kelulusan rumpun: Buku 15 → 16 → 17 → 18 → 19 → 20 → 21.</p>
  <h4>Rumus &amp; prosedur</h4><p>Empat kriteria keberhasilan desain: (1) v_s & slip terverifikasi; (2) gaya normal & lendutan balok aman; (3) profil efisiensi & daya gardu realistis; (4) sistem fail-safe lengkap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah menuntaskan perancangan transportasi nirkontak pada Buku 20 (di mana sensor posisi menentukan sudut daya δ LSM), pembaca akan mendalami sensor posisi sudut elektromagnetik ultra-andal (synchro & resolver) di Buku 21. Latihan: Tuliskan satu perbedaan mendasar antara kebutuhan sensor posisi linear pada Maglev dan sensor posisi sudut pada radar/CNC.</p>
  <h4>Batas Cakupan</h4><p>Penutup lengkap seluruh 19 bab Buku 20.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan akhir Buku 20 menuju awal Buku 21 dalam rumpun Motor Kecil, Stepper, dan Mesin Listrik Khusus.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sistem propulsi canggih dapat bekerja andal tanpa arsitektur sensor posisi dan proteksi yang sama matangnya.</p>
  </details>
</details>

<details>
<summary><h2>Sumber Acuan Utama</h2></summary>
<p><strong>Catatan:</strong> Daftar lima sumber primer, makalah ilmiah, dan referensi spesifikasi operasional yang dirujuk secara konsisten melalui penanda inline <code>[S1]</code>–<code>[S5]</code> di seluruh Bab 1–19.</p>
<ul>
<li><strong>[S1]</strong> ResearchGate (2026). <em>Linear Induction Motors in Transportation Systems</em> (analogi mesin putar, single/double-sided LIM, static &amp; dynamic end effect). <a href="https://www.researchgate.net/publication/351219461_Linear_Induction_Motors_in_Transportation_Systems">ResearchGate</a></li>
<li><strong>[S2]</strong> IET Digital Library (1974). <em>Simulation of High-Speed Linear-Induction-Motor End Effects in Low-Speed Equivalent LIM</em> (goodness factor G, faktor Duncan, impedansi sekunder). <a href="https://digital-library.theiet.org/doi/pdf/10.1049/piee.1974.0221?download=true">IET PDF</a></li>
<li><strong>[S3]</strong> Pai, R. M., Boldea, I., &amp; Laithwaite, E. R. (diringkas dalam Semantic Scholar). <em>Simulink Model of Vector Controlled Linear Induction Motor with End Effect</em>. <a href="https://pdfs.semanticscholar.org/1070/055043f7bd3bae5050034d7c03a6c95ee06e.pdf">Semantic Scholar PDF</a></li>
<li><strong>[S4]</strong> Wikipedia. <em>Shanghai Maglev Train</em> (data rute 29,86 km, kecepatan 431 km/jam → 300 km/jam pasca-Mei 2021, waktu tempuh, panjang 153 m, kapasitas 574 penumpang). <a href="https://en.wikipedia.org/wiki/Shanghai_maglev_train">Wikipedia EN</a> · <a href="https://id.wikipedia.org/wiki/Kereta_maglev_Shanghai">Wikipedia ID</a></li>
<li><strong>[S5]</strong> Dewesoft (2023/2026). <em>Shanghai Maglev: World's Fastest Train Tested</em> (spesifikasi Transrapid SMT / TR-08, celah udara ~1 cm, biaya USD 1,33 miliar / 30,5 km, serta pembanding JR Central L0 EDS 603 km/jam). <a href="https://dewesoft.com/blog/testing-worlds-fastest-train">Dewesoft</a></li>
</ul>
</details>

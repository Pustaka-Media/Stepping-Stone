<h1>Blueprint Buku 36 — Aplikasi VR/AR: Medis, Pendidikan, dan Industri</h1>

<h2>Daftar Bab Buku 36</h2>
<p><strong>Batas Cakupan:</strong> Penerapan nyata Realitas Virtual (VR) dan Realitas Tertambah (AR) pada domain terapan: medis (simulasi pelatihan bedah, perencanaan operasi, terapi eksposur VRET untuk fobia, rehabilitasi dan distraksi nyeri), pendidikan (model pedagogi CAMIL, laboratorium virtual sains, museum virtual dan warisan budaya, pelatihan vokasi serta kedokteran), industri (pelatihan K3, panduan perakitan/pemeliharaan AR, Remote Assist, digital twin fasilitas, tinjauan desain dan ergonomi), ritel (virtual try-on, pratinjau furnitur, properti, toko hibrida), konteks infrastruktur Indonesia, metodologi ROI dan pilot project, etika/privasi/regulasi, serta tata kelola armada perangkat. TIDAK membahas pengembangan game hiburan (dibahas di Buku 18 sampai 22, rumpun Pengembangan Game), TIDAK mengulas perangkat keras VR/HMD, optik, dan cybersickness tingkat lanjut (dibahas di Buku 33), TIDAK membahas algoritma SLAM/ArUco internal (dibahas di Buku 34), TIDAK membahas pemrograman API WebXR/Three.js/Babylon.js (dibahas di Buku 35), dan TIDAK membahas Metaverse atau NFT (dibahas di Buku 37).</p>

<details open><summary><h2>Bab 1: Spektrum Aplikasi VR/AR dan Kerangka Pemilihan Domain</h2></summary>
<p><strong>Catatan:</strong> Memetakan kontinum realitas-virtualitas dan kriteria kapan organisasi perlu memilih VR, AR, atau media 2D biasa.</p>
<details open><summary><h3>A. Kontinum Realitas-Virtualitas untuk Sistem Terapan</h3></summary>
<p><em>Menempatkan medis, pendidikan, industri, dan ritel pada spektrum Milgram dan Kishino.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan posisi VR, AR, dan Augmented Virtuality (AV) dalam studi kasus terapan (Milgram &amp; Kishino, 1994).</p>
<h4>Poin bahasan</h4>
<p>Lingkungan nyata penuh hingga virtual penuh; peran AR yang menambahkan informasi digital di atas benda fisik; peran VR yang mengisolasi pengguna untuk latihan berisiko tinggi; kriteria memilih spektrum yang tepat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kontinum Realitas-Virtualitas adalah klasifikasi yang menghubungkan lingkungan nyata di satu ujung dengan lingkungan virtual penuh di ujung lain, dengan realitas campuran (MR) di antaranya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Skor kebutuhan imersi = 0,4 x risiko_fisik + 0,3 x kebutuhan_konteks_nyata + 0,3 x skala_spasial.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pelatihan pemeliharaan panel listrik bertegangan tinggi memiliki risiko fisik 10, kebutuhan konteks nyata 4, dan skala spasial 6, sehingga skor = 0,4(10) + 0,3(4) + 0,3(6) = 4,0 + 1,2 + 1,8 = 7,0 (sangat cocok untuk VR pra-lapangan). Latihan: Hitung skor kebutuhan imersi bila risiko fisik 2, konteks nyata 9, dan skala spasial 5.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pengembangan game hiburan (dibahas di Buku 18 sampai 22).</p>
<h4>Keterkaitan</h4>
<p>Menjadi peta dasar bagi domain medis (Bab 2 sampai 5), pendidikan (Bab 6 sampai 9), industri (Bab 10 sampai 13), dan ritel (Bab 14 sampai 15).</p>
<h4>Kesalahan umum</h4>
<p>Memilih VR tertutup untuk pekerjaan inspeksi mesin aktif yang justru membutuhkan pandangan langsung ke komponen nyata.</p>
</details>
<details open><summary><h3>B. Tiga Ciri Inti Sistem AR Terapan</h3></summary>
<p><em>Mengidentifikasi syarat agar sistem AR layak dipakai di klinik, pabrik, maupun toko.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menilai suatu prototipe aplikasi menggunakan tiga kriteria definisi AR (Azuma, 1997).</p>
<h4>Poin bahasan</h4>
<p>Kombinasi dunia nyata dan virtual; interaktivitas secara waktu nyata; registrasi akurat dalam ruang tiga dimensi; perbedaan overlay 2D statis pada layar dengan AR sejati.</p>
<h4>Definisi &amp; notasi</h4>
<p>Registrasi 3D adalah penyelarasan posisi dan orientasi objek virtual terhadap struktur fisik nyata dalam ruang tiga dimensi secara akurat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Galat registrasi linier e = ||p_virtual - p_nyata|| (dalam mm atau cm). Toleransi industri perakitan umumnya &le; 2,0 mm, sedangkan ritel furnitur &le; 20,0 mm.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Panduan bor bedah saraf menunjukkan titik virtual di (10,2; 4,5; 8,0) mm sementara posisi target fisik adalah (10,0; 4,8; 8,0) mm. Galat registrasi = sqrt(0,2^2 + 0,3^2) = 0,36 mm, masih aman di bawah batas 2,0 mm. Latihan: Hitung galat registrasi linier jika selisih posisi sumbu X adalah 1,2 mm dan sumbu Y adalah 1,6 mm.</p>
<h4>Batas Cakupan</h4>
<p>Algoritma pelacakan SLAM dan ArUco yang menghasilkan registrasi telah dibahas di Buku 34.</p>
<h4>Keterkaitan</h4>
<p>Menjadi standar kelayakan bagi Bab 3 (AR klinis) dan Bab 11 (AR pemeliharaan).</p>
<h4>Kesalahan umum</h4>
<p>Menyebut stiker gambar 2D tetap di sudut layar kamera sebagai sistem AR padahal tidak memiliki registrasi 3D.</p>
</details>
<details open><summary><h3>C. Kerangka Kelayakan Ekonomi dan Risiko (Use Case Triage)</h3></summary>
<p><em>Menyaring ide aplikasi yang benar-benar memberi dampak dibanding sekadar pamer teknologi.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengevaluasi rasio biaya, risiko, dan frekuensi pemakaian sebelum membangun aplikasi VR/AR (Nee et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Empat kuadran keputusan: DICE (Dangerous, Impossible, Counterproductive, Expensive); perbandingan biaya bahan habis pakai pelatihan tradisional dengan investasi perangkat lunak; kesiapan sumber daya manusia.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kerangka DICE adalah metode pemilihan kasus penggunaan VR/AR dengan memprioritaskan skenario yang berbahaya, mustahil dilakukan secara fisik, kontra-produktif bila mengganggu operasi, atau sangat mahal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Nilai ekonomis tahunan kasar = (biaya_pelatihan_lama - biaya_pelatihan_VR) x jumlah_peserta_per_tahun.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pelatihan pemadam kebakaran menelan bahan habis pakai Rp800.000/peserta untuk 150 peserta per tahun (Rp120.000.000/tahun). Simulasi VR memangkas biaya bahan menjadi Rp200.000/peserta (Rp30.000.000/tahun), menghemat Rp90.000.000/tahun. Latihan: Hitung penghematan tahunan untuk 200 peserta bila biaya turun dari Rp650.000 menjadi Rp250.000 per peserta.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas struktur pajak korporasi atau skema pembiayaan sewa perangkat.</p>
<h4>Keterkaitan</h4>
<p>Terhubung langsung dengan perhitungan ROI terperinci pada Bab 17.C.</p>
<h4>Kesalahan umum</h4>
<p>Membangun aplikasi VR mahal hanya untuk membaca dokumen prosedur singkat yang jauh lebih cepat dipahami lewat PDF 1 halaman.</p>
</details>
<details open><summary><h3>D. Taksonomi Perangkat Target Menurut Lingkungan Kerja</h3></summary>
<p><em>Memetakan headset VR mandiri, PC-VR, kacamata AR optik, dan ponsel pintar ke profil pengguna.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mencocokkan kelas perangkat dengan batas kebersihan klinik, mobilitas pabrik, dan anggaran sekolah (Billinghurst et al., 2015).</p>
<h4>Poin bahasan</h4>
<p>Headset VR mandiri (standalone) untuk ruang kelas dan terapi; PC-VR untuk simulasi bedah grafis tinggi; kacamata AR hands-free di pabrik; ponsel pintar sebagai perangkat paling terjangkau bagi ritel dan sekolah di Indonesia.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ergonomi Operasional adalah kecocokan berat, ventilasi, sterilisasi permukaan, dan daya tahan baterai perangkat terhadap durasi kerja nyata pengguna.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ketersediaan armada harian = jumlah_perangkat_siap / total_perangkat x 100%, setelah memperhitungkan waktu isi daya dan sanitasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dari 20 unit headset pelatihan di rumah sakit, 2 unit sedang diisi daya dan 2 unit dalam proses sterilisasi UV, sehingga 16 unit siap pakai (ketersediaan 80,0%). Latihan: Hitung persentase ketersediaan jika dari 25 unit tablet AR sekolah, 5 unit sedang diisi daya atau diperbarui.</p>
<h4>Batas Cakupan</h4>
<p>Detail spesifikasi optik Fresnel atau pancake tidak dibahas ulang karena sudah ada di Buku 33.</p>
<h4>Keterkaitan</h4>
<p>Mendasari manajemen armada perangkat di Bab 19.C.</p>
<h4>Kesalahan umum</h4>
<p>Membeli kacamata AR mahal tanpa baterai cadangan untuk shift kerja pabrik berdurasi 8 jam.</p>
</details>
<details open><summary><h3>E. Pembedaan Domain Terapan dengan Pengembangan Game</h3></summary>
<p><em>Menjaga fokus buku agar solusi terukur pada kesembuhan, nilai belajar, keselamatan, dan penjualan.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami perbedaan tujuan, metrik keberhasilan, dan keterbatasan desain antara aplikasi terapan dan hiburan (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Aplikasi terapan menuntut akurasi data, konsistensi metrik objektif, dan kepatuhan regulasi; hiburan mengejar retensi dan sensasi; pemanfaatan elemen gamifikasi secukupnya tanpa mengaburkan prosedur wajib.</p>
<h4>Definisi &amp; notasi</h4>
<p>Serious Application adalah perangkat lunak interaktif yang tujuan utamanya bukan hiburan, melainkan pelatihan keterampilan, terapi klinis, edukasi, atau efisiensi operasional.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perbandingan keberhasilan: rasio penyelesaian tugas sesuai standar (task compliance rate) = tugas_benar / total_tugas x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada simulasi perakitan rem mobil, 18 dari 20 teknisi menyelesaikan urutan baut secara benar tanpa melewati langkah torsi (kepatuhan 90,0%). Angka ini jauh lebih bermakna daripada skor poin hiburan. Latihan: Hitung tingkat kepatuhan jika 27 dari 30 peserta menyelesaikan urutan sterilisasi alat dengan tepat.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas mekanik desain game, monetization, maupun arsitektur Unity/Unreal game (Buku 18 sampai 22).</p>
<h4>Keterkaitan</h4>
<p>Menegaskan batas cakupan yang konsisten dari Bab 1 hingga Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Menambahkan efek ledakan dramatis atau papan skor kecepatan pada pelatihan medis yang seharusnya mengutamakan ketelitian.</p>
</details>
</details>

<details open><summary><h2>Bab 2: VR untuk Pelatihan Bedah dan Prosedur Medis</h2></summary>
<p><strong>Catatan:</strong> Mengulas bukti empiris pengurangan galat di ruang operasi serta perancangan kurikulum simulasi bedah.</p>
<details open><summary><h3>A. Bukti Empiris Transfer Keterampilan VR ke Ruang Operasi</h3></summary>
<p><em>Menguraikan hasil uji acak terkontrol klasik tentang efektivitas latihan bedah berbasis VR.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami mekanisme transfer keterampilan psikomotorik dari simulator VR ke operasi laparoskopi nyata (Seymour et al., 2002).</p>
<h4>Poin bahasan</h4>
<p>Studi acak ganda-tersamar (randomized double-blinded) pada kolesistektomi laparoskopi; penurunan waktu diseksi; pengurangan tajam risiko cedera jaringan sekitar; validasi peran kriteria mahir (proficiency-based training).</p>
<h4>Definisi &amp; notasi</h4>
<p>Transfer Keterampilan adalah peningkatan kinerja terukur pada tugas klinis nyata sebagai hasil langsung dari latihan pada simulator virtual sebelumnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio penurunan galat = (galat_kontrol - galat_VR) / galat_kontrol x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada studi Seymour et al. (2002), rata-rata galat per kasus pada kelompok tanpa VR adalah 7,38 sedangkan kelompok terlatih VR adalah 1,19. Penurunan galat mencapai (7,38 - 1,19) / 7,38 x 100% = 83,9% (sekitar 6 kali lebih rendah). Latihan: Hitung persentase penurunan galat bila rata-rata galat turun dari 6,40 menjadi 1,60 per kasus.</p>
<h4>Batas Cakupan</h4>
<p>Buku ini tidak menggantikan panduan klinis resmi atau sertifikasi spesialis bedah.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar pembenaran klinis bagi Bab 2.B sampai 2.E.</p>
<h4>Kesalahan umum</h4>
<p>Melatih residen hanya berdasarkan jumlah jam pakai simulator tanpa menetapkan ambang skor kompetensi yang harus dicapai.</p>
</details>
<details open><summary><h3>B. Simulasi Prosedur Bedah Minimal Invasif dan Endoskopi</h3></summary>
<p><em>Menjelaskan kebutuhan visualisasi kedalaman dan koordinasi tangan-mata pada operasi tertutup.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang modul latihan laparoskopi dan endoskopi dengan metrik jalur instrumen objektif (Seymour et al., 2002).</p>
<h4>Poin bahasan</h4>
<p>Tantangan efek fulcrum (gerak gagang terbalik dari ujung alat); latihan navigasi kamera 30 derajat; pemotongan dan kauterisasi jaringan lunak; penilaian ekonomi gerak instrumen.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ekonomi Gerak (Path Length) adalah total panjang lintasan ujung instrumen bedah di dalam rongga virtual; semakin pendek lintasannya untuk hasil sama, semakin efisien gerakan dokter.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Indeks efisiensi lintasan = panjang_lintasan_ahli / panjang_lintasan_peserta x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk memindahkan satu klip virtual, dokter ahli menempuh lintasan 14,0 cm sementara peserta pemula menempuh 35,0 cm. Indeks efisiensi peserta = (14,0 / 35,0) x 100% = 40,0%. Latihan: Hitung indeks efisiensi lintasan bila lintasan ahli adalah 18,0 cm dan lintasan peserta adalah 30,0 cm.</p>
<h4>Batas Cakupan</h4>
<p>Detail persamaan fisika deformasi jaringan FEM tingkat lanjut tidak diulas.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan simulasi medis ke evaluasi pendidikan kedokteran pada Bab 9.B.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan orientasi kamera miring sehingga simulasi terasa terlalu mudah dibanding ruang operasi sesungguhnya.</p>
</details>
<details open><summary><h3>C. Umpan Balik Haptik dan Deformasi Jaringan pada Simulator Medis</h3></summary>
<p><em>Membedakan pelatihan prosedur kognitif (urutan langkah) dari pelatihan psikomotorik berbasis gaya sentuh.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami peran perangkat haptik force-feedback serta batas penggunaan pengendali VR biasa untuk bedah (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Kesesuaian headset VR mandiri untuk latihan urutan alat (scrubbing, persiapan operasi) versus simulator meja ber-haptik untuk penjahitan jaringan; latensi sentuh ideal (&lt; 5 ms); pencegahan kebiasaan tekan berlebih.</p>
<h4>Definisi &amp; notasi</h4>
<p>Force-Feedback Haptic adalah mekanisme aktuator mekanis yang memberikan gaya lawan terukur ke tangan pengguna sesuai kekakuan jaringan virtual yang disentuh.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gaya pegas kontak linier F = k x delta_x, dengan k kekakuan jaringan (N/m) dan delta_x kedalaman tekan (m).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jaringan hati lunak memiliki kekakuan efektif k = 120 N/m. Ketika ujung alat menekan sedalam 0,005 m (5 mm), gaya lawan yang dirasakan dokter adalah F = 120 x 0,005 = 0,60 N. Latihan: Hitung gaya lawan bila jaringan tendon memiliki k = 800 N/m dan ditekan sedalam 0,002 m.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas desain elektromekanis motor aktuator haptik komersial.</p>
<h4>Keterkaitan</h4>
<p>Melandasi pemilihan perangkat antara Bab 1.D dan Bab 2.D.</p>
<h4>Kesalahan umum</h4>
<p>Mengklaim simulator pengendali tanpa gaya lawan mampu melatih kepekaan robekan pembuluh darah halus secara penuh.</p>
</details>
<details open><summary><h3>D. Pelatihan Prosedur Keperawatan, Triage, dan Resusitasi Darurat</h3></summary>
<p><em>Memanfaatkan VR mandiri berbiaya terjangkau untuk melatih keputusan cepat tenaga medis.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyusun skenario latihan tim medis darurat seperti resusitasi jantung paru (RJP) dan penanganan syok (Makransky &amp; Petersen, 2021).</p>
<h4>Poin bahasan</h4>
<p>Skenario ruangan IGD virtual dengan pasien avatar; pelatihan urutan penilaian ABCDE; komunikasi tim tertutup (closed-loop communication); pencatatan waktu kritis pemberian obat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Closed-Loop Communication adalah pola komunikasi medis ketika instruksi diulang kembali oleh penerima lalu dikonfirmasi pengirim untuk mencegah salah dosis atau tindakan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Skor ketepatan waktu kritis = max(0, 100 - penalti_per_detik x max(0, t_aksi - t_target)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Target waktu penanganan jalan napas adalah 60 detik dengan penalti 2 poin per detik keterlambatan. Jika peserta selesai pada detik ke-72, skor ketepatan = 100 - 2(72 - 60) = 76. Latihan: Hitung skor ketepatan waktu bila t_target = 45 detik, t_aksi = 53 detik, dan penalti 2,5 poin per detik.</p>
<h4>Batas Cakupan</h4>
<p>Bukan pengganti ujian praktik manekin fisik sertifikasi BLS/ACLS resmi.</p>
<h4>Keterkaitan</h4>
<p>Terkait erat dengan simulasi keadaan darurat industri pada Bab 10.C.</p>
<h4>Kesalahan umum</h4>
<p>Membuat tampilan visual IGD terlalu rumit sehingga peserta kebingungan membaca angka monitor tanda vital.</p>
</details>
<details open><summary><h3>E. Penilaian Kompetensi Objektif dan Kurva Belajar Simulator</h3></summary>
<p><em>Melacak perkembangan residen dari tingkat pemula hingga siap mendampingi operasi asli.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan kurva belajar dan rubrik Objective Structured Assessment of Technical Skills (OSATS) dalam VR (Seymour et al., 2002).</p>
<h4>Poin bahasan</h4>
<p>Pencatatan otomatis waktu penyelesaian, jumlah galat kritis, dan ekonomi gerak; penentuan batas lulus berdasarkan rata-rata dokter ahli; grafik kurva belajar per sesi latihan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kurva Belajar Simulasi adalah grafik perubahan skor atau waktu eksekusi peserta terhadap jumlah pengulangan sesi latihan hingga mencapai tingkat mendatar (plateau).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rata-rata pengurangan waktu per sesi = (T_sesi_awal - T_sesi_akhir) / (N_sesi - 1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada sesi ke-1, peserta menyelesaikan simulasi dalam 24 menit; setelah 7 sesi (sesi ke-7), waktu turun menjadi 9 menit. Rata-rata pengurangan per transisi sesi adalah (24 - 9) / (7 - 1) = 15 / 6 = 2,5 menit per sesi. Latihan: Hitung rata-rata pengurangan waktu jika waktu turun dari 30 menit di sesi ke-1 menjadi 14 menit di sesi ke-5.</p>
<h4>Batas Cakupan</h4>
<p>Data penilaian simulasi wajib disimpan secara aman sesuai etika akademik rumah sakit.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan tata kelola privasi data pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan kelulusan hanya dari nilai rata-rata tanpa mendiskualifikasi galat fatal seperti memotong arteri utama.</p>
</details>
</details>

<details open><summary><h2>Bab 3: AR dalam Perencanaan Operasi, Navigasi Klinis, dan Visualisasi Anatomi</h2></summary>
<p><strong>Catatan:</strong> Membahas pemetaan citra CT/MRI ke tubuh pasien, panduan visual saat operasi, dan kendala sterilitas.</p>
<details open><summary><h3>A. Segmentasi Citra DICOM (CT/MRI) Menuju Model 3D Siap AR</h3></summary>
<p><em>Mengubah irisan gambar medis dua dimensi menjadi mesh organ dan tumor tiga dimensi.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami tahapan alur kerja dari berkas DICOM menuju aset 3D ringan yang aman ditampilkan pada kacamata AR (Billinghurst et al., 2015).</p>
<h4>Poin bahasan</h4>
<p>Pembacaan seri irisan CT/MRI berformat DICOM; pemisahan jaringan memakai ambang Hounsfield Unit (HU) dan segmentasi manual/semi-otomatis; rekonstruksi permukaan dan penyederhanaan poligon tanpa menghilangkan batas tumor.</p>
<h4>Definisi &amp; notasi</h4>
<p>DICOM (Digital Imaging and Communications in Medicine) adalah standar internasional penyimpanan dan pertukaran citra medis beserta metadata pasien.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jarak fisik antar-irisan (voxel spacing) menentukan resolusi sumbu Z: volume_voxel = dx x dy x dz (mm^3).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Satu pemindaian CT memiliki ukuran piksel dx = 0,5 mm, dy = 0,5 mm, dan ketebalan irisan dz = 1,0 mm. Volume satu voxel = 0,5 x 0,5 x 1,0 = 0,25 mm^3. Tumor yang mencakup 40.000 voxel memiliki volume 40.000 x 0,25 = 10.000 mm^3 (10,0 cm^3). Latihan: Hitung volume tumor (cm^3) jika mencakup 24.000 voxel dengan dx = 0,5 mm, dy = 0,5 mm, dan dz = 2,0 mm.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penulisan algoritma segmentasi jaringan saraf (dijelaskan di buku pengolahan citra medis).</p>
<h4>Keterkaitan</h4>
<p>Wajib mematuhi penghapusan identitas pasien (de-identifikasi) pada Bab 18.B.</p>
<h4>Kesalahan umum</h4>
<p>Menyederhanakan mesh tumor secara agresif sehingga tepi batas reseksi berubah dan menyesatkan perencanaan bedah.</p>
</details>
<details open><summary><h3>B. Registrasi Pra-Operasi dan Navigasi Visual Bedah Ortopedi atau Saraf</h3></summary>
<p><em>Menyelaraskan model organ 3D tepat ke posisi anatomis pasien di meja operasi.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami prinsip pencocokan titik fidusial dan toleransi galat navigasi klinis (Azuma, 1997).</p>
<h4>Poin bahasan</h4>
<p>Pemakaian penanda fidusial anatomis atau pelacak optik infra merah; perhitungan Target Registration Error (TRE); manfaat visualisasi arah sekrup tulang belakang tanpa sering melihat layar dinding.</p>
<h4>Definisi &amp; notasi</h4>
<p>Target Registration Error (TRE) adalah jarak antara posisi titik sasaran bedah sebenarnya di dalam tubuh pasien dan posisi titik tersebut yang ditampilkan oleh sistem AR.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rata-rata kuadrat galat TRE = sqrt((1/N) x sum(e_i^2)) dari N titik validasi terpisah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tiga titik validasi pasca-registrasi memiliki galat masing-masing 1,0 mm, 1,2 mm, dan 1,4 mm. Nilai RMS TRE = sqrt((1,00 + 1,44 + 1,96) / 3) = sqrt(4,40 / 3) = 1,21 mm. Latihan: Hitung RMS TRE untuk empat titik validasi dengan galat 1,0 mm, 1,0 mm, 1,4 mm, dan 1,6 mm.</p>
<h4>Batas Cakupan</h4>
<p>Sistem navigasi AR klinis wajib memperoleh izin edar alat kesehatan sebelum dipakai untuk pasien.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan aspek regulasi alat kesehatan pada Bab 18.C.</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan organ lunak seperti hati atau otak tidak bergeser (brain shift) setelah rongga operasi dibuka.</p>
</details>
<details open><summary><h3>C. Panduan AR untuk Akses Vena dan Intervensi Berisiko Rendah</h3></summary>
<p><em>Menampilkan proyeksi pembuluh darah tepi atau titik suntikan untuk mempermudah tindakan perawat.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengevaluasi kelebihan dan batas sistem AR proyeksi permukaan dalam praktik rawat inap (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Integrasi pencitraan inframerah dekat (NIR) dengan proyeksi AR; pengurangan jumlah percobaan tusukan jarum berulang; kenyamanan pasien anak dan lansia; tantangan warna kulit dan pencahayaan ruang.</p>
<h4>Definisi &amp; notasi</h4>
<p>First-Stick Success Rate adalah persentase prosedur akses vena yang berhasil masuk dengan tepat pada percobaan tusukan pertama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Peningkatan keberhasilan tusukan pertama (absolut) = tingkat_AR - tingkat_standar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di bangsal pediatrik, tingkat keberhasilan tusukan pertama tanpa alat bantu adalah 62,0%. Dengan panduan proyeksi pembuluh darah AR, keberhasilan naik menjadi 84,0% (kenaikan absolut +22,0 poin persentase). Latihan: Hitung kenaikan absolut dan jumlah pasien tertolong per 200 tindakan jika keberhasilan naik dari 70,0% ke 88,5%.</p>
<h4>Batas Cakupan</h4>
<p>Bukan pengganti USG vaskular pada kasus pembuluh darah dalam.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan dengan kemudahan adopsi alat di rumah sakit pada Bab 16.A.</p>
<h4>Kesalahan umum</h4>
<p>Menyalakan proyektor AR di bawah lampu sorot kamar tindakan yang terlalu terang sehingga kontras gambar pembuluh darah hilang.</p>
</details>
<details open><summary><h3>D. Visualisasi Anatomi 3D Interaktif untuk Diskusi Pasien (Informed Consent)</h3></summary>
<p><em>Membantu pasien memahami rencana tindakan medis dengan melihat model organ yang mudah dipahami.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat merancang aplikasi komunikasi dokter-pasien berbasis AR tablet untuk meningkatkan pemahaman tindakan (Billinghurst et al., 2015).</p>
<h4>Poin bahasan</h4>
<p>Penggantian istilah teknis rumit dengan sorotan warna bagian organ; perbandingan kondisi sebelum dan sesudah operasi; peningkatan kepuasan dan ketenangan pasien saat mengambil keputusan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Informed Consent adalah proses persetujuan tindakan medis setelah pasien menerima penjelasan memadai mengenai tujuan, manfaat, risiko, dan alternatif prosedur.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Skor pemahaman pasien dihitung dari persentase jawaban benar pada kuis singkat pasca-penjelasan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebelum menggunakan model AR tablet, rata-rata skor pemahaman pasien terhadap prosedur kateterisasi adalah 58,0%. Setelah melihat visualisasi 3D interaktif selama 5 menit, skor naik menjadi 84,0% (kenaikan +26,0 poin). Latihan: Hitung persentase kenaikan relatif apabila skor pemahaman meningkat dari 50,0% menjadi 75,0%.</p>
<h4>Batas Cakupan</h4>
<p>Model generik wajib diberi label jelas bahwa bukan reproduksi pasti anatomi unik pasien bila bukan hasil DICOM pribadi.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan kualitas layanan medis dengan etika informasi pasien di Bab 18.B.</p>
<h4>Kesalahan umum</h4>
<p>Menampilkan model organ yang terlalu realistis dan berdarah sehingga justru memicu kecemasan pasien.</p>
</details>
<details open><summary><h3>E. Ergonomi Ruang Operasi, Sterilitas, dan Interaksi Bebas Sentuh</h3></summary>
<p><em>Menjamin pemakaian headset AR tidak mengganggu prosedur aseptik tim bedah.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami protokol kontrol suara/pandangan mata dan prosedur desinfeksi perangkat di kamar operasi (Nee et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Larangan dokter bedah menyentuh tombol fisik headset saat mengenakan sarung tangan steril; penggunaan perintah suara singkat atau gestur tangan di luar zona steril; pemakaian pelindung sekali pakai atau UV-C.</p>
<h4>Definisi &amp; notasi</h4>
<p>Zona Steril adalah area di sekitar pasien dan instrumen bedah yang dijaga bebas dari mikroorganisme; perangkat elektronik non-steril dilarang bersentuhan langsung dengannya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio kegagalan perintah suara = perintah_salah_atau_ulang / total_perintah x 100% di tengah kebisingan alat hisap ruang operasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di ruang operasi dengan tingkat kebisingan 68 dB, sistem suara sederhana mengalami 14 kegagalan dari 100 perintah (14,0%). Penambahan mikrofon directional dan kata pemicu menurunkan kegagalan menjadi 4 dari 100 (4,0%). Latihan: Hitung persentase penurunan kegagalan bila error turun dari 18 dari 120 perintah menjadi 6 dari 120 perintah.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas standar desain ventilasi ruang operasi HEPA.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan manajemen armada dan sanitasi perangkat di Bab 19.C.</p>
<h4>Kesalahan umum</h4>
<p>Menyertakan menu pop-up padat yang mengharuskan banyak ketukan tangan saat dokter sedang bekerja.</p>
</details>
</details>

<details open><summary><h2>Bab 4: Terapi Eksposur Realitas Virtual (VRET) untuk Fobia dan Kecemasan</h2></summary>
<p><strong>Catatan:</strong> Membahas prinsip psikoterapi berbasis VR, bukti meta-analisis, dan protokol pengawasan terapis.</p>
<details open><summary><h3>A. Bukti Meta-Analisis Efektivitas VRET terhadap Kecemasan dan Fobia</h3></summary>
<p><em>Menjelaskan posisi VRET dibandingkan terapi eksposur dunia nyata (in vivo).</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami hasil meta-analisis Powers dan Emmelkamp (2008) mengenai ukuran efek VRET (Powers &amp; Emmelkamp, 2008).</p>
<h4>Poin bahasan</h4>
<p>Perbandingan VRET terhadap kelompok kontrol tanpa terapi dan terapi in vivo; besar efek positif (Cohen d); hubungan dosis-respons dengan jumlah sesi; keunggulan keamanan dan kerahasiaan ruang terapi.</p>
<h4>Definisi &amp; notasi</h4>
<p>VRET (Virtual Reality Exposure Therapy) adalah metode terapi perilaku kognitif yang memaparkan pasien secara bertahap pada rangsangan pemicu kecemasan di dalam lingkungan virtual terkendali.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran efek standar Cohen d = (rata_rata_grup_1 - rata_rata_grup_2) / simpangan_baku_gabungan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada meta-analisis Powers dan Emmelkamp (2008), perbandingan VRET terhadap terapi in vivo menghasilkan ukuran efek kecil yang menguntungkan VRET sebesar d = 0,35 (95% CI: 0,05 sampai 0,65). Ini menunjukkan efektivitas VRET sebanding atau sedikit melampaui terapi dunia nyata. Latihan: Jika skor kecemasan pasca-terapi kelompok VRET rata-rata 32,0 dan kelompok kontrol 46,0 dengan simpangan baku gabungan 14,0, hitung nilai Cohen d.</p>
<h4>Batas Cakupan</h4>
<p>VRET wajib dijalankan oleh tenaga kesehatan jiwa berlisensi, bukan aplikasi mandiri tanpa pengawasan untuk gangguan berat.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar klinis bagi protokol fobia spesifik pada Bab 4.B sampai 4.E.</p>
<h4>Kesalahan umum</h4>
<p>Mengklaim aplikasi VR dapat menyembuhkan gangguan kecemasan dalam satu kali sesi tanpa keterlibatan psikolog.</p>
</details>
<details open><summary><h3>B. Perancangan Hierarki Eksposur Bertahap (Akrofobia dan Aerofobia)</h3></summary>
<p><em>Menyusun tingkat intensitas rangsangan virtual dari skala paling ringan hingga menantang.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang tangga eksposur bertingkat dengan kontrol terapis real-time (Powers &amp; Emmelkamp, 2008).</p>
<h4>Poin bahasan</h4>
<p>Skala kecemasan subjektif SUDS (Subjective Units of Distress Scale, 0 sampai 100); contoh skenario ketinggian (balkon lantai 2 ke jembatan kaca); skenario penerbangan (ruang tunggu, naik pesawat, turbulensi ringan); tombol penghenti darurat.</p>
<h4>Definisi &amp; notasi</h4>
<p>SUDS (Subjective Units of Distress Scale) adalah skala penilaian mandiri pasien dari 0 (tenang penuh) hingga 100 (kepanikan ekstrem) untuk memantau intensitas kecemasan selama sesi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kriteria naik tingkat eksposur: pasien siap naik level bila skor SUDS turun minimal 50% dari puncak awal sesi atau &le; 30 selama 2 menit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada skenario berdiri di balkon lantai 4, skor SUDS pasien memuncak di 80 pada menit ke-2. Setelah berlatih napas selama 8 menit, SUDS turun ke 36 (penurunan 44 poin atau 55,0%), memenuhi syarat naik ke level berikutnya. Latihan: Tentukan persentase penurunan SUDS dan apakah syarat &ge; 50% terpenuhi jika puncak awal 70 turun menjadi 42.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas resep farmakoterapi pendamping kecemasan.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan pemantauan pasien ke keamanan klinis pada Bab 18.A.</p>
<h4>Kesalahan umum</h4>
<p>Melompat langsung ke level turbulensi ekstrem sebelum pasien terbiasa di level kabin diam.</p>
</details>
<details open><summary><h3>C. Skenario Fobia Sosial, Kecemasan Berbicara di Depan Umum, dan PTSD</h3></summary>
<p><em>Memanfaatkan avatar audiens yang dapat diatur ekspresi dan jumlahnya oleh terapis.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami parameter desain lingkungan sosial virtual dan pertimbangan etika pasien trauma (Powers &amp; Emmelkamp, 2008).</p>
<h4>Poin bahasan</h4>
<p>Pengaturan jumlah penonton (3 orang ramah hingga 50 orang netral); variasi kebisingan latar dan pertanyaan tak terduga; pencegahan pemicu berlebih pada terapi trauma (PTSD); evaluasi pasca-sesi (debriefing).</p>
<h4>Definisi &amp; notasi</h4>
<p>Debriefing Klinis adalah sesi diskusi penenang setelah simulasi virtual selesai untuk membantu pasien memproses emosi dan memastikan kondisi kembali stabil sebelum pulang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Waktu pemulihan denyut jantung = t_saat_HR_kembali_baseline - t_akhir_eksposur.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Denyut jantung pasien memuncak 112 bpm saat berbicara di depan 30 avatar (baseline 74 bpm). Lima menit sesudah debriefing, HR turun ke 78 bpm (penurunan 34 bpm dari puncak). Latihan: Hitung persentase selisih terhadap lonjakan awal bila HR naik dari 70 bpm ke 110 bpm lalu turun kembali ke 80 bpm.</p>
<h4>Batas Cakupan</h4>
<p>Terapi PTSD berat memerlukan supervisi psikiater berpengalaman dan tidak cocok dilakukan di luar klinik.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan etika keselamatan pasien pada Bab 18.A.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan avatar penonton berwajah kaku tidak wajar (uncanny valley) sehingga mengalihkan fokus emosional pasien.</p>
</details>
<details open><summary><h3>D. Dasbor Kontrol Terapis dan Integrasi Sensor Biometrik Ringan</h3></summary>
<p><em>Memberi terapis kendali penuh atas variabel adegan sambil memantau stres fisiologis.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang antarmuka terapis dua layar (tablet/PC) yang terhubung ke headset pasien (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Tampilan cermin (mirror view) pandangan pasien di layar terapis; tombol kendali cuaca, jumlah orang, dan suara; pembacaan denyut jantung (HR) serta respons konduktansi kulit (GSR) sebagai indikator objektif.</p>
<h4>Definisi &amp; notasi</h4>
<p>GSR (Galvanic Skin Response) adalah ukuran perubahan hantaran listrik kulit akibat aktivitas kelenjar keringat yang meningkat saat terjadi rangsangan emosional atau stres.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perubahan relatif denyut jantung delta_HR = ((HR_sesi - HR_baseline) / HR_baseline) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Bila baseline pasien adalah 72 bpm dan saat sesi eksposur HR meningkat ke 90 bpm, maka delta_HR = ((90 - 72) / 72) x 100% = +25,0%. Latihan: Hitung delta_HR jika baseline 80 bpm meningkat menjadi 104 bpm.</p>
<h4>Batas Cakupan</h4>
<p>Sensor biometrik konsumen tidak boleh dijadikan satu-satunya alat diagnosis gangguan jantung.</p>
<h4>Keterkaitan</h4>
<p>Terkait dengan pengelolaan data kesehatan pribadi pada Bab 18.B.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan panel pengaturan terapis di dalam headset pasien sehingga pasien sendiri melihat pemicu yang akan dimunculkan.</p>
</details>
<details open><summary><h3>E. Kepatuhan Pasien, Durasi Sesi Aman, dan Pencegahan Drop-Out</h3></summary>
<p><em>Menjaga kenyamanan pasien agar bersedia menuntaskan seluruh rangkaian terapi.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami alasan drop-out pada terapi VR dan aturan jeda sesi yang aman (Powers &amp; Emmelkamp, 2008).</p>
<h4>Poin bahasan</h4>
<p>Durasi ideal eksposur aktif 15 sampai 25 menit per sesi; pemanasan pengenalan perangkat pada sesi pertama; skrining riwayat mabuk perjalanan atau epilepsi fotosensitif; jadwal tindak lanjut di rumah.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tingkat Retensi Terapi (Completion Rate) adalah persentase pasien yang menyelesaikan seluruh protokol sesi yang dijadwalkan tanpa mengundurkan diri di tengah jalan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Completion Rate = jumlah_pasien_tuntas / total_pasien_mulai x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di sebuah klinik, 40 pasien memulai paket 8 sesi VRET; 34 pasien menyelesaikan seluruh sesi (85,0%), jauh lebih tinggi dari kelompok eksposur in vivo tertentu yang tercatat 65,0%. Latihan: Hitung Completion Rate jika dari 60 pasien terdapat 9 pasien yang berhenti sebelum sesi terakhir.</p>
<h4>Batas Cakupan</h4>
<p>Pertimbangan klinis per individu tetap berada pada wewenang psikolog/psikiater.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi evaluasi kualitas layanan pada Bab 17.C.</p>
<h4>Kesalahan umum</h4>
<p>Memperpanjang sesi VR lebih dari 45 menit tanpa jeda sehingga pasien merasa mual dan enggan kembali.</p>
</details>
</details>

<details open><summary><h2>Bab 5: Rehabilitasi Medis, Manajemen Nyeri, dan Kepatuhan Klinis</h2></summary>
<p><strong>Catatan:</strong> Menguraikan penggunaan VR/AR sebagai alat distraksi nyeri akut serta latihan fisik pasca-stroke.</p>
<details open><summary><h3>A. Distraksi Nyeri Akut pada Perawatan Luka dan Prosedur Gigi</h3></summary>
<p><em>Mengalihkan perhatian kognitif pasien dari rasa nyeri melalui lingkungan virtual menenangkan.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami mekanisme teori atensi nyeri dan bukti pengurangan skor nyeri subjektif selama prosedur singkat (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Lingkungan bernuansa alam tenang dan interaksi ringan bebas gerak kepala berlebih; pemakaian pada perawatan luka bakar, vaksinasi anak, atau tindakan gigi; pemantauan skala nyeri VAS (0 sampai 10).</p>
<h4>Definisi &amp; notasi</h4>
<p>Skala VAS (Visual Analog Scale) adalah skala nyeri subjektif dari 0 (tidak ada nyeri) hingga 10 (nyeri paling berat yang terbayangkan).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Persentase penurunan nyeri = (VAS_standar - VAS_VR) / VAS_standar x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Saat pembersihan luka, pasien melaporkan skor nyeri rata-rata VAS 7,5 tanpa distraksi. Saat menggunakan pemandangan hutan VR interaktif, skor turun menjadi 4,5 (penurunan 3,0 poin atau 40,0%). Latihan: Hitung penurunan poin dan persentase jika skor VAS turun dari 8,0 menjadi 5,2.</p>
<h4>Batas Cakupan</h4>
<p>Distraksi VR tidak menggantikan obat anestesi atau analgesik utama pada tindakan bedah besar.</p>
<h4>Keterkaitan</h4>
<p>Sejalan dengan desain ramah pasien pada Bab 3.D.</p>
<h4>Kesalahan umum</h4>
<p>Memilih adegan olahraga cepat yang memicu gerakan leher tiba-tiba saat dokter gigi sedang bekerja di mulut pasien.</p>
</details>
<details open><summary><h3>B. Rehabilitasi Motorik Pasca-Stroke Berbasis Tugas Fungsional</h3></summary>
<p><em>Mengubah latihan fisik berulang yang membosankan menjadi tugas interaktif terukur.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang latihan rentang gerak (ROM) lengan dan keseimbangan berbasis VR/AR (Billinghurst et al., 2015).</p>
<h4>Poin bahasan</h4>
<p>Kalibrasi batas jangkauan awal sesuai kemampuan pasien; peningkatan target secara bertahap seiring kemajuan terapi; umpan balik visual posisi tubuh; dukungan mode duduk aman bagi pasien lansia.</p>
<h4>Definisi &amp; notasi</h4>
<p>Range of Motion (ROM) adalah sudut jangkauan gerak maksimum suatu sendi tubuh (dalam derajat) yang dapat dicapai pasien secara aktif maupun dibantu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Persentase pemulihan ROM = (ROM_saat_ini - ROM_awal) / (ROM_normal - ROM_awal) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sudut angkat bahu normal adalah 180 derajat. Pasien pasca-stroke memulai dengan ROM 60 derajat. Setelah 6 minggu latihan VR, ROM meningkat menjadi 120 derajat, sehingga pemulihan relatif = (120 - 60) / (180 - 60) x 100% = 50,0%. Latihan: Hitung persentase pemulihan ROM jika ROM awal 50 derajat, saat ini 102 derajat, dan target normal 180 derajat.</p>
<h4>Batas Cakupan</h4>
<p>Pengawasan fisioterapis wajib tersedia untuk mencegah risiko jatuh.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan kalibrasi ergonomi dari Bab 1.D.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan target jangkauan objek virtual di luar kemampuan fisik pasien sehingga menimbulkan frustrasi.</p>
</details>
<details open><summary><h3>C. Pelatihan Keseimbangan dan Pencegahan Jatuh bagi Lansia</h3></summary>
<p><em>Memadukan lingkungan simulasi berjalan aman dengan pengukuran stabilitas postur.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami kebutuhan pengaman fisik (harness/pegangan) dan metrik goyangan tubuh saat terapi keseimbangan (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Skenario melangkahi rintangan rendah virtual di atas lantai datar nyata; penyesuaian kecepatan objek visual agar tidak memicu vertigo; pencatatan waktu reaksi langkah koreksi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Stabilitas Postural adalah kemampuan sistem saraf dan otot mempertahankan proyeksi pusat massa tubuh tetap di dalam bidang tumpu kedua kaki.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio keberhasilan langkah aman = langkah_tanpa_tersandung / total_rintangan x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam lintasan latihan dengan 20 rintangan virtual, seorang pasien berhasil melangkahi 17 rintangan dengan stabil (85,0%), meningkat dari 12 dari 20 (60,0%) di awal bulan. Latihan: Hitung kenaikan absolut poin persentase jika skor meningkat dari 14 dari 25 menjadi 21 dari 25.</p>
<h4>Batas Cakupan</h4>
<p>Tidak boleh dilakukan tanpa pendampingan fisik langsung untuk pasien risiko jatuh tinggi.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan dengan pemantauan keselamatan klinik pada Bab 18.A.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan rintangan virtual pada permukaan miring di lantai nyata tanpa pegangan tangan pengaman.</p>
</details>
<details open><summary><h3>D. Telerehabilitasi Jarak Jauh untuk Pasien di Luar Kota</h3></summary>
<p><em>Memungkinkan pasien menjalani latihan terpandu di rumah sambil mengirim ringkasan kemajuan ke terapis.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat merancang alur sinkronisasi metrik latihan ringan agar tetap berjalan pada koneksi internet terbatas di daerah (Nee et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Penyimpanan sesi latihan lokal (offline-first); pengiriman berkas log numerik kecil (JSON KB) alih-alih rekaman video berat; jadwal evaluasi mingguan lewat panggilan video biasa.</p>
<h4>Definisi &amp; notasi</h4>
<p>Telerehabilitasi adalah layanan pemulihan fisik atau kognitif yang diberikan dari jarak jauh menggunakan perangkat digital untuk menjangkau pasien yang sulit datang ke klinik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran paket laporan sesi latihan harian = N_pengulangan x 120 byte; untuk 100 gerakan hanya 12 KB.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Klinik dengan 50 pasien jarak jauh mengirim laporan harian 12 KB per pasien. Total beban server per hari hanya 600 KB (0,59 MB), sangat ringan bagi jaringan seluler daerah. Latihan: Hitung total beban data (dalam KB) per minggu untuk 40 pasien yang masing-masing mengirim 15 KB per hari selama 6 hari latihan.</p>
<h4>Batas Cakupan</h4>
<p>Pasien wajib melewati sesi uji pertama secara tatap muka untuk memastikan keamanan gerak di rumah.</p>
<h4>Keterkaitan</h4>
<p>Sangat relevan dengan kondisi geografis Indonesia pada Bab 16.A.</p>
<h4>Kesalahan umum</h4>
<p>Mengirim streaming video kamera 3D terus-menerus yang gagal di jaringan internet pedesaan berkecepatan rendah.</p>
</details>
<details open><summary><h3>E. Evaluasi Kepatuhan Latihan Rumah dan Faktor Keberlanjutan</h3></summary>
<p><em>Mengukur apakah pasien tetap konsisten berlatih setelah kebaruan teknologi memudar.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami penurunan efek kebaruan (novelty effect) dan cara menjaga motivasi melalui laporan kemajuan terukur (Makransky &amp; Petersen, 2021).</p>
<h4>Poin bahasan</h4>
<p>Pengukuran jumlah hari latihan aktif per minggu; perbandingan kepatuhan minggu ke-1 dengan minggu ke-8; penyederhanaan prosedur pasang headset (&lt; 60 detik) agar tidak membebani keluarga pendamping.</p>
<h4>Definisi &amp; notasi</h4>
<p>Efek Kebaruan (Novelty Effect) adalah lonjakan antusiasme dan kepatuhan sementara saat pengguna pertama kali mencoba teknologi baru sebelum kembali ke tingkat kebiasaan wajar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Indeks keberlanjutan kepatuhan = kepatuhan_minggu_ke_8 / kepatuhan_minggu_ke_1 x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada minggu ke-1, pasien menyelesaikan 6 dari 6 jadwal latihan (100%). Pada minggu ke-8, pasien tetap menyelesaikan 4,5 dari 6 jadwal (75%). Indeks keberlanjutan = 75,0%. Latihan: Hitung indeks keberlanjutan jika kepatuhan turun dari 90% pada minggu ke-1 menjadi 63% pada minggu ke-8.</p>
<h4>Batas Cakupan</h4>
<p>Dukungan keluarga tetap menjadi faktor penentu utama di luar desain perangkat lunak.</p>
<h4>Keterkaitan</h4>
<p>Menutup bagian medis sebelum masuk ke teori pembelajaran pada Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Menilai keberhasilan produk telerehabilitasi hanya berdasarkan survei kepuasan di hari pertama pemakaian.</p>
</details>
</details>

<details open><summary><h2>Bab 6: Teori Pembelajaran Imersif (CAMIL) dan Desain Pedagogi VR/AR</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan mengapa imersi tinggi tidak otomatis meningkatkan nilai belajar tanpa desain pedagogi tepat.</p>
<details open><summary><h3>A. Kerangka CAMIL: Presence, Agency, dan Faktor Kognitif-Afektif</h3></summary>
<p><em>Menjelaskan enam jalur psikologis utama yang menghubungkan VR dengan hasil belajar.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami model Cognitive Affective Model of Immersive Learning (CAMIL) untuk merancang materi edukasi berbasis bukti (Makransky &amp; Petersen, 2021).</p>
<h4>Poin bahasan</h4>
<p>Dua affordance utama: rasa hadir (presence) dan rasa kendali (agency); enam faktor perantara (minat, motivasi, efikasi diri, perwujudan/embodiment, beban kognitif, dan regulasi diri); pemetaan ke pengetahuan faktual, konseptual, dan prosedural.</p>
<h4>Definisi &amp; notasi</h4>
<p>CAMIL adalah kerangka teoretis berbasis riset yang menjelaskan bagaimana imersi, kontrol interaksi, dan fidelitas representasi memengaruhi keterlibatan dan transfer pengetahuan dalam VR.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Efektivitas instruksional bergantung pada kesesuaian: hasil_belajar_optimal = interaksi(metode_pedagogi x affordance_VR).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada evaluasi 60 siswa SMA, modul fisika VR tanpa panduan tugas menghasilkan rata-rata nilai 68,0 meskipun skor kesukaan tinggi (4,6/5,0). Setelah menambahkan pertanyaan refleksi tiap tahap, skor naik menjadi 82,0 (+14,0 poin). Latihan: Hitung kenaikan relatif persentase apabila skor rata-rata meningkat dari 64,0 menjadi 80,0.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemrograman mesin grafis di balik lingkungan pembelajaran.</p>
<h4>Keterkaitan</h4>
<p>Menjadi landasan pedagogis bagi Bab 7 (lab virtual), Bab 8 (museum), dan Bab 9 (vokasi).</p>
<h4>Kesalahan umum</h4>
<p>Mengira semakin realistis grafis 3D maka siswa pasti semakin cepat memahami rumus abstrak.</p>
</details>
<details open><summary><h3>B. Manajemen Beban Kognitif (Cognitive Load) di Ruang 3D</h3></summary>
<p><em>Mencegah siswa kewalahan oleh ornamen visual yang tidak relevan dengan tujuan belajar.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan beban intrinsik, extraneous, dan germane dalam desain antarmuka belajar (Makransky &amp; Petersen, 2021).</p>
<h4>Poin bahasan</h4>
<p>Pengurangan elemen dekoratif yang mengganggu fokus (extraneous load); segmentasi materi menjadi modul singkat 5 sampai 10 menit; prinsip koherensi dan penandaan visual (signaling).</p>
<h4>Definisi &amp; notasi</h4>
<p>Extraneous Cognitive Load adalah beban mental tambahan yang tidak membantu pemahaman konsep akibat tata letak antarmuka rumit atau gangguan visual berlebih.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kapasitas memori kerja efektif: beban_intrinsik + beban_extraneous &le; kapasitas_maksimum. Mengurangi beban extraneous membuka ruang bagi pemahaman mendalam.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Menghapus efek suara latar ramai dan 12 poster dekoratif dari lab kimia virtual memangkas waktu penyelesaian tugas dari 18 menit menjadi 12 menit (hemat 33,3%) sekaligus menaikkan skor kuis 15%. Latihan: Hitung persentase penghematan waktu bila durasi pengerjaan turun dari 20 menit menjadi 14 menit.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas psikometri EEG pengukur beban otak di laboratorium.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan langsung dengan kejelasan antarmuka lab virtual di Bab 7.A.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan paragraf teks panjang di papan tulis virtual yang jauh dari objek yang sedang diamati.</p>
</details>
<details open><summary><h3>C. Prinsip Pre-Training dan Pembelajaran Generatif</h3></summary>
<p><em>Menyiapkan kosakata serta tombol interaksi sebelum siswa masuk ke simulasi imersif.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan aktivitas pra-latihan dan strategi merangkum sendiri agar transfer belajar meningkat (Makransky &amp; Petersen, 2021).</p>
<h4>Poin bahasan</h4>
<p>Pemberian panduan singkat istilah dan komponen sebelum mengenakan headset; integrasi aktivitas generatif seperti menjelaskan ulang proses dengan suara sendiri atau menggambar diagram konsep pasca-VR.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pre-Training Principle adalah strategi memperkenalkan nama serta fungsi komponen utama sebelum simulasi dimulai sehingga perhatian siswa di dalam VR fokus pada hubungan sebab-akibat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Peningkatan skor transfer (gain) = (skor_pasca - skor_pra) / (100 - skor_pra) (normalized learning gain Hake).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Rata-rata nilai pra-tes siswa adalah 40. Tanpa pre-training, pasca-tes menjadi 64 (gain = 24 / 60 = 0,40). Dengan pre-training 5 menit sebelum VR, pasca-tes mencapai 76 (gain = 36 / 60 = 0,60). Latihan: Hitung normalized learning gain Hake jika skor pra-tes 50 dan pasca-tes 80.</p>
<h4>Batas Cakupan</h4>
<p>Hasil bervariasi tergantung tingkat usia dan latar belakang pengetahuan awal siswa.</p>
<h4>Keterkaitan</h4>
<p>Dipakai pada skenario laboratorium sekolah dan kampus di Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Langsung melemparkan siswa pemula ke simulasi laboratorium kompleks tanpa pengenalan navigasi terlebih dahulu.</p>
</details>
<details open><summary><h3>D. Scaffolding Adaptif dan Umpan Balik Konstruktif</h3></summary>
<p><em>Memberikan petunjuk bertingkat sesuai kebutuhan tanpa langsung memberi jawaban akhir.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun sistem petunjuk (hint) tiga tingkat untuk menjaga efikasi diri peserta didik (Makransky &amp; Petersen, 2021).</p>
<h4>Poin bahasan</h4>
<p>Tingkat 1 berupa sorotan visual ringan; Tingkat 2 berupa petunjuk konseptual singkat; Tingkat 3 berupa peragaan langkah; pencatatan berapa kali siswa membutuhkan bantuan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Scaffolding adalah dukungan sementara yang disesuaikan dengan tingkat penguasaan peserta didik dan dikurangi perlahan seiring meningkatnya kemandirian.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Indeks kemandirian belajar = max(0, 100 - (jumlah_bantuan x bobot_bantuan)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dengan bobot 10 poin per bantuan, siswa yang menyelesaikan eksperimen listrik dengan 2 petunjuk memperoleh indeks kemandirian 80, sedangkan siswa dengan 5 petunjuk memperoleh 50. Latihan: Hitung indeks kemandirian bila bobot per bantuan adalah 8 poin dan siswa memakai 4 petunjuk.</p>
<h4>Batas Cakupan</h4>
<p>Algoritma tutor cerdas berbasis LLM skala besar tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Meningkatkan hasil ujian praktik vokasi pada Bab 9.A.</p>
<h4>Kesalahan umum</h4>
<p>Menampilkan pop-up peringatan salah berwarna merah keras tanpa menjelaskan alasan ilmiahnya.</p>
</details>
<details open><summary><h3>E. Kolaborasi Kelas dan Manajemen Waktu Sesi Singkat</h3></summary>
<p><em>Mengatur giliran pemakaian headset terbatas agar satu kelas berisi 30 siswa tetap aktif.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat merancang pola rotasi stasiun (station rotation) untuk sekolah dengan jumlah perangkat terbatas (Billinghurst et al., 2015).</p>
<h4>Poin bahasan</h4>
<p>Pembagian 30 siswa menjadi 3 kelompok (stasiun VR, stasiun AR tablet, stasiun diskusi lembar kerja); durasi 12 sampai 15 menit per rotasi agar cocok dengan jam pelajaran 45 menit; peran pengamat aktif.</p>
<h4>Definisi &amp; notasi</h4>
<p>Station Rotation adalah model pengajaran kelas di mana siswa bergantian melewati beberapa pos aktivitas dalam satu sesi jam pelajaran.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kebutuhan minimal headset untuk N siswa dalam R rotasi = ceil(N / R) (atau ceil(N / (R x siswa_per_unit))).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Kelas berisi 36 siswa dengan 3 putaran rotasi berdurasi 12 menit hanya membutuhkan 36 / 3 = 12 unit headset, bukan 36 unit (hemat biaya perangkat keras 66,7%). Latihan: Berapa unit headset minimal untuk 32 siswa dengan 4 putaran rotasi?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penganggaran dana BOS sekolah secara hukum.</p>
<h4>Keterkaitan</h4>
<p>Menjawab keterbatasan perangkat sekolah di Indonesia pada Bab 16.B.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan 25 siswa menganggur menonton di kursi sementara hanya 5 siswa mengenakan headset tanpa lembar tugas pengamatan.</p>
</details>
</details>

<details open><summary><h2>Bab 7: Laboratorium Virtual Sains, Kimia, dan Fisika untuk Sekolah serta Kampus</h2></summary>
<p><strong>Catatan:</strong> Membahas eksperimen virtual yang aman, hemat bahan kimia, dan mampu memvisualisasikan konsep abstrak.</p>
<details open><summary><h3>A. Simulasi Titrasi dan Reaksi Kimia Tanpa Risiko Bahan Berbahaya</h3></summary>
<p><em>Memungkinkan siswa mengulang percobaan asam-basa maupun reaksi eksotermis secara aman.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat merancang alur percobaan kimia virtual lengkap dengan pengukuran volume buret dan perubahan warna indikator (Makransky &amp; Petersen, 2021).</p>
<h4>Poin bahasan</h4>
<p>Visualisasi kurva pH waktu nyata saat larutan diteteskan; tidak ada biaya pembuangan limbah kimia; pengulangan instan bila siswa melewati titik ekuivalen.</p>
<h4>Definisi &amp; notasi</h4>
<p>Titik Ekuivalen adalah keadaan saat jumlah mol asam tepat bereaksi secara stoikiometri dengan jumlah mol basa selama proses titrasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus pengenceran dan penetralan stoikiometri: M_asam x V_asam = M_basa x V_basa (untuk reaksi 1:1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Titrasi 25,0 mL larutan HCl 0,10 M memakai NaOH 0,20 M mencapai titik ekuivalen pada volume NaOH = (0,10 x 25,0) / 0,20 = 12,5 mL. Simulator wajib mengubah warna indikator fenolftalein tepat di dekat 12,5 mL. Latihan: Hitung volume NaOH 0,25 M yang diperlukan untuk menetralkan 50,0 mL HCl 0,10 M.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menggantikan keterampilan motorik memegang pipet kaca asli pada tingkat mahasiswa kimia murni.</p>
<h4>Keterkaitan</h4>
<p>Menjawab kendala minimnya fasilitas lab basah sekolah di Indonesia (Bab 16.B).</p>
<h4>Kesalahan umum</h4>
<p>Menampilkan animasi perubahan warna statis tanpa menghitung konsentrasi molaritas secara matematis.</p>
</details>
<details open><summary><h3>B. Visualisasi Medan Listrik, Magnet, dan Optik di Ruang 3D</h3></summary>
<p><em>Mengubah konsep vektor abstrak yang sulit digambar di papan tulis menjadi bentuk spasial nyata.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memvisualisasikan garis medan, lensa, dan rangkaian listrik interaktif berbasis AR/VR (Billinghurst et al., 2015).</p>
<h4>Poin bahasan</h4>
<p>Tampilan vektor medan magnet di sekitar kawat berarus; eksperimen pembiasan cahaya pada prisma dan lensa cembung; simulasi bahaya korsleting aman pada modul rangkaian listrik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Visualisasi Spasial Fenomena Tak Kasatmata adalah representasi geometris 3D dari besaran fisika abstrak seperti medan gaya, fluks, atau gelombang elektromagnetik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kuat medan listrik titik bermuatan q pada jarak r: E = k x |q| / r^2, dengan k = 8,99 x 10^9 N m^2 / C^2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika jarak sensor virtual digeser dari r = 1,0 m menjadi r = 2,0 m, kuat medan listrik turun menjadi (1/2)^2 = 1/4 atau 25,0% dari nilai awal. Latihan: Berapa persen kekuatan medan listrik tersisa bila jarak sensor diperbesar dari 0,5 m menjadi 1,5 m (3 kali lipat)?</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas simulasi mekanika kuantum penuh tingkat riset.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan prinsip manajemen beban kognitif dari Bab 6.B.</p>
<h4>Kesalahan umum</h4>
<p>Menampilkan terlalu banyak ratusan garis medan bertumpuk sehingga menutupi bentuk sumber muatannya.</p>
</details>
<details open><summary><h3>C. Eksperimen Biologi, Anatomi Sel, dan Ekosistem Skala Mikro</h3></summary>
<p><em>Membawa siswa menjelajahi bagian dalam organel sel atau struktur DNA dalam ukuran raksasa.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami keuntungan perubahan skala (scale manipulation) VR/AR untuk materi biologi (Makransky &amp; Petersen, 2021).</p>
<h4>Poin bahasan</h4>
<p>Manipulasi ukuran sel dari skala mikrometer menjadi sebesar ruangan; pemisahan lapisan kulit, otot, rangka, dan organ dalam; simulasi dampak perubahan suhu terhadap aktivitas enzim.</p>
<h4>Definisi &amp; notasi</h4>
<p>Scale Manipulation adalah kemampuan lingkungan virtual memperbesar struktur mikroskopis atau memperkecil sistem tata surya agar mudah diamati langsung dari berbagai sudut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Faktor perbesaran visual = ukuran_tampil_virtual / ukuran_asli_fisik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sel darah merah berdiameter asli 7,5 mikrometer (7,5 x 10^-6 m) ditampilkan sebesar 0,75 m di dalam ruang VR. Faktor perbesarannya adalah 0,75 / (7,5 x 10^-6) = 100.000 kali. Latihan: Hitung diameter tampil (dalam meter) sebuah virus berdiameter asli 120 nm (1,2 x 10^-7 m) bila diperbesar 5.000.000 kali.</p>
<h4>Batas Cakupan</h4>
<p>Proporsi skala yang disederhanakan wajib mencantumkan keterangan eksplisit agar tidak menimbulkan salah konsep.</p>
<h4>Keterkaitan</h4>
<p>Sejalan dengan visualisasi anatomi pasien di Bab 3.D.</p>
<h4>Kesalahan umum</h4>
<p>Menggambar seluruh organel sel dalam satu warna mencolok tanpa label legenda jelas.</p>
</details>
<details open><summary><h3>D. Integrasi Lembar Kerja Otomatis dan Pengukuran Galat Eksperimen</h3></summary>
<p><em>Melatih metode ilmiah nyata dengan mengizinkan hasil pengukuran mengandung variasi wajar.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memasukkan simulasi ketidakpastian alat ukur ke dalam lab virtual sehingga siswa belajar analisis data (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Penambahan derau pembacaan kecil sesuai ketelitian jangka sorong atau voltmeter virtual; pencatatan tabel data otomatis ke CSV; perhitungan galat relatif terhadap nilai teoretis.</p>
<h4>Definisi &amp; notasi</h4>
<p>Galat Pengukuran Eksperimen adalah selisih antara nilai hasil pembacaan alat ukur virtual dengan nilai acuan teoretis yang dihitung dari rumus fisika.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Galat relatif = |nilai_ukur - nilai_teori| / nilai_teori x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada eksperimen bandul sederhana dengan nilai teori percepatan gravitasi g = 9,81 m/s^2, hasil pengukuran waktu ayun siswa menghasilkan g_ukur = 9,56 m/s^2. Galat relatif adalah |9,56 - 9,81| / 9,81 x 100% = 2,55%. Latihan: Hitung galat relatif bila nilai ukur adalah 10,05 m/s^2 terhadap nilai teori 9,81 m/s^2.</p>
<h4>Batas Cakupan</h4>
<p>Derau tidak boleh terlalu besar sehingga menyamarkan hukum fisika yang sedang dipelajari.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan aktivitas lab dengan evaluasi akademik di Bab 9.C.</p>
<h4>Kesalahan umum</h4>
<p>Memberikan angka hasil ukur bulat sempurna setiap kali sehingga siswa tidak pernah belajar menghitung ketidakpastian.</p>
</details>
<details open><summary><h3>E. Efisiensi Biaya Lab Virtual dibanding Lab Basah Tahunan</h3></summary>
<p><em>Membantu pimpinan sekolah dan kampus menyusun proposal pengadaan berbasis penghematan nyata.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membandingkan biaya awal pembuatan lab virtual terhadap pengeluaran bahan habis pakai tahunan (Nee et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Penghematan pembelian bahan kimia, alat pecah belah, dan biaya listrik; perbandingan skenario sewa lisensi SaaS versus kepemilikan modul lokal; aksesibilitas bagi mahasiswa kelas malam atau jarak jauh.</p>
<h4>Definisi &amp; notasi</h4>
<p>Break-Even Point (BEP) Pengadaan adalah titik waktu saat akumulasi penghematan biaya bahan habis pakai menyamai total investasi awal sistem lab virtual.</p>
<h4>Rumus &amp; prosedur</h4>
<p>BEP (tahun) = investasi_awal / penghematan_bersih_per_tahun.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Investasi pengadaan lab virtual kimia sebesar Rp90.000.000 menggantikan pembelian bahan habis pakai dan perbaikan alat sebesar Rp45.000.000/tahun sambil tetap mempertahankan praktikum dasar Rp15.000.000/tahun (penghematan bersih Rp30.000.000/tahun). BEP tercapai dalam 90 / 30 = 3,0 tahun. Latihan: Hitung BEP bila investasi awal Rp75.000.000 dan penghematan bersih tahunan Rp25.000.000.</p>
<h4>Batas Cakupan</h4>
<p>Tidak memperhitungkan biaya perawatan perangkat keras lanjutan bila tidak dimasukkan ke anggaran tahunan.</p>
<h4>Keterkaitan</h4>
<p>Mendukung analisis ROI pada Bab 17.C.</p>
<h4>Kesalahan umum</h4>
<p>Mengusulkan penutupan seluruh laboratorium fisik padahal sebagian kompetensi tangan tetap membutuhkan alat nyata.</p>
</details>
</details>

<details open><summary><h2>Bab 8: Museum Virtual, Pelestarian Warisan Budaya, dan Pameran AR</h2></summary>
<p><strong>Catatan:</strong> Memadukan digitalisasi artefak bersejarah dengan pengalaman pameran interaktif tanpa merusak benda asli.</p>
<details open><summary><h3>A. Digitalisasi Artefak Budaya dengan Fotogrametri dan Pemindaian 3D</h3></summary>
<p><em>Mengabadikan relief candi, keris, atau naskah kuno menjadi aset digital berakurasi tinggi.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami alur dokumentasi artefak warisan budaya dari pemindaian fisik menuju model pameran ringan (Billinghurst et al., 2015).</p>
<h4>Poin bahasan</h4>
<p>Pemotretan tumpang tindih 60 sampai 80% dengan cahaya merata tanpa kilat keras; pembuatan arsip induk resolusi tinggi (master archive) dan versi ringan pameran (viewing mesh); pencatatan metadata kurator.</p>
<h4>Definisi &amp; notasi</h4>
<p>Fotogrametri Digital adalah teknik rekonstruksi bentuk dan tekstur objek 3D dari kumpulan foto dua dimensi yang diambil dari berbagai sudut pandang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio penyusutan segitiga untuk pameran seluler = (tri_arsip - tri_pameran) / tri_arsip x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Hasil pindai patung batu menghasilkan arsip induk 2.000.000 segitiga. Untuk pameran AR ponsel, mesh disederhanakan menjadi 40.000 segitiga dengan normal map yang dipanggang (baked), memangkas beban geometri sebesar 98,0%. Latihan: Hitung persentase pengurangan segitiga bila arsip 1.500.000 segitiga disederhanakan ke 60.000 segitiga.</p>
<h4>Batas Cakupan</h4>
<p>Arsip digital tidak menggantikan kewajiban konservasi fisik benda cagar budaya.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan dengan pelestarian warisan budaya Nusantara pada Bab 16.C.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus arsip master resolusi tinggi sesudah mengekspor versi ringan untuk ponsel.</p>
</details>
<details open><summary><h3>B. Rekonstruksi Virtual Situs Sejarah dan Pengalaman Waktu Lampau</h3></summary>
<p><em>Memungkinkan pengunjung melihat wujud utuh bangunan kuno berdampingan dengan reruntuhan asli.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat merancang antarmuka perbandingan zaman (slider masa lalu dan masa kini) di dalam AR/VR museum (Azuma, 1997).</p>
<h4>Poin bahasan</h4>
<p>Pemisahan visual tegas antara bagian asli yang tersisa dan rekonstruksi dugaan arkeolog (misalnya transparansi atau perbedaan nada warna); penyertaan keterangan tingkat keyakinan historis.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rekonstruksi Arkeologis Virtual adalah penyajian ulang bagian bangunan sejarah yang telah hilang berdasarkan bukti riset arkeologi dan catatan sejarah terverifikasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Indeks transparansi etis = proporsi bagian rekonstruksi yang diberi penanda pembeda dari struktur asli (target 100%).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada candi yang 65% strukturnya masih utuh dan 35% berupa rekonstruksi atap dugaan, seluruh 35% bagian digital diberi warna semi-transparan dengan keterangan kurator (indeks transparansi 100%). Latihan: Tentukan berapa persen struktur candi yang harus diberi label dugaan bila 420 dari 1.200 blok penyusun merupakan rekonstruksi.</p>
<h4>Batas Cakupan</h4>
<p>Spekulasi estetis tanpa dasar kajian arkeologi harus dihindari dalam materi edukasi publik.</p>
<h4>Keterkaitan</h4>
<p>Sejalan dengan etika akurasi data pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menampilkan bagian rekaan digital seolah-olah fakta sejarah pasti tanpa penjelasan kurator.</p>
</details>
<details open><summary><h3>C. Panduan Pengunjung Museum Berbasis AR Tablet dan Marker</h3></summary>
<p><em>Menghidupkan diorama statis dengan narasi suara dan animasi konteks sejarah singkat.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang alur kunjungan AR yang tidak memacetkan lorong pameran (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Durasi interaksi per titik pameran ideal 60 sampai 90 detik; penggunaan headphone atau audio terarah agar ruangan tenang; penempatan penanda di lokasi cukup cahaya; teks multibahasa.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dwell Time adalah rata-rata waktu yang dihabiskan pengunjung untuk berhenti dan mengamati satu koleksi museum.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kapasitas pengunjung per titik pameran per jam = 3.600 / (durasi_interaksi_detik + waktu_transisi_detik).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika tiap pengunjung berhenti 75 detik untuk animasi AR dan butuh 15 detik untuk bergeser, kapasitas satu titik adalah 3.600 / 90 = 40 pengunjung/jam. Bila 120 pengunjung datang per jam, diperlukan minimal 3 titik atau 3 replika penanda. Latihan: Hitung kapasitas pengunjung/jam bila durasi interaksi 60 detik dan waktu transisi 20 detik.</p>
<h4>Batas Cakupan</h4>
<p>Penggunaan AR wajib tetap membolehkan pengunjung tanpa ponsel menikmati label cetak biasa.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan prinsip aksesibilitas ruang publik pada Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Membuat video animasi AR berdurasi 8 menit pada satu patung sempit sehingga terjadi antrean panjang.</p>
</details>
<details open><summary><h3>D. Aksesibilitas Jarak Jauh dan Wisata Edukasi Sekolah Luar Daerah</h3></summary>
<p><em>Membuka akses koleksi museum nasional bagi pelajar di pulau dan kota terpencil.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami model pameran virtual berformat tur 360 dan koleksi 3D ringan untuk sekolah di luar kota besar (Makransky &amp; Petersen, 2021).</p>
<h4>Poin bahasan</h4>
<p>Pembuatan katalog artefak digital yang dapat diakses via laptop/ponsel sekolah; penyertaan lembar kerja guru sesuai kurikulum; mode kontras tinggi dan takarir teks.</p>
<h4>Definisi &amp; notasi</h4>
<p>Demokratisasi Akses Budaya adalah perluasan kesempatan belajar koleksi museum lintas batas geografis dan ekonomi menggunakan media digital.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penghematan biaya studi wisata per rombongan 40 siswa dibandingkan perjalanan fisik luar kota.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Kunjungan fisik dari kota daerah ke museum pusat menghabiskan biaya transportasi dan penginapan Rp350.000/siswa (Rp14.000.000 untuk 40 siswa). Pameran virtual berbiaya akses Rp20.000/siswa (Rp800.000), memangkas biaya 94,3% untuk kegiatan pengantar kurikulum. Latihan: Hitung penghematan biaya untuk 50 siswa bila biaya fisik Rp400.000/siswa dibanding akses virtual Rp25.000/siswa.</p>
<h4>Batas Cakupan</h4>
<p>Kunjungan virtual berperan sebagai perluasan akses dan pengantar, bukan pengganti nilai pengalaman fisik seluruhnya.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan langsung ke pemerataan pendidikan Indonesia pada Bab 16.B.</p>
<h4>Kesalahan umum</h4>
<p>Mengemas museum virtual hanya dalam berkas PC berat berukuran belasan gigabyte yang mustahil diunduh sekolah.</p>
</details>
<details open><summary><h3>E. Hak Kekayaan Intelektual dan Tata Kelola Aset Budaya Digital</h3></summary>
<p><em>Melindungi karya pemindaian artefak tradisional agar pemakaian komersialnya adil dan sah.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami pentingnya lisensi pemakaian, izin lembaga pengelola, dan penghormatan masyarakat adat atas aset budaya (Billinghurst et al., 2015).</p>
<h4>Poin bahasan</h4>
<p>Pencatatan sumber koleksi dan izin resmi museum; penerapan watermark metadata digital; pembatasan unduhan komersial tanpa izin; penghormatan benda sakral yang tidak boleh direplikasi sembarangan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tata Kelola Warisan Digital adalah seperangkat aturan kepemilikan, izin reproduksi, dan pelestarian jangka panjang atas model 3D benda bersejarah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Persentase kepatuhan lisensi koleksi = aset_terverifikasi_izin / total_aset_tayang x 100% (wajib 100%).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebelum pameran virtual diluncurkan, dari 80 model artefak baru 74 yang telah mengantongi surat izin kurator. Skor kepatuhan baru 92,5%, sehingga 6 model ditahan hingga izin lengkap. Latihan: Hitung persentase kepatuhan jika 45 dari 50 artefak telah memiliki dokumentasi izin lengkap.</p>
<h4>Batas Cakupan</h4>
<p>Bukan merupakan nasihat hukum hak cipta formal.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan kepatuhan etika dan regulasi di Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Memindai artefak museum atau motif kain adat tanpa persetujuan tertulis dari lembaga atau komunitas pemilik.</p>
</details>
</details>

<details open><summary><h2>Bab 9: Pelatihan Vokasi, Pendidikan Kedokteran, dan Evaluasi Hasil Belajar</h2></summary>
<p><strong>Catatan:</strong> Membahas penerapan VR/AR untuk SMK, politeknik, fakultas kedokteran, dan metode pengukuran objektif.</p>
<details open><summary><h3>A. Simulasi Praktik SMK dan Politeknik (Pengelasan, Otomotif, Elektronika)</h3></summary>
<p><em>Menghemat kawat las, bahan bakar, dan komponen elektronik saat siswa masih tahap pemula.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memetakan kompetensi vokasi mana yang efisien dilatih di VR/AR sebelum masuk bengkel fisik (Nee et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Simulator las VR yang menilai sudut obor, kecepatan gerak, dan jarak busur listrik; panduan AR pembongkaran mesin otomotif; penurunan limbah bahan latihan hingga lebih dari 50%.</p>
<h4>Definisi &amp; notasi</h4>
<p>Blended Vocational Training adalah model pelatihan kejuruan yang menggabungkan penguasaan urutan dan postur dasar di simulator virtual dengan praktik akhir di mesin bengkel nyata.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penghematan bahan habis pakai = (biaya_bahan_tanpa_VR - biaya_bahan_dengan_VR) x jumlah_siswa.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Satu siswa jurusan las menghabiskan pelat baja dan kawat las Rp450.000 per semester. Dengan 50% jam latihan awal dipindah ke simulator VR, biaya bahan turun menjadi Rp225.000/siswa. Untuk 80 siswa, hemat Rp18.000.000/semester. Latihan: Hitung penghematan per tahun (2 semester) untuk 60 siswa bila biaya bahan turun dari Rp500.000 menjadi Rp250.000 per siswa per semester.</p>
<h4>Batas Cakupan</h4>
<p>Sertifikasi kelulusan akhir tetap wajib melalui uji praktik fisik di bengkel resmi.</p>
<h4>Keterkaitan</h4>
<p>Menjadi solusi bagi keterbatasan mesin bengkel vokasi di Bab 16.B.</p>
<h4>Kesalahan umum</h4>
<p>Menggantikan seluruh jam praktik bengkel nyata dengan VR sehingga siswa tidak terbiasa dengan bobot fisik alat sebenarnya.</p>
</details>
<details open><summary><h3>B. Pendidikan Anatomi dan Simulasi Klinis bagi Mahasiswa Kedokteran</h3></summary>
<p><em>Memperkuat pemahaman spasial struktur tubuh manusia tanpa bergantung penuh pada kadaver.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami peran meja anatomi virtual dan skenario pasien virtual untuk pendidikan pra-klinik (Seymour et al., 2002).</p>
<h4>Poin bahasan</h4>
<p>Penjelajahan sistem organ berlapis secara kolaboratif; latihan pengambilan anamnesis dan diagnosis diferensial pada pasien virtual; pencatatan alasan klinis mahasiswa.</p>
<h4>Definisi &amp; notasi</h4>
<p>Anamnesis Virtual adalah latihan wawancara riwayat keluhan pasien menggunakan skenario percabangan atau avatar guna melatih penalaran klinis sebelum berhadapan dengan pasien nyata.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio ketepatan diagnosis awal = jumlah_kasus_benar / total_kasus_uji x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebelum latihan 10 kasus pasien virtual, mahasiswa angkatan baru mencatat ketepatan diagnosis awal 52,0%. Sesudah menyelesaikan seluruh skenario dan umpan balik dosen, skor naik menjadi 78,0% (+26,0 poin). Latihan: Hitung kenaikan absolut bila ketepatan diagnosis naik dari 60,0% ke 82,5%.</p>
<h4>Batas Cakupan</h4>
<p>Tetap tidak menggantikan rotasi klinis langsung di rumah sakit pendidikan.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan prinsip simulasi bedah pada Bab 2.A.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan umpan balik penalaran (clinical reasoning) dan hanya menuntut hafalan nama tulang.</p>
</details>
<details open><summary><h3>C. Desain Evaluasi Pembelajaran: Pra-Tes, Pasca-Tes, dan Uji Retensi</h3></summary>
<p><em>Mengukur apakah pemahaman siswa benar-benar bertahan setelah beberapa minggu.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat merancang evaluasi tiga tahap (pra-tes, pasca-tes langsung, dan tes tunda 4 minggu) untuk membuktikan efektivitas program (Makransky &amp; Petersen, 2021).</p>
<h4>Poin bahasan</h4>
<p>Perbandingan adil dengan kelompok kontrol media konvensional (video/modul cetak); uji retensi tertunda; pengukuran efikasi diri dan minat belajar sebagai data pendukung.</p>
<h4>Definisi &amp; notasi</h4>
<p>Delayed Retention Test adalah pengujian kembali penguasaan materi beberapa minggu setelah pelatihan berakhir untuk mengukur kekuatan ingatan jangka panjang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio retensi = (skor_tes_tunda - skor_pra) / (skor_pasca - skor_pra) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Skor pra-tes 45, pasca-tes langsung 85 (kenaikan 40 poin), dan tes tunda 4 minggu kemudian adalah 77 (kenaikan tersisa 32 poin). Rasio retensi = (32 / 40) x 100% = 80,0%. Latihan: Hitung rasio retensi bila pra-tes 40, pasca-tes 80, dan tes tunda 68.</p>
<h4>Batas Cakupan</h4>
<p>Memerlukan izin etik penelitian apabila hasil akan dipublikasikan secara akademik.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan kerangka pengukuran ROI pelatihan di Bab 17.C.</p>
<h4>Kesalahan umum</h4>
<p>Hanya melakukan kuesioner senang atau tidak senang sesudah demo tanpa mengukur hasil belajar aktual.</p>
</details>
<details open><summary><h3>D. Analisis Keterlibatan dan Telemetri Belajar di Dalam VR/AR</h3></summary>
<p><em>Menggunakan data perilaku seperti waktu fokus dan jumlah galat berulang untuk memperbaiki kurikulum.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih indikator telemetri belajar yang bermakna tanpa melanggar privasi siswa (Makransky &amp; Petersen, 2021).</p>
<h4>Poin bahasan</h4>
<p>Peta sebaran kesalahan langkah (error heatmap); waktu henti pada instruksi tertentu yang menandakan kalimat membingungkan; penghindaran pengumpulan data wajah atau suara mentah tanpa izin.</p>
<h4>Definisi &amp; notasi</h4>
<p>Learning Analytics VR/AR adalah pengumpulan dan analisis data interaksi peserta di dalam ruang simulasi untuk mengenali titik kesulitan dan memperbaiki rancangan materi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tingkat kesulitan langkah = jumlah_siswa_gagal_pertama / total_siswa x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada simulasi instalasi panel surya, 18 dari 30 siswa salah memasang polaritas kabel pada percobaan pertama (tingkat kesulitan 60,0%). Dosen memperbaiki warna indikator dan diagram pra-latihan, menurunkan galat menjadi 4 dari 30 (13,3%). Latihan: Hitung persentase penurunan galat jika kegagalan turun dari 20 dari 40 siswa menjadi 6 dari 40 siswa.</p>
<h4>Batas Cakupan</h4>
<p>Data individu siswa harus dilindungi dan hanya dipakai untuk pembinaan akademik.</p>
<h4>Keterkaitan</h4>
<p>Terkait dengan prinsip minimisasi data di Bab 18.B.</p>
<h4>Kesalahan umum</h4>
<p>Menumpuk jutaan titik posisi tangan tiap detik yang tidak pernah diolah menjadi keputusan pengajaran.</p>
</details>
<details open><summary><h3>E. Kesiapan Guru, Dosen, dan Panduan Fasilitasi Kelas</h3></summary>
<p><em>Memastikan teknologi tidak terbengkalai di lemari akibat pengajar belum terlatih.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami komponen pelatihan fasilitator (train-the-trainer) agar adopsi di sekolah bertahan lama (Billinghurst et al., 2015).</p>
<h4>Poin bahasan</h4>
<p>Pelatihan praktis 2 jam untuk memasang headset, me-reset ruangan, dan menangani kendala umum; penyediaan buku pegangan guru 1 halaman; penunjukan asisten teknis di tiap fakultas atau sekolah.</p>
<h4>Definisi &amp; notasi</h4>
<p>Train-the-Trainer adalah program pembekalan tenaga pengajar inti agar mampu mengoperasikan, memecahkan masalah dasar, dan memandu siswa memakai teknologi imersif secara mandiri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio kesiapan fasilitas = jumlah_pengajar_terlatih / total_pengajar_target x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di sekolah kejuruan dengan 12 guru produktif, 9 guru telah lulus uji praktik pengoperasian headset dan skenario rotasi (kesiapan 75,0%). Target aman sebelum peluncuran penuh adalah minimal 85%. Latihan: Berapa tambahan guru yang wajib dilatih dari total 20 guru agar kesiapan naik dari 60% menjadi 90%?</p>
<h4>Batas Cakupan</h4>
<p>Program dukungan berkelanjutan dibahas lebih luas pada tata kelola di Bab 19.</p>
<h4>Keterkaitan</h4>
<p>Menutup rangkaian domain pendidikan sebelum masuk ke sektor industri pada Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Membeli puluhan perangkat keras mahal tanpa mengalokasikan waktu dan anggaran pelatihan bagi guru pengampu.</p>
</details>
</details>

<details open><summary><h2>Bab 10: Pelatihan Industri, Prosedur K3, dan Simulasi Keadaan Darurat</h2></summary>
<p><strong>Catatan:</strong> Membahas simulasi keselamatan kerja berisiko tinggi seperti kebakaran, ruang terbatas, dan tegangan tinggi.</p>
<details open><summary><h3>A. Simulasi Prosedur Lockout/Tagout (LOTO) dan Isolasi Energi</h3></summary>
<p><em>Melatih teknisi memutus sumber energi berbahaya secara benar tanpa risiko tersengat listrik.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyusun skenario VR pemutusan daya, penguncian gembok, dan uji energi nol (zero energy state) (Nee et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Urutan baku identifikasi sumber energi, pematian sakelar, pemasangan gembok dan tag peringatan, serta verifikasi dengan multimeter virtual; konsekuensi visual aman bila urutan terlewat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Lockout/Tagout (LOTO) adalah prosedur keselamatan kerja wajib untuk memastikan mesin berbahaya telah dimatikan sepenuhnya dan tidak dapat menyala kembali selama perbaikan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio pelanggaran kritis = jumlah_peserta_melewati_uji_nol / total_peserta x 100% (target akhir 0%).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada latihan pertama dari 40 teknisi baru, 10 orang lupa melakukan uji energi nol (pelanggaran 25,0%). Setelah mengulang simulasi dengan umpan balik langsung, pelanggaran turun menjadi 0 orang (0,0%) sebelum diizinkan masuk area mesin. Latihan: Hitung persentase pelanggaran awal bila 12 dari 60 peserta melewati langkah pemasangan tag peringatan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menggantikan inspeksi izin kerja fisik (permit to work) di lapangan.</p>
<h4>Keterkaitan</h4>
<p>Sejalan dengan kerangka DICE pada Bab 1.C.</p>
<h4>Kesalahan umum</h4>
<p>Mengizinkan peserta lulus walau melewati satu langkah verifikasi tegangan nol karena nilai waktunya cepat.</p>
</details>
<details open><summary><h3>B. Pelatihan Pekerjaan di Ketinggian dan Ruang Terbatas (Confined Space)</h3></summary>
<p><em>Membangun kewaspadaan bahaya jatuh dan kekurangan oksigen tanpa menempatkan pekerja di bahaya.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang latihan pemeriksaan harness, detektor gas, dan prosedur evakuasi ruang terbatas (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Uji inspeksi tali pengaman sebelum naik perancah; pembacaan kadar oksigen (O2) dan gas beracun (H2S/CO) virtual; latihan komunikasi radio darurat dengan pengawas luar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Confined Space adalah area kerja tertutup yang tidak dirancang untuk dihuni terus-menerus dan memiliki risiko keterbatasan ventilasi atau penumpukan gas berbahaya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ambang aman kadar oksigen udara ruang kerja umumnya berada di rentang 19,5% hingga 23,5%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Saat simulasi memeriksa tangki, detektor virtual menunjukkan kadar O2 sebesar 17,8%. Peserta wajib membatalkan masuk dan mengaktifkan blower ventilasi karena nilai tersebut di bawah batas aman 19,5% (kurang 1,7 poin persentase). Latihan: Tentukan apakah kadar O2 sebesar 18,9% aman untuk masuk tanpa alat bantu napas dan hitung selisihnya dari ambang bawah 19,5%.</p>
<h4>Batas Cakupan</h4>
<p>Perangkat VR tidak pernah menggantikan sertifikasi resmi ahli K3 dari instansi berwenang.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan penanganan ketakutan ketinggian pada Bab 4.B.</p>
<h4>Kesalahan umum</h4>
<p>Menampilkan lingkungan ruang terbatas tanpa memaksa peserta membaca indikator alat detektor gas.</p>
</details>
<details open><summary><h3>C. Simulasi Kebakaran, Penggunaan APAR, dan Jalur Evakuasi</h3></summary>
<p><em>Melatih karyawan menghadapi kepanikan asap dan memilih jenis pemadam api sesuai kelas kebakaran.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan skenario kebakaran kelas A, B, dan C beserta prinsip PASS (Pull, Aim, Squeeze, Sweep) dalam VR (Nee et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Pengenalan jenis APAR air, busa, CO2, dan serbuk kering; konsekuensi salah pilih pemadam (misalnya menyemprotkan air ke panel listrik); navigasi jalur evakuasi menuju titik kumpul dalam kondisi asap.</p>
<h4>Definisi &amp; notasi</h4>
<p>Metode PASS adalah panduan penggunaan alat pemadam api ringan: tarik pin, arahkan ke pangkal api, tekan tuas, dan sapukan merata dari sisi ke sisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Waktu evakuasi efektif dibandingkan target = t_titik_kumpul &le; t_maks_gedung (umumnya &le; 180 detik).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada simulasi gedung 3 lantai, waktu evakuasi rata-rata pekerja baru turun dari 215 detik menjadi 148 detik setelah 2 kali latihan jalur darurat VR (hemat 67 detik atau 31,2%). Latihan: Hitung persentase pengurangan waktu evakuasi jika turun dari 240 detik menjadi 156 detik.</p>
<h4>Batas Cakupan</h4>
<p>Latihan fisik evakuasi gedung bersama tim tanggap darurat tetap wajib dijadwalkan berkala.</p>
<h4>Keterkaitan</h4>
<p>Terhubung erat dengan pelatihan darurat medis pada Bab 2.D.</p>
<h4>Kesalahan umum</h4>
<p>Mengarahkan peserta menyemprotkan APAR ke ujung atas nyala api alih-alih pangkal sumber api.</p>
</details>
<details open><summary><h3>D. Pelatihan Operator Alat Berat, Crane, dan Forklift</h3></summary>
<p><em>Mengasah koordinasi tuas kemudi serta kesadaran titik buta (blind spot) di gudang digital.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami manfaat simulator kendaraan industri untuk mengurangi kecelakaan tabrakan dan kerusakan barang (Nee et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Integrasi tuas fisik joystick industri dengan headset VR; skenario pemuatan palet rak tinggi dan penyeimbangan pusat massa; deteksi jarak aman terhadap pejalan kaki virtual.</p>
<h4>Definisi &amp; notasi</h4>
<p>Titik Buta (Blind Spot) adalah area di sekitar kendaraan atau beban alat berat yang tidak terlihat langsung oleh operator dari kursi kemudi maupun kaca spion.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kerugian kerusakan barang akibat tabrakan yang dicegah = (kasus_sebelum - kasus_sesudah) x biaya_rata_rata.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Gudang distribusi mencatat rata-rata 8 insiden kerusakan rak/palet per tahun (rata-rata Rp5.000.000/insiden). Sesudah program penyegaran forklift VR, insiden turun menjadi 3 per tahun, menghemat Rp25.000.000/tahun. Latihan: Hitung penghematan tahunan bila insiden turun dari 12 menjadi 4 dengan rata-rata kerugian Rp4.000.000 per insiden.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas simulasi balap atau kendaraan hiburan.</p>
<h4>Keterkaitan</h4>
<p>Mendukung analisis penghematan biaya pada Bab 17.C.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan kursi putar tanpa pengunci rem sehingga operator berisiko kehilangan keseimbangan.</p>
</details>
<details open><summary><h3>E. Pelaporan Kepatuhan K3 dan Audit Keselamatan Berbasis Data</h3></summary>
<p><em>Menyimpan bukti partisipasi dan skor kompetensi pekerja untuk kebutuhan audit internal.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang rekapitulasi kelulusan pelatihan K3 yang ringkas dan mudah diverifikasi tim HSE (Nee et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Pencatatan ID pekerja (terenkripsi), tanggal sesi, jenis modul, skor kelulusan, dan masa berlaku sertifikat penyegaran; peringatan otomatis jadwal ulang tahunan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Compliance Audit Trail adalah catatan riwayat pelatihan yang dapat ditelusuri untuk membuktikan bahwa setiap pekerja telah lulus uji keselamatan sebelum bertugas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tingkat kepatuhan tim HSE = pekerja_lulus_aktif / total_pekerja_wajib x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dari 120 teknisi pemeliharaan listrik, 114 memiliki status lulus LOTO aktif dalam 12 bulan terakhir (kepatuhan 95,0%), sedangkan 6 pekerja telah kedaluwarsa dan wajib dijadwalkan ulang minggu ini. Latihan: Hitung tingkat kepatuhan jika dari 80 operator gudang terdapat 72 orang berstatus lulus aktif.</p>
<h4>Batas Cakupan</h4>
<p>Pengarsipan data pekerja wajib mematuhi perlindungan data pribadi ketenagakerjaan.</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan tata kelola privasi pada Bab 18.B.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus log nilai latihan lama tanpa menyimpan rekam jejak kelulusan tahunan yang dibutuhkan audit.</p>
</details>
</details>

<details open><summary><h2>Bab 11: AR untuk Perakitan, Pemeliharaan, dan Inspeksi Lapangan</h2></summary>
<p><strong>Catatan:</strong> Membahas panduan kerja bebas genggam di lantai produksi untuk memangkas waktu perbaikan dan kesalahan.</p>
<details open><summary><h3>A. Panduan Perakitan Kompleks Berbasis AR di Lantai Produksi</h3></summary>
<p><em>Menggantikan buku manual kertas dengan sorotan posisi kabel dan urutan baut tepat di atas produk.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami bagaimana instruksi AR memangkas waktu perakitan dan galat operator baru (Nee et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Penyorotan komponen aktif berurutan; animasi arah putar baut dan nilai torsi; eliminasi bolak-balik membaca manual kertas; perbandingan kinerja operator pemula dan berpengalaman.</p>
<h4>Definisi &amp; notasi</h4>
<p>Work Instruction AR adalah panduan langkah kerja digital yang diproyeksikan langsung di atas peralatan fisik sesuai urutan standar operasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pengurangan waktu perakitan = (waktu_manual - waktu_AR) / waktu_manual x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Perakitan panel kontrol memerlukan 50 menit bagi teknisi baru memakai manual kertas. Dengan panduan AR bertahap, waktu turun menjadi 34 menit (hemat 16 menit atau 32,0%). Latihan: Hitung persentase penghematan waktu bila perakitan kabel turun dari 40 menit menjadi 26 menit.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemrograman pengenalan objek marker/SLAM tingkat rendah (Buku 34).</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar operasional bagi pemeliharaan mesin pada Bab 11.B.</p>
<h4>Kesalahan umum</h4>
<p>Menampilkan 10 langkah instruksi sekaligus dalam satu bidang pandang sehingga menutupi objek fisik.</p>
</details>
<details open><summary><h3>B. Pemeliharaan Terjadwal dan Diagnostik Kerusakan Mesin</h3></summary>
<p><em>Mempercepat teknisi mengenali katup, sekering, dan titik pelumasan pada mesin yang jarang ditemui.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang alur pemeliharaan preventif berbasis AR dengan konfirmasi foto otomatis (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Overlay skema pipa tersembunyi di balik panel; daftar periksa interaktif suara; pemindaian kode QR aset untuk langsung membuka riwayat servis; penurunan waktu henti mesin (MTTR).</p>
<h4>Definisi &amp; notasi</h4>
<p>MTTR (Mean Time To Repair) adalah rata-rata waktu yang dibutuhkan tim teknisi untuk mendiagnosis dan memperbaiki mesin yang rusak hingga kembali beroperasi normal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Nilai ekonomis penurunan MTTR = delta_jam_henti x biaya_kerugian_produksi_per_jam.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Biaya henti produksi lini pengemasan adalah Rp12.000.000/jam. Jika panduan diagnostik AR memangkas MTTR dari 3,0 jam menjadi 2,0 jam per kejadian untuk 10 gangguan/tahun, penghematan mencapai Rp120.000.000/tahun. Latihan: Hitung penghematan tahunan bila MTTR turun dari 2,5 jam menjadi 1,5 jam pada 8 kejadian/tahun dengan biaya henti Rp10.000.000/jam.</p>
<h4>Batas Cakupan</h4>
<p>Tindakan pembongkaran wajib tetap mematuhi prosedur LOTO pada Bab 10.A.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan pemeliharaan dengan Remote Assist pada Bab 12.A.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menyediakan mode cadangan teks cetak ketika baterai kacamata AR habis di lapangan.</p>
</details>
<details open><summary><h3>C. Inspeksi Kualitas (QA) Berbasis Overlay Model CAD</h3></summary>
<p><em>Membandingkan produk hasil rakitan terhadap bentuk CAD asli untuk mendeteksi bagian kurang atau miring.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami konsep pemeriksaan deviasi visual menggunakan AR pada manufaktur presisi (Nee et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Pencocokan batas luar sasis atau lubang baut terhadap model referensi CAD 1:1; penandaan titik lulus/gagal langsung pada tablet inspektur; pengarsipan foto bukti cacat.</p>
<h4>Definisi &amp; notasi</h4>
<p>First-Pass Yield (FPY) adalah persentase produk yang lolos inspeksi kualitas pertama tanpa memerlukan pengerjaan ulang atau pembuangan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio penurunan pengerjaan ulang (rework) = (cacat_sebelum - cacat_sesudah) / cacat_sebelum x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dari 500 unit kabinet listrik per bulan, sebelumnya 40 unit membutuhkan pengerjaan ulang pemasangan kabel (8,0%). Setelah memakai inspeksi overlay AR, cacat turun menjadi 12 unit (2,4%), penurunan cacat sebesar 70,0%. Latihan: Hitung persentase penurunan cacat jika unit rework turun dari 50 menjadi 20 unit per bulan.</p>
<h4>Batas Cakupan</h4>
<p>Overlay AR optik bukan pengganti mesin ukur koordinat CMM untuk toleransi mikrometer.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi tinjauan desain CAD pada Bab 13.A.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan AR untuk memverifikasi ketepatan ukuran 0,05 mm yang jauh melampaui akurasi pelacakan kamera.</p>
</details>
<details open><summary><h3>D. Integrasi Manajemen Inventaris Gudang dan Pick-by-Vision</h3></summary>
<p><em>Membantu pekerja gudang menemukan lokasi rak dan menghitung barang lebih cepat tanpa memegang pemindai.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengevaluasi peningkatan kecepatan dan akurasi pengambilan barang dengan kacamata AR (Billinghurst et al., 2015).</p>
<h4>Poin bahasan</h4>
<p>Penampilan nomor lorong, tingkat rak, dan jumlah ambil di sudut pandang periferal; pemindaian barcode otomatis lewat kamera headset; tangan bebas membawa kotak barang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pick-by-Vision adalah metode pemenuhan pesanan gudang yang menampilkan informasi lokasi dan jumlah barang langsung melalui kacamata AR ringan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tingkat akurasi pengambilan = pesanan_tanpa_salah_item / total_pesanan x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dengan daftar kertas, gudang e-commerce mencatat akurasi 98,2% (18 salah dari 1.000 pesanan). Setelah beralih ke pick-by-vision, akurasi naik ke 99,7% (3 salah dari 1.000 pesanan), memangkas salah kirim sebesar 83,3%. Latihan: Hitung persentase penurunan kesalahan bila salah kirim turun dari 24 menjadi 6 per 2.000 pesanan.</p>
<h4>Batas Cakupan</h4>
<p>Desain kacamata monokular ringan wajib diutamakan agar tidak menyebabkan kelelahan mata pada shift panjang.</p>
<h4>Keterkaitan</h4>
<p>Memperhatikan faktor ergonomi perangkat dari Bab 1.D.</p>
<h4>Kesalahan umum</h4>
<p>Memasang headset VR tertutup yang berat bagi petugas gudang yang harus berjalan 10 km per hari.</p>
</details>
<details open><summary><h3>E. Adaptasi Antarmuka AR untuk Lingkungan Pabrik Bising dan Redup</h3></summary>
<p><em>Memastikan informasi AR tetap terbaca di bawah lampu natrium kuning, debu, atau kebisingan mesin.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih kombinasi warna UI kontras tinggi, input tombol fisik helm, dan operasi offline (Nee et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Penghindaran teks putih tipis di atas latar logam mengilap; pemakaian kotak latar semi-gelap; alternatif tombol klik sisi kacamata saat kebisingan melampaui 85 dB; penyimpanan prosedur lokal tanpa ketergantungan Wi-Fi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Environmental Robustness adalah ketahanan keterbacaan visual dan keandalan interaksi sistem AR saat beroperasi di kondisi lapangan nyata yang tidak ideal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Batas rasio kontras keterbacaan cepat untuk UI industri disarankan &ge; 7,0:1 terhadap latar rata-rata.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Teks kuning muda (luminansi relatif 0,80) di atas dinding terang pabrik (0,50) hanya memberi kontras (0,85)/(0,55) = 1,55:1 (sulit terbaca). Memasang panel belakang gelap (0,05) menaikkan kontras ke (0,85)/(0,10) = 8,50:1. Latihan: Hitung rasio kontras teks putih (L1 = 1,00) di atas latar gelap (L2 = 0,15).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas standar IP65/IP67 rekayasa casing tahan air perangkat keras.</p>
<h4>Keterkaitan</h4>
<p>Berhubungan dengan kondisi lapangan energi/tambang Indonesia di Bab 16.D.</p>
<h4>Kesalahan umum</h4>
<p>Menguji aplikasi AR hanya di ruang kantor ber-AC terang lalu langsung menerapkannya di gudang remang-remang.</p>
</details>
</details>

<details open><summary><h2>Bab 12: Kolaborasi Jarak Jauh (Remote Assist) dan Digital Twin Fasilitas</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan pakar pusat dengan teknisi lapangan serta memvisualisasikan status sensor fasilitas secara real-time.</p>
<details open><summary><h3>A. Arsitektur See-What-I-See Remote Assist Berbasis AR</h3></summary>
<p><em>Memungkinkan ahli senior memandu teknisi junior memperbaiki mesin tanpa harus terbang ke lokasi.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami cara kerja streaming video satu arah yang diperkaya anotasi panah 3D stabil pada ruang nyata (Billinghurst et al., 2015).</p>
<h4>Poin bahasan</h4>
<p>Pengiriman umpan kamera kacamata/ponsel teknisi ke layar pakar; fitur bekukan gambar (freeze frame) saat sinyal lemah; penghematan biaya perjalanan dinas dan waktu respons gangguan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Remote Assist AR adalah layanan dukungan teknis jarak jauh yang menggabungkan panggilan video langsung dengan penanda gambar 3D yang menempel di objek fisik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penghematan biaya per kejadian = biaya_perjalanan_pakar - biaya_sesi_remote.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Mengirim insinyur spesialis dari Jakarta ke lokasi pabrik di luar Jawa menghabiskan Rp7.500.000 per kunjungan (tiket + hotel). Menyelesaikan gangguan lewat AR Remote Assist memakan biaya operasional ~Rp500.000/sesi (hemat Rp7.000.000 atau 93,3% per kasus). Latihan: Hitung penghematan tahunan untuk 15 kasus jika biaya kunjungan fisik Rp6.000.000 dibanding remote Rp400.000.</p>
<h4>Batas Cakupan</h4>
<p>Masalah penggantian suku cadang besar fisik tetap membutuhkan teknisi lokal yang kompeten di lokasi.</p>
<h4>Keterkaitan</h4>
<p>Sangat relevan bagi industri kepulauan Indonesia pada Bab 16.D.</p>
<h4>Kesalahan umum</h4>
<p>Mewajibkan streaming resolusi 4K di lokasi pabrik terpencil yang hanya memiliki sinyal 3G/4G terbatas.</p>
</details>
<details open><summary><h3>B. Digital Twin Fasilitas dan Visualisasi Telemetry IoT</h3></summary>
<p><em>Menampilkan suhu, tekanan, dan status operasi seluruh lini produksi pada satu model 3D terpadu.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghubungkan nilai sensor fisik ke indikator warna status mesin di dalam tampilan VR/AR (Nee et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Kode warna seragam (hijau normal, kuning peringatan, merah kritis); klik mesin untuk melihat grafik tren 24 jam terakhir; pemantauan kapasitas gudang secara visual dari ruang kendali.</p>
<h4>Definisi &amp; notasi</h4>
<p>Digital Twin Fasilitas adalah replika digital tiga dimensi dari pabrik atau gedung yang terhubung langsung dengan data sensor operasional secara waktu nyata.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio utilisasi mesin = waktu_operasi_produktif / waktu_jadwal_total x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Lini pengemasan dijadwalkan bekerja 16 jam/hari. Sensor mencatat 13,6 jam waktu aktif produktif dan 2,4 jam berhenti. Utilisasi = (13,6 / 16,0) x 100% = 85,0%. Latihan: Hitung rasio utilisasi jika mesin aktif selama 18,0 jam dari jadwal total 24,0 jam.</p>
<h4>Batas Cakupan</h4>
<p>Pengembangan protokol broker MQTT dan arsitektur cloud IoT berada di luar cakupan buku.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan dengan implementasi dashboard WebXR pada Buku 35.</p>
<h4>Kesalahan umum</h4>
<p>Memenuhi layar digital twin dengan angka desimal berganti tiap milidetik sehingga operator gagal mengenali alarm kritis.</p>
</details>
<details open><summary><h3>C. Simulasi Aliran Proses (Throughput) dan Tata Letak Pabrik</h3></summary>
<p><em>Menguji perubahan letak mesin dan jalur forklift secara virtual sebelum biaya pemindahan fisik dikeluarkan.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami bagaimana ruang simulasi 3D mencegah kemacetan material (bottleneck) saat ekspansi pabrik (Nee et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Visualisasi jalur jalan operator dan area putar kendaraan; perhitungan jarak tempuh material sebelum dan sesudah penataan ulang; peninjauan bersama antara manajer operasi dan pekerja lantai.</p>
<h4>Definisi &amp; notasi</h4>
<p>Spaghetti Diagram 3D adalah pemetaan visual lintasan gerak pekerja atau bahan selama satu siklus produksi untuk mengungkap perpindahan mubazir.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penghematan jarak tempuh harian = (jarak_awal - jarak_baru) x jumlah_siklus_per_hari.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Penataan ulang rak bahan baku memangkas jarak dorong troli dari 85 m menjadi 52 m per siklus. Untuk 120 siklus per hari, penghematan jarak mencapai 120 x 33 = 3.960 m (3,96 km/hari). Latihan: Hitung penghematan jarak per hari (km) jika jarak turun dari 110 m menjadi 75 m untuk 100 siklus.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menggantikan perhitungan simulasi kejadian diskret matematis (Discrete Event Simulation).</p>
<h4>Keterkaitan</h4>
<p>Melengkapi tinjauan desain ergonomis pada Bab 13.C.</p>
<h4>Kesalahan umum</h4>
<p>Memutuskan tata letak hanya dari denah 2D datar tanpa mengecek ruang tinggi pipa dan kabel di langit-langit.</p>
</details>
<details open><summary><h3>D. Ruang Rapat Tinjauan Teknis Multi-Pengguna</h3></summary>
<p><em>Mempertemukan tim desain, produksi, dan pengawas di dalam satu model fasilitas berskala penuh.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membandingkan efektivitas pertemuan tinjauan 3D terhadap berbagi layar 2D biasa (Billinghurst et al., 2015).</p>
<h4>Poin bahasan</h4>
<p>Kemampuan berjalan bersama di sekitar mesin ukuran asli; pencatatan isu desain langsung di lokasi titik bermasalah; dukungan akses campuran (sebagian memakai headset VR, sebagian memakai laptop biasa).</p>
<h4>Definisi &amp; notasi</h4>
<p>Hybrid Cross-Device Meeting adalah sesi kolaborasi 3D yang mengizinkan pengguna headset VR dan pengguna layar desktop berinteraksi di dalam ruang virtual yang sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pengurangan iterasi revisi gambar = siklus_revisi_2D - siklus_revisi_VR.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada proyek pembangunan gardu listrik, tim memangkas jumlah putaran rapat revisi koordinasi pipa dari 7 putaran menjadi 4 putaran setelah memakai tinjauan virtual bersama (hemat 3 putaran atau 42,9%). Latihan: Hitung persentase penghematan jika putaran revisi turun dari 8 menjadi 5.</p>
<h4>Batas Cakupan</h4>
<p>Sesi tinjauan efektif dibatasi maksimal 30 sampai 45 menit agar peserta tetap fokus.</p>
<h4>Keterkaitan</h4>
<p>Menjaga inklusivitas akses bagi anggota tim tanpa headset di Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Mewajibkan seluruh peserta memiliki headset mahal sehingga pihak manajemen atau pemasok gagal bergabung.</p>
</details>
<details open><summary><h3>E. Keamanan Akses dan Retensi Rekaman Sesi Remote Assist</h3></summary>
<p><em>Melindungi rahasia dagang desain mesin serta data operasional selama sesi dukungan jarak jauh.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami kebutuhan enkripsi ujung ke ujung, otentikasi dua faktor, dan kendali retensi video lapangan (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Pencegahan kebocoran gambar area terbatas pabrik; penghapusan otomatis rekaman sementara bila tidak diperlukan untuk audit; pembatasan izin tamu eksternal (vendor mesin).</p>
<h4>Definisi &amp; notasi</h4>
<p>Zero-Trust Session Access adalah kebijakan akses dukungan jarak jauh di mana setiap peserta luar hanya memperoleh izin sementara untuk satu perangkat dan durasi tertentu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Masa simpan rekaman audit wajib mengikuti kebijakan keamanan perusahaan (misalnya 30 hari lalu dihapus otomatis).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dari 50 sesi remote vendor per tahun, membatasi akses otomatis berakhir dalam 2 jam mencegah 100% potensi koneksi tersisa pasca-perbaikan. Latihan: Jika 12 sesi menyimpan video rata-rata 250 MB per sesi, berapa GB ruang penyimpanan terpakai sebelum kebijakan penghapusan 30 hari berjalan?</p>
<h4>Batas Cakupan</h4>
<p>Bukan merupakan panduan audit keamanan siber ISO 27001 lengkap.</p>
<h4>Keterkaitan</h4>
<p>Selaras dengan tata kelola privasi dan regulasi pada Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan aplikasi panggilan video konsumen publik untuk memperlihatkan ruang kendali industri rahasia.</p>
</details>
</details>

<details open><summary><h2>Bab 13: Perancangan Produk, Tinjauan Desain 3D, dan Ergonomi Pabrik</h2></summary>
<p><strong>Catatan:</strong> Menggunakan VR/AR untuk mengevaluasi bentuk, proporsi, dan kenyamanan pekerja sebelum membuat prototipe fisik.</p>
<details open><summary><h3>A. Virtual Prototyping dan Pengurangan Biaya Mock-Up Fisik</h3></summary>
<p><em>Mengevaluasi desain bodi kendaraan, kemasan, atau peralatan rumah tangga pada skala 1:1 di VR.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami bagaimana tinjauan desain virtual memangkas biaya dan waktu pembuatan model tanah liat atau cetak 3D berulang (Nee et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Penggantian variasi warna dan tekstur bodi secara instan; evaluasi garis pantulan cahaya permukaan melengkung; pengurangan jumlah iterasi prototipe fisik tahap awal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Virtual Prototyping adalah pembuatan dan pengujian model produk digital berskala nyata di dalam lingkungan VR/AR untuk memvalidasi desain sebelum proses manufaktur.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penghematan biaya prototipe = (N_awal - N_akhir) x biaya_per_mockup_fisik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Satu mock-up fisik peralatan elektronik berukuran besar memakan biaya Rp45.000.000 dan waktu 4 minggu. Dengan memvalidasi 3 iterasi awal di VR dan hanya mencetak 1 mock-up akhir, perusahaan menghemat 3 x Rp45.000.000 = Rp135.000.000 dan 12 minggu waktu tunggu. Latihan: Hitung penghematan biaya bila mock-up seharga Rp30.000.000 dikurangi dari 5 unit menjadi 2 unit.</p>
<h4>Batas Cakupan</h4>
<p>Uji kekuatan mekanis dan keamanan jatuh tetap membutuhkan prototipe fisik akhir.</p>
<h4>Keterkaitan</h4>
<p>Meningkatkan kecepatan peluncuran produk sebelum fase ritel pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan hanya layar monitor 24 inci untuk menilai kenyamanan proporsi ukuran benda yang seharusnya sebesar lemari.</p>
</details>
<details open><summary><h3>B. Simulasi Jarak Pandang dan Aksesibilitas Perakitan</h3></summary>
<p><em>Memeriksa apakah tangan teknisi mampu menjangkau baut yang tersembunyi di balik rangka mesin.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengevaluasi clearance ruang kerja tangan dan sudut pandang mata dari dalam model CAD 3D (Nee et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Uji jangkauan alat kunci pas di sela pipa; deteksi tabrakan (clash detection) visual antar-komponen; penilaian apakah teknisi harus membungkuk secara tidak wajar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Design for Assembly (DFA) adalah prinsip perancangan produk agar mudah, cepat, dan aman dirakit serta dibongkar kembali saat perawatan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah temuan benturan desain yang diperbaiki sebelum cetak cetakan baja (tooling) mengurangi biaya revisi hingga 10 kali lipat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Menemukan 6 posisi baut yang terhalang rangka saat tinjauan VR memakan biaya revisi CAD Rp6.000.000. Jika baru ditemukan saat produksi fisik, modifikasi cetakan menelan Rp60.000.000 (penghematan Rp54.000.000 atau 90,0%). Latihan: Hitung penghematan bersih bila revisi virtual seharga Rp10.000.000 mencegah revisi cetakan fisik senilai Rp85.000.000.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menggantikan simulasi struktur elemen hingga (FEA).</p>
<h4>Keterkaitan</h4>
<p>Mencegah kesulitan pemeliharaan lapangan pada Bab 11.B.</p>
<h4>Kesalahan umum</h4>
<p>Merancang komponen tanpa menyertakan ruang gerak untuk tangan pekerja yang memakai sarung tangan tebal.</p>
</details>
<details open><summary><h3>C. Evaluasi Ergonomi Stasiun Kerja Menggunakan Skala Antropometri</h3></summary>
<p><em>Menyesuaikan tinggi meja kerja, rak komponen, dan layar kendali bagi postur tubuh pekerja lokal.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami cara menguji jangkauan kerja nyaman berdasarkan data antropometri pengguna di VR (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Simulasi postur kerja persentil ke-5 (pendek) hingga persentil ke-95 (tinggi); evaluasi sudut tekuk leher dan punggung; pengurangan risiko gangguan otot dan tulang (musculoskeletal disorders).</p>
<h4>Definisi &amp; notasi</h4>
<p>Zona Jangkauan Primer adalah area di depan tubuh pekerja yang dapat diraih dengan nyaman oleh lengan bawah tanpa membungkukkan bahu atau punggung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Persentase kepuasan ergonomi stasiun = jumlah_penguji_tanpa_keluhan_postur / total_penguji x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tinggi rak pengambilan dirancang berdasarkan rata-rata pekerja 175 cm sehingga hanya 60% pekerja Indonesia yang nyaman menjangkaunya. Setelah simulasi VR menggunakan rentang tinggi 152 cm sampai 178 cm, kenyamanan naik menjadi 95% (+35 poin). Latihan: Hitung kenaikan absolut kenyamanan bila jumlah pekerja nyaman naik dari 14 dari 20 menjadi 19 dari 20 penguji.</p>
<h4>Batas Cakupan</h4>
<p>Penilaian ergonomi klinis formal seperti RULA/REBA tetap memerlukan evaluasi ahli ergonomi.</p>
<h4>Keterkaitan</h4>
<p>Selaras dengan tata letak fasilitas pada Bab 12.C.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan ukuran tubuh default luar negeri untuk merancang meja kerja pabrik di Indonesia.</p>
</details>
<details open><summary><h3>D. Visualisasi Arsitektur dan Tinjauan Ruang Sebelum Konstruksi</h3></summary>
<p><em>Mengajak pemilik gedung dan kontraktor berjalan di dalam rancangan bangunan skala nyata.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengevaluasi pencahayaan alami, tinggi plafon, dan lebar koridor melalui VR arsitektur (Billinghurst et al., 2015).</p>
<h4>Poin bahasan</h4>
<p>Perbandingan pencahayaan pagi, siang, dan sore hari; identifikasi titik sempit pada lobi dan tangga darurat; persetujuan akhir material lantai dan dinding sebelum pengecoran.</p>
<h4>Definisi &amp; notasi</h4>
<p>Walkthrough Arsitektur VR adalah penjelajahan interaktif model bangunan (BIM) skala 1:1 guna memeriksa proporsi ruang dan koordinasi utilitas sebelum dibangun.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio biaya perubahan konstruksi: 1x di tahap desain, 5x saat konstruksi berjalan, hingga 20x pasca-bangunan selesai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Memperlebar pintu jalur ranjang pasien di gambar VR memakan biaya desain Rp2.000.000. Membongkar dinding beton yang sudah jadi menelan Rp40.000.000 (hemat Rp38.000.000 atau 95,0%). Latihan: Hitung rasio biaya bila perbaikan di tahap desain Rp5.000.000 mencegah pembongkaran senilai Rp75.000.000.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemodelan Revit atau ArchiCAD tingkat operator BIM.</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan visualisasi properti ritel pada Bab 15.B.</p>
<h4>Kesalahan umum</h4>
<p>Menampilkan pencahayaan buatan terlalu terang sehingga menutupi kekurangan bukaan cahaya matahari alami.</p>
</details>
<details open><summary><h3>E. Validasi Desain Kemasan dan Pengalaman Membuka Produk</h3></summary>
<p><em>Menguji apakah rak display dan kemasan produk terlihat menonjol di lorong toko virtual.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami pengujian penempatan rak (planogram) dan keterbacaan label kemasan dalam simulasi toko (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Pengujian daya tarik visual pada jarak pandang 2 meter dan 0,5 meter; variasi susunan rak tanpa mencetak ratusan kotak contoh; pengamatan urutan produk yang pertama kali dilihat penguji.</p>
<h4>Definisi &amp; notasi</h4>
<p>Planogram Virtual adalah tata letak rak toko ritel yang disimulasikan dalam 3D untuk menguji visibilitas dan pengelompokan produk sebelum diterapkan di gerai nyata.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Waktu pencarian produk (findability time) = rata-rata detik sejak penguji mulai melihat rak hingga menemukan produk target.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Setelah mengubah warna pita label kemasan di rak virtual, waktu pencarian rata-rata turun dari 6,8 detik menjadi 3,4 detik (lebih cepat 50,0%). Latihan: Hitung persentase percepatan waktu pencarian jika turun dari 8,0 detik menjadi 5,2 detik.</p>
<h4>Batas Cakupan</h4>
<p>Pengujian perilaku belanja sesungguhnya tetap perlu divalidasi lewat uji lapangan di gerai terpilih.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani bagian industri menuju domain ritel pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan pencahayaan studio sempurna di toko virtual sehingga kemasan terlihat jauh lebih mengilap daripada di minimarket nyata.</p>
</details>
</details>

<details open><summary><h2>Bab 14: Retail Virtual Try-On: Kacamata, Kosmetik, Sepatu, dan Pakaian</h2></summary>
<p><strong>Catatan:</strong> Membahas penerapan AR pelacakan wajah, kaki, dan tubuh untuk meningkatkan kepercayaan belanja daring.</p>
<details open><summary><h3>A. Virtual Try-On Kacamata Berbasis Pelacakan Wajah Akurat</h3></summary>
<p><em>Memungkinkan pembeli mencocokkan lebar bingkai kacamata dengan proporsi wajah langsung dari kamera ponsel.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami faktor akurasi jarak antar-pupil (IPD) dan oklusi pelipis pada try-on kacamata AR (Billinghurst et al., 2015).</p>
<h4>Poin bahasan</h4>
<p>Kalibrasi skala bingkai kacamata berdasarkan estimasi IPD pengguna atau kartu referensi; penyembunyian gagang kacamata di balik kepala (head occlusion); pantulan cahaya alami pada lensa.</p>
<h4>Definisi &amp; notasi</h4>
<p>Virtual Try-On (VTO) adalah fitur AR yang menempelkan model digital produk langsung ke bagian tubuh pengguna secara real-time guna memperkirakan kesesuaian ukuran dan gaya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Galat ukuran lebar bingkai yang dapat diterima pembeli = |lebar_tampil - lebar_asli| &le; 3,0 mm.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pembeli memiliki lebar wajah 140 mm dan menguji kacamata selebar 138 mm. Bila kalibrasi kamera akurat dengan galat 1,5 mm, proporsi bingkai tampil realistis. Tanpa kalibrasi, galat bisa mencapai 12 mm sehingga barang berisiko dikembalikan. Latihan: Hitung selisih relatif jika bingkai asli 142 mm tampil seukuran 135 mm.</p>
<h4>Batas Cakupan</h4>
<p>Detail arsitektur model landmark wajah tidak diulas di sini (dibahas di buku visi komputer).</p>
<h4>Keterkaitan</h4>
<p>Menjadi contoh ritel berkonversi tinggi pada Bab 17.C.</p>
<h4>Kesalahan umum</h4>
<p>Menampilkan gagang kacamata menembus pipi saat pengguna menoleh ke samping karena tidak ada oklusi kepala.</p>
</details>
<details open><summary><h3>B. Try-On Kosmetik: Lipstik, Perona Pipi, dan Konsistensi Warna Kulit</h3></summary>
<p><em>Mensimulasikan hasil akhir matte, satin, atau glossy pada beragam warna kulit di kamera depan.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami tantangan keseimbangan putih (white balance) kamera ponsel terhadap akurasi warna kosmetik (Azuma, 1997).</p>
<h4>Poin bahasan</h4>
<p>Deteksi area bibir dan kelopak mata real-time; pemisahan tingkat kilap (gloss/matte) dari warna pigmen; pengujian lintas variasi warna kulit (inklusivitas) dan kondisi cahaya ruangan.</p>
<h4>Definisi &amp; notasi</h4>
<p>White Balance Bias adalah pergeseran warna kamera ponsel akibat cahaya lampu kekuningan atau kebiruan sehingga warna lipstik digital tampak berbeda dari produk asli.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio penurunan pengembalian akibat salah pilih warna = (retur_lama - retur_baru) / retur_lama x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Merek kosmetik mencatat 200 retur/bulan akibat warna tidak sesuai harapan. Sesudah mengaktifkan VTO yang terkalibrasi, retur turun menjadi 120 unit/bulan (turun 40,0%). Latihan: Hitung penghematan biaya retur per bulan jika tiap retur merugikan Rp50.000 dan jumlah retur turun dari 150 menjadi 96 unit.</p>
<h4>Batas Cakupan</h4>
<p>Kamera ponsel murah dengan mode beautify bawaan dapat mengaburkan tekstur kulit asli.</p>
<h4>Keterkaitan</h4>
<p>Sejalan dengan kalibrasi warna pada Bab 15.A.</p>
<h4>Kesalahan umum</h4>
<p>Hanya menguji tampilan shade lipstik pada satu jenis warna kulit terang di ruang studio.</p>
</details>
<details open><summary><h3>C. Try-On Sepatu dan Aksesori Pergelangan Tangan</h3></summary>
<p><em>Menempatkan sepatu atau jam tangan 3D mengikuti gerak kaki dan pergelangan tangan pembeli.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami kebutuhan oklusi pergelangan kaki dan stabilitas pelacakan saat pengguna melangkah (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Estimasi ukuran dan arah telapak kaki; penyembunyian bagian dalam sepatu oleh pergelangan kaki; mode pratinjau cepat 360 derajat selain AR kamera; perbandingan warna tali jam tangan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Body Part Occlusion adalah penyembunyian piksel objek virtual yang secara fisik berada di belakang kaki atau pergelangan tangan pengguna agar ilusi tempel tampak nyata.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penurunan tingkat keraguan beli (cart abandonment) = (abandon_awal - abandon_AR) / abandon_awal x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Halaman produk sepatu mencatat tingkat meninggalkan keranjang 72,0%. Setelah fitur try-on kaki ditambahkan, angka tersebut turun menjadi 60,0% (penurunan absolut 12,0 poin atau relatif 16,7%). Latihan: Hitung penurunan relatif apabila cart abandonment turun dari 75,0% menjadi 63,0%.</p>
<h4>Batas Cakupan</h4>
<p>VTO sepatu menunjukkan kecocokan gaya visual, bukan jaminan kenyamanan lengkungan sol dalam.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan pengalaman ritel daring ke toko hibrida di Bab 15.C.</p>
<h4>Kesalahan umum</h4>
<p>Menempelkan sepatu 3D terlalu tinggi di atas permukaan kaki sehingga tampak melayang saat pengguna berjalan.</p>
</details>
<details open><summary><h3>D. Ruang Ganti Virtual (Virtual Fitting Room) untuk Pakaian</h3></summary>
<p><em>Membedakan pendekatan pelapisan gambar 2D dari simulasi kain 3D dan batasan ukuran akurat.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menilai ekspektasi realistis pembeli terhadap fitur coba pakaian virtual saat ini (Billinghurst et al., 2015).</p>
<h4>Poin bahasan</h4>
<p>Kelebihan overlay pakaian untuk melihat warna dan potongan gaya; keterbatasan estimasi keketatan kain (fit) dari foto tunggal; integrasi rekomendasi ukuran berbasis tabel lingkar dada/pinggang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Garment Drape Simulation adalah pemodelan perilaku jatuhnya kain pakaian mengikuti gravitasi, kelenturan serat, dan lekuk tubuh pemakai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Akurasi rekomendasi ukuran = pesanan_tanpa_tukar_ukuran / total_pesanan x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Toko pakaian daring mencatat 22% permintaan tukar ukuran. Menggabungkan avatar ukuran tubuh sederhana dengan panduan dimensi berhasil memangkas permintaan tukar ukuran menjadi 13% (akurasi ukuran naik dari 78% menjadi 87%). Latihan: Hitung kenaikan absolut poin persentase jika permintaan tukar turun dari 25% ke 14%.</p>
<h4>Batas Cakupan</h4>
<p>Mengklaim AR kamera biasa dapat mengukur elastisitas kain dengan presisi milimeter masih belum realistis.</p>
<h4>Keterkaitan</h4>
<p>Sejalan dengan transparansi informasi konsumen di Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menjanjikan kecocokan ukuran pasti padahal sistem hanya menempelkan gambar pakaian datar 2D.</p>
</details>
<details open><summary><h3>E. Privasi Foto Wajah dan Kepercayaan Pembeli Ritel</h3></summary>
<p><em>Menjaga rasa aman pengguna ketika fitur try-on meminta akses kamera depan.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang pemrosesan kamera lokal di perangkat (on-device) tanpa mengunggah foto wajah ke server (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Penjelasan singkat sebelum izin kamera muncul (pre-permission prompt); jaminan tertulis bahwa foto diproses langsung di memori lokal dan tidak disimpan; opsi menghapus sesi seketika.</p>
<h4>Definisi &amp; notasi</h4>
<p>On-Device Processing adalah pengolahan aliran gambar kamera sepenuhnya di prosesor perangkat pengguna sehingga data wajah tidak pernah meninggalkan ponsel.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah data biometrik wajah yang diunggah ke server eksternal pada mode on-device = 0 byte.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Saat toko menambahkan pesan singkat 'Foto tidak pernah disimpan atau diunggah', tingkat persetujuan akses kamera melonjak dari 48,0% menjadi 74,0% (+26,0 poin persentase). Latihan: Hitung persentase kenaikan relatif apabila rasio izin kamera naik dari 40,0% ke 64,0%.</p>
<h4>Batas Cakupan</h4>
<p>Bukan merupakan nasihat hukum perlindungan data pribadi formal.</p>
<h4>Keterkaitan</h4>
<p>Terhubung erat dengan regulasi privasi data di Bab 18.B.</p>
<h4>Kesalahan umum</h4>
<p>Meminta akses kamera otomatis saat halaman dibuka tanpa menjelaskan alasannya kepada pembeli.</p>
</details>
</details>

<details open><summary><h2>Bab 15: Visualisasi Furnitur, Properti, dan Pengalaman Toko Hibrida</h2></summary>
<p><strong>Catatan:</strong> Membahas pratinjau barang berukuran besar di rumah pembeli serta integrasi AR di dalam toko fisik.</p>
<details open><summary><h3>A. Pratinjau Furnitur Skala 1:1 di Ruangan Pembeli</h3></summary>
<p><em>Memastikan sofa, lemari, atau kulkas muat secara fisik dan serasi dengan warna dinding rumah.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang pengalaman pratinjau furnitur yang akurat secara dimensi dan warna material (Azuma, 1997).</p>
<h4>Poin bahasan</h4>
<p>Kewajiban skala 1:1 meter dan titik pivot di kaki bawah; tampilan label panjang x lebar x tinggi opsional; bayangan lembut agar furnitur tidak tampak melayang di lantai.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dimensional Confidence adalah keyakinan pembeli bahwa suatu barang berukuran besar akan benar-benar muat di ruang yang tersedia setelah tiba di rumah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penghematan biaya logistik retur furnitur = N_retur_turun x biaya_angkut_bolak_balik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Biaya angkut retur sofa besar rata-rata Rp400.000/unit. Jika pratinjau AR memangkas 15 kasus retur per bulan, perusahaan menghemat Rp6.000.000/bulan atau Rp72.000.000/tahun. Latihan: Hitung penghematan tahunan bila biaya retur Rp350.000/unit dan retur turun 20 unit per bulan.</p>
<h4>Batas Cakupan</h4>
<p>Implementasi kode WebXR/model-viewer dibahas secara teknis pada Buku 35.</p>
<h4>Keterkaitan</h4>
<p>Menjadi kasus penggunaan ritel paling matang untuk UMKM furnitur Indonesia pada Bab 16.C.</p>
<h4>Kesalahan umum</h4>
<p>Mengizinkan pembeli memperbesar/memperkecil ukuran sofa di mode AR sehingga kehilangan fungsi uji ruang nyata.</p>
</details>
<details open><summary><h3>B. Tur Virtual Properti dan Visualisasi Unit Apartemen Inden</h3></summary>
<p><em>Membantu calon pembeli merasakan tata ruang dan pencahayaan rumah yang belum selesai dibangun.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami perbandingan antara tur foto 360 derajat berbiaya murah dan model VR interaktif penuh (Billinghurst et al., 2015).</p>
<h4>Poin bahasan</h4>
<p>Pemasaran lintas kota tanpa kunjungan fisik berulang; tampilan denah lantai (floor plan) terintegrasi dengan posisi kamera; opsi ganti tema interior (minimalis, kayu hangat).</p>
<h4>Definisi &amp; notasi</h4>
<p>Virtual Staging adalah pengisian furnitur dan dekorasi digital ke dalam foto atau model ruangan kosong agar calon pembeli dapat membayangkan skala ruang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Efisiensi penyaringan prospek = jumlah_survei_fisik_berkualitas / total_kunjungan_awal x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Agen properti sebelumnya mengantar 50 kunjungan fisik untuk memperoleh 2 transaksi (4,0%). Sesudah menyaring minat lewat tur virtual, cukup 20 kunjungan fisik untuk 2 transaksi (10,0%), menghemat 60% waktu tempuh agen. Latihan: Hitung persentase penghematan kunjungan fisik jika turun dari 40 menjadi 18 survei untuk hasil transaksi yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Perubahan visual staging wajib mencantumkan catatan bahwa unit asli diserahkan dalam kondisi kosong atau berbeda.</p>
<h4>Keterkaitan</h4>
<p>Sejalan dengan tinjauan arsitektur pada Bab 13.D.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan lensa sudut ultra-lebar ekstrem pada foto 360 sehingga ruangan sempit terlihat dua kali lebih luas dari aslinya.</p>
</details>
<details open><summary><h3>C. Pengalaman Toko Fisik Hibrida (Cermin Pintar dan Kios AR)</h3></summary>
<p><em>Memperpanjang kapasitas pajangan toko fisik kecil menggunakan katalog 3D dan AR di dalam gerai.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat merancang kios ritel AR yang memungkinkan pembeli melihat warna lain yang sedang kosong di rak (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Konsep endless aisle (lorong tak terbatas) bagi toko berukuran kecil; cermin pintar untuk mencoba aksesori cepat; cetak kode QR produk di tag harga untuk dibawa pulang dan dicoba di rumah.</p>
<h4>Definisi &amp; notasi</h4>
<p>Endless Aisle adalah strategi ritel yang memungkinkan pembeli di toko fisik melihat dan memesan seluruh varian ukuran atau warna yang tidak dipajang langsung di rak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio penyelamatan penjualan (saved sale) = transaksi_varian_kosong_via_kios / total_kunjungan_varian_kosong x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika 100 pembeli per minggu mencari warna produk yang habis di rak dan kios AR menyelamatkan 28 transaksi pesan antar, rasio penyelamatan adalah 28,0%. Latihan: Hitung jumlah transaksi terselamatkan per bulan (4 minggu) bila ada 80 pencarian per minggu dengan rasio penyelamatan 25,0%.</p>
<h4>Batas Cakupan</h4>
<p>Perangkat kios publik wajib memiliki jadwal pembersihan layar rutin dan perawatan baterai/kabel.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi manajemen armada perangkat pada Bab 19.C.</p>
<h4>Kesalahan umum</h4>
<p>Memasang cermin pintar tanpa staf pendamping yang tahu cara mengulang aplikasi saat layar macet.</p>
</details>
<details open><summary><h3>D. Strategi Kemasan Interaktif dan QR AR untuk Ritel FMCG</h3></summary>
<p><em>Menambahkan informasi nutrisi, asal produk, atau cara pemakaian melalui pemindaian kemasan.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami kapan AR kemasan bernilai guna (tutorial perakitan/resep) versus sekadar gimik singkat (Nee et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Pemicu cepat lewat kode QR kemasan tanpa unduh aplikasi terpisah; panduan langkah merakit mainan atau menyeduh kopi; pelacakan asal bahan baku lokal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Packaging AR adalah konten tambahan digital yang aktif ketika pembeli memindai label atau kode QR pada kemasan fisik barang konsumen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio pemindaian aktif = jumlah_pindai_QR_unik / total_unit_terjual x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Kemasan kopi dengan video AR resep seduh dipindai oleh 4.500 pembeli dari 30.000 bungkus terjual (rasio pemindaian 15,0%). Kemasan berfokus hiburan kosong umumnya hanya mencatat &lt; 2%. Latihan: Hitung rasio pemindaian bila 3.600 dari 24.000 kemasan dipindai pembeli.</p>
<h4>Batas Cakupan</h4>
<p>Aplikasi harus ringan agar tidak mengharuskan instalasi ratusan megabyte hanya untuk melihat kemasan.</p>
<h4>Keterkaitan</h4>
<p>Sejalan dengan arsitektur web ringan pada Buku 35.</p>
<h4>Kesalahan umum</h4>
<p>Membuat QR AR yang mewajibkan pembeli membuat akun terlebih dahulu sebelum melihat panduan pemakaian.</p>
</details>
<details open><summary><h3>E. Pemetaan Metrik Konversi Lintas Kanal (Omnichannel)</h3></summary>
<p><em>Mengukur kontribusi VR/AR baik terhadap pembelian daring maupun kunjungan ke toko fisik.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghubungkan data interaksi digital dengan hasil penjualan offline lewat kode kupon atau reservasi (Makransky &amp; Petersen, 2021).</p>
<h4>Poin bahasan</h4>
<p>Penggunaan kode promo unik dari dalam sesi AR untuk melacak penukaran di kasir fisik; perbandingan nilai belanja rata-rata (AOV) pengguna AR terhadap non-AR; pelaporan lintas divisi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Average Order Value (AOV) adalah rata-rata nilai transaksi rupiah setiap kali seorang pelanggan menyelesaikan satu pesanan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertumbuhan nilai AOV = (AOV_AR - AOV_standar) / AOV_standar x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Rata-rata pesanan pelanggan reguler adalah Rp600.000. Pelanggan yang melihat produk 3D/AR sebelum membeli mencatat AOV Rp750.000 (naik +25,0%). Latihan: Hitung persentase kenaikan AOV jika rata-rata belanja meningkat dari Rp480.000 menjadi Rp576.000.</p>
<h4>Batas Cakupan</h4>
<p>Korelasi AOV tinggi tidak otomatis membuktikan sebab-akibat tanpa uji A/B terkontrol.</p>
<h4>Keterkaitan</h4>
<p>Menjadi bahan masukan utama metodologi ROI pada Bab 17.C.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kampanye AR gagal hanya karena transaksi tidak terjadi di detik yang sama di halaman aplikasi.</p>
</details>
</details>

<details open><summary><h2>Bab 16: Studi Kasus dan Realitas Infrastruktur VR/AR di Indonesia</h2></summary>
<p><strong>Catatan:</strong> Membahas tantangan geografis kepulauan, keterbatasan perangkat, dan peluang nyata di rumah sakit, sekolah, serta industri nasional.</p>
<details open><summary><h3>A. Adopsi VR/AR di Rumah Sakit Pendidikan dan Layanan Kesehatan Daerah</h3></summary>
<p><em>Mengatasi ketimpangan alat simulasi klinis antar-rumah sakit di Jawa dan luar Jawa.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami strategi penerapan simulasi medis terjangkau bagi fakultas kedokteran dan RS daerah di Indonesia (Seymour et al., 2002).</p>
<h4>Poin bahasan</h4>
<p>Pemakaian headset mandiri tanpa ruang PC khusus; berbagi modul anatomi dan triage darurat lintas kampus; telerehabilitasi ringan bagi pasien luar pulau dengan internet terbatas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kesenjangan Akses Simulasi adalah perbedaan ketersediaan manekin fisik mahal dan fasilitas laboratorium klinis antara kota besar dan daerah kepulauan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penghematan biaya per mahasiswa bila 10 headset berbagi dipakai bergantian oleh 120 mahasiswa per semester.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pengadaan 10 headset mandiri seharga Rp80.000.000 untuk 120 mahasiswa menghasilkan biaya awal Rp666.667 per mahasiswa, jauh di bawah pembelian 1 manekin canggih seharga Rp600.000.000 (hemat 86,7% investasi awal). Latihan: Hitung biaya perangkat per mahasiswa jika 12 headset total Rp96.000.000 dipakai oleh 160 mahasiswa.</p>
<h4>Batas Cakupan</h4>
<p>Angka ilustrasi bukan kutipan anggaran resmi kementerian.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 2 dan Bab 5 ke konteks layanan kesehatan nasional.</p>
<h4>Kesalahan umum</h4>
<p>Mengimpor sistem PC-VR mahal tanpa memperhitungkan ketersediaan suku cadang dan teknisi lokal di daerah.</p>
</details>
<details open><summary><h3>B. Peluang Laboratorium Virtual dan Vokasi di Sekolah Indonesia</h3></summary>
<p><em>Memperkuat kualitas praktikum sains dan kejuruan di sekolah dengan ruang lab terbatas.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat merancang strategi penerapan lab virtual ringan bagi sekolah negeri maupun swasta di Indonesia (Makransky &amp; Petersen, 2021).</p>
<h4>Poin bahasan</h4>
<p>Kombinasi AR ponsel siswa (BYOD) untuk materi harian dan rotasi headset bersama untuk modul prioritas; dukungan bahasa Indonesia baku sesuai istilah kurikulum; mode offline penuh saat sinyal tidak stabil.</p>
<h4>Definisi &amp; notasi</h4>
<p>BYOD (Bring Your Own Device) adalah kebijakan pemanfaatan ponsel atau tablet milik peserta didik sendiri untuk menjalankan modul AR ringan tanpa pengadaan massal sekolah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cakupan siswa = siswa_dengan_ponsel_kompatibel + siswa_dengan_perangkat_pinjaman_sekolah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di satu kelas berisi 32 siswa, 24 siswa memiliki ponsel kelas menengah yang mendukung AR dasar (75,0%) dan sekolah menyiapkan 4 tablet pinjaman untuk kelompok berpasangan bagi 8 siswa sisanya, sehingga cakupan mencapai 100%. Latihan: Hitung jumlah minimal tablet pinjaman (1 tablet per 2 siswa) jika dari 36 siswa, 26 siswa membawa ponsel sendiri.</p>
<h4>Batas Cakupan</h4>
<p>Sekolah tetap wajib menjamin tidak ada siswa yang tertinggal akibat keterbatasan perangkat pribadi.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan model rotasi stasiun dari Bab 6.E.</p>
<h4>Kesalahan umum</h4>
<p>Mewajibkan spesifikasi ponsel flagship terbaru untuk membuka aplikasi edukasi di sekolah umum.</p>
</details>
<details open><summary><h3>C. Pelestarian Warisan Nusantara dan Pemberdayaan UMKM Furnitur</h3></summary>
<p><em>Memanfaatkan AR ringan untuk mempromosikan budaya lokal serta memperluas ekspor kerajinan kayu.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami potensi AR tanpa instalasi aplikasi bagi museum daerah dan perajin furnitur Indonesia (Billinghurst et al., 2015).</p>
<h4>Poin bahasan</h4>
<p>Digitalisasi kerajinan rotan, ukir kayu Jepara, batik, dan koleksi cagar budaya; pratinjau ukuran skala 1:1 untuk pembeli ekspor luar negeri; pengurangan risiko salah kirim ukuran.</p>
<h4>Definisi &amp; notasi</h4>
<p>Katalog Ekspor AR adalah daftar produk 3D ringan berbasis web yang memungkinkan pembeli di negara lain memeriksa detail tekstur dan proporsi barang sebelum memesan kontainer.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Peningkatan peluang penutupan kontrak pembeli ekspor akibat visualisasi 3D akurat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pengirim sampel kursi fisik ke Eropa menghabiskan biaya kurir udara Rp6.500.000 per unit. Mengirim pratinjau 3D/AR sebelum sampel akhir memangkas permintaan kirim sampel awal dari 10 kali menjadi 3 kali per tahun, menghemat Rp45.500.000/tahun. Latihan: Hitung penghematan biaya kirim sampel jika biaya per sampel Rp5.000.000 dan pengiriman berkurang dari 8 menjadi 2 kali.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menggantikan kontrak inspeksi kualitas fisik pra-pengiriman (pre-shipment inspection).</p>
<h4>Keterkaitan</h4>
<p>Berhubungan langsung dengan Bab 8 (museum) dan Bab 15.A (furnitur).</p>
<h4>Kesalahan umum</h4>
<p>Mengunggah foto 2D beresolusi rendah untuk pasar ekspor yang menuntut detail serat kayu dan sambungan.</p>
</details>
<details open><summary><h3>D. Implementasi AR Industri pada Sektor Energi, Tambang, dan Manufaktur</h3></summary>
<p><em>Menjawab tantangan geografis lokasi tambang dan pembangkit listrik tersebar di Indonesia.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengevaluasi manfaat Remote Assist dan pelatihan K3 di lokasi operasional terpencil (Nee et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Pengurangan frekuensi perjalanan udara insinyur spesialis; pelatihan K3 terstandar bagi kontraktor baru di berbagai site; penyesuaian perangkat tahan debu dan cuaca tropis lembap.</p>
<h4>Definisi &amp; notasi</h4>
<p>Site Coverage Ratio adalah persentase lokasi operasional lapangan terpencil yang dapat dilayani oleh tim ahli pusat melalui AR Remote Assist tanpa perjalanan fisik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total penghematan perjalanan tahunan = jumlah_site x kunjungan_berkurang_per_site x biaya_per_kunjungan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Perusahaan energi mengelola 6 site pembangkit luar Jawa. Memangkas 4 kunjungan spesialis per site per tahun (biaya rata-rata Rp8.000.000/kunjungan) menghasilkan penghematan 6 x 4 x Rp8.000.000 = Rp192.000.000/tahun. Latihan: Hitung penghematan tahunan untuk 5 site bila tiap site memangkas 3 kunjungan seharga Rp7.000.000/kunjungan.</p>
<h4>Batas Cakupan</h4>
<p>Daerah dengan larangan sinyal nirkabel atau risiko gas mudah meledak memerlukan sertifikasi perangkat khusus.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 10, Bab 11, dan Bab 12 ke lanskap industri nasional.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan kelembapan tinggi dan suhu panas lapangan tropis yang mempercepat panas berlebih pada headset.</p>
</details>
<details open><summary><h3>E. Kendala Jaringan, Bahasa Lokal, dan Kesiapan Ekosistem Pengembang</h3></summary>
<p><em>Menyusun mitigasi teknis agar aplikasi tetap berjalan baik di luar pusat kota besar.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami empat hambatan utama adopsi VR/AR di Indonesia beserta langkah mitigasinya (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Keterbatasan kecepatan unggah internet di daerah (atasi dengan offline-first dan aset ringan); kebutuhan terminologi antarmuka Bahasa Indonesia yang alami; keterbatasan teknisi perangkat lokal; pilihan model kemitraan studio lokal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Lokalisasi Konten Terapan adalah penyesuaian bahasa, satuan metrik, prosedur keselamatan nasional, dan contoh budaya agar aplikasi mudah dipahami pengguna lokal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Target ukuran unduhan awal modul AR seluler di Indonesia &le; 15 MB (aplikasi) atau &le; 4 MB (web 3D).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada jaringan seluler daerah berkecepatan 4 Mbps (0,5 MB/detik), aplikasi berukuran 120 MB memerlukan 240 detik (4 menit) untuk diunduh. Memangkasnya menjadi modul web 3D 3,5 MB menurunkannya ke 7,0 detik (lebih cepat 97,1%). Latihan: Hitung waktu unduh di koneksi 4 Mbps (0,5 MB/detik) untuk berkas 5,0 MB dibanding berkas 40 MB.</p>
<h4>Batas Cakupan</h4>
<p>Kecepatan internet rata-rata terus berubah antar-wilayah dan antar-operator.</p>
<h4>Keterkaitan</h4>
<p>Menjadi acuan realisme teknis bagi perencanaan proyek di Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Menerjemahkan istilah medis atau K3 secara kaku memakai mesin penerjemah tanpa ditinjau ahli domain lokal.</p>
</details>
</details>

<details open><summary><h2>Bab 17: Metodologi Riset Pengguna, Pengukuran ROI, dan Pilot Project</h2></summary>
<p><strong>Catatan:</strong> Membantu manajer produk dan tim inovasi membuktikan nilai nyata sebelum melakukan pengadaan skala besar.</p>
<details open><summary><h3>A. Perancangan Pilot Project Skala Kecil (Proof of Value)</h3></summary>
<p><em>Memulai dari satu masalah sempit berdampak tinggi selama 6 sampai 12 minggu.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan sekadar demo teknis (PoC) dari uji nilai bisnis nyata (Proof of Value) (Nee et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Pemilihan satu lini mesin, satu mata pelajaran, atau 10 produk terlaris; penetapan metrik dasar (baseline) sebelum pilot berjalan; kriteria lulus/batal (go/no-go) yang disepakati di awal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Proof of Value (PoV) adalah uji coba terbatas di lingkungan kerja nyata dengan metrik terukur untuk membuktikan apakah solusi menghasilkan manfaat bisnis melebihi biayanya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Durasi ideal pilot: 2 minggu persiapan, 4 sampai 6 minggu pemakaian nyata, dan 2 minggu evaluasi keputusan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Daripada mendigitalisasi 500 SKU produk sekaligus (biaya Rp500.000.000), tim menguji 20 SKU furnitur terlaris dulu (biaya Rp25.000.000). Jika retur turun &ge; 15%, barulah sisa katalog dilanjutkan. Latihan: Hitung berapa persen pengurangan risiko anggaran awal jika pilot hanya memakai Rp30.000.000 dari rencana penuh Rp300.000.000.</p>
<h4>Batas Cakupan</h4>
<p>Pilot yang terlalu singkat (&lt; 2 minggu) rawan bias efek kebaruan.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pintu masuk menuju tata kelola skala besar di Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Memulai proyek percontohan tanpa pernah mencatat angka kinerja lama (baseline) sebagai pembanding.</p>
</details>
<details open><summary><h3>B. Riset Pengguna, Uji Ketergunaan (SUS), dan Kuesioner Kenyamanan</h3></summary>
<p><em>Mengumpulkan masukan objektif dan subjektif dari pekerja, pasien, atau siswa yang memakai alat.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengukur kemudahan pakai menggunakan System Usability Scale (SUS) pada aplikasi VR/AR (Billinghurst et al., 2015).</p>
<h4>Poin bahasan</h4>
<p>Observasi langsung tanpa banyak mengintervensi penguji; pelaksanaan kuesioner SUS 10 butir; pencatatan keluhan mata lelah atau pusing; wawancara singkat pasca-tugas.</p>
<h4>Definisi &amp; notasi</h4>
<p>SUS (System Usability Scale) adalah instrumen kuesioner standar 10 pertanyaan untuk menghasilkan skor kemudahan pakai aplikasi pada rentang 0 sampai 100 (skor &ge; 68 dianggap di atas rata-rata).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus SUS: jumlahkan skor kontribusi (ganjil: skor - 1; genap: 5 - skor), lalu kalikan totalnya dengan 2,5.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Seorang penguji memberikan total nilai kontribusi 30 dari 10 pertanyaan SUS. Maka skor SUS akhirnya adalah 30 x 2,5 = 75,0 (tergolong baik, di atas ambang 68). Latihan: Hitung skor SUS bila total kontribusi dari 10 pertanyaan adalah 26 dan tentukan apakah di atas ambang rata-rata 68.</p>
<h4>Batas Cakupan</h4>
<p>Kuesioner ketidaknyamanan fisik spesifik VR dibahas lebih lanjut pada Buku 33.</p>
<h4>Keterkaitan</h4>
<p>Mengevaluasi kesiapan antarmuka sebelum tahap penerapan penuh.</p>
<h4>Kesalahan umum</h4>
<p>Menguji aplikasi hanya pada tim pengembang sendiri yang sudah hafal lokasi seluruh tombol.</p>
</details>
<details open><summary><h3>C. Perhitungan Return on Investment (ROI) dan Total Cost of Ownership (TCO)</h3></summary>
<p><em>Menyusun kasus bisnis jujur yang mencakup seluruh biaya perangkat, konten, dan pemeliharaan.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung TCO 3 tahun dan ROI tahunan secara transparan bagi pengambil keputusan (Nee et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Komponen TCO: pembelian perangkat keras, pengembangan/lisensi konten, pelatihan staf, penggantian baterai/aksesori, serta dukungan IT; manfaat terukur: hemat waktu, hemat bahan, turun insiden, dan kenaikan penjualan.</p>
<h4>Definisi &amp; notasi</h4>
<p>ROI (Return on Investment) adalah persentase perbandingan antara keuntungan bersih yang dihasilkan sebuah proyek terhadap total biaya investasi yang dikeluarkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>ROI (%) = ((total_manfaat - total_biaya_TCO) / total_biaya_TCO) x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Proyek pelatihan industri memiliki TCO total 2 tahun sebesar Rp200.000.000 (perangkat Rp80 juta, konten Rp90 juta, operasional Rp30 juta). Manfaat penghematan bahan dan waktu selama 2 tahun mencapai Rp340.000.000. ROI = ((340 - 200) / 200) x 100% = +70,0%. Latihan: Hitung ROI bila TCO total Rp150.000.000 dan total manfaat terukur Rp210.000.000.</p>
<h4>Batas Cakupan</h4>
<p>Perkiraan manfaat tidak boleh membesar-besarkan penghematan yang sulit diverifikasi di laporan keuangan.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan angka penghematan dari Bab 2, 7, 9, 10, 11, 12, dan 15.</p>
<h4>Kesalahan umum</h4>
<p>Hanya memasukkan harga headset dalam anggaran awal tanpa menghitung biaya pembuatan konten 3D dan pemeliharaan tahunan.</p>
</details>
<details open><summary><h3>D. Menghindari Jebakan Pilot Purgatory (Proyek Berhenti di Tahap Demo)</h3></summary>
<p><em>Mengenali alasan utama mengapa pilot yang sukses secara teknis gagal diterapkan ke seluruh organisasi.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami penyebab organisasi berhenti pada tahap percontohan dan cara mengatasinya (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Ketiadaan sponsor eksekutif yang memiliki anggaran produksi; ketidaksesuaian dengan alur kerja IT/ERP yang sudah ada; beban perawatan perangkat di luar jam kerja; kurangnya rencana transisi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pilot Purgatory adalah kondisi ketika sebuah proyek inovasi berulang kali diperagakan dalam tahap uji coba terbatas namun tidak pernah diintegrasikan ke operasi harian.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Persentase konversi pilot ke produksi = proyek_aktif_operasional / total_pilot_dilaksanakan x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sebuah divisi menjalankan 8 pilot VR/AR dalam 2 tahun namun hanya 2 yang dipakai rutin setiap minggu (konversi 25,0%). Penyusunan syarat sponsor dan rencana TCO di awal mampu menaikkan rasio ini secara signifikan. Latihan: Hitung persentase konversi jika dari 10 proyek pilot, 4 berhasil beroperasi penuh.</p>
<h4>Batas Cakupan</h4>
<p>Faktor budaya organisasi sering kali lebih menentukan dibanding kecanggihan teknologi.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 17 ke manajemen perubahan pada Bab 19.A.</p>
<h4>Kesalahan umum</h4>
<p>Membuat demo menarik untuk pameran direksi tanpa memikirkan siapa yang akan merawat perangkat sesudahnya.</p>
</details>
<details open><summary><h3>E. Penulisan Laporan Dampak Pilot untuk Pengambil Keputusan</h3></summary>
<p><em>Menyajikan hasil uji dalam format ringkas berbasis data yang mudah dinilai pimpinan non-teknis.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyusun struktur laporan evaluasi pilot mencakup baseline, hasil, risiko, dan rekomendasi (Makransky &amp; Petersen, 2021).</p>
<h4>Poin bahasan</h4>
<p>Ringkasan 1 halaman berisi tabel sebelum-sesudah; bukti kuantitatif (waktu, galat, skor SUS); daftar kendala yang belum selesai; rencana biaya fase perluasan berikutnya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Decision Memo Pilot adalah dokumen evaluasi ringkas yang membandingkan pencapaian proyek terhadap kriteria go/no-go guna menentukan kelanjutan investasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Seluruh klaim perbaikan wajib menampilkan angka absolut dan persentase relatif beserta ukuran sampel (N).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Menyatakan 'Pelatihan lebih cepat 30% (turun dari 40 ke 28 menit, N=25 teknisi)' jauh lebih kredibel dibanding hanya menulis 'Teknisi merasa aplikasi sangat membantu'. Latihan: Ubah pernyataan 'Error turun drastis' menjadi kalimat terukur jika error turun dari 12 menjadi 3 kejadian pada sampel 30 uji.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menyembunyikan hasil negatif atau kegagalan perangkat selama periode pilot.</p>
<h4>Keterkaitan</h4>
<p>Menjadi panduan komunikasi sebelum tahap tata kelola penuh di Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Mengirim laporan 80 halaman penuh istilah grafis 3D kepada direktur keuangan yang hanya butuh bukti ROI dan risiko.</p>
</details>
</details>

<details open><summary><h2>Bab 18: Etika, Privasi Data Pasien, Keamanan Klinis, dan Regulasi</h2></summary>
<p><strong>Catatan:</strong> Membahas enam aspek kritis perlindungan pasien, data pribadi, regulasi alat kesehatan, dan tanggung jawab hukum.</p>
<details open><summary><h3>A. Keamanan Klinis dan Protokol Penghenti Darurat (Kill Switch)</h3></summary>
<p><em>Melindungi pasien dan pekerja dari mual, kepanikan, atau cedera fisik selama sesi VR/AR.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang mekanisme penghentian instan dan pemantauan fisik selama simulasi sensitif (Powers &amp; Emmelkamp, 2008).</p>
<h4>Poin bahasan</h4>
<p>Kewajiban pengawas langsung pada terapi fobia dan pasien lansia; tombol jeda atau gelap seketika (fade to black) di layar operator; pengecekan batas ruang kosong bebas benda tajam sebelum mulai.</p>
<h4>Definisi &amp; notasi</h4>
<p>Protokol Penghenti Darurat adalah prosedur teknis dan fisik untuk mengakhiri sesi VR/AR secara seketika dalam hitungan detik bila pengguna merasa tidak nyaman atau panik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Waktu respons penghentian darurat sistem &le; 1,0 detik sejak tombol diklik operator.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada sesi terapi ketinggian, pasien mengalami peningkatan kecemasan mendadak. Operator menekan tombol berhenti darurat yang menurunkan kecerahan layar secara halus dalam 0,4 detik sambil menyalakan panduan napas, mencegah kepanikan mendadak akibat layar hitam keras. Latihan: Jika waktu pemadaman instan terlalu mengejutkan (0,05 detik), hitung durasi transisi aman yang berada di antara 0,3 dan 1,0 detik (misal 0,5 detik).</p>
<h4>Batas Cakupan</h4>
<p>Bukan merupakan standar keselamatan elektrikal perangkat keras.</p>
<h4>Keterkaitan</h4>
<p>Melandasi seluruh aplikasi medis pada Bab 2 sampai 5.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan pengguna terapi duduk menghadap meja kaca tajam tanpa pengawas di ruangan.</p>
</details>
<details open><summary><h3>B. Privasi Data Pasien, De-Identifikasi DICOM, dan Minimisasi Data</h3></summary>
<p><em>Mencegah kebocoran identitas medis, rekaman wajah, maupun biometrik mata pengguna.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami kewajiban penghapusan metadata identitas sebelum mengolah citra medis ke 3D/AR (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Pembersihan tag DICOM (nama, nomor rekam medis, tanggal lahir, lokasi RS); prinsip hanya menyimpan data yang benar-benar dibutuhkan untuk layanan; enkripsi saat disimpan (at rest) dan dikirim (in transit).</p>
<h4>Definisi &amp; notasi</h4>
<p>De-Identifikasi Data Medis adalah proses penghapusan seluruh penanda identitas pribadi dari citra atau catatan klinis sehingga tidak dapat ditautkan kembali ke pasien tertentu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Skor kepatuhan de-identifikasi wajib 100% dari seluruh tag identitas pasien sebelum berkas keluar dari jaringan rumah sakit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Satu berkas DICOM mentah memuat 18 tag identitas pribadi. Skrip anonimisasi menghapus seluruh 18 tag tersebut dan menggantinya dengan kode acak proyek (misal KASUS_014), sehingga kepatuhan mencapai 18/18 = 100%. Latihan: Berapa sisa tag identitas yang masih berisiko bila dari 20 tag sensitif baru 17 yang dihapus?</p>
<h4>Batas Cakupan</h4>
<p>Bukan merupakan nasihat hukum resmi terkait kepatuhan UU PDP atau HIPAA.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi privasi kamera ritel pada Bab 14.E.</p>
<h4>Kesalahan umum</h4>
<p>Mengirim berkas DICOM mentah pasien ke layanan konversi 3D publik gratis di internet.</p>
</details>
<details open><summary><h3>C. Klasifikasi Perangkat Lunak Medis (SaMD) dan Izin Edar</h3></summary>
<p><em>Membedakan aplikasi edukasi anatomi biasa dari sistem AR navigasi bedah yang wajib berizin edar.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami prinsip dasar regulasi Software as a Medical Device (SaMD) untuk produk kesehatan (Seymour et al., 2002).</p>
<h4>Poin bahasan</h4>
<p>Perbedaan tujuan penggunaan (intended use): edukasi/pelatihan umum versus diagnosis/panduan tindakan langsung pada pasien; kewajiban uji validasi klinis dan manajemen mutu untuk perangkat berisiko sedang/tinggi.</p>
<h4>Definisi &amp; notasi</h4>
<p>SaMD (Software as a Medical Device) adalah perangkat lunak yang dirancang untuk tujuan medis seperti diagnosis, pemantauan, atau panduan tindakan langsung tanpa menjadi bagian perangkat keras fisik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tingkat beban regulasi berbanding lurus dengan tingkat keparahan risiko klinis bila terjadi galat tampilan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Aplikasi kuis anatomi mahasiswa memiliki risiko rendah dan tidak memerlukan izin edar alat diagnostik. Sebaliknya, sistem AR yang memandu pengeboran tulang belakang memiliki risiko tinggi sehingga wajib melalui uji klinis dan persetujuan regulator kesehatan sebelum digunakan pada pasien. Latihan: Kelompokkan tiga aplikasi berikut ke kategori edukasi non-SaMD atau kandidat SaMD: (1) atlas tulang 3D kampus, (2) penentu batas potong tumor saat operasi, (3) poster AR cara cuci tangan.</p>
<h4>Batas Cakupan</h4>
<p>Aturan perizinan rinci wajib dikonsultasikan langsung dengan tenaga ahli regulasi alat kesehatan setempat.</p>
<h4>Keterkaitan</h4>
<p>Menjaga kepatuhan hukum aplikasi navigasi pada Bab 3.B.</p>
<h4>Kesalahan umum</h4>
<p>Memasarkan aplikasi AR penelitian yang belum tervalidasi seolah-olah sudah layak menggantikan perangkat navigasi bedah resmi.</p>
</details>
<details open><summary><h3>D. Hak Kekayaan Intelektual Aset CAD dan Kontrak Vendor</h3></summary>
<p><em>Menjelaskan siapa pemilik model 3D, kode sumber, dan data pelatihan sesudah proyek selesai.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengenali klausul kepemilikan aset yang perlu disepakati saat menyewa studio VR/AR eksternal (Nee et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Pemisahan hak atas kerangka dasar vendor dengan hak milik model mesin/produk perusahaan; larangan vendor memamerkan data pabrik rahasia pada portofolio publik tanpa izin; format serah terima aset terbuka (misalnya glTF/FBX).</p>
<h4>Definisi &amp; notasi</h4>
<p>Vendor Lock-In adalah ketergantungan penuh suatu organisasi pada satu penyedia jasa akibat format aset tertutup atau ketiadaan penyerahan berkas sumber proyek.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kesiapan kemandirian aset = jumlah_aset_format_terbuka / total_aset_proyek x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Perusahaan menyewa studio untuk membuat 20 modul AR pabrik. Menuntut penyerahan 20 berkas sumber glTF/Blender terbuka memberi kesiapan kemandirian 100% apabila di masa depan pemeliharaan berpindah ke tim internal. Latihan: Hitung persentase kemandirian aset jika dari 25 model yang dibayar perusahaan, baru 15 model diserahkan dalam format terbuka.</p>
<h4>Batas Cakupan</h4>
<p>Bukan merupakan pengganti peninjauan kontrak oleh bagian hukum perusahaan.</p>
<h4>Keterkaitan</h4>
<p>Sejalan dengan tata kelola aset museum pada Bab 8.E.</p>
<h4>Kesalahan umum</h4>
<p>Membayar mahal proyek pelatihan industri namun hanya menerima berkas terkompilasi tanpa berkas sumber 3D.</p>
</details>
<details open><summary><h3>E. Transparansi Informasi, Persetujuan Eksplisit, dan Pencegahan Bias</h3></summary>
<p><em>Memastikan pengguna memahami batasan akurasi sistem serta diperlakukan adil lintas demografi.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan pernyataan batas kemampuan (disclaimer) yang jujur dan pengujian lintas kelompok pengguna (Billinghurst et al., 2015).</p>
<h4>Poin bahasan</h4>
<p>Uji coba AR wajah/kosmetik pada beragam warna kulit; uji ergonomi headset bagi pengguna berkacamata atau berhijab; kejelasan informasi ketika simulasi menyederhanakan fisika nyata.</p>
<h4>Definisi &amp; notasi</h4>
<p>Uji Inklusivitas Demografis adalah evaluasi performa sistem VR/AR lintas perbedaan usia, gender, warna kulit, tinggi badan, dan kebiasaan mengenakan kacamata atau penutup kepala.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selisih tingkat keberhasilan pelacakan antar-kelompok pengguna harus dijaga minimal (&le; 5 poin persentase).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada uji awal VTO kacamata, pelacakan wajah berhasil 98% pada ruang terang tetapi turun ke 82% pada ruang redup untuk kelompok pengguna tertentu (selisih 16 poin). Penyesuaian kompensasi eksposur memangkas selisih menjadi 4 poin. Latihan: Tentukan apakah selisih keberhasilan 96% dibanding 88% masih melampaui ambang batas &le; 5 poin persentase.</p>
<h4>Batas Cakupan</h4>
<p>Evaluasi bias harus diperbarui secara berkala setiap kali pembaruan perangkat lunak dirilis.</p>
<h4>Keterkaitan</h4>
<p>Memperkuat kualitas layanan publik dan ritel pada Bab 14 dan Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Menguji aplikasi hanya pada sekelompok penguji muda berkulit serupa tanpa melibatkan variasi pengguna akhir nyata.</p>
</details>
<details open><summary><h3>F. Keamanan Data Spasial Rumah dan Lingkungan Kerja</h3></summary>
<p><em>Melindungi pemetaan kamar pribadi atau denah pabrik dari penyimpanan tidak semestinya.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami risiko kebocoran data geometri ruang (mesh ruangan/point cloud) dan prinsip penyimpanan lokal (Azuma, 1997).</p>
<h4>Poin bahasan</h4>
<p>Alasan peta ruang rumah pembeli atau area keamanan pabrik bersifat sensitif; penghapusan otomatis peta spasial sementara ketika sesi berakhir; penonaktifan sinkronisasi cloud bila tidak disetujui pengguna.</p>
<h4>Definisi &amp; notasi</h4>
<p>Data Spasial Sensitif adalah representasi tiga dimensi lingkungan fisik nyata seperti denah dalam rumah pribadi atau tata letak ruang brankas/server pabrik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Durasi retensi peta spasial sementara pada aplikasi pratinjau ritel = 0 menit pasca-sesi selesai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Aplikasi pratinjau furnitur memproses titik lantai di RAM perangkat selama 5 menit pemakaian lalu menghapusnya seketika saat tab ditutup (retensi cloud 0 byte). Latihan: Jika aplikasi industri memiliki 40 sesi survei per minggu dan menyimpan rata-rata 8 MB point cloud per sesi tanpa izin hapus, berapa MB data menumpuk dalam 4 minggu?</p>
<h4>Batas Cakupan</h4>
<p>Perlu disesuaikan dengan kebijakan klasifikasi dokumen rahasia masing-masing organisasi.</p>
<h4>Keterkaitan</h4>
<p>Menutup pembahasan etika dan regulasi sebelum masuk ke tata kelola operasional pada Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Mengunggah peta lengkap interior rumah pelanggan ke server pusat hanya untuk keperluan analitik umum.</p>
</details>
</details>

<details open><summary><h2>Bab 19: Manajemen Perubahan, Tata Kelola Konten, dan Pemeliharaan Armada Perangkat</h2></summary>
<p><strong>Catatan:</strong> Menguraikan enam langkah agar adopsi VR/AR bertahan bertahun-tahun pasca-peluncuran.</p>
<details open><summary><h3>A. Strategi Manajemen Perubahan dan Penerimaan Karyawan</h3></summary>
<p><em>Mengatasi kekhawatiran pekerja senior bahwa teknologi baru akan menggantikan peran mereka.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu melibatkan pengguna akhir sejak awal untuk meningkatkan rasa memiliki terhadap proyek (Nee et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Menjadikan teknisi atau guru senior sebagai peninjau skenario (champion); komunikasi tegas bahwa VR/AR adalah alat bantu peningkatan kompetensi bukan pengurang tenaga kerja; penyediaan jam belajar berbayar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Change Champion adalah perwakilan pengguna akhir yang dilatih lebih awal dan berperan mendampingi rekan sejawatnya saat beradaptasi dengan alur kerja baru.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio ideal pendamping internal: 1 champion untuk setiap 10 sampai 15 pengguna aktif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pabrik dengan 90 operator menunjuk 6 Change Champion (1 per 15 operator) dari tiap regu kerja untuk memandu transisi pelatihan AR. Latihan: Berapa minimal Change Champion yang dibutuhkan untuk mendampingi 120 karyawan bila rasionya 1 per 12 karyawan?</p>
<h4>Batas Cakupan</h4>
<p>Faktor insentif manajemen berada di ranah kebijakan sumber daya manusia masing-masing instansi.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan solusi Pilot Purgatory dari Bab 17.D ke implementasi jangka panjang.</p>
<h4>Kesalahan umum</h4>
<p>Mengumumkan kewajiban pemakaian headset secara mendadak tanpa pelatihan dan tanpa menjelaskan manfaat bagi pekerja.</p>
</details>
<details open><summary><h3>B. Tata Kelola Pembaruan Konten dan Sinkronisasi SOP</h3></summary>
<p><em>Mencegah modul pelatihan AR/VR menjadi usang ketika prosedur mesin atau kurikulum berubah.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyusun alur kendali versi (versioning) konten 3D selaras dengan dokumen standar operasi resmi (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Penautan nomor versi modul VR/AR dengan nomor revisi SOP pabrik atau kurikulum sekolah; peninjauan berkala setiap 6 bulan; arsitektur konten terpisah dari kode program agar revisi teks cepat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Content Drift adalah ketidaksesuaian antara langkah kerja di dalam simulasi VR/AR dengan prosedur resmi terbaru yang berlaku di lapangan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tingkat keselarasan konten = modul_sesuai_SOP_terbaru / total_modul_aktif x 100% (target 100%).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dari 25 modul pelatihan pabrik, 3 modul masih memakai SOP lama akibat pergantian tipe katup bulan lalu (keselarasan 88,0%). Ketiga modul wajib diberi penanda nonaktif sementara sampai revisi selesai. Latihan: Hitung persentase keselarasan jika 27 dari 30 modul sudah mengikuti edisi kurikulum terbaru.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas sistem manajemen konten (CMS) proprietary vendor tertentu.</p>
<h4>Keterkaitan</h4>
<p>Menjaga akurasi keselamatan prosedur K3 pada Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah tata letak sakelar di pabrik nyata namun membiarkan aplikasi pelatihan menampilkan lokasi sakelar lama.</p>
</details>
<details open><summary><h3>C. Manajemen Armada Perangkat (MDM), Pengisian Daya, dan Sanitasi</h3></summary>
<p><em>Mengelola puluhan headset agar selalu bersih, terisi penuh, dan menjalankan versi aplikasi seragam.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan Mobile Device Management (MDM) serta protokol kebersihan untuk penggunaan bersama (Billinghurst et al., 2015).</p>
<h4>Poin bahasan</h4>
<p>Pembaruan aplikasi massal dari satu dasbor jarak jauh (kiosk mode); penggunaan bantalan wajah kulit sintetis mudah dilap atau penutup sekali pakai; lemari pengisian daya berventilasi; pelacakan nomor seri.</p>
<h4>Definisi &amp; notasi</h4>
<p>MDM (Mobile Device Management) adalah perangkat lunak pengelola pusat untuk mengonfigurasi, memantau baterai, mengunci mode aplikasi, dan memperbarui puluhan headset secara serentak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Waktu pergantian higienis antar-peserta = waktu_lap_antiseptik + waktu_cek_baterai (umumnya 1 sampai 2 menit).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Menggunakan lemari pengisi daya terpadu untuk 20 headset memangkas waktu pengecekan manual tiap pagi dari 40 menit menjadi 5 menit (hemat 35 menit/hari atau 87,5%). Latihan: Hitung penghematan jam kerja per bulan (22 hari kerja) jika pengecekan harian dipangkas dari 30 menit menjadi 6 menit.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas garansi resmi masing-masing merek perangkat keras.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi perhitungan ketersediaan armada pada Bab 1.D.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan headset dipakai bergantian oleh puluhan siswa tanpa bantalan wajah yang dapat dibersihkan.</p>
</details>
<details open><summary><h3>D. Perencanaan Anggaran Penggantian Perangkat dan Siklus Hidup</h3></summary>
<p><em>Menyiapkan dana penyusutan realistis agar program tidak mati ketika perangkat generasi awal menua.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami siklus hidup rata-rata perangkat keras VR/AR (3 sampai 4 tahun) dan perencanaan anggaran tahunan (Nee et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Penyusutan nilai perangkat keras dan cadangan suku cadang (baterai, tali kepala, pengendali); pencatatan tingkat kerusakan tahunan; strategi penggantian bertahap (rolling refresh).</p>
<h4>Definisi &amp; notasi</h4>
<p>Rolling Refresh adalah strategi mengganti sebagian kecil perangkat lama setiap tahun secara terjadwal alih-alih membeli ulang seluruh armada sekaligus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Biaya cadangan penggantian tahunan = total_nilai_armada / umur_pakai_ekonomis_tahun.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Armada 24 headset senilai Rp192.000.000 dengan umur pakai 4 tahun membutuhkan cadangan penyusutan Rp48.000.000/tahun (atau mengganti 6 unit per tahun secara bertahap). Latihan: Hitung dana cadangan tahunan bila armada 30 unit senilai Rp210.000.000 memiliki umur pakai 3 tahun.</p>
<h4>Batas Cakupan</h4>
<p>Perkembangan harga perangkat keras baru dapat mempercepat atau memperlambat siklus penggantian.</p>
<h4>Keterkaitan</h4>
<p>Mendukung keakuratan TCO pada Bab 17.C.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pembelian headset sebagai investasi satu kali untuk selamanya tanpa dana cadangan kerusakan.</p>
</details>
<details open><summary><h3>E. Dukungan Teknis Harian (Helpdesk) dan Panduan Pemecahan Masalah Cepat</h3></summary>
<p><em>Menyelesaikan kendala ringan seperti pelacakan kabur atau suara hilang dalam waktu singkat.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyusun panduan pemecahan masalah 1 halaman bagi staf nonteknis di sekolah atau pabrik (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Lima langkah cek awal (lensa bersih, cahaya ruang cukup, baterai &gt; 20%, ruang lantai terbebas hambatan, restart cepat); jalur eskalasi tingkat 1 (lokal) ke tingkat 2 (vendor/IT pusat).</p>
<h4>Definisi &amp; notasi</h4>
<p>First-Contact Resolution (FCR) adalah persentase gangguan perangkat yang berhasil diselesaikan langsung oleh tim lokal pada laporan pertama tanpa dikirim ke pusat servis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>FCR = gangguan_tuntas_lokal / total_tiket_gangguan x 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Setelah menempelkan kartu panduan 5 langkah di rak penyimpanan, dari 40 laporan kendala teknis bulan lalu sebanyak 32 kasus langsung selesai di tempat (FCR 80,0%). Latihan: Hitung nilai FCR bila 27 dari 36 tiket gangguan berhasil diselesaikan di tingkat lokal.</p>
<h4>Batas Cakupan</h4>
<p>Perbaikan pembongkaran komponen elektronik internal wajib dilakukan pusat servis resmi.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi kesiapan guru dan fasilitator di Bab 9.E.</p>
<h4>Kesalahan umum</h4>
<p>Menulis buku panduan perbaikan teknis ratusan halaman yang tidak sempat dibaca staf saat kelas sudah dimulai.</p>
</details>
<details open><summary><h3>F. Aksesibilitas Inklusif di Lingkungan Kerja dan Pendidikan</h3></summary>
<p><em>Memastikan program VR/AR dapat diikuti oleh karyawan atau siswa dengan keterbatasan fisik tertentu.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyediakan opsi duduk, takarir teks, kontras warna aman, dan alternatif desktop 2D (Makransky &amp; Petersen, 2021).</p>
<h4>Poin bahasan</h4>
<p>Dukungan penuh mode duduk bagi pengguna kursi roda; penyesuaian tinggi mata virtual; penyediaan transkrip teks bagi peserta gangguan pendengaran; alternatif modul layar biasa bagi peserta pusing berat di VR.</p>
<h4>Definisi &amp; notasi</h4>
<p>Universal Design for Learning/Work adalah perancangan sistem pelatihan sejak awal agar dapat dimanfaatkan secara setara oleh sebanyak mungkin profil pengguna tanpa modifikasi rumit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio akses setara = total_pengguna_terlayani / total_populasi_target x 100% (target 100%).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dari 100 peserta pelatihan kantor, 4 orang mengalami mabuk gerak di VR dan 2 orang menggunakan alat bantu dengar. Menyediakan alternatif desktop 2D dan takarir teks membuat seluruh 100 peserta tetap tuntas belajar (akses setara 100%). Latihan: Hitung persentase peserta yang terhambat tanpa alternatif bila 6 dari 80 karyawan tidak dapat mengenakan headset.</p>
<h4>Batas Cakupan</h4>
<p>Bukan merupakan standar sertifikasi legal disabilitas.</p>
<h4>Keterkaitan</h4>
<p>Menyelaraskan kembali aspek keadilan akses pada Bab 18.E.</p>
<h4>Kesalahan umum</h4>
<p>Menjadikan kelulusan wajib hanya dapat diperoleh melalui headset VR tanpa opsi jalur akses alternatif.</p>
</details>
</details>

<details open><summary><h2>Bab 20: Strategi Skalabilitas Multi-Domain dan Referensi Primer Terverifikasi</h2></summary>
<p><strong>Catatan:</strong> Menutup buku dengan panduan memperluas keberhasilan satu proyek ke seluruh organisasi beserta daftar pustaka terverifikasi.</p>
<details open><summary><h3>A. Arsitektur Pustaka Aset dan Komponen Dapat Dipakai Ulang</h3></summary>
<p><em>Menghemat biaya pengembangan modul kedua dan seterusnya dengan memakai ulang aset dasar.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami cara membangun pustaka komponen (asset library) lintas proyek medis, edukasi, dan industri (Nee et al., 2012).</p>
<h4>Poin bahasan</h4>
<p>Standarisasi model alat ukur, tombol UI, dan sistem petunjuk suara yang dapat dipakai ulang; pemisahan aset mesin dari logika simulasi; penurunan biaya pembuatan modul lanjutan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Reusable XR Library adalah kumpulan model 3D, skrip interaksi, dan templat penilaian teruji yang dapat dirakit ulang untuk membangun modul pelatihan baru lebih cepat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penghematan biaya modul ke-N = biaya_modul_awal x faktor_pakai_ulang (umumnya 30 sampai 50% lebih murah).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pembuatan modul pelatihan mesin pertama memakan biaya Rp100.000.000. Berkat pustaka komponen dan antarmuka yang dipakai ulang, modul mesin kedua hingga keempat hanya memakan Rp55.000.000 per modul (hemat Rp45.000.000/modul atau 45,0%). Latihan: Hitung total biaya untuk 4 modul apabila modul ke-1 Rp80.000.000 dan modul ke-2 sampai ke-4 hemat 40% per modul.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas struktur arsitektur kode mesin grafis tertentu.</p>
<h4>Keterkaitan</h4>
<p>Memperbaiki nilai ROI jangka panjang pada Bab 17.C.</p>
<h4>Kesalahan umum</h4>
<p>Membuat ulang tombol, pencahayaan, dan logika evaluasi dari nol setiap kali proyek departemen baru dimulai.</p>
</details>
<details open><summary><h3>B. Model Kemitraan: Tim Internal, Studio Eksternal, dan Kampus</h3></summary>
<p><em>Memilih kombinasi paling sehat antara membeli produk jadi, menyewa studio, atau membangun internal.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menilai opsi Buy, Partner, atau Build berdasarkan frekuensi kebutuhan inovasi (Billinghurst et al., 2015).</p>
<h4>Poin bahasan</h4>
<p>Opsi Buy untuk kebutuhan umum (terapi standar, simulasi APAR dasar); Partner untuk proyek khusus berskala besar; Build internal bila VR/AR menjadi keunggulan inti organisasi; kolaborasi riset bersama universitas lokal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Model Buy-Partner-Build adalah kerangka pengambilan keputusan sumber daya pengembangan perangkat lunak berdasarkan kecepatan waktu, keunikan kebutuhan, dan biaya pemeliharaan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Indeks kesesuaian sumber daya = 0,4 x keunikan_konten + 0,3 x anggaran_tersedia + 0,3 x urgensi_waktu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk simulasi APAR umum yang tidak unik (keunikan 2/10), membeli lisensi jadi (Buy) jauh lebih hemat waktu (2 minggu) dibanding membangun sendiri selama 4 bulan. Latihan: Tentukan opsi terbaik (Buy atau Build) untuk pelatihan mesin khusus rahasia pabrik yang memiliki keunikan konten 10/10 dan dipakai rutin oleh 500 karyawan.</p>
<h4>Batas Cakupan</h4>
<p>Pertimbangan pengadaan pemerintah dapat memiliki aturan tender tambahan.</p>
<h4>Keterkaitan</h4>
<p>Selaras dengan klausul kontrak vendor di Bab 18.D.</p>
<h4>Kesalahan umum</h4>
<p>Memaksakan membentuk tim pengembang internal penuh hanya untuk satu modul pameran tahunan berdurasi 3 hari.</p>
</details>
<details open><summary><h3>C. Roadmap Penerapan Bertahap 12 Bulan Lintas Unit</h3></summary>
<p><em>Menyusun peta jalan realistis mulai dari studi kebutuhan, pilot, evaluasi, hingga perluasan.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membagi implementasi menjadi empat kuartal dengan pencapaian terukur (Schmalstieg &amp; Höllerer, 2016).</p>
<h4>Poin bahasan</h4>
<p>Kuartal 1: seleksi masalah prioritas dan pengukuran baseline; Kuartal 2: pembangunan dan uji pilot terbatas; Kuartal 3: evaluasi ROI, SUS, dan revisi; Kuartal 4: peluncuran operasional dan pelatihan champion.</p>
<h4>Definisi &amp; notasi</h4>
<p>Roadmap Bertahap adalah jadwal kerja terstruktur dengan tonggak keputusan (milestone) di setiap kuartal untuk mengendalikan risiko anggaran dan adopsi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Target kesiapan rilis akhir tahun hanya tercapai jika minimal 100% syarat keselamatan dan &ge; 80% target bisnis pilot terpenuhi pada Kuartal 3.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Organisasi menetapkan 12 tonggak kerja sepanjang 4 kuartal (3 per kuartal). Bila di akhir Kuartal 2 telah tuntas 6 tonggak (50,0%) sesuai jadwal, proyek dinyatakan tepat jalur (on track). Latihan: Hitung persentase kemajuan roadmap bila 9 dari 12 tonggak telah selesai.</p>
<h4>Batas Cakupan</h4>
<p>Durasi dapat menyesuaikan skala birokrasi rumah sakit, universitas, atau pabrik.</p>
<h4>Keterkaitan</h4>
<p>Mengintegrasikan seluruh kerangka Bab 17 sampai Bab 19.</p>
<h4>Kesalahan umum</h4>
<p>Langsung melompat ke pengadaan massal ratusan perangkat di bulan pertama sebelum ada bukti pilot.</p>
</details>
<details open><summary><h3>D. Sinergi AI Generatif, Sensor Murah, dan Masa Depan Aplikasi Terapan</h3></summary>
<p><em>Meninjau secara realistis tren percepatan pembuatan aset 3D dan asisten percakapan adaptif.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memahami peluang dan batasan teknologi pendukung masa depan tanpa terbawa sensasi pasar (Makransky &amp; Petersen, 2021).</p>
<h4>Poin bahasan</h4>
<p>Pemanfaatan AI untuk membantu pembuatan skenario teks percakapan pasien/pelatihan; penurunan biaya perangkat keras VR/AR mandiri tiap generasi; tetap mengutamakan verifikasi manusia ahli pada konten medis dan K3.</p>
<h4>Definisi &amp; notasi</h4>
<p>Human-in-the-Loop Verification adalah kewajiban pemeriksaan hasil buatan AI oleh pakar domain manusia sebelum dipakai dalam pelatihan berisiko tinggi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tingkat kesalahan kritis yang lolos ke pengguna akhir pada materi medis dan K3 harus tetap 0%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Alat bantu AI memangkas waktu penulisan draf 20 dialog kasus pasien virtual dari 10 jam menjadi 2 jam (hemat 80%), namun dokter pengampu tetap meluangkan 3 jam untuk verifikasi medis (total 5 jam, hemat bersih 50,0%). Latihan: Hitung penghematan waktu bersih jika draf awal 12 jam dipangkas AI menjadi 3 jam lalu diperiksa ahli selama 3 jam.</p>
<h4>Batas Cakupan</h4>
<p>Aspek metaverse, mata uang kripto, dan NFT dibahas terpisah pada Buku 37.</p>
<h4>Keterkaitan</h4>
<p>Menutup pembahasan Buku 36 sebelum menjembatani ke lanskap ekosistem lebih luas di Buku 37.</p>
<h4>Kesalahan umum</h4>
<p>Menerbitkan simulasi medis hasil buatan AI secara otomatis tanpa ditinjau oleh dokter atau ahli keselamatan.</p>
</details>
<details open><summary><h3>E. Daftar Pustaka dan Referensi Primer Terverifikasi Buku 36</h3></summary>
<p><em>Menghimpun delapan rujukan utama dari jurnal peer-reviewed dan buku teks terverifikasi yang dikutip di seluruh bab.</em></p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memperoleh sumber akademik primer lengkap dengan DOI dan ISBN untuk pendalaman lanjutan (Milgram &amp; Kishino, 1994).</p>
<h4>Poin bahasan</h4>
<p>1. Milgram, P., &amp; Kishino, F. (1994), A Taxonomy of Mixed Reality Visual Displays, IEICE Trans. Inf. Syst., E77-D(12), 1321-1329. 2. Azuma, R. T. (1997), A Survey of Augmented Reality, Presence: Teleoperators and Virtual Environments, 6(4), 355-385, DOI 10.1162/pres.1997.6.4.355. 3. Seymour, N. E., Gallagher, A. G., Roman, S. A., et al. (2002), Virtual Reality Training Improves Operating Room Performance: Results of a Randomized, Double-Blinded Study, Annals of Surgery, 236(4), 458-464, DOI 10.1097/00000658-200210000-00008. 4. Powers, M. B., &amp; Emmelkamp, P. M. (2008), Virtual Reality Exposure Therapy for Anxiety Disorders: A Meta-Analysis, Journal of Anxiety Disorders, 22(3), 561-569, DOI 10.1016/j.janxdis.2007.04.006. 5. Nee, A. Y. C., Ong, S. K., Chryssolouris, G., &amp; Mourtzis, D. (2012), Augmented Reality Applications in Design and Manufacturing, CIRP Annals, 61(2), 657-679, DOI 10.1016/j.cirp.2012.05.010. 6. Billinghurst, M., Clark, A., &amp; Lee, G. (2015), A Survey of Augmented Reality, Foundations and Trends in Human-Computer Interaction, 8(2-3), 73-272, DOI 10.1561/1100000049. 7. Schmalstieg, D., &amp; Höllerer, T. (2016), Augmented Reality: Principles and Practice, Addison-Wesley, ISBN 978-0-321-88357-5. 8. Makransky, G., &amp; Petersen, G. B. (2021), The Cognitive Affective Model of Immersive Learning (CAMIL), Educational Psychology Review, 33, 937-958, DOI 10.1007/s10648-020-09586-2.</p>
<h4>Definisi &amp; notasi</h4>
<p>Referensi Primer adalah artikel jurnal ilmiah ber-DOI dan buku teks akademik ber-ISBN yang telah melalui tinjauan sejawat dan diverifikasi keberadaannya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rasio sumber primer terverifikasi = 8 / 8 = 100% dari daftar pustaka yang dirujuk di buku ini.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Seluruh 102 subbab dalam buku ini menyertakan minimal satu kutipan sumber primer pada bagian Tujuan (rasio cakupan 102 / 102 = 100%). Latihan: Jika sebuah naskah lanjutan berisi 120 subbab dan ditargetkan mengutip minimal 1 sumber primer tiap 12 subbab, berapa minimal referensi unik yang harus disiapkan?</p>
<h4>Batas Cakupan</h4>
<p>Perkembangan regulasi alat kesehatan dan standar pendidikan terbaru wajib diperiksa langsung pada sumber resmi.</p>
<h4>Keterkaitan</h4>
<p>Menjadi acuan verifikasi faktual untuk seluruh Bab 1 hingga Bab 20.</p>
<h4>Kesalahan umum</h4>
<p>Mengutip statistik adopsi pasar dari infografis promosi tanpa menyebutkan tahun, metode, atau sumber akademik aslinya.</p>
</details>
</details>

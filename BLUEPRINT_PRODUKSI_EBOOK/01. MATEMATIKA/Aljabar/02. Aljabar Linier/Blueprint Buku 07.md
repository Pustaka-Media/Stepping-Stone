# Sistem Persamaan Linear: Eliminasi Gauss, Ruang Solusi, dan Konsistensi

## Daftar Bab Buku 07

<details>
<summary><strong>Bab 1: Persamaan linear dan himpunan solusi</strong></summary>

**Catatan:** Menetapkan objek SPL, ukuran data, dan kriteria pemenuhan serentak sebelum eliminasi.

<details>
<summary><strong>A. Linearitas terhadap variabel yang dicari</strong></summary>

**Catatan:** Kata linear selalu dibaca relatif terhadap daftar besaran yang sedang dicari, bukan tampilan huruf semata.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan persamaan linear dari persamaan nonlinear.
- **Poin bahasan:** koefisien tetap; pangkat satu; produk variabel bukan linear.
- **Definisi & notasi:** a₁x₁ + … + aₙxₙ = b dengan aᵢ dan b skalar tetap.
- **Rumus & prosedur:** tentukan variabel → periksa setiap kemunculan → klasifikasikan.
- **Contoh & latihan:** bedakan 2x − 3y = 5, xy = 1, dan x² + y = 0; ax + y = 1 linear terhadap x,y jika a tetap.
- **Batas & asumsi:** Bekerja atas ℝ; koefisien boleh nol; parameter bukan variabel yang sedang diselesaikan.
- **Keterkaitan:** Perbedaan parameter dan variabel dipakai kembali saat klasifikasi koefisien berparameter pada Bab 12.

</details>

<details>
<summary><strong>B. Urutan variabel dan koefisien nol</strong></summary>

**Catatan:** Kesalahan penempatan satu nol akan mengubah sistem sebelum metode eliminasi sempat dijalankan.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun koefisien tanpa mengubah urutan variabel.
- **Poin bahasan:** suku absen; pengurutan x₁,…,xₙ; ruas kanan.
- **Definisi & notasi:** aᵢⱼ adalah koefisien variabel xⱼ pada persamaan ke-i.
- **Rumus & prosedur:** pilih urutan tetap → pindahkan konstanta → tulis nol pada suku absen.
- **Contoh & latihan:** ubah y + 2x = 5 dan x − z = 1 ke urutan x,y,z: (2,1,0;5), (1,0,−1;1).
- **Batas & asumsi:** Pengurutan hanya notasi; tidak menukar nilai variabel secara diam-diam.
- **Keterkaitan:** Urutan koordinat ini menjadi acuan kolom matriks diperbesar pada Bab 4 dan pembacaan jawaban Bab 6D.

</details>

<details>
<summary><strong>C. Solusi sebagai tupel serentak</strong></summary>

**Catatan:** Pemeriksaan kandidat harus berjalan sampai persamaan terakhir meskipun persamaan awal sudah cocok.

**Brief:**
- **Tujuan:** Pembaca mampu memverifikasi tupel terhadap seluruh persamaan.
- **Poin bahasan:** urutan komponen; satu persamaan tidak cukup; penolakan kandidat.
- **Definisi & notasi:** S = {x ∈ ℝⁿ : setiap persamaan terpenuhi}.
- **Rumus & prosedur:** substitusi komponen berurutan → hitung setiap ruas → terima hanya bila semua benar.
- **Contoh & latihan:** uji (2,1) dan (1,2) pada x+y=3, 2x−y=3; hanya (2,1) lolos.
- **Batas & asumsi:** Satu kandidat sah belum membuktikan keunikan atau kelengkapan.
- **Keterkaitan:** Substitusi digunakan sebagai pemeriksa independen bagi keluaran eliminasi Bab 5 dan audit Bab 18F.

</details>

<details>
<summary><strong>D. Konsisten dan tidak konsisten</strong></summary>

**Catatan:** Keberadaan satu saksi cukup untuk konsistensi, tetapi klaim ketidakadaan memerlukan alasan yang menutup semua kandidat.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan keberadaan solusi dari cara menghitungnya.
- **Poin bahasan:** minimal satu solusi; kontradiksi; sistem ekuivalen.
- **Definisi & notasi:** konsisten berarti S ≠ ∅; tidak konsisten berarti S = ∅.
- **Rumus & prosedur:** bandingkan syarat yang harus dipenuhi → identifikasi kontradiksi atau tunjukkan saksi.
- **Contoh & latihan:** x+y=2, x+y=3 tidak konsisten; x+y=2, 2x+2y=4 konsisten.
- **Batas & asumsi:** Tak hingga solusi berbeda dari tidak ada solusi; bukti klasifikasi umum menunggu eliminasi.
- **Keterkaitan:** Bahasa eksistensi ini diterjemahkan menjadi baris kontradiksi pada Bab 4E dan kriteria rank Bab 10B.

</details>

<details>
<summary><strong>E. Jumlah persamaan bukan jumlah kendala bebas</strong></summary>

**Catatan:** Dua soal berukuran sama sengaja dipasangkan agar pembaca mencari isi kendala, bukan menghitung baris.

**Brief:**
- **Tujuan:** Pembaca mampu menyangkal penentuan jumlah solusi hanya dari m dan n.
- **Poin bahasan:** redundansi; persamaan bertentangan; jumlah variabel.
- **Definisi & notasi:** m menyatakan banyak persamaan, n banyak variabel.
- **Rumus & prosedur:** buat dua sistem dengan ukuran sama tetapi solusi berbeda → bandingkan kendalanya.
- **Contoh & latihan:** bandingkan x+y=2, 2x+2y=4 dengan x+y=2, 2x+2y=5.
- **Batas & asumsi:** Ukuran m×n tidak cukup menentukan rank atau konsistensi.
- **Keterkaitan:** Redundansi mendapat gambaran geometris pada Bab 2D dan ukuran aljabarnya pada Bab 10A.

</details>

</details>

<details>
<summary><strong>Bab 2: Geometri sistem dua dan tiga variabel</strong></summary>

**Catatan:** Menafsirkan solusi sebagai irisan agar keluaran eliminasi memiliki makna, tanpa menjadikan gambar sebagai bukti tunggal.

<details>
<summary><strong>A. Garis berpotongan dan titik solusi</strong></summary>

**Catatan:** Ilustrasi titik potong membantu memaknai solusi, bukan menggantikan pemeriksaan koordinat eksak.

**Brief:**
- **Tujuan:** Pembaca mampu menghubungkan solusi unik dengan perpotongan dua garis.
- **Poin bahasan:** arah garis; titik bersama; pemeriksaan aljabar.
- **Definisi & notasi:** garis ax+by=c dengan (a,b) ≠ (0,0).
- **Rumus & prosedur:** gambar dua garis → baca kandidat titik → substitusi ke kedua persamaan.
- **Contoh & latihan:** x+y=3 dan x−y=1 berpotongan pada (2,1).
- **Batas & asumsi:** Gambar hanya ilustrasi; koordinat eksak ditetapkan aljabar.
- **Keterkaitan:** Titik potong ini menjadi kasus nol parameter dalam klasifikasi rank pada Bab 10C.

</details>

<details>
<summary><strong>B. Garis sejajar dan garis berhimpit</strong></summary>

**Catatan:** Membandingkan seluruh persamaan membuat kasus garis vertikal tidak memerlukan aturan terpisah.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan irisan kosong dan tak hingga titik.
- **Poin bahasan:** koefisien proporsional; konstanta proporsional atau tidak.
- **Definisi & notasi:** berhimpit berarti himpunan titik kedua garis sama.
- **Rumus & prosedur:** bandingkan kelipatan seluruh persamaan, bukan kemiringan saja.
- **Contoh & latihan:** x+2y=4 dengan 2x+4y=8 berhimpit; dengan 2x+4y=9 sejajar.
- **Batas & asumsi:** Hindari membagi koefisien yang nol; garis vertikal tetap tercakup.
- **Keterkaitan:** Kelipatan yang sama pada dua ruas menjelaskan munculnya identitas atau kontradiksi pada Bab 4E.

</details>

<details>
<summary><strong>C. Bidang dan garis irisan di ruang tiga</strong></summary>

**Catatan:** Satu huruf bebas harus menggerakkan titik di ruang tiga, bukan sekadar memberi nilai satu koordinat.

**Brief:**
- **Tujuan:** Pembaca mampu membaca satu parameter sebagai arah irisan bidang.
- **Poin bahasan:** dua kendala independen; arah garis; titik pangkal.
- **Definisi & notasi:** bidang ax+by+cz=d dengan normal tak nol.
- **Rumus & prosedur:** nyatakan satu variabel sebagai t → tulis tiga koordinat → periksa dua bidang.
- **Contoh & latihan:** x+y+z=3, x−y=1 memberi (2−t/2,1−t/2,t).
- **Batas & asumsi:** Tidak membangun teori normal atau hasil kali silang; cukup koordinat konkret.
- **Keterkaitan:** Penulisan tiga koordinat diperluas menjadi bentuk vektor parametrik pada Bab 7D.

</details>

<details>
<summary><strong>D. Tiga bidang dengan garis bersama</strong></summary>

**Catatan:** Persamaan tambahan dapat benar-benar hadir di soal tanpa menyusutkan irisan yang sudah ada.

**Brief:**
- **Tujuan:** Pembaca mampu mengenali persamaan ketiga yang tidak menambah kendala.
- **Poin bahasan:** persamaan turunan; irisan tetap garis; dependensi.
- **Definisi & notasi:** persamaan redundan adalah akibat linear persamaan lain.
- **Rumus & prosedur:** jumlahkan dua persamaan → cocokkan persamaan ketiga → pertahankan parameter.
- **Contoh & latihan:** x+y+z=3, x−y=1, 2x+z=4; persamaan ketiga jumlah dua pertama.
- **Batas & asumsi:** Redundansi tidak berarti sistem kosong dan tidak berarti semua persamaan identik.
- **Keterkaitan:** Ide kendala turunan mendahului operasi penjumlahan baris Bab 3C dan pembacaan rank Bab 10A.

</details>

<details>
<summary><strong>E. Persamaan degenerat dan ruang seluruhnya</strong></summary>

**Catatan:** Sebelum menggambar, pembaca harus memastikan persamaan memang mendefinisikan objek geometris yang disebut.

**Brief:**
- **Tujuan:** Pembaca mampu memisahkan garis/bidang dari persamaan 0=0.
- **Poin bahasan:** normal nol; seluruh ruang; himpunan kosong.
- **Definisi & notasi:** 0x+0y=0 berlaku pada ℝ²; 0x+0y=1 tidak mempunyai titik.
- **Rumus & prosedur:** periksa semua koefisien sebelum memakai istilah garis atau bidang.
- **Contoh & latihan:** tentukan irisan x+y=2 dengan 0x+0y=0 dan dengan 0x+0y=1.
- **Batas & asumsi:** Bentuk linear dapat degenerat; jangan selalu menganggap setiap persamaan sebuah garis.
- **Keterkaitan:** Pembedaan seluruh ruang dan himpunan kosong menjadi penafsiran baris nol di Bab 4E.

</details>

</details>

<details>
<summary><strong>Bab 3: Operasi baris yang mempertahankan solusi</strong></summary>

**Catatan:** Membuktikan reversibilitas tiga operasi dasar dan mencegah perubahan sistem yang tidak ekuivalen.

<details>
<summary><strong>A. Menukar dua persamaan</strong></summary>

**Catatan:** Pembuktian dimulai dari perubahan urutan yang paling sederhana agar arti ekuivalensi terlihat langsung.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan urutan persamaan tidak memengaruhi solusi.
- **Poin bahasan:** urutan syarat; pertukaran baris; operasi invers.
- **Definisi & notasi:** Rᵢ ↔ Rⱼ menukar baris i dan j.
- **Rumus & prosedur:** lakukan pertukaran → tulis operasi balik yang sama → bandingkan syarat.
- **Contoh & latihan:** tukar dua baris sistem 2x+y=5, x−y=1.
- **Batas & asumsi:** Pertukaran baris berbeda dari pertukaran kolom/variabel.
- **Keterkaitan:** Pertukaran yang aman ini dipakai ketika calon pivot pertama nol pada Bab 5A.

</details>

<details>
<summary><strong>B. Mengalikan seluruh baris dengan skalar tak nol</strong></summary>

**Catatan:** Contoh pengali nol memperlihatkan informasi yang hilang dan mengapa operasi balik menjadi syarat.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan alasan larangan pengali nol.
- **Poin bahasan:** semua koefisien dan ruas kanan; faktor invers.
- **Definisi & notasi:** Rᵢ ← cRᵢ, c ≠ 0.
- **Rumus & prosedur:** kalikan setiap entri → balik dengan 1/c → simpulkan ekuivalen.
- **Contoh & latihan:** ubah 2x−4y=6 menjadi x−2y=3; bandingkan pengalian dengan nol.
- **Batas & asumsi:** Skalar boleh negatif atau pecahan, tetapi harus tetap dan tak nol pada kasus yang ditinjau.
- **Keterkaitan:** Larangan pembagian oleh nol mendasari percabangan parameter pada Bab 12B.

</details>

<details>
<summary><strong>C. Menambahkan kelipatan baris lain</strong></summary>

**Catatan:** Baris sumber dipertahankan agar pembaca dapat menuliskan operasi invers secara eksplisit.

**Brief:**
- **Tujuan:** Pembaca mampu menjaga solusi saat menghilangkan satu koefisien.
- **Poin bahasan:** baris sumber tetap; baris sasaran; operasi balik.
- **Definisi & notasi:** Rᵢ ← Rᵢ+cRⱼ dengan i ≠ j.
- **Rumus & prosedur:** pilih c agar koefisien sasaran nol → ubah seluruh baris sasaran → catat sumber.
- **Contoh & latihan:** dari x+y=3 dan 2x−y=3, lakukan R₂←R₂−2R₁ sehingga −3y=−3.
- **Batas & asumsi:** Untuk i≠j, c boleh nol dan operasi selalu reversibel dengan Rᵢ←Rᵢ−cRⱼ. Memakai baris sendiri menghasilkan (1+c)Rᵢ, yang tidak reversibel saat c=−1. Penskalaan Rᵢ←cRᵢ memerlukan c≠0.
- **Keterkaitan:** Pemilihan kelipatan untuk meniadakan entri dihitung secara sistematis pada Bab 5B.

</details>

<details>
<summary><strong>D. Ruas kanan mengikuti operasi yang sama</strong></summary>

**Catatan:** Kolom konstanta diperlakukan sebagai bagian persamaan, bukan catatan di luar perhitungan.

**Brief:**
- **Tujuan:** Pembaca mampu mendeteksi eliminasi koefisien tanpa pembaruan konstanta.
- **Poin bahasan:** koefisien diperbesar; operasi serentak.
- **Definisi & notasi:** [A|b] memuat koefisien A dan konstanta b.
- **Rumus & prosedur:** operasikan baris lengkap termasuk b → baca kembali persamaannya.
- **Contoh & latihan:** R₂−2R₁ pada (1,1;3),(2,−1;3) harus memberi (0,−3;−3), bukan (0,−3;3).
- **Batas & asumsi:** Belum memakai perkalian matriks elementer; fokus persamaan.
- **Keterkaitan:** Kekeliruan yang sama muncul sebagai jejak salah yang harus diperbaiki pada Bab 18A.

</details>

<details>
<summary><strong>E. Membatalkan operasi untuk membuktikan kesetaraan</strong></summary>

**Catatan:** Argumen maju dan balik mengangkat pengamatan numerik menjadi jaminan bagi semua solusi.

**Brief:**
- **Tujuan:** Pembaca mampu memberi argumen dua arah pada eliminasi.
- **Poin bahasan:** solusi lama memenuhi baru; operasi balik memulihkan lama.
- **Definisi & notasi:** S(A,b) = S(A′,b′) untuk langkah baris reversibel.
- **Rumus & prosedur:** tulis operasi maju dan balik → buktikan inklusi dua arah.
- **Contoh & latihan:** tunjukkan R₂←R₂+3R₁ dibalik R₂←R₂−3R₁.
- **Batas & asumsi:** Uji satu tupel hanya pemeriksaan contoh, bukan bukti kesetaraan umum.
- **Keterkaitan:** Jaminan dua arah dipakai untuk membuktikan kelengkapan parameterisasi pada Bab 7E.

</details>

<details>
<summary><strong>F. Mengapa operasi kolom bukan operasi baris</strong></summary>

**Catatan:** Perubahan posisi koefisien dapat mengubah arti koordinat meskipun angka jawaban tampak masuk akal.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan akibat pertukaran variabel pada jawaban.
- **Poin bahasan:** urutan masukan berubah; koefisien kolom; pelabelan ulang.
- **Definisi & notasi:** pertukaran kolom x,y berarti pertukaran peran koordinat.
- **Rumus & prosedur:** bandingkan sistem sebelum/sesudah → jika kolom ditukar, kembalikan label solusi.
- **Contoh & latihan:** 2x+y=5, x−y=1 mempunyai (2,1); kolom ditukar menghasilkan koordinat (1,2).
- **Batas & asumsi:** Metode utama buku hanya operasi baris; tidak mengajarkan pivot kolom penuh.
- **Keterkaitan:** Pelabelan kolom mengikuti urutan variabel Bab 1B; operasi matriks yang lebih umum ditangani Buku 08.

</details>

</details>

<details>
<summary><strong>Bab 4: Matriks diperbesar dan bentuk eselon</strong></summary>

**Catatan:** Menetapkan REF serta letak pivot untuk sistem persegi maupun persegi panjang.

<details>
<summary><strong>A. Membaca ukuran matriks diperbesar</strong></summary>

**Catatan:** Pencocokan jumlah kolom dengan daftar variabel menjadi pemeriksaan awal sebelum aritmetika.

**Brief:**
- **Tujuan:** Pembaca mampu menghubungkan m persamaan dan n variabel dengan ukuran representasi.
- **Poin bahasan:** baris persamaan; kolom variabel; kolom terakhir.
- **Definisi & notasi:** A ∈ ℝ^{m×n}; [A|b] ∈ ℝ^{m×(n+1)}.
- **Rumus & prosedur:** hitung m,n → tulis A,b terpisah → periksa ukuran.
- **Contoh & latihan:** sistem dua persamaan tiga variabel memberi A berukuran 2×3 dan [A|b] 2×4.
- **Batas & asumsi:** Matriks adalah objek notasi; penyajian bukan tabel data Markdown.
- **Keterkaitan:** Ukuran yang sama menentukan ruang masukan dan keluaran pada Bab 11A.

</details>

<details>
<summary><strong>B. Entri pemimpin dan baris nol</strong></summary>

**Catatan:** Pemindaian harus mencakup konstanta agar kontradiksi tidak tertutup oleh nol di bagian koefisien.

**Brief:**
- **Tujuan:** Pembaca mampu menemukan entri pertama tak nol pada setiap baris.
- **Poin bahasan:** pemimpin dibaca dari kiri; baris nol tidak punya pemimpin.
- **Definisi & notasi:** pivot adalah entri pemimpin tak nol pada tahap eliminasi.
- **Rumus & prosedur:** pindai setiap baris → tandai pemimpin → bedakan bagian A dan b.
- **Contoh & latihan:** identifikasi pemimpin pada (0,2,−1;4) dan (0,0,0;1).
- **Batas & asumsi:** Pemimpin pada kolom konstanta berarti kontradiksi, bukan variabel baru.
- **Keterkaitan:** Pivot konstanta menjelaskan perbedaan dua rank pada Bab 10B.

</details>

<details>
<summary><strong>C. Syarat bentuk eselon baris</strong></summary>

**Catatan:** Bentuk eselon diperkenalkan sebagai sekumpulan syarat yang bisa diuji, bukan rupa diagonal tertentu.

**Brief:**
- **Tujuan:** Pembaca mampu menguji REF tanpa mewajibkan diagonal satu.
- **Poin bahasan:** baris nol di bawah; pivot bergerak ke kanan; nol di bawah pivot.
- **Definisi & notasi:** REF adalah bentuk eselon baris; pivot boleh bukan 1.
- **Rumus & prosedur:** cek syarat satu per satu → tunjukkan syarat pertama yang gagal.
- **Contoh & latihan:** (2,1;3),(0,−3;−3) adalah REF; (0,1;2),(1,0;3) bukan REF.
- **Batas & asumsi:** Definisi REF di buku ini tidak mewajibkan pivot 1; RREF berbeda.
- **Keterkaitan:** REF merupakan keluaran tahap maju Bab 5 dan masukan normalisasi Gauss–Jordan Bab 6A.

</details>

<details>
<summary><strong>D. Kolom yang dilewati saat mencari pivot</strong></summary>

**Catatan:** Kemajuan algoritme diukur lewat posisi aktif, bukan tuntutan pivot pada setiap diagonal.

**Brief:**
- **Tujuan:** Pembaca mampu menangani kolom nol tanpa berhenti terlalu dini.
- **Poin bahasan:** pivot bukan selalu diagonal; perpindahan kolom kandidat.
- **Definisi & notasi:** kolom tanpa pivot pada A mengarah pada variabel bebas.
- **Rumus & prosedur:** bila kolom tersisa nol di bawah posisi aktif, lanjut kolom berikutnya.
- **Contoh & latihan:** (0,1,2;3),(0,0,1;1) mempunyai pivot di kolom 2 dan 3.
- **Batas & asumsi:** Kolom pertama nol tidak berarti seluruh sistem tidak punya solusi.
- **Keterkaitan:** Kolom terlewati menjadi variabel bebas yang didaftarkan pada Bab 7A.

</details>

<details>
<summary><strong>E. Baris kontradiksi dan baris identitas</strong></summary>

**Catatan:** Dua baris dengan koefisien nol dapat memiliki akibat logis yang berlawanan.

**Brief:**
- **Tujuan:** Pembaca mampu menafsirkan baris akhir tanpa menghapus informasi.
- **Poin bahasan:** 0=0; 0=c; baris kosong.
- **Definisi & notasi:** (0,…,0;c) bertentangan jika c ≠ 0.
- **Rumus & prosedur:** baca sebagai persamaan → putuskan apakah kendala, identitas, atau kontradiksi.
- **Contoh & latihan:** bedakan (0,0;0) dengan (0,0;2); jelaskan akibatnya pada solusi.
- **Batas & asumsi:** Keberadaan satu kontradiksi mengalahkan parameter bebas pada baris lain.
- **Keterkaitan:** Pembacaan ini harus dilakukan sebelum menghitung parameter pada Bab 10D dan audit Bab 18C.

</details>

</details>

<details>
<summary><strong>Bab 5: Eliminasi Gauss dan substitusi balik</strong></summary>

**Catatan:** Menghasilkan solusi dari REF melalui proses maju dan balik yang dapat ditelusuri.

<details>
<summary><strong>A. Memilih pivot tak nol</strong></summary>

**Catatan:** Pertukaran baris menyelamatkan pilihan pivot tanpa perlu mengubah nama variabel.

**Brief:**
- **Tujuan:** Pembaca mampu memilih baris aktif yang memungkinkan eliminasi.
- **Poin bahasan:** kandidat pivot; pertukaran bila perlu; pecahan eksak.
- **Definisi & notasi:** posisi aktif (i,j) adalah lokasi calon pivot berikut.
- **Rumus & prosedur:** cari entri tak nol di kolom aktif → tukar ke baris aktif → catat pivot.
- **Contoh & latihan:** pada (0,1;1),(1,1;3), tukar baris dulu; hasil (2,1).
- **Batas & asumsi:** Tidak membagi dengan pivot nol; strategi stabilitas numerik dibahas tersendiri.
- **Keterkaitan:** Menggunakan operasi Bab 3A; kasus parameter yang sekadar memerlukan pertukaran diuji pada Bab 12E.

</details>

<details>
<summary><strong>B. Menghilangkan entri di bawah pivot</strong></summary>

**Catatan:** Pengali eliminasi diturunkan dari tuntutan nol pada satu posisi agar rumus tidak dihafal tanpa alasan.

**Brief:**
- **Tujuan:** Pembaca mampu menerapkan pengali eliminasi pada setiap baris bawah.
- **Poin bahasan:** faktor pengali; menjaga baris atas; operasi penuh.
- **Definisi & notasi:** untuk pivot p=aᵢⱼ ≠ 0, gunakan Rₖ←Rₖ−(aₖⱼ/p)Rᵢ.
- **Rumus & prosedur:** hitung pengali → operasikan baris → periksa nol sasaran.
- **Contoh & latihan:** (2,1;5),(1,−1;1): R₂←R₂−R₁/2 memberi (0,−3/2;−3/2).
- **Batas & asumsi:** Semua hitungan rasional eksak; pemilihan pecahan bukan pembulatan.
- **Keterkaitan:** Reversibilitas berasal dari Bab 3C dan pengulangan pada blok sisanya dibahas Bab 5C.

</details>

<details>
<summary><strong>C. Mengulang proses pada blok tersisa</strong></summary>

**Catatan:** Sistem tiga variabel memperlihatkan bahwa eliminasi adalah pengulangan lokal dengan bagian yang sudah selesai tetap terjaga.

**Brief:**
- **Tujuan:** Pembaca mampu menyelesaikan eliminasi maju tanpa merusak pivot lama.
- **Poin bahasan:** baris aktif bertambah; nol lama dipertahankan; berhenti saat habis.
- **Definisi & notasi:** blok aktif adalah baris di bawah pivot terakhir dan kolom di kanannya.
- **Rumus & prosedur:** cari pivot pada blok aktif → eliminasi di bawahnya → jaga nol lama → ulangi pada blok tersisa → substitusi balik dari baris terbawah.
- **Contoh & latihan:** contoh terhitung: [1,1,1|6]; [2,−1,1|3]; [1,2,−1|2] → R₂←R₂−2R₁, R₃←R₃−R₁ memberi [1,1,1|6]; [0,−3,−1|−9]; [0,1,−2|−4] → R₃←R₃+(1/3)R₂ memberi baris [0,0,−7/3|−7]; substitusi balik: z=3, y=2, x=1. Latihan: selesaikan x+y+z=5, 2x−y=1, x+2y+z=6 dan tulis REF-nya (kunci: (1,1,3)).
- **Batas & asumsi:** Tidak mengklaim semua sistem menjadi segitiga persegi; baris nol mungkin muncul.
- **Keterkaitan:** Menggabungkan syarat REF Bab 4C dengan substitusi balik pada Bab 5D.

</details>

<details>
<summary><strong>D. Substitusi balik pada sistem segitiga</strong></summary>

**Catatan:** Membaca persamaan dari bawah memastikan setiap nilai yang digunakan sudah tersedia.

**Brief:**
- **Tujuan:** Pembaca mampu memperoleh nilai variabel dari persamaan terbawah.
- **Poin bahasan:** urutan terbalik; koefisien pivot; konstanta terbarui.
- **Definisi & notasi:** aᵢᵢxᵢ + Σ_{j&gt;i} aᵢⱼxⱼ = bᵢ pada kasus segitiga persegi.
- **Rumus & prosedur:** mulai baris terakhir → substitusi nilai yang telah diketahui → bagi pivot.
- **Contoh & latihan:** z=3, y+z=5, x+y+z=6 memberi (1,2,3).
- **Batas & asumsi:** Jika variabel bebas ada, nilai pivot dinyatakan sebagai fungsi parameter, bukan dipaksa angka.
- **Keterkaitan:** Sesudah substitusi balik, pemeriksaan terhadap seluruh persamaan asal dilakukan pada Bab 5E.

</details>

<details>
<summary><strong>E. Memeriksa solusi pada sistem asal</strong></summary>

**Catatan:** Pemeriksaan dilakukan terhadap input awal agar kesalahan yang konsisten di baris antara tetap dapat terdeteksi.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan verifikasi akhir dan pengecekan langkah.
- **Poin bahasan:** residu per persamaan; solusi eksak; kesalahan salin.
- **Definisi & notasi:** residu rᵢ = ruas kiri ke-i − bᵢ.
- **Rumus & prosedur:** substitusi seluruh komponen ke persamaan awal → tulis setiap residu.
- **Contoh & latihan:** periksa (1,2,3) pada sistem Bab 5C: ketiga residu 0.
- **Batas & asumsi:** Residu nol membuktikan kandidat solusi, bukan kelengkapan semua solusi pada sistem singular.
- **Keterkaitan:** Menerapkan uji tupel Bab 1C dan menjadi kebiasaan pada tugas integratif Bab 19A.

</details>

<details>
<summary><strong>F. Membandingkan urutan eliminasi</strong></summary>

**Catatan:** Dua jejak yang sah dapat memiliki pecahan antara berbeda tanpa menandakan salah satu metode keliru.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan mengapa jalur berbeda memberi himpunan solusi sama.
- **Poin bahasan:** pivot berbeda; biaya pecahan; ekuivalensi.
- **Definisi & notasi:** REF tidak tunggal, tetapi operasi sah menjaga S.
- **Rumus & prosedur:** selesaikan sistem sama dengan dua urutan pivot → cocokkan hasil akhir.
- **Contoh & latihan:** 2x+y=5, x−y=1: mulai baris pertama atau kedua; solusi tetap (2,1).
- **Batas & asumsi:** Tidak menurunkan algoritme LU; hanya membandingkan jejak baris.
- **Keterkaitan:** Perbedaan REF ini dikontraskan dengan keunikan RREF pada Bab 6E.

</details>

</details>

<details>
<summary><strong>Bab 6: Gauss–Jordan dan eselon tereduksi</strong></summary>

**Catatan:** Menggunakan RREF untuk membaca solusi dan mendiskusikan keunikannya tanpa mengulang eliminasi maju.

<details>
<summary><strong>A. Menormalkan pivot menjadi satu</strong></summary>

**Catatan:** Normalisasi dipisahkan dari eliminasi agar pembaca tahu tambahan yang diminta oleh bentuk tereduksi.

**Brief:**
- **Tujuan:** Pembaca mampu mengubah pemimpin tak nol menjadi pivot satu.
- **Poin bahasan:** pembagian baris; skalar invers; ruas kanan.
- **Definisi & notasi:** Rᵢ←Rᵢ/p dengan p ≠ 0.
- **Rumus & prosedur:** ambil baris REF → bagi seluruh entri dengan pivot → cek pemimpin 1.
- **Contoh & latihan:** (0,−3;−3) menjadi (0,1;1).
- **Batas & asumsi:** Normalisasi bukan syarat wajib REF, tetapi wajib RREF.
- **Keterkaitan:** Memakai perkalian baris tak nol Bab 3B dan menyediakan pivot satu untuk Bab 6B.

</details>

<details>
<summary><strong>B. Menghilangkan entri di atas pivot</strong></summary>

**Catatan:** Penghapusan ke arah atas menyelesaikan kolom pivot, bukan mengharuskan semua kolom berisi pivot.

**Brief:**
- **Tujuan:** Pembaca mampu menuntaskan reduksi tanpa substitusi balik terpisah.
- **Poin bahasan:** kolom pivot bersih; gerak dari bawah; operasi penuh.
- **Definisi & notasi:** RREF memiliki pivot 1 sebagai satu-satunya entri tak nol di kolomnya.
- **Rumus & prosedur:** gunakan pivot bawah → nolkan entri di atas → lanjut ke pivot sebelumnya.
- **Contoh & latihan:** (1,1;3),(0,1;1) menjadi (1,0;2),(0,1;1).
- **Batas & asumsi:** Nol di atas pivot tidak berarti semua kolom adalah kolom pivot.
- **Keterkaitan:** Setelah kolom pivot bersih, variabel bebas tetap harus diperiksa pada Bab 7A.

</details>

<details>
<summary><strong>C. Menguji seluruh syarat RREF</strong></summary>

**Catatan:** Contoh diagonal satu yang gagal mencegah pemberian nama RREF berdasarkan satu ciri visual.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan bentuk tereduksi dan bentuk yang hanya tampak rapi.
- **Poin bahasan:** syarat REF ditambah pivot 1 dan kolom pivot bersih.
- **Definisi & notasi:** RREF = reduced row echelon form.
- **Rumus & prosedur:** audit baris nol, urutan pivot, nilai pivot dan kolomnya.
- **Contoh & latihan:** (1,2;3),(0,1;1) belum RREF karena entri di atas pivot kedua 2.
- **Batas & asumsi:** Jangan memakai istilah RREF hanya karena diagonal satu.
- **Keterkaitan:** Pemeriksaan seluruh syarat diperlukan sebelum menggunakan teorema keunikan Bab 6E.

</details>

<details>
<summary><strong>D. Membaca variabel dari baris tereduksi</strong></summary>

**Catatan:** Matriks yang telah rapi tetap harus diterjemahkan kembali ke bahasa variabel semula.

**Brief:**
- **Tujuan:** Pembaca mampu menerjemahkan RREF kembali menjadi relasi koordinat.
- **Poin bahasan:** baris persamaan; kolom konstanta; urutan variabel.
- **Definisi & notasi:** xⱼ variabel pivot jika kolom j pada A memuat pivot.
- **Rumus & prosedur:** cocokkan kolom dengan urutan variabel → tulis setiap baris tak nol sebagai persamaan → tandai variabel bebas.
- **Contoh & latihan:** baca (1,0,2;3),(0,1,−1;1) menjadi x+2z=3, y−z=1.
- **Batas & asumsi:** Tetap belum menetapkan nilai variabel bebas; parameterisasi lengkap pada Bab 7.
- **Keterkaitan:** Relasi yang dibaca di sini menjadi input penetapan parameter pada Bab 7B.

</details>

<details>
<summary><strong>E. Keunikan RREF dan pemeriksaan dua jalur</strong></summary>

**Catatan:** Keunikan menyangkut matriks tereduksi, bukan keunikan solusi sistem yang diwakilinya.

**Brief:**
- **Tujuan:** Pembaca mampu memakai keunikan bentuk tereduksi sebagai pemeriksa hasil kerja.
- **Poin bahasan:** matriks ekuivalen baris; REF dapat berbeda; RREF tunggal.
- **Definisi & notasi:** dua matriks ekuivalen baris mempunyai RREF sama.
- **Rumus & prosedur:** buktikan setiap kombinasi baris tak nol RREF memiliki pemimpin pada suatu kolom pivot → kesamaan kombinasi baris memaksa set pivot sama → selisih baris berpadanan nol pada semua kolom pivot sehingga nol → bandingkan hasil dua jalur.
- **Contoh & latihan:** reduksi (1,1;3),(2,−1;3) dengan dua pilihan pivot hingga identitas diperbesar (2,1).
- **Batas & asumsi:** Gunakan kesamaan himpunan kombinasi baris akibat operasi reversibel; bukan kesamaan himpunan solusi saja, terutama untuk sistem tidak konsisten.
- **Keterkaitan:** Jaminan kombinasi baris berasal dari Bab 3E; jumlah solusi tetap ditentukan secara terpisah pada Bab 10.

</details>

</details>

<details>
<summary><strong>Bab 7: Variabel bebas dan bentuk parametrik</strong></summary>

**Catatan:** Menulis seluruh solusi konsisten tanpa menghilangkan koordinat bebas atau mengacaukan parameter dan variabel.

<details>
<summary><strong>A. Menentukan variabel pivot dan bebas</strong></summary>

**Catatan:** Variabel bebas dibaca dari bagian koefisien setelah konsistensi diperiksa terlebih dahulu.

**Brief:**
- **Tujuan:** Pembaca mampu menandai kolom A yang tidak mempunyai pivot.
- **Poin bahasan:** indeks kolom; pemimpin; parameter independen.
- **Definisi & notasi:** variabel bebas adalah variabel yang kolomnya pada A tanpa pivot.
- **Rumus & prosedur:** temukan pivot dalam RREF → daftar semua kolom A → tandai sisanya bebas.
- **Contoh & latihan:** pada x+2z=3, y−z=1, z bebas; x,y pivot.
- **Batas & asumsi:** Kolom b bukan variabel bebas; klasifikasi solusi tetap memerlukan konsistensi.
- **Keterkaitan:** Memakai pivot Bab 4D dan menyiapkan perhitungan nullitas pada Bab 9F.

</details>

<details>
<summary><strong>B. Satu parameter dan tiga koordinat</strong></summary>

**Catatan:** Koordinat yang dipilih bebas tetap dituliskan dalam tupel akhir agar jawaban tidak kehilangan dimensi.

**Brief:**
- **Tujuan:** Pembaca mampu menuliskan satu keluarga solusi dengan semua komponen.
- **Poin bahasan:** parameter t; koordinat pivot bergantung t; cakupan ℝ.
- **Definisi & notasi:** z=t berarti t ∈ ℝ bebas.
- **Rumus & prosedur:** tetapkan z=t → nyatakan x,y → tulis tupel lengkap.
- **Contoh & latihan:** x+2z=3, y−z=1 memberi (3−2t,1+t,t).
- **Batas & asumsi:** Tidak menetapkan t=0 kecuali mencari satu solusi partikular.
- **Keterkaitan:** Pengelompokan tupel menjadi pangkal dan arah dilakukan pada Bab 7D.

</details>

<details>
<summary><strong>C. Dua parameter yang independen</strong></summary>

**Catatan:** Pembaca membandingkan keluarga dua parameter dengan keluarga satu parameter yang keliru untuk melihat solusi yang terbuang.

**Brief:**
- **Tujuan:** Pembaca mampu menjaga dua derajat kebebasan tetap terpisah.
- **Poin bahasan:** s,t independen; satu relasi tiga variabel.
- **Definisi & notasi:** x+y+z=2 menyisakan dua parameter.
- **Rumus & prosedur:** y=s, z=t → x=2−s−t → tulis semua koordinat.
- **Contoh & latihan:** (x,y,z)=(2−s−t,s,t); bandingkan kesalahan y=z=t yang hanya memberi sebagian solusi.
- **Batas & asumsi:** Parameter berbeda tidak boleh disamakan tanpa kendala tambahan.
- **Keterkaitan:** Independensi arah yang menjamin parameter tidak berlebihan dibuktikan pada Bab 8E.

</details>

<details>
<summary><strong>D. Bentuk vektor parametrik</strong></summary>

**Catatan:** Memisahkan konstanta dari koefisien parameter membuat struktur keluarga dapat diperiksa dengan substitusi.

**Brief:**
- **Tujuan:** Pembaca mampu memisahkan komponen tetap dan arah keluarga solusi.
- **Poin bahasan:** vektor pangkal; vektor arah; koefisien parameter.
- **Definisi & notasi:** x=x_p+t v untuk satu parameter.
- **Rumus & prosedur:** kelompokkan konstanta dan koefisien t per koordinat.
- **Contoh & latihan:** (3−2t,1+t,t)=(3,1,0)+t(−2,1,1).
- **Batas & asumsi:** Vektor arah bukan titik solusi sistem nonhomogen secara otomatis.
- **Keterkaitan:** Arah homogen dibangun pada Bab 8C dan pangkal partikular dijelaskan pada Bab 9A.

</details>

<details>
<summary><strong>E. Memastikan seluruh solusi terwakili</strong></summary>

**Catatan:** Dua arah pembuktian harus ditulis terpisah agar rumus yang hanya menghasilkan sebagian solusi tidak diterima.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan dua arah dalam parameterisasi.
- **Poin bahasan:** setiap parameter menghasilkan solusi; setiap solusi memiliki parameter.
- **Definisi & notasi:** representasi lengkap berarti tepat S, bukan subhimpunan S.
- **Rumus & prosedur:** substitusi rumus parametrik → kemudian ambil solusi sembarang dan pilih parameter dari koordinat bebas.
- **Contoh & latihan:** buktikan { (2−s−t,s,t):s,t∈ℝ } tepat solusi x+y+z=2.
- **Batas & asumsi:** Uji beberapa nilai parameter bukan bukti kelengkapan.
- **Keterkaitan:** Teknik ini menjadi dasar pembuktian S=x_p+N(A) pada Bab 9C.

</details>

<details>
<summary><strong>F. Parameterisasi berbeda untuk himpunan sama</strong></summary>

**Catatan:** Kesamaan keluarga ditentukan oleh himpunan yang tercapai, bukan kesamaan nama atau skala parameter.

**Brief:**
- **Tujuan:** Pembaca mampu membandingkan keluarga solusi tanpa terpaku nama parameter.
- **Poin bahasan:** pergeseran parameter; arah diskalakan; parameter domain.
- **Definisi & notasi:** t=2u+1 tetap mencakup ℝ jika u ∈ ℝ.
- **Rumus & prosedur:** cari hubungan parameter dua arah → cek himpunan yang dicapai.
- **Contoh & latihan:** bandingkan (3−2t,1+t,t) dengan (1−4u,2+2u,1+2u).
- **Batas & asumsi:** Penggantian t=u² tidak mencakup seluruh ℝ; domain parameter harus diperiksa.
- **Keterkaitan:** Pergeseran pangkal dipelajari kembali pada Bab 9E; domain parameter layak berbeda pada Bab 15C.

</details>

</details>

<details>
<summary><strong>Bab 8: Sistem homogen dan ruang nol</strong></summary>

**Catatan:** Menjelaskan solusi trivial, solusi khusus dan kombinasi linear yang membangun semua solusi Ax=0.

<details>
<summary><strong>A. Mengapa solusi nol selalu ada</strong></summary>

**Catatan:** Solusi nol adalah titik awal pembuktian konsistensi homogen, bukan jawaban lengkap secara otomatis.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan konsistensi setiap sistem homogen.
- **Poin bahasan:** ruas kanan nol; substitusi nol; kasus unik.
- **Definisi & notasi:** homogen berarti Ax=0; solusi trivial x=0 ∈ ℝⁿ.
- **Rumus & prosedur:** substitusikan nol pada setiap persamaan → simpulkan konsisten.
- **Contoh & latihan:** 2x−y+z=0 selalu dipenuhi (0,0,0).
- **Batas & asumsi:** Vektor nol ruas kanan berada di ℝᵐ, berbeda ukuran dari nol masukan bila m≠n.
- **Keterkaitan:** Setelah eksistensi terjamin, Bab 8B menentukan apakah ada solusi nonnol.

</details>

<details>
<summary><strong>B. Solusi nontrivial dan kolom bebas</strong></summary>

**Catatan:** Satu koordinat bebas yang dapat diaktifkan menghubungkan hasil eliminasi dengan keberadaan solusi nontrivial.

**Brief:**
- **Tujuan:** Pembaca mampu menghubungkan nontrivialitas dengan kebebasan parameter.
- **Poin bahasan:** parameter tidak semuanya nol; pivot kurang dari n.
- **Definisi & notasi:** nontrivial berarti x≠0; untuk homogen, ada nontrivial iff r&lt;n.
- **Rumus & prosedur:** hitung pivot → cari kolom bebas → bangun solusi dengan satu parameter 1.
- **Contoh & latihan:** x+2y=0 mempunyai t(−2,1); x=0,y=0 hanya trivial.
- **Batas & asumsi:** Pernyataan berlaku atas ℝ; tidak menyimpulkan rank dari banyak persamaan saja.
- **Keterkaitan:** Konstruksi satu per satu ini disistematisasi menjadi solusi khusus pada Bab 8C.

</details>

<details>
<summary><strong>C. Membangun solusi khusus homogen</strong></summary>

**Catatan:** Pola satu parameter aktif membuat tiap vektor memiliki jejak yang jelas pada koordinat bebas.

**Brief:**
- **Tujuan:** Pembaca mampu memperoleh satu vektor untuk setiap variabel bebas.
- **Poin bahasan:** satu parameter 1; lainnya 0; koordinat pivot dihitung.
- **Definisi & notasi:** vⱼ adalah solusi khusus untuk parameter bebas ke-j.
- **Rumus & prosedur:** reduksi → parameterisasi → aktifkan satu parameter tiap kali.
- **Contoh & latihan:** x+y+z=0 memberi (−1,1,0) dan (−1,0,1).
- **Batas & asumsi:** Jangan mengubah koordinat pivot menjadi nol tanpa menghitung relasi.
- **Keterkaitan:** Pola koordinat ini digunakan untuk membuktikan independensi pada Bab 8E.

</details>

<details>
<summary><strong>D. Kombinasi linear solusi homogen</strong></summary>

**Catatan:** Distributivitas menunjukkan mengapa kombinasi solusi homogen tetap sah untuk setiap skalar.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan tertutupnya solusi terhadap kombinasi linear.
- **Poin bahasan:** distributivitas sistem; penjumlahan solusi; skalar.
- **Definisi & notasi:** N(A)={x∈ℝⁿ:Ax=0}; span adalah seluruh kombinasi linear berhingga.
- **Rumus & prosedur:** gunakan A(su+tv)=sAu+tAv → simpulkan nol.
- **Contoh & latihan:** gabungkan (−1,1,0) dan (−1,0,1) untuk x+y+z=0.
- **Batas & asumsi:** Aksioma ruang vektor abstrak Buku 09; di sini bukti konkret pada persamaan.
- **Keterkaitan:** Sifat homogen ini menjadi bagian arah dari keluarga nonhomogen pada Bab 9C.

</details>

<details>
<summary><strong>E. Independensi solusi khusus</strong></summary>

**Catatan:** Koordinat bebas berfungsi sebagai pembaca koefisien kombinasi, sehingga bukti tidak membutuhkan determinan.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan mengapa parameter bebas memberi arah yang tidak berlebihan.
- **Poin bahasan:** pola 1 pada koordinat bebas berbeda; kombinasi nol.
- **Definisi & notasi:** v₁,…,v_k independen jika Σcⱼvⱼ=0 hanya saat semua cⱼ=0.
- **Rumus & prosedur:** lihat koordinat bebas satu per satu dalam kombinasi nol.
- **Contoh & latihan:** buktikan (−1,1,0),(−1,0,1) independen dari koordinat kedua dan ketiga.
- **Batas & asumsi:** Basis dan dimensi abstrak dikembangkan Buku 09; gunakan bukti koordinat konkret.
- **Keterkaitan:** Jumlah arah independen menghasilkan nullitas pada Bab 9F; teori basis umum dilanjutkan Buku 09.

</details>

</details>

<details>
<summary><strong>Bab 9: Solusi partikular dan himpunan afin</strong></summary>

**Catatan:** Menghubungkan Ax=b dengan ruang nol serta membedakan solusi nonhomogen dari subruang.

<details>
<summary><strong>A. Memilih satu solusi partikular</strong></summary>

**Catatan:** Menolkan parameter adalah pilihan praktis untuk pangkal, bukan kewajiban yang menentukan jawaban tunggal.

**Brief:**
- **Tujuan:** Pembaca mampu memperoleh titik pangkal untuk sistem konsisten.
- **Poin bahasan:** set parameter bebas nol; solusi tidak harus unik.
- **Definisi & notasi:** x_p menyatakan satu vektor dengan Ax_p=b.
- **Rumus & prosedur:** reduksi sistem konsisten → set parameter bebas 0 → hitung koordinat pivot.
- **Contoh & latihan:** pada x+2z=3, y−z=1, pilih x_p=(3,1,0).
- **Batas & asumsi:** Sistem tidak konsisten tidak mempunyai solusi partikular.
- **Keterkaitan:** Pangkal baru yang juga sah dibandingkan pada Bab 9E.

</details>

<details>
<summary><strong>B. Selisih dua solusi berada di ruang nol</strong></summary>

**Catatan:** Pengurangan dua persamaan menghilangkan ruas kanan dan menjelaskan asal arah homogen.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan arah perpindahan antarsolusi homogen.
- **Poin bahasan:** linearitas; ruas kanan saling menghapus.
- **Definisi & notasi:** jika Au=Av=b maka A(u−v)=0.
- **Rumus & prosedur:** kurangkan dua persamaan matriks atau tiap persamaan komponen.
- **Contoh & latihan:** (3,1,0) dan (1,2,1) sama-sama solusi; selisih (−2,1,1) berada di N(A).
- **Batas & asumsi:** Jumlah dua solusi nonhomogen umumnya menghasilkan ruas kanan 2b, bukan b.
- **Keterkaitan:** Menggunakan linearitas konkret Bab 8D dan memasok arah kelengkapan pada Bab 9C.

</details>

<details>
<summary><strong>C. Menurunkan rumus seluruh solusi</strong></summary>

**Catatan:** Pembuktian keluarga lengkap memadukan satu pangkal yang diketahui dan seluruh perpindahan yang diperbolehkan.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan S=x_p+N(A) dengan dua arah.
- **Poin bahasan:** konstruksi kandidat; kelengkapan; homogen terkait.
- **Definisi & notasi:** x_p+N(A)={x_p+v:v∈N(A)}.
- **Rumus & prosedur:** buktikan setiap x_p+v solusi → untuk solusi x gunakan v=x−x_p.
- **Contoh & latihan:** terapkan pada x+y=2: (2,0)+t(−1,1).
- **Batas & asumsi:** Rumus hanya setelah konsistensi dan x_p telah tersedia.
- **Keterkaitan:** Menggabungkan parameterisasi Bab 7E, ruang nol Bab 8, dan selisih solusi Bab 9B.

</details>

<details>
<summary><strong>D. Mengapa garis tidak melalui nol bukan subruang</strong></summary>

**Catatan:** Ketiadaan nol menjadi penyangkal cepat sebelum mencoba membuktikan aksioma penutupan.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan afin dan linear dengan contoh penyangkal.
- **Poin bahasan:** tidak memuat nol; tidak tertutup tambah; translasi.
- **Definisi & notasi:** himpunan afin di sini adalah translasi subruang.
- **Rumus & prosedur:** uji nol → uji jumlah dua solusi → bandingkan sistem homogen.
- **Contoh & latihan:** x+y=2 memuat (2,0),(0,2), tetapi tidak (0,0) dan tidak jumlahnya (2,2).
- **Batas & asumsi:** Jangan menyebut seluruh solusi Ax=b sebagai ruang vektor bila b≠0.
- **Keterkaitan:** Gagasan subruang diperdalam di Buku 09; di sini perbandingan cukup memakai solusi homogen Bab 8A.

</details>

<details>
<summary><strong>E. Mengganti titik pangkal tanpa mengubah keluarga</strong></summary>

**Catatan:** Pangkal dapat berganti sementara himpunan perpindahannya tetap, sehingga jawaban tidak perlu seragam bentuknya.

**Brief:**
- **Tujuan:** Pembaca mampu menunjukkan ketaktergantungan S pada pilihan x_p.
- **Poin bahasan:** dua titik pangkal; selisih di N(A); perubahan parameter.
- **Definisi & notasi:** x_p+N(A)=x_q+N(A) bila Ax_p=Ax_q=b.
- **Rumus & prosedur:** tulis x_q=x_p+v₀ dengan v₀∈N(A) → serap v₀ ke parameter.
- **Contoh & latihan:** x+y=2: pangkal (2,0) atau (0,2) memberi garis sama.
- **Batas & asumsi:** Titik pangkal boleh diubah hanya ke solusi sistem yang sama.
- **Keterkaitan:** Mengembangkan penggantian parameter Bab 7F menggunakan selisih homogen Bab 9B.

</details>

<details>
<summary><strong>F. Dimensi arah dan jumlah parameter</strong></summary>

**Catatan:** Derajat kebebasan menghitung arah, bukan jumlah persamaan yang tercetak atau jumlah titik sampel.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung derajat kebebasan sistem konsisten.
- **Poin bahasan:** banyak kolom n; pivot r; parameter n−r.
- **Definisi & notasi:** nullitas(A)=n−r; dimensi afin S sama dengan dimensi N(A).
- **Rumus & prosedur:** hitung variabel bebas → cocokkan jumlah arah independen → nyatakan ukuran keluarga.
- **Contoh & latihan:** satu persamaan x+y+z=2 memiliki dua arah bebas; sistem unik memiliki nol parameter.
- **Batas & asumsi:** Himpunan kosong tidak diberi dimensi n−r sebagai ruang solusi afin.
- **Keterkaitan:** Kriteria rank pada Bab 10 memisahkan kapan hitungan ini sah dan kapan himpunan solusi kosong.

</details>

</details>

<details>
<summary><strong>Bab 10: Rank dan kriteria konsistensi</strong></summary>

**Catatan:** Menyatukan pivot, rank matriks koefisien dan rank diperbesar untuk klasifikasi lengkap.

<details>
<summary><strong>A. Rank sebagai banyak pivot koefisien</strong></summary>

**Catatan:** Menghitung baris asal yang tidak nol dapat melebihkan banyak kendala yang sungguh independen.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung rank tanpa determinan.
- **Poin bahasan:** baris tak nol REF A; invariansi operasi baris.
- **Definisi & notasi:** r=rank(A)=banyak pivot pada A.
- **Rumus & prosedur:** reduksi A → hitung pivot → cocokkan r≤min(m,n).
- **Contoh & latihan:** rank dari baris (1,2,3),(2,4,6) adalah 1.
- **Batas & asumsi:** Baris tak nol pada matriks asal tidak selalu independen.
- **Keterkaitan:** Menggunakan REF Bab 4C dan memberi ukuran aljabar bagi redundansi Bab 1E.

</details>

<details>
<summary><strong>B. Membandingkan rank A dan rank diperbesar</strong></summary>

**Catatan:** Satu kolom tambahan cukup mendeteksi ruas kanan yang bertentangan dengan kendala koefisien.

**Brief:**
- **Tujuan:** Pembaca mampu mengenali pivot konstanta sebagai sumber ketidakkonsistenan.
- **Poin bahasan:** tambahan satu kolom; rank sama atau naik satu.
- **Definisi & notasi:** rank(A)≤rank([A|b])≤rank(A)+1.
- **Rumus & prosedur:** reduksi [A|b] → hitung pivot sebelum dan termasuk kolom b.
- **Contoh & latihan:** x+y=2, 2x+2y=5 mempunyai rank A=1, rank diperbesar=2.
- **Batas & asumsi:** Jangan menghitung kolom b sebagai kolom variabel.
- **Keterkaitan:** Baris kontradiksi Bab 4E diterjemahkan ke syarat konsistensi sebelum Bab 10C–D.

</details>

<details>
<summary><strong>C. Kriteria rank untuk solusi unik</strong></summary>

**Catatan:** Contoh sistem tinggi sengaja dipakai untuk mematahkan dugaan bahwa unik selalu berarti matriks persegi.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan syarat konsisten dan n pivot.
- **Poin bahasan:** eksistensi; tidak ada parameter; persegi panjang tinggi.
- **Definisi & notasi:** unik iff rank(A)=rank([A|b])=n.
- **Rumus & prosedur:** cek rank sama → cek semua n kolom A pivot → baca solusi.
- **Contoh & latihan:** x+y=3, x−y=1, 2x=4 adalah sistem 3×2 dengan solusi unik (2,1).
- **Batas & asumsi:** Matriks tidak perlu persegi untuk suatu b mempunyai solusi unik.
- **Keterkaitan:** Kasus m&gt;n diuji lagi melalui data tambahan pada Bab 16E dan tugas Bab 19A.

</details>

<details>
<summary><strong>D. Kriteria rank untuk tak hingga solusi</strong></summary>

**Catatan:** Parameter baru dihitung setelah pemeriksaan keberadaan selesai agar sistem konflik tidak diberi keluarga palsu.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan peran konsistensi sebelum menghitung parameter.
- **Poin bahasan:** r&lt;n; satu parameter real sudah memberi tak hingga nilai.
- **Definisi & notasi:** jika rank A=rank diperbesar=r&lt;n, ada n−r parameter.
- **Rumus & prosedur:** cek kontradiksi dahulu → hitung parameter → tulis bentuk solusi.
- **Contoh & latihan:** x+y+z=2 dan 2x+2y+2z=4 memberi r=1 dan dua parameter.
- **Batas & asumsi:** r&lt;n saja tidak menjamin solusi jika rank diperbesar lebih besar.
- **Keterkaitan:** Menggunakan bukti kelengkapan Bab 7E dan jumlah arah homogen Bab 8E.

</details>

<details>
<summary><strong>E. Klasifikasi sistem dari data rank</strong></summary>

**Catatan:** Pohon keputusan harus sekaligus menolak pasangan angka rank yang melanggar ukuran matriks.

**Brief:**
- **Tujuan:** Pembaca mampu memutuskan tiga kemungkinan secara lengkap.
- **Poin bahasan:** kosong; satu; tak hingga; batas ukuran.
- **Definisi & notasi:** atas ℝ SPL hanya memiliki 0,1, atau tak hingga solusi.
- **Rumus & prosedur:** susun cabang berdasarkan dua rank dan n → uji apakah data rank mungkin.
- **Contoh & latihan:** klasifikasikan m=3,n=4,r=2 dengan rank diperbesar 2 atau 3; tolak r=5.
- **Batas & asumsi:** Tidak memakai determinan atau menyatakan sistem luas pasti konsisten.
- **Keterkaitan:** Mengonsolidasikan Bab 10A–D dan menjadi pemeriksa akhir pada Bab 18F.

</details>

</details>

<details>
<summary><strong>Bab 11: Persamaan vektor dan ruang kolom</strong></summary>

**Catatan:** Membaca Ax=b sebagai pencarian koefisien kombinasi kolom tanpa mengulang teori ruang vektor abstrak.

<details>
<summary><strong>A. Perkalian matriks dengan vektor dari persamaan</strong></summary>

**Catatan:** Perkalian Ax diperkenalkan dari persamaan komponen sehingga ukuran hasil tidak sekadar dihafal.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan Ax dari koefisien tiap baris.
- **Poin bahasan:** ukuran masukan dan keluaran; penjumlahan skalar.
- **Definisi & notasi:** (Ax)ᵢ=Σⱼaᵢⱼxⱼ; A:m×n mengirim ℝⁿ ke ℝᵐ.
- **Rumus & prosedur:** hitung komponen hasil satu per satu → cocokkan sistem.
- **Contoh & latihan:** A dengan baris (1,2),(0,1),(1,0) mengirim (2,1) ke (4,1,2).
- **Batas & asumsi:** Operasi matriks umum dan komposisi tetap Buku 08–09.
- **Keterkaitan:** Menggunakan tata letak koefisien Bab 1B; perkalian matriks umum tetap menjadi materi Buku 08.

</details>

<details>
<summary><strong>B. Kombinasi linear kolom</strong></summary>

**Catatan:** Membaca secara kolom memberi sudut pandang baru terhadap variabel sebagai bobot yang dicari.

**Brief:**
- **Tujuan:** Pembaca mampu menafsirkan variabel sebagai bobot kolom.
- **Poin bahasan:** kolom aⱼ; bobot xⱼ; b yang dicapai.
- **Definisi & notasi:** Ax=x₁a₁+…+xₙaₙ.
- **Rumus & prosedur:** tulis kolom → kalikan bobot → jumlahkan → samakan dengan b.
- **Contoh & latihan:** untuk a₁=(1,0,1),a₂=(2,1,0), bobot (2,1) memberi (4,1,2).
- **Batas & asumsi:** Kolom berada di ℝᵐ, bukan ℝⁿ secara otomatis.
- **Keterkaitan:** Penafsiran ini membuat konsistensi menjadi masalah keanggotaan pada Bab 11C.

</details>

<details>
<summary><strong>C. Konsistensi sebagai keanggotaan ruang kolom</strong></summary>

**Catatan:** Syarat pada b menggambarkan keluaran yang mungkin, sedangkan x tetap merupakan masukan yang dicari.

**Brief:**
- **Tujuan:** Pembaca mampu menyatakan keberadaan solusi melalui b.
- **Poin bahasan:** seluruh kombinasi kolom; syarat jangkauan; keluaran.
- **Definisi & notasi:** Col(A)={Ax:x∈ℝⁿ}⊆ℝᵐ.
- **Rumus & prosedur:** tulis Ax=b → reduksi → tafsirkan kondisi pada b sebagai keanggotaan.
- **Contoh & latihan:** untuk A Bab 11A, b=(p,q,r) tercapai iff p=2q+r.
- **Batas & asumsi:** Jangan menyamakan Col(A) dengan himpunan solusi yang berada di ℝⁿ.
- **Keterkaitan:** Membantu membedakan Col(A) dari N(A) Bab 8D dan menangani banyak ruas kanan pada Bab 13C.

</details>

<details>
<summary><strong>D. Pivot kolom asli dan pembangkit minimal</strong></summary>

**Catatan:** Reduksi dipakai sebagai penunjuk indeks; vektor jawaban diambil kembali dari data asli.

**Brief:**
- **Tujuan:** Pembaca mampu mengambil kolom pembangkit dari A, bukan dari hasil reduksi.
- **Poin bahasan:** indeks pivot; kolom bebas; ruang kolom berubah oleh operasi baris.
- **Definisi & notasi:** kolom asli pada indeks pivot membentuk basis Col(A).
- **Rumus & prosedur:** reduksi A untuk indeks → kembali ke A → pilih kolom asli.
- **Contoh & latihan:** A berkolom (1,2),(2,4): ambil (1,2), bukan (1,0) dari RREF.
- **Batas & asumsi:** Istilah basis dipakai operasional sebagai pembangkit independen; teori umum Buku 09.
- **Keterkaitan:** Alasan larangan mengambil kolom RREF dijelaskan pada Bab 11F dan didiagnosis pada Bab 18E.

</details>

<details>
<summary><strong>E. Dependensi kolom dan ketidakunikan bobot</strong></summary>

**Catatan:** Dua bobot berbeda menghasilkan keluaran sama tepat karena selisihnya memberi kombinasi kolom nol.

**Brief:**
- **Tujuan:** Pembaca mampu mengaitkan Ax=0 dengan banyak representasi b.
- **Poin bahasan:** bobot nol nontrivial; solusi berbeda; kolom saling bergantung.
- **Definisi & notasi:** Σcⱼaⱼ=0 dengan c≠0 berarti kolom dependen.
- **Rumus & prosedur:** cari c di N(A) → tambahkan tc ke satu bobot yang menghasilkan b.
- **Contoh & latihan:** kolom (1,2),(2,4) menghasilkan b=(3,6) dari (3,0) maupun (1,1).
- **Batas & asumsi:** Banyak representasi hanya untuk b yang memang tercapai.
- **Keterkaitan:** Ini adalah penafsiran kolom dari selisih solusi Bab 9B dan nullspace Bab 8D.

</details>

<details>
<summary><strong>F. Baris tereduksi tidak menjaga ruang kolom sebagai himpunan</strong></summary>

**Catatan:** Contoh garis yang berubah menunjukkan bahwa mempertahankan rank lebih lemah daripada mempertahankan ruang kolom.

**Brief:**
- **Tujuan:** Pembaca mampu menyangkal invariansi yang keliru dengan ukuran tetap.
- **Poin bahasan:** N(A) tetap; Col(A) umumnya berubah; rank tetap.
- **Definisi & notasi:** R=EA, E invertibel dari operasi baris; Col(R)=E Col(A).
- **Rumus & prosedur:** bandingkan kolom asli dan tereduksi → periksa contoh vektor keanggotaan.
- **Contoh & latihan:** A berkolom (1,2),(2,4) mempunyai ruang kolom garis y=2x; RREF bergaris y=0.
- **Batas & asumsi:** Bukti matriks elementer formal di Buku 08; contoh ini cukup menunjukkan batas eliminasi.
- **Keterkaitan:** Menjelaskan aturan Bab 11D; matriks elementer formal baru dibangun di Buku 08.

</details>

</details>

<details>
<summary><strong>Bab 12: Koefisien berparameter dan pembagian kasus</strong></summary>

**Catatan:** Menghindari hilangnya kasus singular ketika pivot berupa ekspresi parameter.

<details>
<summary><strong>A. Parameter tetap dan variabel solusi</strong></summary>

**Catatan:** Parameter ditempatkan sebagai data tetap untuk setiap anggota keluarga agar ukuran sistem tidak berubah diam-diam.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan a dari x,y dalam keluarga sistem.
- **Poin bahasan:** satu sistem per nilai a; koefisien berubah; jumlah solusi dapat berubah.
- **Definisi & notasi:** a∈ℝ adalah parameter, bukan variabel eliminasi bersama x,y.
- **Rumus & prosedur:** tulis variabel solusi → tempatkan parameter pada koefisien → cari pivot bersyarat.
- **Contoh & latihan:** x+y=1, x+ay=2 memiliki dua variabel solusi untuk setiap a.
- **Batas & asumsi:** Jangan menghitung a sebagai kolom variabel bila tugasnya klasifikasi keluarga.
- **Keterkaitan:** Mengembangkan pembedaan linearitas Bab 1A dan mempersiapkan percabangan pivot pada Bab 12B.

</details>

<details>
<summary><strong>B. Memisahkan kasus sebelum membagi</strong></summary>

**Catatan:** Kasus nol diperiksa sebelum pembagian agar informasi yang hilang dapat ditangani pada sistem asal.

**Brief:**
- **Tujuan:** Pembaca mampu melindungi nilai parameter yang menolkan pivot.
- **Poin bahasan:** syarat a−1≠0; kasus nol; kembali ke persamaan asal.
- **Definisi & notasi:** (a−1)y=1 hanya boleh dibagi jika a≠1.
- **Rumus & prosedur:** catat faktor calon pembagi → cabang nol dan tak nol → selesaikan tiap cabang.
- **Contoh & latihan:** x+y=1, x+ay=2: a≠1 memberi y=1/(a−1); a=1 tidak konsisten.
- **Batas & asumsi:** Menyebut penyebut nol setelah selesai tidak menggantikan analisis cabang.
- **Keterkaitan:** Dasarnya operasi reversibel Bab 3B; kelalaian cabang menjadi bahan audit Bab 18D.

</details>

<details>
<summary><strong>C. Parameter yang mengubah unik menjadi tak hingga</strong></summary>

**Catatan:** Hilangnya pivot dapat membebaskan variabel bila ruas kanannya menghilang bersama koefisien.

**Brief:**
- **Tujuan:** Pembaca mampu menganalisis hilangnya kendala tanpa kontradiksi.
- **Poin bahasan:** koefisien dan ruas kanan sama-sama nol; rank turun.
- **Definisi & notasi:** x+y=1, x+ay=a mengarah (a−1)y=a−1.
- **Rumus & prosedur:** a≠1: y=1,x=0; a=1: x+y=1.
- **Contoh & latihan:** tulis solusi setiap cabang dan verifikasi untuk a=0,1,2.
- **Batas & asumsi:** Pada a=1 jangan mencoret a−1; parameter bebas harus dipertahankan.
- **Keterkaitan:** Dibandingkan dengan kontradiksi Bab 12B; klasifikasi umumnya memakai Bab 10D.

</details>

<details>
<summary><strong>D. Dua parameter dan syarat kompatibilitas</strong></summary>

**Catatan:** Wilayah parameter dipisah berdasarkan koefisien dan kompatibilitas, bukan sekadar daftar contoh nilai.

**Brief:**
- **Tujuan:** Pembaca mampu menyatakan locus parameter sistem konsisten.
- **Poin bahasan:** a mengontrol koefisien; b ruas kanan; kondisi bersyarat.
- **Definisi & notasi:** x+y=1, x+ay=b memberi (a−1)y=b−1.
- **Rumus & prosedur:** jika a≠1 selesaikan; jika a=1 wajib b=1 → bedakan tak hingga/kosong.
- **Contoh & latihan:** petakan (a,b)=(2,3),(1,1),(1,2) ke tiga jenis solusi.
- **Batas & asumsi:** Hasil merupakan kondisi pada pasangan parameter, bukan hanya nilai a.
- **Keterkaitan:** Kasus dua parameter yang lebih integratif diberikan pada Bab 19C.

</details>

<details>
<summary><strong>E. Pivot nol yang dapat ditukar</strong></summary>

**Catatan:** Pilihan baris yang buruk tidak boleh ditafsirkan sebagai sifat singular dari seluruh sistem.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan kegagalan pilihan pivot dari singularitas sistem.
- **Poin bahasan:** nol pada diagonal; baris lain tak nol; pertukaran aman.
- **Definisi & notasi:** a=0 tidak otomatis membuat rank turun.
- **Rumus & prosedur:** uji baris bawah sebelum menyimpulkan kehilangan pivot.
- **Contoh & latihan:** ax+y=1, x=2 tetap unik untuk semua a, solusi (2,1−2a), termasuk a=0.
- **Batas & asumsi:** Jangan memakai rumus yang membagi a lalu menyatakan a=0 tidak ada solusi.
- **Keterkaitan:** Menggunakan pertukaran aman Bab 5A dan membedakan pivot nol dari pivot kecil pada Bab 17C.

</details>

<details>
<summary><strong>F. Memeriksa cabang parameter pada sistem asal</strong></summary>

**Catatan:** Contoh numerik berfungsi sebagai alarm tambahan setelah identitas simbolik dan cakupan cabang diperiksa.

**Brief:**
- **Tujuan:** Pembaca mampu menguji kelengkapan klasifikasi parameter.
- **Poin bahasan:** gabungan cabang menutup ℝ; cabang saling lepas; substitusi.
- **Definisi & notasi:** untuk a≠1 pada x+y=1,x+ay=2: x=(a−2)/(a−1).
- **Rumus & prosedur:** substitusi rumus simbolik → periksa a=1 terpisah → pastikan tidak ada nilai hilang.
- **Contoh & latihan:** uji a=2 memberi (0,1), a=0 memberi (2,−1), a=1 kontradiksi.
- **Batas & asumsi:** Contoh nilai hanya tes tambahan; pembuktian berlaku untuk seluruh a pada cabang.
- **Keterkaitan:** Memakai pemeriksaan substitusi Bab 5E dan pembuktian semua kasus dari Bab 12B–D.

</details>

</details>

<details>
<summary><strong>Bab 13: Banyak ruas kanan dengan koefisien yang sama</strong></summary>

**Catatan:** Memakai jejak eliminasi yang sama untuk beberapa b tanpa mengajarkan invers atau faktorisasi formal.

<details>
<summary><strong>A. Memisahkan masalah A yang sama</strong></summary>

**Catatan:** Dua ruas kanan menandai dua tugas yang berbagi koefisien, bukan tambahan persamaan untuk satu tupel.

**Brief:**
- **Tujuan:** Pembaca mampu mengenali keluarga Ax=bⱼ sebagai tugas berbeda.
- **Poin bahasan:** koefisien tetap; keluaran berubah; jejak baris dapat dipakai ulang.
- **Definisi & notasi:** b₁,b₂∈ℝᵐ; setiap xⱼ memenuhi Axⱼ=bⱼ.
- **Rumus & prosedur:** tetapkan A → tulis daftar b → jangan menjumlah b tanpa alasan.
- **Contoh & latihan:** x+y=p, x−y=q diselesaikan untuk (p,q)=(3,1) dan (1,3).
- **Batas & asumsi:** Bukan satu sistem yang menuntut satu x untuk dua b berbeda sekaligus.
- **Keterkaitan:** Menggunakan pemisahan A dan b Bab 4A dan menyiapkan pencatatan paralel Bab 13B.

</details>

<details>
<summary><strong>B. Menerapkan operasi pada semua kolom ruas kanan</strong></summary>

**Catatan:** Penghematan terjadi pada jejak operasi, sementara tiap kolom keluaran tetap dibaca sendiri.

**Brief:**
- **Tujuan:** Pembaca mampu menghemat kerja sambil menjaga konstanta konsisten.
- **Poin bahasan:** operasi sumber sama; setiap b ikut; pencatatan terpisah.
- **Definisi & notasi:** [A|b₁ b₂] mewakili dua tugas dengan A sama.
- **Rumus & prosedur:** reduksi A sambil membawa kedua b → baca dua solusi terpisah.
- **Contoh & latihan:** untuk A berbaris (1,1),(1,−1), b₁=(3,1) memberi (2,1), b₂=(1,3) memberi (2,−1).
- **Batas & asumsi:** Matriks hasil bukan invers kecuali b yang dipilih tepat kolom identitas dan A persegi invertibel.
- **Keterkaitan:** Menerapkan pembaruan konstanta Bab 3D; kaitan dengan invers dipelajari kelak di Buku 08.

</details>

<details>
<summary><strong>C. Ruas kanan kompatibel pada A singular</strong></summary>

**Catatan:** A yang sama dapat menerima satu data keluaran dan menolak data keluaran lainnya.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan b mana yang lolos kendala akhir.
- **Poin bahasan:** kolom tertransformasi; baris nol A; syarat b.
- **Definisi & notasi:** untuk A berbaris (1,2),(2,4), wajib b₂=2b₁.
- **Rumus & prosedur:** eliminasi kedua baris → tulis syarat ruas kanan → parameterisasi bila lolos.
- **Contoh & latihan:** b=(3,6) konsisten; b=(3,7) tidak konsisten.
- **Batas & asumsi:** Tidak semua b harus mendapat status sama hanya karena A sama.
- **Keterkaitan:** Memakai keanggotaan Col(A) Bab 11C serta perbandingan dua rank Bab 10B.

</details>

<details>
<summary><strong>D. Superposisi untuk solusi yang diketahui</strong></summary>

**Catatan:** Kombinasi solusi mengubah ruas kanan dengan kombinasi yang sama; ini bukan penutupan pada satu b tetap.

**Brief:**
- **Tujuan:** Pembaca mampu membangun solusi ruas kanan gabungan dari linearitas.
- **Poin bahasan:** A(su+tv)=sAu+tAv; b gabungan; keunikan terpisah.
- **Definisi & notasi:** bila Au=b₁ dan Av=b₂, maka su+tv solusi s b₁+t b₂.
- **Rumus & prosedur:** bentuk kombinasi → hitung ruas kanan → verifikasi.
- **Contoh & latihan:** solusi (2,1) untuk (3,1) dan (2,−1) untuk (1,3) memberi (4,0) untuk (4,4).
- **Batas & asumsi:** Superposisi tidak menyatakan solusi nonhomogen tertutup pada b yang tetap.
- **Keterkaitan:** Memperluas linearitas homogen Bab 8D dan menjelaskan peringatan penjumlahan solusi Bab 9B.

</details>

<details>
<summary><strong>E. Informasi rank yang dapat dipakai ulang</strong></summary>

**Catatan:** Arah solusi dapat dipakai ulang, tetapi pangkal tetap bergantung pada data keluaran yang sedang diminta.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan sifat A dari sifat pasangan A,b.
- **Poin bahasan:** nullspace tetap; rank A tetap; konsistensi tergantung b.
- **Definisi & notasi:** jumlah parameter bila konsisten tetap n−r untuk A sama.
- **Rumus & prosedur:** simpan pivot dan arah homogen → uji b → cari pangkal sesuai b.
- **Contoh & latihan:** A berbaris (1,2),(2,4) selalu ber-nullitas 1; b kompatibel memberi garis dengan pangkal berbeda.
- **Batas & asumsi:** Tidak menyalin x_p lama untuk b baru tanpa uji.
- **Keterkaitan:** Menggabungkan S=x_p+N(A) Bab 9C dengan uji kompatibilitas Bab 13C.

</details>

</details>

<details>
<summary><strong>Bab 14: Model campuran dan neraca linear</strong></summary>

**Catatan:** Menerjemahkan persamaan konservasi dan komposisi dengan unit serta syarat fisik eksplisit.

<details>
<summary><strong>A. Variabel besaran dan satuan dalam model</strong></summary>

**Catatan:** Definisi besaran dan unit ditulis sebelum koefisien supaya hasil hitung dapat dikembalikan ke situasi asal.

**Brief:**
- **Tujuan:** Pembaca mampu menetapkan arti setiap variabel sebelum merakit sistem.
- **Poin bahasan:** jumlah bahan; unit sama; data terukur.
- **Definisi & notasi:** x,y adalah massa bahan dalam kg; koefisien konsentrasi tak bersatuan.
- **Rumus & prosedur:** definisikan variabel dan unit → tulis target → pisahkan koefisien dan konstanta.
- **Contoh & latihan:** campuran x+y=10, 0,2x+0,5y=3,2 memakai total zat dalam kg.
- **Batas & asumsi:** Persamaan linear hanya jika koefisien konsentrasi diketahui tetap.
- **Keterkaitan:** Menggunakan linearitas terhadap variabel Bab 1A dan memasok model massa pada Bab 14B.

</details>

<details>
<summary><strong>B. Neraca total dan neraca komponen</strong></summary>

**Catatan:** Persamaan total dan persamaan zat terlarut memiliki makna berbeda meskipun memakai variabel yang sama.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan dua kendala yang tidak saling menggantikan.
- **Poin bahasan:** total massa; massa zat; dua syarat independen.
- **Definisi & notasi:** total zat = c₁x+c₂y.
- **Rumus & prosedur:** tulis x+y=M → tulis c₁x+c₂y=K → eliminasi.
- **Contoh & latihan:** data Bab 14A memberi x=6,y=4; cek total 10 dan zat 3,2.
- **Batas & asumsi:** Jangan memakai persen 20 sebagai pengganti 0,2 pada perhitungan massa.
- **Keterkaitan:** Penyelesaian memakai Gauss Bab 5; hasilnya masih harus disaring secara fisik pada Bab 14C.

</details>

<details>
<summary><strong>C. Kelayakan fisik setelah solusi aljabar</strong></summary>

**Catatan:** Nilai negatif dapat menunjukkan target model mustahil tanpa membuat perhitungan SPL menjadi salah.

**Brief:**
- **Tujuan:** Pembaca mampu menolak besaran negatif meskipun memenuhi persamaan.
- **Poin bahasan:** nonnegatif; batas stok; pemisahan model dan SPL.
- **Definisi & notasi:** layak berarti solusi memenuhi juga x,y≥0 dan batas fisik yang diberikan.
- **Rumus & prosedur:** selesaikan SPL → cek unit dan tanda → nyatakan ketidaklayakan, bukan salah eliminasi.
- **Contoh & latihan:** target zat 8 pada total massa 10 dengan kadar 0,2 dan 0,5 memberi x=−10,y=20, tidak layak.
- **Batas & asumsi:** Tidak menyelesaikan optimasi atau program linear; hanya menyaring solusi.
- **Keterkaitan:** Pemisahan solusi aljabar dan kelayakan dipakai kembali pada aliran Bab 15B serta tugas Bab 19D.

</details>

<details>
<summary><strong>D. Model produksi dengan tiga produk</strong></summary>

**Catatan:** Lebih banyak komponen menguji disiplin satuan dan urutan variabel, bukan memperkenalkan metode baru.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun tiga kendala sumber daya.
- **Poin bahasan:** tiap kolom produk; tiap baris sumber; total terpakai.
- **Definisi & notasi:** x₁,x₂,x₃ jumlah unit produk.
- **Rumus & prosedur:** definisikan kebutuhan per unit → bentuk tiga persamaan → selesaikan dan cek unit.
- **Contoh & latihan:** x+y+z=6, 2x+y+z=7, x+2y+z=8 memberi (1,2,3).
- **Batas & asumsi:** Model persamaan mengasumsikan sumber habis tepat; kapasitas ≤ adalah topik berbeda.
- **Keterkaitan:** Mengembangkan model Bab 14A–B dengan eliminasi tiga variabel Bab 5C.

</details>

<details>
<summary><strong>E. Pengukuran redundan dan data bertentangan</strong></summary>

**Catatan:** Pengukuran ekstra berfungsi sebagai pemeriksa kompatibilitas, bukan persamaan yang boleh dibuang ketika mengganggu.

**Brief:**
- **Tujuan:** Pembaca mampu mengevaluasi apakah data baru menambah informasi.
- **Poin bahasan:** pengukuran turunan; syarat jumlah; konflik.
- **Definisi & notasi:** data redundan tidak mengubah S; data konflik membuat S kosong.
- **Rumus & prosedur:** cek persamaan tambahan pada solusi lama → uji apakah akibat linear atau pembatas baru.
- **Contoh & latihan:** pada campuran Bab 14B, tambahkan 2x+2y=20 atau =21; yang kedua bertentangan.
- **Batas & asumsi:** Tidak otomatis mengubah data yang konflik menjadi solusi pendekatan.
- **Keterkaitan:** Memakai kriteria rank Bab 10B dan mendahului pemeriksaan titik tambahan Bab 16E.

</details>

<details>
<summary><strong>F. Mengembalikan jawaban ke pertanyaan model</strong></summary>

**Catatan:** Menyampaikan status model adalah bagian jawaban agar angka yang benar tidak diberi makna fisik yang keliru.

**Brief:**
- **Tujuan:** Pembaca mampu menuliskan interpretasi yang menyebut unit dan batas.
- **Poin bahasan:** nilai variabel; seluruh kendala; sisa sumber.
- **Definisi & notasi:** jawaban model adalah nilai besaran bersama validasi, bukan tupel tanpa arti.
- **Rumus & prosedur:** tulis hasil aljabar → beri unit → periksa neraca → sebutkan kelayakan.
- **Contoh & latihan:** tulis 6 kg bahan kadar 20% dan 4 kg bahan kadar 50%, bukan sekadar (6,4).
- **Batas & asumsi:** Tidak menambah klaim tentang biaya atau mutu yang tidak tersedia dalam data.
- **Keterkaitan:** Menggabungkan verifikasi Bab 5E, kelayakan Bab 14C, dan audit kelengkapan Bab 18F.

</details>

</details>

<details>
<summary><strong>Bab 15: Aliran jaringan dan persamaan simpul</strong></summary>

**Catatan:** Memakai konservasi lokal untuk melihat redundansi dan parameter bebas pada jaringan kecil.

<details>
<summary><strong>A. Arah aliran dan konvensi tanda</strong></summary>

**Catatan:** Konvensi tanda dibuat eksplisit sehingga kesalahan orientasi tidak tersamarkan sebagai kesalahan eliminasi.

**Brief:**
- **Tujuan:** Pembaca mampu membangun persamaan masuk sama dengan keluar.
- **Poin bahasan:** orientasi sisi; suplai; aliran bertanda.
- **Definisi & notasi:** fᵢ negatif berarti arah aktual berlawanan dari orientasi yang ditetapkan.
- **Rumus & prosedur:** gambar jaringan berpanah → tetapkan orientasi → tulis neraca tiap simpul.
- **Contoh & latihan:** satu simpul dengan masuk 5 dan keluar f₁,f₂ memberi f₁+f₂=5.
- **Batas & asumsi:** Jika arah fisik satu arah wajib, fᵢ≥0 menjadi syarat tambahan.
- **Keterkaitan:** Melanjutkan neraca besaran Bab 14A dan menyediakan persamaan bagi Bab 15B.

</details>

<details>
<summary><strong>B. Dua jalur paralel dan satu parameter</strong></summary>

**Catatan:** Satu simpul percabangan dapat menyisakan pilihan aliran; conservation tidak selalu menentukan satu angka.

**Brief:**
- **Tujuan:** Pembaca mampu menafsirkan kebebasan pembagian aliran.
- **Poin bahasan:** suplai total tetap; pembagian tidak ditentukan; rentang layak.
- **Definisi & notasi:** f₁+f₂=10 memberi (f₁,f₂)=(t,10−t).
- **Rumus & prosedur:** selesaikan aljabar → kemudian iris t dengan syarat arah fisik.
- **Contoh & latihan:** untuk aliran nonnegatif, 0≤t≤10; tunjukkan t=3 dan t=7 sama-sama layak.
- **Batas & asumsi:** Eliminasi tidak memilih pembagian terbaik tanpa fungsi tujuan.
- **Keterkaitan:** Menggunakan parameterisasi Bab 7B; pembatasan nonnegatif ini diterapkan pada tugas Bab 19D.

</details>

<details>
<summary><strong>C. Neraca simpul yang redundan</strong></summary>

**Catatan:** Rentang parameter diperoleh dari arti fisik setiap komponen, bukan ditambahkan sebagai tebakan masuk akal.

**Brief:**
- **Tujuan:** Pembaca mampu mengidentifikasi akibat menjumlahkan seluruh neraca.
- **Poin bahasan:** aliran internal saling hapus; suplai total nol.
- **Definisi & notasi:** jumlah masuk eksternal harus sama dengan keluar eksternal.
- **Rumus & prosedur:** jumlahkan persamaan simpul → hapus kontribusi sisi internal → baca syarat global.
- **Contoh & latihan:** jaringan rantai masuk 5, keluar 5 mempunyai dua persamaan identik f=5.
- **Batas & asumsi:** Tidak menyatakan semua persamaan jaringan selalu independen.
- **Keterkaitan:** Memperluas penyaringan Bab 14C dan dipadukan dengan dua neraca pada Bab 19D.

</details>

<details>
<summary><strong>D. Ketidakseimbangan suplai sebagai sertifikat konflik</strong></summary>

**Catatan:** Menjumlahkan neraca dapat memberi pemeriksaan global yang lebih cepat daripada menyelesaikan semua variabel.

**Brief:**
- **Tujuan:** Pembaca mampu menunjukkan ketidakmungkinan tanpa menghitung semua aliran.
- **Poin bahasan:** total suplai; total permintaan; kontradiksi global.
- **Definisi & notasi:** jumlah semua neraca menghasilkan 0=selisih suplai–permintaan.
- **Rumus & prosedur:** tulis neraca → jumlahkan → temukan angka tak nol.
- **Contoh & latihan:** rantai dengan suplai 5 dan permintaan 6 menuntut f=5 serta f=6.
- **Batas & asumsi:** Model keadaan tunak tanpa penyimpanan; bila ada penumpukan model perlu diubah.
- **Keterkaitan:** Ini penerapan kombinasi persamaan Bab 3C dan pendahulu sertifikat konflik Bab 19F.

</details>

<details>
<summary><strong>E. Siklus dan keluarga aliran</strong></summary>

**Catatan:** Aliran yang beredar dalam siklus mengubah nilai sisi tanpa menambah suplai dari luar.

**Brief:**
- **Tujuan:** Pembaca mampu menghubungkan sirkulasi dengan solusi homogen.
- **Poin bahasan:** tambahan sama sepanjang siklus; neraca tidak berubah; satu arah bebas.
- **Definisi & notasi:** sirkulasi homogen memberi tambahan masuk=keluar pada tiap simpul.
- **Rumus & prosedur:** tambahkan t pada semua sisi siklus berorientasi → cek neraca simpul tetap.
- **Contoh & latihan:** tiga simpul melingkar tanpa suplai memberi f₁=f₂=f₃=t.
- **Batas & asumsi:** Tidak mengajarkan teori graf lengkap atau optimasi aliran; hanya sistem kecil.
- **Keterkaitan:** Sirkulasi dibaca sebagai arah homogen Bab 8D; keseluruhan aliran menjadi translasi seperti Bab 9C.

</details>

</details>

<details>
<summary><strong>Bab 16: Interpolasi sebagai pencarian koefisien linear</strong></summary>

**Catatan:** Membedakan linear terhadap koefisien dari nonlinear terhadap titik serta memeriksa data interpolasi yang berulang.

<details>
<summary><strong>A. Koefisien polinomial sebagai variabel</strong></summary>

**Catatan:** Titik input dianggap data tetap sehingga kuadrat pada t tidak menghilangkan linearitas terhadap koefisien.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun SPL dari nilai fungsi yang diketahui.
- **Poin bahasan:** titik tetap; a,b,c tak diketahui; evaluasi linear dalam koefisien.
- **Definisi & notasi:** p(t)=a+bt+ct².
- **Rumus & prosedur:** substitusi setiap t yang diketahui → tulis persamaan dalam a,b,c.
- **Contoh & latihan:** p(0)=1,p(1)=3,p(2)=7 memberi a=1, a+b+c=3, a+2b+4c=7.
- **Batas & asumsi:** t bukan variabel solusi sistem ini; derajat maksimal dua bukan selalu tepat dua.
- **Keterkaitan:** Menggunakan definisi linear relatif terhadap variabel Bab 1A dan materi polinomial Buku 05.

</details>

<details>
<summary><strong>B. Menentukan polinomial derajat paling tinggi dua</strong></summary>

**Catatan:** Pemeriksaan pada titik input asal memastikan koefisien hasil eliminasi benar-benar membangun fungsi yang diminta.

**Brief:**
- **Tujuan:** Pembaca mampu menyelesaikan sistem koefisien dengan eliminasi.
- **Poin bahasan:** urutan a,b,c; titik berbeda; cek kembali nilai.
- **Definisi & notasi:** koefisien (a,b,c) mendefinisikan p secara tunggal.
- **Rumus & prosedur:** eliminasi dua persamaan setelah a diketahui → cari b,c → evaluasi ulang.
- **Contoh & latihan:** data Bab 16A memberi p(t)=1+t+t².
- **Batas & asumsi:** Tidak memakai rumus determinan Vandermonde; teori polinomial umum Buku 05.
- **Keterkaitan:** Menggunakan eliminasi Bab 5C dan verifikasi substitusi Bab 5E.

</details>

<details>
<summary><strong>C. Titik berulang dengan nilai sama atau berbeda</strong></summary>

**Catatan:** Mengulang input tidak memberi informasi baru kecuali nilainya justru menimbulkan konflik.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan kendala redundan dan tidak konsisten pada interpolasi.
- **Poin bahasan:** input sama; keluaran sama; konflik fungsi.
- **Definisi & notasi:** p(t₀)=u dan p(t₀)=v kompatibel iff u=v.
- **Rumus & prosedur:** bandingkan t dulu → cocokkan nilai → klasifikasikan kendala.
- **Contoh & latihan:** p(1)=3 dua kali tidak menambah informasi; p(1)=3 dan p(1)=4 mustahil.
- **Batas & asumsi:** Data berulang tidak boleh dihitung sebagai titik independen.
- **Keterkaitan:** Menerapkan redundansi Bab 1E dan baris identitas/kontradiksi Bab 4E dalam bahasa fungsi.

</details>

<details>
<summary><strong>D. Terlalu sedikit titik untuk koefisien</strong></summary>

**Catatan:** Keluarga fungsi muncul karena datanya kurang, bukan karena koefisien tidak dapat diperlakukan secara linear.

**Brief:**
- **Tujuan:** Pembaca mampu menulis keluarga interpolan alih-alih satu tebakan.
- **Poin bahasan:** tiga koefisien; dua kendala; parameter c.
- **Definisi & notasi:** p(0)=1,p(1)=3 memberi a=1,b=2−c.
- **Rumus & prosedur:** tetapkan c=t → tulis seluruh p → verifikasi kedua titik.
- **Contoh & latihan:** p(s)=1+(2−t)s+t s² untuk t∈ℝ.
- **Batas & asumsi:** Tidak menyebut satu polinomial sebagai jawaban unik jika ada parameter bebas.
- **Keterkaitan:** Menggunakan dua arah parameterisasi Bab 7E dan jumlah parameter Bab 10D.

</details>

<details>
<summary><strong>E. Data tambahan yang menguji model derajat</strong></summary>

**Catatan:** Titik pemeriksa menguji batas model derajat yang telah dipilih, bukan mengizinkan penggantian model diam-diam.

**Brief:**
- **Tujuan:** Pembaca mampu menilai kesesuaian titik keempat setelah model ditemukan.
- **Poin bahasan:** sistem tinggi; cek data tambahan; penolakan model.
- **Definisi & notasi:** koefisien hasil tiga titik adalah kandidat untuk seluruh data.
- **Rumus & prosedur:** hitung p pada titik tambahan → bandingkan nilai → putuskan konsisten/tidak.
- **Contoh & latihan:** p=1+t+t² memprediksi p(3)=13; data 13 lolos, data 14 membuat derajat ≤2 tidak cocok.
- **Batas & asumsi:** Tidak menaikkan derajat atau melakukan regresi tanpa mengubah soal secara eksplisit.
- **Keterkaitan:** Sejalan dengan pengukuran ekstra Bab 14E dan menjadi tugas mandiri pada Bab 19E.

</details>

</details>

<details>
<summary><strong>Bab 17: Hitungan eksak, pembulatan, dan residu</strong></summary>

**Catatan:** Menandai batas eliminasi tangan pada data hampiran tanpa mengambil alih analisis numerik.

<details>
<summary><strong>A. Pecahan rasional dan persamaan eksak</strong></summary>

**Catatan:** Pembaca diminta menyatakan mana angka yang dianggap eksak sebelum menilai kecocokan hasil.

**Brief:**
- **Tujuan:** Pembaca mampu mempertahankan hasil aritmetika tanpa pembulatan prematur.
- **Poin bahasan:** pecahan tereduksi; digit desimal; makna data.
- **Definisi & notasi:** 1/3 eksak berbeda dari 0,333 jika dianggap bilangan rasional tetap.
- **Rumus & prosedur:** simpan pecahan saat eliminasi → bulatkan hanya jika diminta pada jawaban.
- **Contoh & latihan:** x=1/3 memenuhi 3x=1; x=0,333 meninggalkan residu −0,001.
- **Batas & asumsi:** Tidak menyatakan semua desimal adalah aproksimasi; data 0,5 dapat tepat berarti 1/2.
- **Keterkaitan:** Menggunakan aritmetika pecahan Buku 01 dan pemeriksaan kandidat Bab 1C.

</details>

<details>
<summary><strong>B. Residu bukan galat solusi</strong></summary>

**Catatan:** Dua besaran ini hidup pada ruang yang dapat berbeda ukuran; kesamaan kecil angkanya tidak menyamakan maknanya.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan kecocokan persamaan dari kedekatan ke solusi benar.
- **Poin bahasan:** r=A x̂−b; solusi benar x; dua ukuran berbeda.
- **Definisi & notasi:** residu r∈ℝᵐ, galat e=x̂−x∈ℝⁿ.
- **Rumus & prosedur:** hitung residu dan, bila x diketahui, galat → jangan samakan.
- **Contoh & latihan:** 0,001x=1 punya x=1000; x̂=999 ber-residu −0,001 tetapi galat −1.
- **Batas & asumsi:** Angka kecil memerlukan skala; pembahasan bilangan kondisi lanjut di luar buku.
- **Keterkaitan:** Ukuran mengikuti Ax pada Bab 11A; pembahasan kondisi numerik diarahkan ke cabang Ilmu Komputer.

</details>

<details>
<summary><strong>C. Pivot kecil dan kebutuhan pertukaran numerik</strong></summary>

**Catatan:** Pertukaran pada data hampiran memiliki alasan praktis tambahan meskipun semua langkah sah secara eksak.

**Brief:**
- **Tujuan:** Pembaca mampu memberi peringatan pembagian oleh angka kecil pada data hampiran.
- **Poin bahasan:** valid eksak; pertumbuhan angka; pivoting.
- **Definisi & notasi:** pivot kecil bukan pivot nol dan tidak otomatis singular.
- **Rumus & prosedur:** bandingkan dua urutan baris secara eksak → tunjukkan ukuran pengali.
- **Contoh & latihan:** 0,001x+y=1, x+y=2: pertukaran membuat pivot pertama 1, bukan 0,001.
- **Batas & asumsi:** Tidak memberi ambang toleransi universal; algoritme stabilitas produksi ke Ilmu Komputer.
- **Keterkaitan:** Menggunakan pilihan pivot Bab 5A dan membedakannya dari hilangnya pivot pada Bab 12E.

</details>

<details>
<summary><strong>D. Data hampir redundan berbeda dari data identik</strong></summary>

**Catatan:** Selisih kecil tetap nonnol dalam masalah eksak; keputusan toleransi memerlukan konteks data yang terpisah.

**Brief:**
- **Tujuan:** Pembaca mampu mencegah penghapusan persamaan hanya karena koefisien dekat.
- **Poin bahasan:** 2 dibanding 2,001; rank eksak; toleransi kontekstual.
- **Definisi & notasi:** ekuivalensi eksak tidak sama dengan kedekatan numerik.
- **Rumus & prosedur:** kurangkan baris → pertahankan selisih nonnol → periksa akibatnya.
- **Contoh & latihan:** x+y=2, 2x+2,001y=4,001 memberi (1,1); bukan satu persamaan redundan.
- **Batas & asumsi:** Bila data berasal pengukuran, ketidakpastian harus dinyatakan; tidak mengarang toleransi.
- **Keterkaitan:** Memperjelas perbedaan redundansi Bab 1E dan parameter yang tepat menolkan pivot Bab 12B.

</details>

<details>
<summary><strong>E. Ketidakcocokan data dan batas solusi eksak</strong></summary>

**Catatan:** Mengganti tujuan menjadi pendekatan merupakan perubahan masalah yang harus disebut, bukan langkah eliminasi tersembunyi.

**Brief:**
- **Tujuan:** Pembaca mampu memisahkan tidak konsisten dari pencarian pendekatan.
- **Poin bahasan:** model eksak; data bising; least squares sebagai pertanyaan baru.
- **Definisi & notasi:** solusi eksak memenuhi semua persamaan, pendekatan meminimalkan ukuran residu yang ditentukan.
- **Rumus & prosedur:** uji konsistensi → jika konflik, laporkan kosong → nyatakan pendekatan perlu tujuan tambahan.
- **Contoh & latihan:** x=1 dan x=1,1 tidak punya solusi eksak; jangan langsung menjawab x=1,05 sebagai solusi sistem.
- **Batas & asumsi:** Penurunan proyeksi/least squares tidak di buku ini; arah teori ke ruang hasil kali dalam Buku 09.
- **Keterkaitan:** Kriteria konflik tetap Bab 10B; proyeksi dan least squares memerlukan bekal ruang hasil kali dalam Buku 09.

</details>

</details>

<details>
<summary><strong>Bab 18: Diagnosis eliminasi dan kelengkapan jawaban</strong></summary>

**Catatan:** Menguji hasil kerja yang sengaja salah, bukan mencetak ulang katalog aturan dari Bab 1–17.

<details>
<summary><strong>A. Operasi baris yang kehilangan konstanta</strong></summary>

**Catatan:** Audit dimulai dari langkah pertama yang tidak ekuivalen agar koreksi tidak menutupi sumber kesalahan.

**Brief:**
- **Tujuan:** Pembaca mampu menemukan langkah pertama yang tidak ekuivalen.
- **Poin bahasan:** audit jejak; ruas kanan tertinggal; koreksi minimal.
- **Definisi & notasi:** baris diperbesar menyimpan seluruh persamaan.
- **Rumus & prosedur:** tandai langkah salah → hitung ulang → selesaikan dan cek.
- **Contoh & latihan:** pada x+y=3,2x−y=3, audit R₂−2R₁ ditulis −3y=3; koreksi menjadi −3y=−3.
- **Batas & asumsi:** Hanya diagnosis operasi; tidak menurunkan ulang tiga operasi baris.
- **Keterkaitan:** Memakai operasi seluruh baris Bab 3D dan verifikasi akhir Bab 5E.

</details>

<details>
<summary><strong>B. Variabel bebas yang dipaksa nol</strong></summary>

**Catatan:** Satu jawaban yang benar dapat tetap gagal memenuhi tuntutan seluruh solusi.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan satu contoh solusi bukan seluruh keluarga.
- **Poin bahasan:** solusi partikular; parameter hilang; contoh tandingan.
- **Definisi & notasi:** x_p satu anggota S; S umumnya lebih besar.
- **Rumus & prosedur:** uji jawaban tunggal → temukan solusi lain → tulis keluarga lengkap.
- **Contoh & latihan:** untuk x+y=2, jawaban hanya (2,0) tidak lengkap; (0,2) juga solusi.
- **Batas & asumsi:** Gunakan Bab 7 untuk prosedur; di sini fokus deteksi ketidaklengkapan.
- **Keterkaitan:** Prosedur pemulihan keluarga berasal dari Bab 7B–E dan pangkal partikular Bab 9A.

</details>

<details>
<summary><strong>C. Baris kontradiksi yang dibuang</strong></summary>

**Catatan:** Baris yang tampak mengganggu justru dapat menjadi bukti penolakan semua kandidat.

**Brief:**
- **Tujuan:** Pembaca mampu menolak klaim solusi dari penghapusan baris bermasalah.
- **Poin bahasan:** 0=c tak nol; parameter tak relevan; kosong.
- **Definisi & notasi:** satu persamaan salah membuat irisan seluruh syarat kosong.
- **Rumus & prosedur:** identifikasi baris akhir → baca sebagai persamaan → batalkan klaim konsistensi.
- **Contoh & latihan:** audit x+y=2,2x+2y=5 yang disimpulkan garis karena satu variabel bebas.
- **Batas & asumsi:** Tidak menyamakan baris (0,0;1) dengan (0,0;0).
- **Keterkaitan:** Menggunakan pembacaan kontradiksi Bab 4E sebelum aturan jumlah parameter Bab 10D.

</details>

<details>
<summary><strong>D. Kasus parameter yang hilang saat pembagian</strong></summary>

**Catatan:** Rumus yang benar pada satu cabang belum mengklasifikasi seluruh keluarga parameter.

**Brief:**
- **Tujuan:** Pembaca mampu memulihkan cabang nol sebelum menerima rumus umum.
- **Poin bahasan:** pembagi a−1; cabang singular; syarat rumus.
- **Definisi & notasi:** domain rumus solusi dapat mengecualikan parameter yang tetap harus dianalisis.
- **Rumus & prosedur:** cari pembagi → buat cabang nol → kembali ke sistem awal.
- **Contoh & latihan:** audit x+y=1,x+ay=a yang hanya dijawab (0,1) untuk semua a; pada a=1 seluruh x+y=1 solusi.
- **Batas & asumsi:** Tidak menambah cabang yang bertentangan dengan syarat soal.
- **Keterkaitan:** Mengembalikan disiplin pembagian kasus Bab 12B–D dan pemeriksaan cakupan Bab 12F.

</details>

<details>
<summary><strong>E. Ruang kolom yang diambil dari matriks salah</strong></summary>

**Catatan:** Kesalahan pembangkit dapat ditemukan dengan menguji satu vektor terhadap garis ruang kolom asal.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan invariansi rank dari invariansi vektor pembangkit.
- **Poin bahasan:** indeks pivot benar; vektor asli; dimensi ruang ambien.
- **Definisi & notasi:** basis Col(A) berasal kolom A, bukan sembarang kolom RREF.
- **Rumus & prosedur:** cek ukuran dan keanggotaan vektor yang diklaim → ambil ulang kolom asli.
- **Contoh & latihan:** A berkolom (1,3),(2,6): RREF memberi kolom pivot (1,0), tetapi (1,0)∉Col(A); klaim basis {(1,0)} salah dan basis kolom asli yang benar {(1,3)}.
- **Batas & asumsi:** Teori basis abstrak tidak diulang; cukup penyangkal numerik.
- **Keterkaitan:** Memakai aturan kolom asli Bab 11D dan contoh perubahan ruang kolom Bab 11F.

</details>

<details>
<summary><strong>F. Audit solusi dan audit kelengkapan secara terpisah</strong></summary>

**Catatan:** Kartu pemeriksaan memisahkan kebenaran anggota, kelengkapan keluarga, dan kelengkapan kasus parameter.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun pemeriksaan akhir yang menguji dua jenis klaim berbeda.
- **Poin bahasan:** kandidat memenuhi; jumlah parameter; semua cabang.
- **Definisi & notasi:** benar sebagai anggota tidak sama dengan lengkap sebagai himpunan.
- **Rumus & prosedur:** substitusi setiap kandidat → cek parameter n−r bila konsisten → verifikasi cakupan dua arah.
- **Contoh & latihan:** audit {(2,0)} untuk x+y=2 dan keluarga (2−t,t); hanya keluarga kedua lengkap.
- **Batas & asumsi:** Kartu audit khusus SPL; tidak menjadi peta administratif antarbuku.
- **Keterkaitan:** Menggabungkan Bab 1C, Bab 7E, Bab 10D, dan Bab 12F sebelum tugas integratif Bab 19.

</details>

</details>

<details>
<summary><strong>Bab 19: Tugas integratif sistem linear</strong></summary>

**Catatan:** Menggabungkan klasifikasi, parameter, interpretasi dan pemeriksaan melalui tugas baru dengan keluaran terukur.

<details>
<summary><strong>A. Sistem tinggi dengan solusi unik yang terverifikasi</strong></summary>

**Catatan:** Dua versi data tambahan menuntut pembaca memeriksa konsistensi sebelum menyebut jawaban unik.

**Brief:**
- **Tujuan:** Pembaca mampu menyelesaikan sistem lebih banyak persamaan daripada variabel.
- **Poin bahasan:** cek konsistensi persamaan tambahan; rank penuh kolom.
- **Definisi & notasi:** A berukuran 3×2 dapat rank 2.
- **Rumus & prosedur:** eliminasi → cari solusi → uji tiga persamaan → jelaskan keunikan.
- **Contoh & latihan:** x+y=4,2x−y=2,3x=6 memberi (2,2); ubah persamaan terakhir menjadi 3x=7 dan tentukan status.
- **Batas & asumsi:** Jangan menyimpulkan konflik hanya dari m&gt;n.
- **Keterkaitan:** Mengintegrasikan sistem tinggi Bab 10C, pemeriksaan persamaan ekstra Bab 14E, dan verifikasi Bab 5E.

</details>

<details>
<summary><strong>B. Sistem lebar dengan dua arah bebas</strong></summary>

**Catatan:** Keluaran harus menyertakan kedua arah bebas agar kelengkapan tidak disembunyikan di balik beberapa titik contoh.

**Brief:**
- **Tujuan:** Pembaca mampu menyajikan seluruh keluarga dan membuktikan kelengkapannya.
- **Poin bahasan:** dua kendala; empat variabel; dua parameter.
- **Definisi & notasi:** x+z=2,y+w=3 memiliki n=4,r=2.
- **Rumus & prosedur:** tetapkan z=s,w=t → tulis vektor pangkal dan dua arah → cek semua koordinat.
- **Contoh & latihan:** (x,y,z,w)=(2,3,0,0)+s(−1,0,1,0)+t(0,−1,0,1).
- **Batas & asumsi:** Nyatakan s,t∈ℝ independen; bukan memilih beberapa sampel saja.
- **Keterkaitan:** Menggabungkan dua parameter Bab 7C, independensi arah Bab 8E, dan hitungan nullitas Bab 9F.

</details>

<details>
<summary><strong>C. Keluarga dua parameter dengan tiga jenis solusi</strong></summary>

**Catatan:** Klasifikasi harus membagi seluruh bidang parameter menjadi wilayah saling lepas dengan status yang jelas.

**Brief:**
- **Tujuan:** Pembaca mampu menuliskan klasifikasi yang lengkap dan saling lepas.
- **Poin bahasan:** parameter a,b; pivot a; ruas kanan kompatibel.
- **Definisi & notasi:** x+y=2,x+(1+a)y=b memberi ay=b−2.
- **Rumus & prosedur:** a≠0: y=(b−2)/a,x=2−y; a=0,b=2: tak hingga; a=0,b≠2: kosong.
- **Contoh & latihan:** verifikasi (a,b)=(1,3),(0,2),(0,3) lalu buktikan formula cabang.
- **Batas & asumsi:** Cabang parameter harus mencakup seluruh ℝ², bukan hanya contoh pasangan.
- **Keterkaitan:** Menggunakan eliminasi bersyarat Bab 12B–D dan audit cakupan Bab 12F.

</details>

<details>
<summary><strong>D. Neraca aliran dengan larangan nilai negatif</strong></summary>

**Catatan:** Tugas memiliki dua jawaban berbeda yang sama-sama perlu ditulis: keluarga aljabar dan bagian yang layak.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan parameter aljabar dan rentang layak model.
- **Poin bahasan:** suplai 12; kebutuhan cabang; nonnegatif.
- **Definisi & notasi:** f₁+f₂=12, f₂−f₃=5.
- **Rumus & prosedur:** f₃=t → f₂=5+t,f₁=7−t → iris nonnegatif.
- **Contoh & latihan:** keluarga (7−t,5+t,t), t∈ℝ secara aljabar; layak tepat 0≤t≤7.
- **Batas & asumsi:** Tanpa optimasi; tidak memilih satu t sebagai terbaik.
- **Keterkaitan:** Menggabungkan neraca Bab 15A–B, pembatasan parameter Bab 15B, dan kelayakan Bab 14C.

</details>

<details>
<summary><strong>E. Interpolasi dan satu pengukuran pemeriksa</strong></summary>

**Catatan:** Prediksi pada titik baru menjadi alat menolak model tanpa mengulang penyusunan koefisien dari awal.

**Brief:**
- **Tujuan:** Pembaca mampu menguji model koefisien terhadap seluruh data.
- **Poin bahasan:** derajat ≤2; tiga koefisien; data tambahan.
- **Definisi & notasi:** p(t)=a+bt+ct².
- **Rumus & prosedur:** susun dari p(0)=2,p(1)=4,p(2)=8 → temukan p → cek p(3).
- **Contoh & latihan:** p(t)=2+t+t² memberi p(3)=14; jelaskan mengapa data tambahan p(3)=15 menolak model.
- **Batas & asumsi:** Tidak mengubah derajat atau merata-ratakan data ketika soal meminta solusi eksak.
- **Keterkaitan:** Memadukan interpolasi Bab 16A–B dan pemeriksaan batas derajat Bab 16E.

</details>

<details>
<summary><strong>F. Sertifikat konflik dari kombinasi persamaan</strong></summary>

**Catatan:** Kontradiksi disajikan sebagai sertifikat singkat yang dapat diperiksa tanpa mempercayai seluruh jejak eliminasi.

**Brief:**
- **Tujuan:** Pembaca mampu memberikan alasan ketidakkonsistenan yang dapat diperiksa langsung.
- **Poin bahasan:** kombinasi ruas kiri nol; ruas kanan tak nol; argumen tanpa semua solusi.
- **Definisi & notasi:** jika kombinasi persamaan menghasilkan 0=c≠0 maka S=∅.
- **Rumus & prosedur:** pilih koefisien kombinasi → tulis hasil di dua ruas → nyatakan kontradiksi.
- **Contoh & latihan:** x+y+z=1, x−y+z=2, 2x+2z=4: jumlah dua pertama mengharuskan 2x+2z=3, bertentangan dengan 4.
- **Batas & asumsi:** Sertifikat cukup membuktikan kosong; tidak menyatakan persamaan ketiga selalu independen.
- **Keterkaitan:** Menggunakan kombinasi reversibel Bab 3C dan makna baris kontradiksi Bab 4E; berbeda dari pencarian solusi Bab 5.

</details>

</details>

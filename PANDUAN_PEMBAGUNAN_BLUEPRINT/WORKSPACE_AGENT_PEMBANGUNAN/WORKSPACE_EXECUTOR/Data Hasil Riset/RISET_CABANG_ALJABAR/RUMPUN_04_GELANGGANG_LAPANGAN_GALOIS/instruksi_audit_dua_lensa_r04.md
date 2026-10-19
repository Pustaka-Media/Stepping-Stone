# Instruksi audit seluruh Brief Rumpun04 — dua lensa

## 1. Mandat, identitas dan snapshot

MODE AUDIT SAJA. Audit seluruh Brief Rumpun04 Gelanggang, Lapangan & Galois, Buku17–22, dengan dua lensa wajib: (1) kebenaran materi/pembahasan; (2) pembahasan berulang dan tumpang tindih.

Repository: `pusakamediaid-dotcom/PANDUAN_KERJA_ARENA_AGENT`.
Branch produk: `arena/b05be8bf-panduan-kerja-arena-agent`.
Snapshot produk: `30dd65ec9a7dc531c79bf70cc04e8a5ba2fdd86e`.
Branch Auditor boleh berbeda; jangan berpindah atau menyamakan branch. Catat snapshot yang sungguh diperiksa, bukan hanya nama branch yang dapat bergerak.

## 2. Target lengkap dan gerbang kelengkapan

Periksa keenam target berikut:

- `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/04. Gelanggang, Lapangan & Galois/Blueprint Buku 17.md`
- `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/04. Gelanggang, Lapangan & Galois/Blueprint Buku 18.md`
- `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/04. Gelanggang, Lapangan & Galois/Blueprint Buku 19.md`
- `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/04. Gelanggang, Lapangan & Galois/Blueprint Buku 20.md`
- `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/04. Gelanggang, Lapangan & Galois/Blueprint Buku 21.md`
- `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/04. Gelanggang, Lapangan & Galois/Blueprint Buku 22.md`

**Snapshot ini belum memuat Brief untuk seluruh rumpun.** Penghitungan target aktual: Buku17 mempunyai94 Brief, Buku18 mempunyai101 Brief, Buku19–22 masing-masing0. Dengan demikian195 Brief tersedia untuk pemeriksaan substantif; empat buku masih kerangka, bukan Brief yang telah lulus atau selesai diaudit.

Mulai dengan inventaris aktual Bab/Subbab/Brief tiap buku. Audit semua195 Brief yang tersedia tanpa sampling sebagai pengganti cakupan penuh. Catat Buku19–22 sebagai BELUM DIBANGUN/TIDAK DAPAT DIAUDIT SUBSTANSINYA. Jangan mengarang isi untuk mengisi kekosongan, memberi skor kelulusan pada unit yang tidak ada, atau menyatakan seluruh Rumpun04 lulus. Audit ulang empat buku itu setelah produknya tersedia pada snapshot lanjutan. Kekurangan cakupan yang sudah diakui tetap menghalangi kesimpulan selesai seluruh rumpun; bedakan dari temuan kebenaran pada isi yang ada.

## 3. Berkas rujukan dan metode baca

Baca panduan `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/README.md`, terutama Pasal6–8,17–19,22,39–40. Baca seluruh Catatan, tujuh label Brief, judul dan metadata terkait, bukan hanya daftar Bab.

Baca `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/README_STATUS_R04.md`, bagian1–7. Data berikut berada di:

`PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_04_GELANGGANG_LAPANGAN_GALOIS/`

- `indeks_riset_r04.md`, seluruh `catatan_riset_buku_17.md` sampai `catatan_riset_buku_22.md` dan bekal JSON masing-masing: judul/cakupan, ownership, celah pembuktian dan prasyarat; bukan produk Brief untuk buku yang belum dibangun.
- `sumber_riset_r04.json`, `sumber_pembangunan_r04.json`: URL immutable, pembacaan aktual, konvensi dan penurunan lokal.
- `field_brief_buku_17.txt`, `field_brief_buku_18.txt`, spec/export masing-masing: sumber authoring dan metadata tersembunyi.
- `baseline_pembangunan_r04.json`, `hasil_pembangunan_r04.json`, `registry_contoh_r04.json`, `review_authoring_r04.json`, `daftar_tunggu_r04.md`: provenance, cakupan uji serta batas klaim. PASS Executor bukan approval Auditor.

Bangun matriks cakupan per Brief dengan ID B17-01A dan seterusnya, lokasi/jangkar, status kedua lensa, klaim numerik, sumber verifikasi serta batas pemeriksaan. Tambahkan baris status per buku yang belum mempunyai Brief, tanpa menciptakan ID Subbab fiktif.

## 4. Lensa pertama — kebenaran materi/pembahasan

Periksa seluruh definisi, kuantor, konvensi, hipotesis lokal, arah implikasi, rumus, urutan argumen, contoh, hasil hitungan dan latihan. Pastikan langkah yang diminta dapat menghasilkan kesimpulan yang dijanjikan tanpa prasyarat tersembunyi atau sirkularitas.

Prioritas isi yang tersedia:

1. Ring umum boleh tanpa1; subring umum versus unital; identitas internal versus ambient. Produksi membolehkan ring nol sebagai ring ber-1 dengan1=0, sedangkan istilah with unity sumber mensyaratkan1≠0. Nilai konsistensi pilihan tersebut, bukan menganggap perbedaan konvensi otomatis salah. Field/domain wajib komutatif ber-1 nonnol. Homomorfisme umum tidak harus menjaga1; unital diberi label eksplisit.
2. Pembatalan tambah versus kali, unit dua sisi, regular versus unit, nilpoten/idempoten/nol-pembagi. Argumen injektif⇒surjektif dan rasio ukuran quotient harus mempunyai syarat finite yang benar.
3. Matriks, fungsi pointwise, product ring, center/centralizer dan pasangan kuadrat nol. Bedakan operasi fungsi dari komposisi serta selisih ring AB−BA dari komutator grup. Pastikan koefisien/ambient dan sisi perkalian tepat.
4. Polynomial formal versus fungsi finite; leading coefficient dan derajat product; modulus dan karakteristik. Gcd unik hanya setelah normalisasi monik. Periksa B18-13F sebelum B18-13G: lemma invers quotient tidak boleh bergantung theorem Buku19 yang belum tersedia.
5. Kernel berada di domain; image tidak otomatis seluruh codomain. Image ideal membutuhkan onto untuk menjadi ideal codomain, preimage ideal tidak. Ideal kiri/kanan berbeda dari dua sisi; contoh M2(Q) dan T2(Q) harus menjaga ambient.
6. Product kelas wajib bebas wakil; subring arbitrary bukan modulus quotient ring. Theorem pertama ke image; theorem kedua memakai S subring dan I ideal; theorem ketiga memerlukan J⊆I. Tipe kelas, kernel map faktor dan quotient dua tahap jangan disederhanakan secara tidak sah.
7. Ideal prima/maksimal proper, ring komutatif ber-1. Pisahkan field dari domain dan implication maksimal⇒prima dari converse yang memerlukan syarat tambahan. M2(Q) nonkomutatif bukan bantahan theorem commutative.
8. CRT: map, kernel, witness surjektivitas av+bu, comaximality, I∩J=IJ dan induksi finite. Uji mod4,6 ketika onto gagal serta evaluasi polynomial pada dua titik berbeda/berimpit.

Hitung ulang semua klaim numerik contoh sejauh memungkinkan menggunakan arithmetic exact; catat mana yang belum diverifikasi. Untuk theorem umum, periksa proof logis dan sumber, bukan hanya contoh finite. Bedakan proof yang terbaca di sumber, statement saja, derivasi lokal serta fixture. Jangan memperlakukan tidak adanya bukti sebagai kesalahan faktual yang sudah terbukti.

Gunakan sumber teori primer/otoritatif dengan URL dan bagian yang sungguh dibaca. Judson rings/poly satu karya, bukan dua sumber independen. GitHub hanya hosting; Sage tidak dijalankan. Jangan mengklaim penelusuran web atau triangulasi yang tidak dilakukan. Untuk kerangka Buku19–22 hanya nilai konsistensi judul/batas/ownership dan kesiapan riset; jangan mengaudit proposisi yang belum ditulis.

## 5. Lensa kedua — pembahasan berulang dan tumpang tindih

Bandingkan antarlabel satu Brief, antarSubbab, antarBab dan antarBuku; gunakan konten aktual. Bandingkan dengan pemilik prasyarat/kelanjutan secukupnya melalui metadata atau bagian relevan, bukan membaca cabang lain tanpa kebutuhan.

- Tujuan harus menyatakan tugas, objek, kondisi dan keluaran; bukan verba yang ditempel pada judul. Poin bahasan harus menjadi cakupan berbeda yang substantif, bukan judul dan Definisi yang disalin. Batas tidak boleh berupa salinan mekanis batas Bab yang menghilangkan hipotesis lokal. Keterkaitan harus menyebut alat/hasil nyata dan ownership, bukan rantai pendahulu-penerus kosong.
- Cari contoh/peta/angka yang diulang dengan tugas kognitif sama. Nama objek atau perubahan modulus saja tidak membuktikan nilai tambah. Reuse dibolehkan bila pengantar singkat, penggunaan prasyarat atau pendalaman benar-benar berbeda; tunjukkan kontribusi baru secara spesifik.
- Periksa cluster matrix units: preview, formula indeks, selisih product/trace, nol-pembagi, uji subring, ideal satu sisi dan isolasi entri ideal dua sisi. Uji apakah pembagian unit memberi kedalaman atau hanya mengulang hasil kali yang sama.
- Bandingkan konstruksi pasangan B17-18 dengan identifikasi quotient B18-13E; produk ring dengan CRT; subring umum/unital dengan kernel/ideal; contoh residu dengan klasifikasi ideal. Periksa apakah contoh pendukung berubah menjadi pengajaran ulang penuh tanpa fungsi baru.
- Jaga ownership: Buku17 definisi/contoh/subring; Buku18 ideal/kernel/quotient/isomorfisme; Buku19 domain/ED/PID/UFD/Bézout; Buku20 ekstensi/derajat/normalitas/klosur; Buku21 Galois/solvabilitas; Buku22 finite fields/primitive polynomial. Buku19–22 belum memiliki isi untuk dibandingkan secara substantif, sehingga tandai pembandingan itu tertunda, bukan bebas overlap.
- Jangan mengambil alih faktorisasi elementer Buku05, matriks Buku08, grup Buku12–16, Noetherian/dekomposisi primer Buku24, spektrum Buku25, kode/kripto Buku34–37, Teori Bilangan atau Geometri. Sebut lokasi ganda dan alasan bila ada pengambilalihan materi.

Untuk setiap cluster, klasifikasikan: pengulangan diperlukan, dapat diterima dengan pendalaman, duplikasi tak perlu, atau konflik definisi/ownership. Catat seluruh lokasi terdampak, jangkar, materi sama, fungsi baru yang ada/tidak ada dan usulan konkret: rujuk, ringkas, pindahkan, gabung atau ganti tugas. Jangan menghapus pengulangan pedagogis yang diperlukan secara membabi buta.

Audit penuh tetap wajib. Sebagai pemeriksaan manual tambahan, pilih20 Brief per buku yang tersedia untuk Poin, sekurang-kurangnya10% Tujuan serta satu dependency per Bab; catat pemilihan dan hasil. Jangan mengganti penilaian semantik dengan uniqueness string, regex atau angka kemiripan tanpa bukti isi.

## 6. Batas kewenangan dan eksekusi aman

Auditor hanya membaca produk dan menulis hasil di workspace Auditor sendiri. Jangan edit target, sumber authoring, spec/export, laporan/status Executor, validator atau workspace Executor. Jangan menjalankan build/uji yang menulis artefak Executor. Baca kode untuk memahami pemeriksaan lokal; hitung ulang secara independen di workspace sendiri.

Validasi read-only dari workspace Executor boleh memakai `python3 -B bangun_r04.py validate`; cakupan alat ini hanya Buku17–18, bukan enam buku. `-B` mencegah penulisan bytecode. Jangan menyatakan validasi alat membuktikan seluruh matematika atau kelengkapan seluruh rumpun. Jangan melonggarkan validator, berpindah branch, merge/close PR17, atau menandai temuan R03 selesai.

## 7. Format temuan dan bukti

Pisahkan temuan wajib dari saran opsional. Tiap temuan wajib memuat ID, prioritas P0/P1/P2 sesuai Pasal22, lensa, buku/Bab/Subbab/label, jangkar aktual, bukti, alasan/dampak, sumber bila faktual, instruksi perbaikan spesifik dan cara memverifikasi. Hindari duplikat akar masalah; satu temuan sistemik boleh mencantumkan seluruh lokasi yang dibuktikan.

Buat artefak di workspace Auditor: laporan dua lensa, matriks cakupan seluruh Brief tersedia plus status buku kosong, hasil verifikasi klaim numerik/teori dan ledger sumber. Catat snapshot produk serta branch/commit audit. Bedakan kesalahan terbukti, kekurangan pembuktian, penilaian editorial dan keterbatasan verifikasi. Jangan mengarang temuan atau kutipan.

## 8. Keputusan dan serah-terima

Berikan keputusan terpisah untuk kebenaran dan overlap pada masing-masing buku yang mempunyai produk; laporkan bagian yang belum dapat disimpulkan. Buku19–22 tetap belum dibangun pada snapshot ini. Tidak boleh menyatakan seluruh Brief Rumpun04 selesai diaudit atau seluruh rumpun layak hanya karena Buku17–18 lulus.

Serahkan rujukan path lengkap, branch Auditor, commit audit, snapshot produk dan bagian relevan kepada Operator. Ikuti Pasal40: artefak repository tidak disalin ke chat. Temuan wajib diteruskan ke Executor untuk perbaikan sumber, rebuild, uji dan commit/push; audit ulang berdasarkan snapshot perbaikan. Saat Brief Buku19–22 tersedia, lanjutkan cakupan kedua lensa pada snapshot baru, termasuk pembandingan lintas keenam buku yang sebelumnya belum mungkin dilakukan.

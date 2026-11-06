# R09 — tindak lanjut parsial temuan T1–T9

## 1. Status dan provenance

**MANDAT BELUM SELESAI. Seluruh temuan tetap terbuka menunggu Auditor.** Buku29–33 dan Rumpun06 tetap BELUM_LULUS. `PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN` hanya menyatakan pemeriksaan yang benar-benar dijalankan, bukan kelulusan seluruh acceptance criteria. Review R09 berstatus `BELUM_LULUS_MENUNGGU_AUDIT_INDEPENDEN_R09`; `export_independent=false`.

- Input R08: `efbf240fc3694f99fb8854a9651c4bc2df35ecca`.
- Audit R08 independen yang menjadi rujukan: `6dbec1258c4a736df294b250c1fde254dca54722`.
- Snapshot isi/artefak R09 yang diukur: `8d6c8f750a12fc7ed83721e921d36f96cab2b3bb`.
- Branch Executor: `arena/b05be8bf-panduan-kerja-arena-agent`.
- Repository: `pusakamediaid-dotcom/PANDUAN_KERJA_ARENA_AGENT`.

Tidak ada perubahan pada artefak R08. Builder baru membaca spec R08 sebagai input immutable dan menulis artefak `_r09`; hanya target produksi Buku29–33 yang diperbarui pada jalur kanonik. Tidak ada download sumber matematika baru, eksekusi Sage/GAP/Lean, atau penutupan temuan oleh Executor. Pengambilan artefak Auditor via GitHub bukan pengambilan sumber matematika.

## 2. Perubahan yang benar-benar dilakukan

- `cards_authoring_r09.json`: authoring penuh **B29-02A sampai B29-02E**, meliputi definisi sebelum notasi, tujuan operasional, contoh dan latihan, prosedur, batas, orientasi penggunaan, serta pemeriksaan lokal. Ini menanggapi jangkar dual/dual ganda pada T1; tidak menyatakan seluruh sisa buku telah ditulis ulang.
- `cards_prosedur_r09.txt`: menulis ulang **41 unit** yang kedua langkahnya tanpa simbol menurut detector Auditor. Tiap langkah baru lebih dari 90 karakter dan mengoperasikan ekspresi matematis; daftar lengkap tersedia di bukti lokal. Termasuk delapan unit authored yang disebut pada T5.
- Hipotesis B33-06D diperjelas: himpunan pembangkit A tak kosong, agar irisan sublattice tidak keliru dianggap pasti tak kosong hanya karena keluarga calon tidak kosong. Domain endomorfisme pada prosedur B31-07D diperjelas sebagai T:V→V.
- `bangun_perbaikan_r09.py`: memperbaiki format Alat/Pemakai, pemisah sebelum Catatan, penyambung imperatif, dan gluing yang disebut pada T9. `—` berarti tidak ada edge tercatat pada graf saat ini, **bukan** hasil review bahwa materi tidak pernah digunakan.
- Registry baru menambahkan **9 kasus terikat klaim contoh**. Actual dibaca dari pernyataan hasil dalam teks dengan regex yang berjangkar; expected dihitung dari definisi koordinat, bentuk bilinear/trilinear, transpose, atau pasangan Gaussian integer. Masukan/definisi contoh juga dijaga agar perubahan input tidak diam-diam memakai expected lama. Bukan pencarian substring angka kecil sembarang.

**Bukti hitungan authoring, daftar prosedur, dan kasus:** `uji_perbaikan_r09.py` → `bukti_r09/metrik_lokal_r09.json` dan `bukti_r09/uji_r09.txt`. Jangan menghitung penggantian stub atau whitespace sebagai authoring penuh.

## 3. Peta T1–T9, hasil, dan residual

Semua angka before/after pada tabel, kecuali jumlah edge dan raw checker yang disebut terpisah, dihasilkan `uji_perbaikan_r09.py` → `bukti_r09/metrik_lokal_r09.json`. Fungsi langkah/fragmen/slot/tujuan memakai definisi dari skrip Auditor asli tanpa mengedit berkasnya. Pemeriksaan penuh `ukur_audit_r08.py` juga dijalankan unchanged melalui scratch filename mapping; hasilnya ada pada `bukti_r09/ukur_auditor_asli_r09.txt/.json`.

| Temuan | Hasil sebelum → sesudah | Residual dan keputusan Executor |
|---|---|---|
| **T1 — cakupan** | Authoring penuh **117→122**, belum authored **388→383**; definisi hanya notasi **388→383**; Tujuan formulaik **271→270**, berkutip **382→377**; fragmen contoh duplikat **233→230** | **BELUM SELESAI.** Baru bab dual Buku29 ditulis ulang. Sisa per buku: **B29 65, B30 69, B31 72, B32 86, B33 91** (`ukur_auditor_asli_r09.txt`). Tidak ada klaim 505 unit selesai. Penulisan sisa harus tetap per unit, bukan padding definisi atau penggantian kata agar metric lulus. |
| **T2 — graf** | Himpunan **1698 edge** tetap sama; metadata masih kandidat belum direview dan verified count tetap null (`cek_graf_r09.txt`, `ukur_auditor_asli_r09.json`) | **BELUM DIKERJAKAN secara substantif.** Tidak mengarang alasan edge, menetapkan angka verified, atau mengubah status review menjadi COMPLETED. Review kebutuhan intra/antar-Bab dan rujukan lintas buku masih wajib. |
| **T3 — registry** | **745→754 kasus**, tambahan **9** kasus baru mencakup B29-01A–D dan B29-02A–E; berkas tidak lagi byte-identik | **BELUM SELESAI.** Masih di bawah minimum **862** dan masih ada **113 unit authored** tanpa kasus baru yang benar-benar menguji klaim contohnya. Daftar ID tepat ada pada `authored_without_new_claim_test_ids`. Tidak menghitung cakupan fixture historis sebagai pengujian contoh baru. |
| **T4 — Orientasi** | Pemisah `. ; Catatan` **117→0**; penyambung `Lanjutkan dengan` **117→0**. Diubah menjadi imperatif baku `Selanjutnya, …` dan titik sebelum delimiter slot dihapus | **BELUM SELESAI.** Restatement Tujuan→Orientasi masih **117→117**, dan salinan latihan pada orientasi lama belum diganti jembatan penggunaan. Perbaikan grammar bukan penyelesaian masalah isi. Orientasi baru pada bab dual menyebut penggunaan spesifik, tidak membuat edge prasyarat baru. |
| **T5 — prosedur** | Unit kedua langkah tanpa simbol **41→0**; tetapi langkah individual tanpa simbol masih **237→155**, median **64→66 karakter**, langkah <30 karakter **52→50** | **BELUM SELESAI.** Perbaikan seluruh kelompok tanpa simbol tercapai, tetapi prosedur lain belum ditulis ulang menyeluruh. Target median >90, langkah pendek 0, tiap langkah bersimbol, dan bahasa Indonesia seluruh prosedur belum tercapai. Tidak menyamakan nol unit tanpa simbol dengan nol langkah tanpa simbol. |
| **T6 — Catatan** | Templat `Titik verifikasi Bab:` **388→383**; string Catatan slot unik **201→205**; Catatan Subbab identik Catatan slot **113→113** | **BELUM SELESAI.** Pemeriksaan lokal hanya ditambahkan pada authoring baru; mayoritas catatan lama belum disentuh. Tidak menambahkan ID atau variasi kosmetik untuk mengejar keunikan. |
| **T7 — Alat non-ID** | Nilai Alat tidak sesuai skema ID/`—` **6→0** | **Target skema lokal tercapai, menunggu Auditor.** Validator membaca nilai slot dalam Brief, menerima daftar ID atau `—`, dan mutan prosa root ditolak. Tidak menambah backlink ke Buku28 yang dilindungi. |
| **T8 — Pemakai** | Frasa `tidak dicatat` **70→0**, diganti sentinel `—` bila daftar users kosong; unit nonpenutup tanpa pemakai **65→65** | **BELUM SELESAI.** Ini hanya perbaikan tipe nilai dan kejujuran representasi graf, bukan pengadaan kelanjutan materi. Sisi balik harus dibangun dari review T2; tidak membuat edge palsu agar semua unit mempunyai pemakai. |
| **T9 — gluing** | Semua literal `ke(`, `dengan−`, `cekΣ`, `dan(`, `,(`, `⊗(` menjadi **0**; detector kata-fungsi+simbol terkurasi **69→0** | **Target literal lokal tercapai, cakupan umum belum diklaim.** Detector kini memeriksa simbol dan tanda kurung pada kata fungsi tertentu, bukan hanya digit. Analisis umum semua huruf kecil→simbol dengan deklarasi fungsi sebagai pengecualian belum lengkap. Multiplicity ditulis `d_i = dim V_i` pada B31-12D. |

Tidak ada satu pun temuan yang dinyatakan tertutup oleh tabel ini. Alasan residual adalah pekerjaan authoring/review yang belum dilakukan, bukan ambang yang dilonggarkan. Tidak ada klaim bahwa penggantian notasi/stub menyelesaikan mutu pedagogis.

## 4. Pemeriksaan dan batas reproduksi

### Pemeriksaan lokal baru

`uji_perbaikan_r09.py` → `bukti_r09/uji_r09.txt`, `metrik_lokal_r09.json`, dan `hash_target_r09.json`:

- **1010 langkah unik**, tepat dua langkah per unit.
- **1026 berkas terlindung** dan **24 anchor** tetap dijaga helper historis yang tidak diedit.
- **745 kasus fixture historis** dieksekusi ulang melalui fungsi murni, bukan driver pembangunan historis. Hasil encoded exact dibandingkan dengan registry historis.
- **9 kasus klaim baru** dieksekusi pada hasil render sumber; seluruh pasangan actual/expected sama. Bilangan kompleks pada contoh Hermitian memakai pasangan integer, tanpa float.
- **20 output** idempotent.
- **5 mutan** ditolak: prosa pada Alat root, gluing kata-simbol, angka contoh salah, anchor kritis hilang, dan definisi input contoh berubah. Hasil pembangunan mencatat mutan baru ini, tidak mewarisi angka uji historis sebagai hasil baru.
- Hash target cocok pada ledger, review, hasil, dan books[target_sha256]; pasangan hash before/after seluruh target dan hash Buku28 disimpan.
- Diff terhadap input R08 membatasi modifikasi berkas historis hanya pada target Buku29–33; semua tambahan lain adalah artefak baru.

Pemeriksaan ini tidak memverifikasi semua contoh maupun semua bukti. `PASS_LOKAL` hanya berlaku pada assertion yang tertulis. Duplikasi contoh dan mutu prosedur yang belum memenuhi target tetap dicatat sebagai gagal mutu, tidak disembunyikan oleh build sukses.

### Skrip Auditor asli

`ukur_auditor_r09.py` menjalankan salinan read-only yang dipin ke commit Auditor pada §1. Command/SHA/output terdapat pada `bukti_r09/manifest_auditor_r09.json`. Tidak ada skrip Auditor yang diubah.

- Parser, struktur, graf, prosedur, restate, amplifikasi R08→R09, dan numerik historis dijalankan; raw semuanya disimpan.
- `verifikasi_r07_69.py` → `verifikasi_historis_r09.txt`: **111 lulus**, bukan pengujian seluruh isi R09.
- `cek_artefak_r08.py` pada view R09 → `cek_artefak_kontrak_r08_pada_view_r09.txt`: **73 assertion, 5 FAIL**, walaupun exit code skrip 0. FAIL: jumlah kasus, fase perbaikan, input_snapshot, audit_reference_commit, dan review status. Ekspektasinya khusus R08; nilai R09 tidak dipalsukan untuk memperoleh PASS. Target jumlah/cakupan registry baru T3 juga tetap gagal secara substantif menurut §3.

Mapping di `mapping_view_r09.json` hanya menyalin isi artefak R09 ke nama R08 hardcoded di scratch `/home/user/r09_audit_view`. Tidak menimpa repo maupun Auditor; status, hitungan, dan ambang tidak diubah. Hasil mapping bukan snapshot produksi dengan nama asli.

**Keterbatasan skrip lama:** `ukur_audit_r08.py` mengisi `registry.kasus_baru_untuk_contoh_authored=0` secara literal, berdasarkan kondisi R08 dahulu. Raw ini tetap disimpan apa adanya; bukan pengukuran kasus baru R09. Untuk kasus baru gunakan eksekusi fixture terikat teks dan daftar kasus pada bukti lokal, bukan field hardcoded itu. Demikian pula hitung unit “berubah substantif” berdasarkan setiap perbedaan field dapat bertambah akibat penggantian sentinel atau kalimat penyambung; tidak dipakai sebagai bukti authoring penuh. Populasi authored dan daftar kartu lengkap adalah batas klaim cakupan yang lebih ketat.

Build awal gagal karena tiga langkah belum memiliki simbol yang ditangkap detector; diperbaiki dengan menuliskan relasi himpunan yang memang dioperasikan, bukan menambahkan angka acak. Raw kegagalan dipertahankan. Runner audit awal juga gagal karena Python tidak mendukung parameter `extractall(filter=...)`; runner milik Executor diperbaiki dengan validasi path dan tipe anggota archive sebelum ekstraksi. Skrip Auditor tidak disentuh.

## 5. Reproduksi dan pekerjaan berikutnya

Dari root repository:

```bash
W='PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR'
python3 -B "$W/bangun_perbaikan_r09.py" validate
python3 -B "$W/bangun_perbaikan_r09.py" build
python3 -B "$W/uji_perbaikan_r09.py"
python3 -B "$W/ukur_auditor_r09.py" 8d6c8f750a12fc7ed83721e921d36f96cab2b3bb \
  --audit-dir /home/user/audit_r08_indep
```

Audit-dir adalah salinan read-only dari commit Auditor pada §1. Runner menggunakan git archive lokal untuk snapshot, bukan unduhan sumber matematika. Jangan menjalankan builder R08 untuk meregenerasi R09, karena output historisnya memang berbeda.

Urutan pekerjaan sisa: lanjutkan authoring Buku29 dan seterusnya; tulis pengujian klaim untuk tiap contoh yang dikerjakan; review graf dengan alasan edge; ganti Orientasi dengan jembatan pemakaian; tulis Catatan lokal; lanjutkan seluruh prosedur pendek/tanpa operasi dan review istilah. Semua target T1–T9 dari mandat tetap berlaku. Tidak ada permintaan agar Auditor menerima residual ini sebagai kelulusan.

## 6. Pasal40

Path utama:
`PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_06_ALJABAR_KHUSUS/`

Berkas: `laporan_perbaikan_r09.md`, `metrik_perbaikan_r09.json`, dan `bukti_r09/`. Baca **§1 dan §3** terlebih dahulu. Commit final dokumentasi/bukti disampaikan pada handoff setelah push; snapshot isi/artefak di §1 tidak boleh berubah oleh commit dokumentasi. PR tidak di-merge atau ditutup.

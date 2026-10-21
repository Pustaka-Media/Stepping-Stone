# Laporan Executor R08 — perbaikan parsial Buku 29–33

## 1. Keputusan dan batas serah-terima

**MANDAT R08 BELUM SELESAI. Bukan permintaan penutupan temuan.**

- Status pemeriksaan lokal: `PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN`.
- `review.status`: `BELUM_LULUS_MENUNGGU_AUDIT_INDEPENDEN_R08`.
- `export_independent=false`.
- Buku 29, 30, 31, 32, 33 serta Rumpun 06 tetap **BELUM_LULUS** menurut putusan independen. Hanya Auditor berwenang mengubah putusan atau menutup temuan.
- Snapshot isi/artefak yang diukur: `1a152de73ae5640cad555235f0ccd5c57c96529d`. Commit dokumentasi/bukti sesudahnya tidak boleh mengubah target atau generator yang telah diukur.
- Pembanding isi R07: `1100d555657b3988b5fde0e9a150253d5bf1658f`; pembanding R06: `98916e31fca51c1ac65a6ed4c29106aeecd9f9ee`; referensi Auditor: `347ee5fb8b69f36a1e1d30ffb61eb5e555f4cbfc`.

Laporan ini menyerahkan kemajuan yang dapat direproduksi, **bukan seluruh hasil yang diminta mandat**. Alasannya bukan perubahan ambang: penulisan dan review matematis per unit belum dikerjakan untuk seluruh cakupan, dan review necessity graf belum dilakukan. Mengisi sisa dengan kalimat generik atau menambah kosakata judul Alat hanya untuk melewati detector sengaja tidak dilakukan. Kekurangan tetap dicatat di bawah.

## 2. Operasi dan berkas

Builder baru `WORKSPACE_EXECUTOR/bangun_r06_lanjutan_r08.py` membaca spec R07 sebagai input immutable dan mengimpor helper render/check/fixture murni; tidak menjalankan driver/CLI historis yang menulis output R07. Semua output baru bersufiks `_r08`, kecuali target produksi Buku 29–33 yang memang ditugaskan.

Operasi substantif:

- `cards_prioritas_r08.txt`: **117 unit** ditulis ulang untuk contoh, latihan, tujuan assessable, definisi objek sebelum notasi lokal, batas, dan jebakan unit. **80 unit** dalam seluruh bab prioritas tercakup. Ada **388 unit** yang belum memperoleh authoring isi contoh R08. Bukti: `ukur_perbaikan_r08.py` → `bukti_r08/cakupan_authoring_r08.json` (daftar ID lengkap, bukan estimasi).
- `cards_prosedur_r08.json`: **11 unit** mendapat dua langkah matematis lebih panjang dan eksplisit; tidak mengklaim seluruh prosedur telah diperbaiki. Bukti: script dan berkas cakupan yang sama; render/check oleh `bangun_r06_lanjutan_r08.py` dan `uji_perbaikan_r08.py` → `bukti_r08/regresi_executor_r08.txt`.
- Contoh B29-01C sekarang benar-benar tiga slot; B32-12D memuat perhitungan complement atom dan latihan; catatan editor B32-12C/B33-13B diganti perhitungan matematis. Ini adalah authoring lokal, bukan atribusi bukti baru kepada sumber historis.
- Normalisasi spasi memakai helper prosa historis serta regex kata-fungsi+digit Auditor. **23 perubahan blok contoh hanya whitespace**, tidak dihitung sebagai authoring substantif. Bukti: `ukur_perbaikan_r08.py` → `bukti_r08/cakupan_authoring_r08.json`.
- Istilah `map/meet/proof/case/criterion` pada kartu baru diterjemahkan menjadi `peta/temu/bukti/kasus/kriteria`. Judul kanonik tidak diganti. Ini bukan klaim seluruh prosa Inggris sudah disunting.

Artefak baru: `spec_buku_29_r08.json` sampai `spec_buku_33_r08.json`, pasangan `export`, graf/registry/hasil/review/ledger `*_r08.json`, `metrik_perbaikan_r08.json`, dan `bukti_r08/`. Ledger baru menambah `verification_phases` dan hash input historis, tanpa menulis ulang ledger lama.

## 3. Peta temuan → operasi → hasil → bukti

**Konvensi bukti numerik:** sebelum yang sebanding dihitung ulang oleh `ukur_perbaikan_r08.py` → `bukti_r08/pengukuran_tambahan_r08.json`, dengan parser Auditor pada dua commit historis. `metrik_perbaikan_r08.json` juga menyimpan metrik Auditor asli tanpa perubahan. Raw pembanding asli disalin byte-identik sebagai `*_referensi_auditor_r08.*`, dengan SHA pada `manifest_referensi_r08.json`. Angka manual Auditor yang detector lengkapnya tidak disertakan tidak disamakan dengan proxy baru.

| Temuan | Berkas/operasi | Sebelum → sesudah terukur; target yang belum dipenuhi | Script dan raw proof |
|---|---|---|---|
| R07-L2-01 | Kartu contoh/latihan unit, terutama bab prioritas; tambah definisi yang memang relevan | Duplikasi fragmen **296→233**, target 0. Fragmen baru tanpa irisan **601→446**, target ≤50, menggunakan jendela **R06→R08** yang sama dengan baseline audit. **Belum tercapai**; duplikasi lama di luar authoring masih tersisa. | `ukur_amplifikasi_r07.py` → `ukur_amplifikasi_r06_ke_r08.txt`; `ukur_perbaikan_r08.py` → `pengukuran_tambahan_r08.json` memuat fragmen dan ID |
| R07-L2-02 | Contoh tersingkat serta celah yang disebut Auditor ditulis ulang, bukan dipanjangkan dengan label | Dibanding R06, tidak berubah **145→101**, target 0. Contoh ≤6 kata **42→0**. Pasangan contoh/latihan berlabel eksplisit **117**, bukan klaim seluruh unit sudah memenuhi secara semantis. Dibanding R07 masih **365** blok identik; kedua jendela tidak boleh dicampur. **Belum tercapai**. | `ukur_amplifikasi_r07.py` → kedua `ukur_amplifikasi_*_ke_r08.txt`; `cek_struktur_r07.py` → `cek_struktur_r08.txt`; tambahan JSON menyimpan semua ID tidak berubah |
| R07-L2-03 | Topologi lama dipertahankan sementara, seluruh edge dinyatakan kandidat belum direview; tidak menambah edge urutan baca | Proxy historis seluruh boundary: lemah **798→782**. Murni Buku29–33: **754→738**, target <200. Unit tengah tak dipakai **21→21**; Alat tanpa ID **6→6**, target keduanya 0. **Belum tercapai; necessity/prasyarat versus urutan baca belum diklasifikasikan**. Penurunan proxy berasal perubahan isi konsumen, bukan bukti edge sudah benar. | `cek_graf_r07.py` → `cek_graf_r08.txt`; `ukur_perbaikan_r08.py` → tambahan JSON, termasuk semua edge lemah/ID tengah |
| R07-L2-04 | Contoh prioritas diganti perhitungan dan latihan; pembatasan lokal ditempatkan di Batas, catatan editor yang disebut dihapus | Frasa literal `akan diuji/proof sumber/Koreksi` **3→0** kemunculan. Negasi proxy **42→38**, target 0. Audit asli melaporkan 45 negasi/meta dan 51 process notes; detector lengkapnya tidak tersedia. Proxy process terbuka menghasilkan **132→118**, **bukan** seri 51→118. Angka after ekuivalen manual 45/51 **belum tersedia**; tidak boleh dianggap selesai. | `ukur_perbaikan_r08.py` → tambahan JSON, regex lengkap pada `detector_notes`; referensi laporan Auditor asli |
| R07-L2-05 | Tujuan kartu baru ditulis sebagai hasil yang bisa dinilai, bukan kutipan R1 | Pola tunggal **346→271**, target <100; kutip R1 **343→268**, target 0; `; ` **48→37**, target 0; Inggris pada Tujuan **40→35**, target ≤20. **Belum tercapai**, terutama tujuan lama yang tidak ditulis ulang. | `ukur_prosedur_r07.py` → `ukur_prosedur_r08.txt`; `cek_struktur_r07.py` → struktur; tambahan JSON untuk titik-koma |
| R07-L2-06 | Definisi objek ditambahkan sebelum notasi pada kartu baru, batas dibuat lokal | Median kata **5→6**, target >12; definisi ≤5 kata **307→227**, target <50; notasi-saja **505→388**. Bab berbatas identik **73→41**, target <20. **Belum tercapai**; tidak menggunakan padding generik pada sisa definisi. | `ukur_prosedur_r07.py` → prosedur; `cek_struktur_r07.py` → struktur; tambahan JSON |
| R07-L2-07 | Kartu prosedur baru berisi ekspresi, ekspansi, residual, membership, dan inverse maps | Unit kedua langkah tanpa simbol **42→41**, target 0; median karakter langkah **64→64**, target >90; langkah <30 karakter **53→52**. Raw restate: tanpa irisan **72→70**, Jaccard 0,3–0,5 **11→11**. **Belum tercapai**. Dua langkah tetap unik, tetapi itu tidak membuktikan mutunya. | `ukur_prosedur_r07.py` → prosedur; `ukur_restate_r07.py` → `ukur_restate_r08.txt`; struktur |
| R07-L3-01 | Normalisasi kata fungsi sebelum angka di seluruh isi yang dirender | Kemunculan **123→0**, unit **75→0**, target mesin lokal tercapai. **Temuan tetap menunggu keputusan Auditor**. | `ukur_prosedur_r07.py` → `ukur_prosedur_r08.txt`; `uji_perbaikan_r08.py` → regresi |
| R07-L3-02 | Terjemahan istilah pada authoring baru, bukan sweeping semua prosa historis | Audit manual asli: **187** unit. Proxy kata pada fields dengan regex yang dipublikasikan: **155→139**, target <40 masih gagal bahkan pada proxy. Angka after yang ekuivalen dengan hitung manual 187 **belum tersedia**; tidak mengklaim 187→139. Tujuan Inggris **40→35**. **Belum tercapai**. | `cek_struktur_r07.py` → struktur untuk Tujuan; `ukur_perbaikan_r08.py` → tambahan JSON untuk proxy fields; referensi laporan Auditor |
| R07-L3-03 | Catatan jebakan lokal dan orientasi penggunaan hasil untuk kartu authoring | Bab Catatan identik **100→57**, target 0; Orientasi unik **200→264**, target ≥480. **Belum tercapai**; masih ada catatan umum dan orientasi lama di luar kartu baru. | `cek_struktur_r07.py` → `cek_struktur_r08.txt`; tambahan JSON |

Seluruh nama raw pada tabel berada di `bukti_r08/`. Semua baris tetap **TERBUKA_MENUNGGU_AUDITOR**, termasuk baris dengan target mesin lokal yang tercapai.

## 4. Pemeriksaan struktural, artefak, dan batas klaim

`bukti_r08/manifest_skrip_r08.json` menyimpan command, SHA skrip asli, exit code, hash output, serta jumlah FAIL yang dicetak checker. **Exit 0 checker artefak tidak berarti seluruh assertion PASS.**

- `cek_struktur_r07.py`/`ukur_prosedur_r07.py` → raw struktur/prosedur: **505 unit**, tepat **2 langkah** per unit, **1010 langkah unik**, **0 langkah identik Poin**, **0 entitas HTML** pada Buku29–33. Ini tidak berarti semua langkah beroperasi pada ekspresi matematis; sisa tanpa simbol ada di tabel.
- `cek_graf_r07.py` → raw graf: **1922 edge termasuk boundary**, **1698 kandidat murni**, **0 forward**, **0 missing backlink**. File graf baru menyatakan `UNREVIEWED_LEGACY_CANDIDATES`, `verified_prerequisite_edge_count=null`, dan review urutan baca `NOT_COMPLETED`. Jumlah kandidat **tidak** diklaim sebagai jumlah prasyarat matematis sah. Orientasi tidak dikonversi menjadi edge prasyarat.
- `bangun_r06_lanjutan_r08.py`/`uji_perbaikan_r08.py` → raw regresi: **1026 berkas terlindung** dan **24 anchor** dipertahankan; **745 kasus registry** dieksekusi ulang dan sama langsung pada encoding aktual/ekspektasi; **20 output** idempotent; **8 mutan R08** ditolak. **56 mutan historis tidak dijalankan ulang** oleh driver R06 yang dibekukan. Hasil R08 tidak menyalin klaim 56 sebagai hasil baru.
- `verifikasi_r07_69.py` unchanged → `verifikasi_numerik_r08.txt`: **111 lulus, 0 gagal**. Ini pilihan numerik historis, bukan verifier seluruh contoh baru ataupun seluruh langkah bukti. Sage/GAP/Lean tidak dijalankan.
- `ukur_perbaikan_r08.py` → `hash_target_r08.json`: hash target cocok dengan ledger/review/hasil R08, termasuk hash per buku pada hasil. Pasangan before/after seluruh target dan hash Buku28 tersedia di berkas tersebut.

**Checker artefak historis tidak lulus penuh pada R08:**

1. Jalur repo sebenarnya → `cek_artefak_path_historis_r08.txt`: **68 assertion, 11 FAIL**. Skrip mengakses nama artefak R07; ledger/spec lama memang tidak lagi menggambarkan target baru. Artefak lama tidak ditimpa agar checker terlihat lulus.
2. Scratch view dengan mapping filename terdokumentasi → `cek_artefak_view_r08.txt`: **68 assertion, 6 FAIL**. Isi artefak tidak diubah; hanya nama file baru dipetakan ke nama hardcoded checker. FAIL: `phase`, `mutan negatif`, `mutan unik`, `idempotent_files`, `review status`, `review repair_phase`. Ekspektasi itu masih R07; status R08, cakupan mutan baru, dan idempotensi tidak dipalsukan.
3. Mapping lengkap: `mapping_checker_view_r08.json`. PASS pada assertion historis tentang identitas commit lama hanya membuktikan sejarah R07; bukan identitas snapshot R08.

Syarat **68/68 tidak diklaim telah dipenuhi**. Tidak ada skrip Auditor atau threshold yang diedit. Manifest mempertahankan raw FAIL, bukan hanya exit code.

Pengecualian format Git: `git diff --cached --check` penuh mendeteksi trailing whitespace pada baris FAIL di `cek_artefak_path_historis_r08.txt`, yang memang dicetak skrip Auditor. Raw tidak dirapikan agar checksum output tetap asli. Pemeriksaan whitespace pada berkas selain raw tersebut lulus; tidak mengklaim full diff-check lulus.

## 5. Sisa pekerjaan yang dapat ditindaklanjuti

Daftar tepat unit/fragmen yang tersisa tersedia di `pengukuran_tambahan_r08.json` dan `cakupan_authoring_r08.json`; jumlah ringkas dan target tetap ada di tabel. Prioritas selanjutnya adalah penulisan isi sisa unit, review semantik contoh/prosedur baru, kemudian review necessity setiap kandidat edge. Tidak ada izin baru diasumsikan untuk mengedit boundary atau driver historis.

Unit tengah tanpa Pemakai yang **masih belum diselesaikan**, dienumerasi ulang oleh `ukur_perbaikan_r08.py` → tambahan JSON:

`B29-02C`, `B29-09C`, `B29-15C`, `B29-16D`, `B29-17D`, `B30-03D`, `B30-04B`, `B30-06D`, `B30-07D`, `B30-09D`, `B30-10D`, `B31-05D`, `B31-08D`, `B31-14E`, `B31-15D`, `B31-16D`, `B32-14C`, `B33-05D`, `B33-08D`, `B33-13D`, `B33-20D`.

Graf belum diperbaiki dengan alasan kebutuhan matematis; tidak ditambal melalui pencocokan judul. Mengisi root Alat secara mekanis dengan ID sebelumnya juga tidak dilakukan: pada graf finite acyclic selalu ada root, dan backlink baru ke boundary memerlukan perubahan berkas yang dibekukan. Ini **bukan pembatalan target non-ID=0**; perlu desain referensi eksternal/root yang tetap mematuhi kontrak layout dan boundary. Executor ini belum menyediakannya.

Hitung manual process-note/negasi-meta/Inggris seluruh prosa belum dapat direproduksi ekuivalen dari skrip yang diterima. Proxy baru dipublikasikan sebagai tambahan, bukan pengganti. Angka after ekuivalen manual yang belum tersedia merupakan **kekurangan deliverable**, bukan nol. Authoring menyeluruh dan review bahasa di luar kartu baru belum dicoba; tidak ada klaim exhaustive pairwise overlap atau pemeriksaan proof semua unit.

## 6. Reproduksi dan perlindungan sejarah

Dari root repo, dengan `W=PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR`:

```bash
python3 -B "$W/bangun_r06_lanjutan_r08.py" validate
python3 -B "$W/bangun_r06_lanjutan_r08.py" build
python3 -B "$W/uji_perbaikan_r08.py"
python3 -B "$W/ukur_perbaikan_r08.py" --audit-dir /home/user/r08_audit \
  --base06 /home/user/r08_compare_base --snapshot 1a152de73ae5640cad555235f0ccd5c57c96529d
```

Direktori audit adalah salinan pinned read-only dari commit Auditor di §1. Direktori base06 adalah `git archive` commit R06 di §1; bukan unduhan sumber matematika. Ubah argumen bila letak scratch berbeda. Runner hanya menulis output R08 dan scratch view, tidak memodifikasi skrip Auditor. Hash dan perintah aktual berada pada manifest; salinan referensi mempertahankan checksum asal.

Buku28, baseline Buku28, baseline perlindungan, pipeline R04/R05, driver/fixture/CLI R06, builder R06/R07, seluruh output R07, dan direktori audit historis tetap read-only dalam pekerjaan ini. Pemeriksaan regresi membatasi semua perubahan pada berkas yang sudah terlacak sejak R07 hanya ke target Buku29–33. Driver historis **jangan** dijalankan untuk meregenerasi R08: nama output historisnya sengaja tidak diubah dan tidak dipakai sebagai CLI R08.

Kegagalan awal sebelum render: kartu memakai variabel ASCII `v2` yang ditolak guard historis sebagai penanda versi; diperbaiki menjadi subscript Unicode pada kartu baru. Guard tidak dilemahkan. Tidak ada bukti yang mengklaim build gagal awal sebagai PASS.

## 7. Pasal 40 — lokasi handoff

- Repository: `pusakamediaid-dotcom/PANDUAN_KERJA_ARENA_AGENT`.
- Branch tetap: `arena/b05be8bf-panduan-kerja-arena-agent`.
- Snapshot isi/artefak: commit di §1; commit final dokumentasi/bukti disampaikan pada handoff setelah push.
- Path utama: `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_06_ALJABAR_KHUSUS/`.
- Baca laporan ini **§1 dan §3–5** sebelum menilai kemajuan; metrik dan bukti bukan putusan independen.
- PR tidak di-merge atau ditutup. Handoff ini adalah **R08 parsial dengan temuan terbuka**, bukan deklarasi kelulusan.

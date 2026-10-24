# Status Sesi Aktif — Workspace Executor

## 1. Identitas Git & Cabang Aktif
- **Cabang Aktif:** `arena/6cbb81ed-stepping-stone`
- **Pull Request Terbuka:** PR `#20` (`https://github.com/pusakamediaid-dotcom/Stepping-Stone/pull/20` -> `main`, status: `OPEN` — jangan di-merge/ditutup kecuali atas perintah eksplisit Operator).
- **Sinkronisasi `origin/main`:** Telah sinkron penuh dengan penutupan cabang `Aljabar` (`PR #21`, commit `3d5391b`).

## 2. Aturan Prioritas Utama Operator (Wajib Dipatuhi di Seluruh Tahap)
1. **LARANGAN KERAS MEMBANGUN BLUEPRINT DENGAN PYTHON (`Dilarang membangun (menulis) Blueprint dengan phyton`):**
   - Seluruh penulisan dan penyuntingan berkas `.md` di dalam `BLUEPRINT_PRODUKSI_EBOOK/` **wajib ditulis/diedit langsung oleh Agent**, bukan dihasilkan oleh skrip Python generator/CLI builder.
   - **Gunakan Python HANYA untuk pemeriksaan, audit, perhitungan matematika, dan validasi (`Gunakan phyton hanya untuk pemeriksaan/Validasi`).**
   - Aturan eksplisit Operator ini mengesampingkan klausa lama generator Python pada panduan terdahulu sesuai hierarki otoritas Pasal 3 butir 1 Master Spec.
2. **Larangan Menghapus Buta:** Saat kelak memperbarui `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/`, pertahankan bagian kerangka yang sudah tepat cakupan dan perbaiki secara terarah berdasarkan hasil audit & riset nyata.
3. **Kepatuhan Ketat Pasal 40:** Dilarang menyalin isi berkas repositori ke ruang percakapan.

## 3. Progres Pengerjaan Cabang `Calculus`
- **Rumpun 01 (`01. Fondasi dan Kalkulus Diferensial`, `Buku 01` s.d. `Buku 08`) — TAHAP RISET SELESAI 100%:**
  - Folder artefak: `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/Data Hasil Riset/RISET_CABANG_CALCULUS/RUMPUN_01_FONDASI_DAN_KALKULUS_DIFERENSIAL/`
  - Seluruh 20 berkas hasil riset (`indeks_riset_r01.md`, `sumber_riset_r01.json`, `audit_kerangka_awal_r01.md`, `catatan_riset_buku_01..08.md`, `bekal_riset_buku_01..08.json`, `hasil_validasi_riset_r01.json`) telah tervalidasi 100% oleh `validasi_riset_calculus_r01.py`.
  - Status `BLUEPRINT_PRODUKSI_EBOOK/`: **`0` perubahan** (menunggu instruksi eksplisit Operator selanjutnya).
- **Rumpun 02 (`02. Kalkulus Integral`, `Buku 09` s.d. `Buku 14`) — TAHAP RISET SELESAI 100%:**
  - Folder artefak: `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/Data Hasil Riset/RISET_CABANG_CALCULUS/RUMPUN_02_KALKULUS_INTEGRAL/`
  - Seluruh 16 berkas hasil riset (`indeks_riset_r02.md`, `sumber_riset_r02.json`, `audit_kerangka_awal_r02.md`, `catatan_riset_buku_09..14.md`, `bekal_riset_buku_09..14.json`, `hasil_validasi_riset_r02.json`) telah tervalidasi 100% oleh `validasi_riset_calculus_r02.py` (`6` buku, `125` rencana bab, `730` rencana subbab, `24/24` pembuktian matematika lokal lolos).
  - Status `BLUEPRINT_PRODUKSI_EBOOK/`: **`0` perubahan** (menunggu instruksi eksplisit Operator selanjutnya).
- **Rumpun 03 (`03. Kalkulus Multivariabel`, `Buku 15` s.d. `Buku 21`) — TAHAP RISET SELESAI 100%:**
  - Folder artefak: `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/Data Hasil Riset/RISET_CABANG_CALCULUS/RUMPUN_03_KALKULUS_MULTIVARIABEL/`
  - Seluruh 18 berkas hasil riset (`indeks_riset_r03.md`, `sumber_riset_r03.json`, `audit_kerangka_awal_r03.md`, `catatan_riset_buku_15..21.md`, `bekal_riset_buku_15..21.json`, `hasil_validasi_riset_r03.json`) telah tervalidasi 100% oleh `validasi_riset_calculus_r03.py` (`7` buku, `147` rencana bab, `860` rencana subbab, `28/28` pembuktian & lawan contoh matematika lokal lolos).
  - Status `BLUEPRINT_PRODUKSI_EBOOK/`: **`0` perubahan** (menunggu instruksi eksplisit Operator selanjutnya).
- **Rumpun 04 (`04. Kalkulus Vektor`, `Buku 22` s.d. `Buku 28`) — TAHAP RISET SELESAI 100%:**
  - Folder artefak: `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/Data Hasil Riset/RISET_CABANG_CALCULUS/RUMPUN_04_KALKULUS_VEKTOR/`
  - Seluruh 18 berkas hasil riset (`indeks_riset_r04.md`, `sumber_riset_r04.json`, `audit_kerangka_awal_r04.md`, `catatan_riset_buku_22..28.md`, `bekal_riset_buku_22..28.json`, `hasil_validasi_riset_r04.json`) telah tervalidasi 100% oleh `validasi_riset_calculus_r04.py` (`7` buku, `141` rencana bab, `830` rencana subbab, `28/28` pembuktian & lawan contoh matematika lokal lolos; termasuk rencana perbaikan pelanggaran Pasal 8 pada `Buku 28` dari `17` ke `20` bab serta penutupan celah prasyarat fluks vektor & Pita Mobius di `Buku 27`).
  - Status `BLUEPRINT_PRODUKSI_EBOOK/`: **`0` perubahan** (menunggu instruksi eksplisit Operator selanjutnya).
- **Rumpun 05 s.d. Rumpun 06 (`Buku 29` s.d. `Buku 40`):** Menunggu instruksi Operator berikutnya.

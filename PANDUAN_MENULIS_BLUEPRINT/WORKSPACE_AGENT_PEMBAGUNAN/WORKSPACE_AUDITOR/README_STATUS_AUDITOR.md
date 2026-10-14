# WORKSPACE AUDITOR — status folder dan cara memakai

Folder ini dibuat atas Pasal 39 huruf D.3 (Perintah Operator 2026-10-15): berkas kerja Auditor
tidak lagi hidup di scratch atau di chat semata, karena keduanya terbukti dapat hilang atau
terpotong. Auditor hanya menulis di folder ini; berkas target dan folder Agent lain tidak disentuh.

## Isi

| Berkas | Kegunaan |
| --- | --- |
| `INDEKS_B03_PENETAPAN_ULANG_2.md` | Indeks Buku 03 (10 label META + 17 judul bab + 51 baris fokus/capaian/batas + 85 judul subbab), ditetapkan ulang sesudah indeks lama hilang bersama `calc_b3.json`. Blok di antara penanda `=== MULAI INDEKS ===` dan `=== AKHIR INDEKS ===` adalah bagian yang disuntik ke spec |
| `JUMLAH_BAB_36_BUKU.md` | Penetapan jumlah bab 36 buku Cabang Calculus beserta turunan subbab dan field, diterbitkan ulang karena angka 223 bab yang beredar di surat Eksekutor terbukti tidak mungkin (lihat bagian Ralat berkas itu) |
| `periksa_indeks_b03.py` | Pemeriksa mekanik blok indeks itu; menyalin ambang `cek_sendiri.py` dan `validate.py` milik Eksekutor (commit `58e3a8e`) sehingga baris indeks tidak menambah temuan |
| `README_STATUS_AUDITOR.md` | berkas ini |

## Cara menjalankan

    cd PANDUAN_MENULIS_BLUEPRINT/WORKSPACE_AGENT_PEMBAGUNAN/WORKSPACE_AUDITOR
    python3 periksa_indeks_b03.py --brief ../WORKSPACE_EXECUTOR --b1 ../WORKSPACE_EXECUTOR/calc_b1.json

Bila `../WORKSPACE_EXECUTOR` tidak tersedia (misalnya pada salin repo yang belum memuat cabang
Eksekutor), pemeriksaan nomor 6 hanya memakai teks Auditor sendiri dan hasil tetap tercetak;
itu **bukan** bukti lolos keunikan lintas buku, dan skrip mencetaknya sebagai `TIDAK ADA`.

## Hasil pemeriksaan terakhir

Dijalankan 2026-10-15 terhadap arsip cabang Eksekutor `arena/b937de1c-...` pada commit `58e3a8e`:
164 baris isi, 17 bab, 85 subbab, 51 baris indeks; nol temuan pada seluruh delapan pemeriksaan;
korpus pembanding 300 field Buku 03 (57.157 karakter) dan 2.323 kalimat Buku 01; kuota R1 per bab
tercetak pada blok 7 dan tidak ada bab yang melebihi tiga rujukan maju.

## Batas yang dicatat agar tidak disalahbaca

1. Auditor tidak menerima begitu saja klaim Eksekutor: checksum 300 field, sha256 `Calculus.md`,
   jumlah `**Brief:**`, dan keluaran `validate` dihitung ulang dari berkas, bukan dari surat.
2. Angka-angka yang tidak dapat dihitung ulang (misalnya tabel acuan §11-§14 yang lama) dinyatakan
   hilang, bukan dipulihkan dengan tafsir.
3. Berkas ini berada di branch Auditor, bukan di `main`. Eksekutor mengambilnya dengan
   `git fetch origin arena/efbcc74e-panduan-kerja-arena-agent` lalu
   `git show FETCH_HEAD:PANDUAN_MENULIS_BLUEPRINT/WORKSPACE_AGENT_PEMBAGUNAN/WORKSPACE_AUDITOR/INDEKS_B03_PENETAPAN_ULANG_2.md`.

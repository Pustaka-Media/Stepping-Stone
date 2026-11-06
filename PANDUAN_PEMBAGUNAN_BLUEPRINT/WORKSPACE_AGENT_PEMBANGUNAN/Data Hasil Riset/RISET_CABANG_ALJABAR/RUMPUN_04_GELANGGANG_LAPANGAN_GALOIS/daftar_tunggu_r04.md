# Daftar tunggu pembangunan Rumpun04

## 1. Ronde Buku17–18

Status: konstruksi dan pemeriksaan mandiri selesai, belum persetujuan Auditor. Mandat lengkap berada di `instruksi_audit_r04_17_18.md`. Temuan tidak dibuat-buat atau ditandai lulus atas nama Auditor. Jika ditemukan masalah, perbaiki sumber field/pipeline, rebuild, periksa ulang bagian terkait lalu commit/push branch sesi.

Masih perlu audit independen kebenaran seluruh proof/angka dan overlap seluruh Brief. Fixture otomatis hanya subset contoh. Review manual20 Brief per buku meliputi empat label yang ditulis pada manifest, bukan audit penuh. Poin singkat, potensi pemecahan topik terlalu halus, reuse matriks dan prasyarat polynomial perlu penilaian editorial independen, tidak cukup uniqueness string.

## 2. Buku19–20 belum dibangun

Baca kembali `catatan_riset_buku_19.md`, `bekal_riset_buku_19.json`, `catatan_riset_buku_20.md`, `bekal_riset_buku_20.json` dan ledger sebelum authoring. Pertahankan judul/cakupan asli. Buktikan atau batasi sesuai pembacaan sumber: ED⇒PID⇒UFD, Gauss, field fractions, norma Gaussian, basis produk, eksistensi/keunikan splitting field dan algebraic closure. Hindari meminjam theorem yang belum tersedia lalu mengaku pembuktian penuh. Jaga bedanya degree dengan jumlah generator dan normal dengan algebraic.

## 3. Buku21–22 belum dibangun

Baca kembali catatan/bekal Buku21–22 dan sumber aktual. Converse solvable⇒radicals serta generalisasi korespondensi di luar batas sumber masih memerlukan verifikasi sebelum digunakan. Jangan menguatkan arah perlu menjadi iff tanpa sumber/bukti. Finite fields: field generator bukan otomatis multiplicative generator; irreducible bukan otomatis primitive; subfield memerlukan divisibility derajat. Modulus dan characteristic tiap contoh harus eksplisit.

## 4. Pagar lintas pekerjaan

Belum ada triangulasi karya teori independen: bab rings/poly Judson satu karya. Jangan mengaku Sage dijalankan. Pemilihan konvensi ring nol ber-1 berbeda dari istilah with unity sumber sudah dicatat dan harus diteruskan secara konsisten.

Empat temuan sistemik R03 tetap terbuka pada status R03; pembangunan R04 tidak menyelesaikannya. Target R02/R03, penelitian historis dan workspace Auditor tidak diubah. Tidak merge/close PR17, tidak membangun rumpun lain.

## 5. Pengikat definisi untuk ronde lanjutan

Buku19 wajib memakai definisi domain B18-17B: komutatif ber-1 nonnol tanpa nol-pembagi. Gcd polynomial dinormalisasi monik sesuai B18-13F; gcd umum hanya unik sampai unit. Jangan mengganti konvensi ini ketika mengembangkan ED/PID/UFD.

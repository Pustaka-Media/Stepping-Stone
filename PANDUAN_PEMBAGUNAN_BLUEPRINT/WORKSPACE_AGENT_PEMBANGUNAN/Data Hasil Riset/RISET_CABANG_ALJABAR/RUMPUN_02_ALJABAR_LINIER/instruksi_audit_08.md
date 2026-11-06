# Instruksi audit independen Buku 08

Status: bahan audit berikutnya, belum merupakan laporan bahwa Auditor sudah memeriksa.

1. Baca target, spec, field authoring, ledger S8–S15, registry angka, serta hasil uji. Jangan menganggap hasil PASS lokal memverifikasi semua kalimat.
2. Cocokkan identitas/batas asli; periksa urutan prasyarat Buku 07 → Buku 08 → Buku 09. Pastikan LU/Schur hanya pengayaan eksak dan tidak menyeberang ke numerik produksi.
3. Periksa tujuh label, Catatan Bab/Sub Bab yang nyata, variasi jumlah, nested toggle dan keterkaitan yang menunjuk materi relevan.
4. Audit bukti asosiativitas, keunikan invers, satu sisi persegi versus persegi panjang, eksistensi/keunikan det, kasus singular pada multiplicativity, dan identitas adjugat.
5. Uji khusus: Sarrus bukan 4×4; adjugat bukan kofaktor tanpa transpose; Cramer tidak sah ketika penyebut nol; semua numerator nol tidak menjamin tak hingga; det kecil bukan ukuran kondisi universal; rumus det(AD−BC) untuk blok memerlukan syarat.
6. Periksa kesesuaian seluruh contoh di prosa dengan fixture numeric_ref, termasuk angka yang tidak menjadi keluaran fixture. Uji pangkal dan arah pada keluarga solusi, bukan hanya beberapa titik.
7. Jalankan perintah di README status; jangan melonggarkan validator untuk meluluskan masalah. Catat temuan substantif yang belum diputuskan ke daftar tunggu, bukan menandainya selesai.
8. Pratinjau toggle dan notasi untuk penerbitan. Jangan merge atau menutup PR tanpa instruksi pengguna.

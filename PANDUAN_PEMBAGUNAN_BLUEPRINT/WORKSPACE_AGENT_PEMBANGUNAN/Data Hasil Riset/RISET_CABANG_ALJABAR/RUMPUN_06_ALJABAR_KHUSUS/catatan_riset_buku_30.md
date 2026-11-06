# Bekal riset Buku 30 — Aljabar Lie: Komutator, Homomorfisme, dan Representasi Dasar

**Batas asli:** Batas: aljabar Lie — komutator, turunan, homomorfisme, dan contoh klasik termasuk representasi dasar. Grup Lie beserta sisi manifoldnya menjadi milik cabang Geometri dan Topologi; teori grup abstrak di Buku 12–16.

**Status:** pembacaan selektif; bukan Blueprint/Brief. Derivasi lokal dibedakan dari bukti sumber.

## R06-B30-T01 — Komutator dari aljabar asosiatif memberi Jacobi
- **Layak:** Satu konstruksi menghasilkan contoh klasik tanpa geometri Lie group.
- **Inti:** [X,Y]=XY−YX bilinear, alternating dan memenuhi Jacobi melalui ekspansi 12 suku yang saling hapus.
- **Batas:** Field Q/char0 untuk contoh; bila char2 tetap definisikan alternating, bukan hanya skew. Ini derivasi lokal; tester Sage sampling bukan bukti umum.
- **Ide lokal:** E12,E21 memberi [E12,E21]=diag(1,−1); cek Jacobi pada basis matrix 2×2 serta tulis pembatalan simbolik.
- **Miskonsepsi:** Bracket harus associative; beberapa tes numerik membuktikan Jacobi universal.
- **Pemilik/rujukan:** Buku 08 dipakai sebagai prasyarat; Lie group/manifold milik Geometri/Topologi.
- **Sumber:** R06-S05; lihat lingkup pada `sumber_riset_r06.json`.

## R06-B30-T02 — sl2 melalui tiga relasi terukur
- **Layak:** Contoh structural ringkas yang cukup kaya untuk homomorfisme.
- **Inti:** Pada Q, e=E12,f=E21,h=diag(1,−1): [h,e]=2e,[h,f]=−2f,[e,f]=h. Trace commutator nol.
- **Batas:** Contoh subalgebra matrices trace zero, char0; tidak mengklaim klasifikasi atau seluruh teori semisimple.
- **Ide lokal:** Periksa semua sembilan bracket pasangan basis dan closure span(e,f,h).
- **Miskonsepsi:** Trace-zero matrices tertutup pada perkalian biasa; relasi char0 dapat dipindah ke char2 tanpa perubahan struktur.
- **Pemilik/rujukan:** Representasi grup finite Buku 31 berbeda dari representasi Lie.
- **Sumber:** R06-S05; lihat lingkup pada `sumber_riset_r06.json`.

## R06-B30-T03 — ad sebagai derivasi dan representasi dasar
- **Layak:** Menghubungkan turunan aljabar dengan Jacobi secara eksplisit.
- **Inti:** ad_x(y)=[x,y]; Jacobi memberi ad_x([y,z])=[ad_x(y),z]+[y,ad_x(z)] serta [ad_x,ad_y]=ad_[x,y]. Kernel ad adalah center.
- **Batas:** Derivasi lokal dari Jacobi, bukan bukti yang dibaca di dokumentasi. Derivasi aljabar bukan calculus derivative.
- **Ide lokal:** ad_h pada basis (e,f,h) berdiag(2,−2,0); ad tidak selalu injektif, misalnya Lie algebra abelian nonzero.
- **Miskonsepsi:** Setiap derivasi inner; ad selalu faithful.
- **Pemilik/rujukan:** Buku 30 memiliki representasi Lie; module pendukung dirujuk Buku 23.
- **Sumber:** R06-S05; lihat lingkup pada `sumber_riset_r06.json`.

# -*- coding: utf-8 -*-
"""bangun_anggaran_r1.py - membangun ulang ANGGARAN_R1_B03.md dari keluaran alat Auditor.

Dipakai: python3 bangun_anggaran_r1.py

MENGAPA BERKAS INI ADA
    ANGGARAN_R1_B03.md menyatakan sendiri "jangan disunting tangan; jalankan ulang
    skripnya". Sampai ronde 2 berkas itu dibangun dengan menyalin keluaran alat ke dalam
    Markdown lewat perintah sisipan, sehingga setiap ronde baru menuntut penyalinan ulang
    oleh tangan dan berisiko basi. Bab 7 membuktikannya: sesudah 50 field ditulis, tabel
    pada berkas itu masih menyebut Bab 7 sebagai `0 | 0 | 0 | 3`.
    Berkas ini membuat pembangunan ulang itu dapat diulang: tabel kuota disalin APA ADANYA
    dari bagian 7 keluaran `periksa_indeks_b03.py`, dan kalimat ringkasannya diturunkan
    dari tabel yang sama, bukan ditulis dari ingatan (T-3 melarang kuota diingat).

    Teks penjelasan (aturan T-4, selisih Bagian 5, perkara terbuka A-6 vs Q8i) adalah
    rekaman putusan dan alasan, bukan data yang dihitung mesin, sehingga disimpan apa
    adanya di sini dan tidak diubah oleh pembangunan ulang.
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KELUAR = os.path.join(HERE, "ANGGARAN_R1_B03.md")
PEMERIKSA = os.path.join(HERE, "periksa_indeks_b03.py")
BARIS = re.compile(r"^\s+(\d+) \|\s+(\d+) \|\s+(\d+) \|\s+(\d+) \|\s+(\d+) \| (.*)$")

KEPALA = """# ANGGARAN R1 BUKU 03 - DIHITUNG MESIN, BUKAN DIINGAT

Dibangun oleh `bangun_anggaran_r1.py`, yang menjalankan `periksa_indeks_b03.py` (berkas
Auditor, disalin apa adanya ke folder ini pada commit `28cfa18`) lalu menyalin tabel
kuota bagian 7 dari keluarannya. Jangan disunting tangan; jalankan ulang:

    python3 bangun_anggaran_r1.py

yang di dalamnya memanggil perintah ini:

    python3 periksa_indeks_b03.py --brief . --b1 ./calc_b1.json

Status pemeriksaan saat berkas ini dibuat: **{status}**

## Aturan yang berlaku (surat Auditor 2026-10-15, T-4 dan Bagian 5)

1. T-4 MENCABUT pemisahan resmi \u00a73.1 pada amar sebelumnya. R1 dihitung atas **INDEKS +
   SELURUH FIELD**, bukan hanya `Keterkaitan`. Yang dipindai: `title`, `fokus`, `capaian`,
   `batas`, seluruh judul subbab, dan seluruh field Brief.
2. Kuota **maksimal 3 rujukan maju per bab**. Satu rujukan maju = `Bab N buku ini` dengan
   N lebih besar dari nomor bab sendiri.
3. Setiap rujukan maju wajib diapit frasa **`didefinisikan pada`** dalam jendela
   \u221270/+25 karakter.
4. Rujukan MENINGGAL (N lebih kecil dari nomor bab) dan rujukan lintas buku TIDAK dihitung.
5. Rujukan `Bab N buku ini` dengan N sama dengan nomor bab sendiri adalah swa-rujuk = ERROR.
6. `cek_sendiri.py` TIDAK BOLEH dilonggarkan untuk menyesuaikan anggaran; Pasal 39 huruf
   D.8 melarangnya. Bila anggaran kurang, field atau indeksnya yang disesuaikan, dan
   perubahan pada baris indeks harus dilaporkan ke Auditor, bukan disunting sendiri.

## Kuota per bab

Kolom `tersedia untuk field` adalah sisa kuota yang boleh dipakai saat menulis field bab
itu. Bab yang kolom fieldnya masih 0 dan belum disebut di bawah berarti fieldnya belum
ditulis, jadi kuotanya belum terpakai sama sekali.

{ringkasan}
```
{tabel}
```

## Selisih terhadap Bagian 5 surat Auditor, dan alasannya

Bagian 5 mencatat Bab 5 sebagai `0/1/1/2`. Setelah amar A-6 diterapkan, Bab 5 menjadi
`0/2/2/1`: A-6 justru memerintahkan penambahan rujukan internal `didefinisikan pada Bab 7
buku ini` pada 5D `Keterkaitan`, dan surat itu sendiri menyatakan "Bab 5 masih punya 2
slot". Jadi selisih satu itu adalah akibat langsung dari amar, bukan penyimpangan.

Seluruh bab lain cocok persis dengan Bagian 5 pada ronde penerimaan indeks. Kecocokan itu
juga menjadi bukti bahwa kuota Bagian 5 dihitung Auditor dari field pada commit `58e3a8e`,
yaitu sebelum suntingan amar ronde 1, dan bahwa penarikan kembali tiga suntingan ronde 1
pada ronde 2 sudah mengembalikan keadaan yang Auditor hitung.

Perubahan sesudah Bagian 5 diterbitkan, semuanya akibat field baru dan bukan akibat
penyimpangan: Bab 7 menjadi `0/2/2/1` ketika 50 fieldnya ditulis pada ronde 3, memakai
dua dari tiga slot yang tersedia.

## Perkara terbuka yang menyangkut anggaran ini

**A-6 bertegangan dengan Q8i.** Ambang \u00a72 pada amar ronde sebelumnya menetapkan Q8i sebagai
"tepat 2 rujukan di `Keterkaitan` (1 internal sah + 1 keluar)". Setelah A-6 diterapkan,
5D `Keterkaitan` memuat tiga token rujukan: `Subbab A di bab ini` (internal, `_SELF_SUB`),
`Buku 01 Bab 16` (keluar), dan `Bab 7 buku ini` (internal, `_SELF_BAB`).

Fakta yang diperiksa ke sumbernya: `validate.py` TIDAK menegakkan "tepat 2". Fungsi
`_check_refs` (baris 136) hanya memeriksa bahwa rujukan menunjuk target yang ada dan bukan
swa-rujuk. Jadi Q8i adalah kriteria audit, bukan aturan perkakas.

Yang Executor lakukan: A-6 diterapkan apa adanya karena lebih akhir dan lebih khusus, dan
`cek_field_b03.py` dibiarkan MELAPORKAN satu temuan `Q8i jumlah rujukan != 2` pada B5/D.
Temuan itu tidak disembunyikan dan pemeriksanya tidak dilonggarkan; putusannya diserahkan
kepada Auditor, yaitu apakah `Subbab X di bab ini` ikut dihitung sebagai rujukan Q8i.
"""


def main():
    if not os.path.exists(PEMERIKSA):
        print(f"ALAT AUDITOR TIDAK ADA: {PEMERIKSA}")
        return 2
    hasil = subprocess.run([sys.executable, PEMERIKSA, "--brief", ".", "--b1", "./calc_b1.json"],
                           cwd=HERE, capture_output=True, text=True)
    keluaran = hasil.stdout + hasil.stderr
    if "R1 rujukan maju" not in keluaran:
        print("BAGIAN 7 TIDAK DITEMUKAN pada keluaran periksa_indeks_b03.py")
        print(keluaran[-1200:])
        return 2

    # Potong tabel bagian 7 apa adanya, dari baris kepala sampai baris kosong berikutnya.
    baris = keluaran.splitlines()
    mulai = next(i for i, b in enumerate(baris) if "R1 rujukan maju" in b)
    tabel = []
    for b in baris[mulai + 1:]:
        if not b.strip():
            break
        tabel.append(b.rstrip())

    status = "TIDAK DAPAT DIBACA"
    for b in baris:
        if b.startswith("HASIL:"):
            status = b.split("HASIL:", 1)[1].strip()

    # Ringkasan diturunkan dari tabel yang baru saja ditangkap, bukan dari ingatan.
    ringkas, tertulis = [], []
    for b in tabel:
        m = BARIS.match(b)
        if not m:
            continue
        nb, n_ind, n_fld, total, sisa, catat = (int(m.group(1)), int(m.group(2)),
                                                int(m.group(3)), int(m.group(4)),
                                                int(m.group(5)), m.group(6).strip())
        if n_fld > 0:
            tertulis.append(nb)
            ringkas.append(f"- Bab {nb}: memakai {total} dari 3 (indeks {n_ind} + field "
                           f"{n_fld}), sisa {sisa}; frasa {catat}")
    kepala_ringkas = (f"Field sudah ditulis untuk Bab {', '.join(str(x) for x in tertulis)}. "
                      f"Rincian pemakaian kuota pada bab-bab itu:\n")

    isi = KEPALA.format(status=status, tabel="\n".join(tabel),
                        ringkasan=kepala_ringkas + "\n".join(ringkas))
    open(KELUAR, "w", encoding="utf-8").write(isi)
    print(f"ANGGARAN_R1_B03.md ditulis: {len(isi.splitlines())} baris")
    print(f"Status dari alat Auditor : {status}")
    print(f"Bab dengan field terpakai: {tertulis}")
    print("Tabel kuota disalin apa adanya dari bagian 7 keluaran alat Auditor:")
    for b in tabel:
        print(b)
    return 0 if hasil.returncode == 0 else 1


if __name__ == "__main__":
    sys.exit(main())

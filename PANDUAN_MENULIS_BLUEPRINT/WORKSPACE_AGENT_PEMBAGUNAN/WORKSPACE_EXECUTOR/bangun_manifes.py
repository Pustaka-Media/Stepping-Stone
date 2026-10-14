# -*- coding: utf-8 -*-
"""bangun_manifes.py - membangun MANIFES_ARTEFAK.md untuk dibaca Auditor.

Dipakai: python3 bangun_manifes.py

Sejak Pasal 39 disahkan, artefak kerja Executor berada di dalam repo sehingga Auditor dapat
membacanya langsung dari branch sesi Executor di remote. Manifes ini mencatat tiap berkas:
ukuran, sha256, jumlah baris, status keasliannya, dan perintah menjalankannya. Tujuannya
agar Auditor tidak perlu menebak berkas mana yang asli, mana yang rekonstruksi, dan mana
yang dihasilkan oleh skrip.

sha256 dicatat penuh, bukan dipotong, supaya kecocokan dapat dipastikan tanpa keraguan.
"""
import glob
import hashlib
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
KELUAR = os.path.join(HERE, "MANIFES_ARTEFAK.md")

# status: ASLI = tidak pernah hilang | PULIH = dipulihkan dan teruji identik
#         REKONSTRUKSI = dibangun ulang dari bahan di repo, bukan byte-per-byte
#         BERSUMBER = sumber kebenaran isi yang keutuhannya terbukti checksum
STATUS = {
    "b03_brief_01_02.py": ("BERSUMBER", "100 field Brief Bab 1-2. Isi terbukti byte-exact lewat checksum, tetapi docstring pemulihannya ditambah sesudah kehilangan sehingga hash berkas berbeda dari sebelum hilang."),
    "b03_brief_03.py": ("BERSUMBER", "50 field Brief Bab 3. Seperti di atas. Docstringnya satu-satunya tempat judul bab verbatim tersisa di repo."),
    "b03_brief_04_06.py": ("BERSUMBER", "150 field Brief Bab 4-6. Seperti di atas. Docstringnya memuat catatan cacat N-1 pada Bab 5 Subbab E dan anggaran R1 yang kini tidak dapat diverifikasi."),
    "calc_b1.json": ("PULIH", "Spec Buku 01, dibangun ulang dengan export --buku 1. validate memberi 0 ERROR, 0 WARN, 125 INFO, persis baseline."),
    "cek_sendiri.py": ("PULIH", "Penegak Q8 a-k, R1, R3, dan panjang baris indeks. Teruji identik: mereproduksi sembilan kelas temuan Buku 01 dengan angka yang sama persis."),
    "suntik.py": ("PULIH", "Penyuntik idempoten b03_brief_*.py ke calc_b3.json. Ditambah pengaman: menolak berjalan selama penanda PENDING_INDEKS_DARI_AUDITOR masih ada."),
    "bangun_acuan.py": ("REKONSTRUKSI", "Pengekstrak angka dari 300 field. Enam galat versi awal dicatat pada RIWAYAT_GALAT di dalam berkasnya."),
    "angka_acuan_b03.md": ("REKONSTRUKSI", "Tabel acuan hasil ekstraksi, 1123 kejadian angka dan 142 nilai berbeda. BUKAN pemulihan 278 baris §1-§14 yang hilang. Jangan disunting tangan."),
    "kandidat_angka_b03.json": ("REKONSTRUKSI", "10 ruas aritmetika yang dapat diuji mesin, masukan bagi rehitung_b03.py."),
    "rehitung_b03.py": ("REKONSTRUKSI", "Penguji ulang angka. Cakupan 10 pernyataan dari 1123 kejadian angka, BUKAN pemulihan 116 pernyataan yang hilang."),
    "bangun_daftar_tunggu.py": ("REKONSTRUKSI", "Penurun daftar tunggu dari calc_b1.json lewat cek_sendiri.py."),
    "daftar_tunggu_kluster1.md": ("REKONSTRUKSI", "Artefak wajib tiap ronde (M-4). 403 temuan, 48 memblokir, 8 kelas pada Buku 01. Jangan disunting tangan."),
    "ringkasan_tunggu_b1.json": ("REKONSTRUKSI", "Ringkasan mesin dari daftar tunggu, untuk pembandingan cepat antar ronde."),
    "indeks_b03.py": ("REKONSTRUKSI", "Inventaris indeks Buku 03 dalam tiga golongan: terbukti dari repo, dari memori sesi yang diuji silang, dan hilang."),
    "indeks_b03_inventaris.json": ("REKONSTRUKSI", "Keluaran mesin indeks_b03.py, termasuk daftar 20 alamat lintas buku yang benar-benar tertulis pada field."),
    "PERMINTAAN_INDEKS_BUKU_03.md": ("ASLI", "Permintaan pengiriman ulang indeks kepada Auditor, disusun ronde ini."),
    "README_STATUS_PEMULIHAN.md": ("ASLI", "Catatan status pemulihan, koreksi atas catatan Executor sendiri, dan riwayat enam galat perkakas."),
    "MANIFES_ARTEFAK.md": ("REKONSTRUKSI", "Berkas ini. Dihasilkan oleh bangun_manifes.py, jangan disunting tangan."),
}

PERINTAH = {
    "cek_sendiri.py": "python3 cek_sendiri.py calc_b1.json 1",
    "bangun_acuan.py": "python3 bangun_acuan.py",
    "rehitung_b03.py": "python3 rehitung_b03.py",
    "bangun_daftar_tunggu.py": "python3 bangun_daftar_tunggu.py",
    "indeks_b03.py": "python3 indeks_b03.py",
    "suntik.py": "python3 suntik.py   (ditolak selama indeks belum lengkap)",
    "bangun_manifes.py": "python3 bangun_manifes.py",
}


def info_repo():
    def j(*a):
        return subprocess.run(["git"] + list(a), capture_output=True, text=True,
                              cwd=os.path.dirname(HERE)).stdout.strip()
    return {
        "branch": j("rev-parse", "--abbrev-ref", "HEAD"),
        "head": j("rev-parse", "HEAD"),
        "remote": j("ls-remote", "--heads", "origin",
                    j("rev-parse", "--abbrev-ref", "HEAD")).split("\t")[0],
        "bersih": "bersih" if not j("status", "--short") else "ADA PERUBAHAN BELUM DI-COMMIT",
    }


def main():
    repo = info_repo()
    berkas = sorted(os.path.basename(p) for p in glob.glob(os.path.join(HERE, "*"))
                    if os.path.isfile(p) and not p.endswith((".pyc",)))
    out = []
    A = out.append
    A("# MANIFES ARTEFAK WORKSPACE EXECUTOR")
    A("")
    A("Dihasilkan oleh `bangun_manifes.py`. **Jangan disunting tangan**; jalankan ulang skripnya.")
    A("")
    A("## Tempat dan keadaan")
    A("")
    A(f"- Folder: `PANDUAN_MENULIS_BLUEPRINT/WORKSPACE_AGENT_PEMBAGUNAN/WORKSPACE_EXECUTOR/`")
    A(f"- Branch: `{repo['branch']}`")
    A(f"- HEAD saat manifes dibuat: `{repo['head']}`")
    A(f"- Remote: `{repo['remote']}`")
    A(f"- Pohon kerja saat manifes dibuat: {repo['bersih']}")
    A("")
    A("HEAD di atas adalah **induk** dari commit yang memuat manifes ini, karena manifes")
    A("merekam keadaan repo sebelum ia sendiri di-commit. Kolom pohon kerja karena itu wajar")
    A("berisi `ADA PERUBAHAN BELUM DI-COMMIT` pada saat dibuat, dan bukan tanda ada pekerjaan")
    A("yang tertinggal. Untuk memastikan tidak ada yang tertinggal, periksa `git status` pada")
    A("commit yang memuat berkas ini, bukan pada baris di atas.")
    A("")
    A("Auditor membaca artefak ini langsung dari remote sesuai Pasal 37 angka 6, yaitu dari")
    A("branch sesi Executor, bukan dari salinan yang ditempel di chat. Manifes ini dibuat")
    A("karena sejak Pasal 39 disahkan artefak Executor berada di dalam repo dan dapat dibaca")
    A("Auditor, sedangkan sebelumnya berada di luar repo dan tidak dapat diakses.")
    A("")
    A("## Arti kolom Status")
    A("")
    A("| Status | Artinya |")
    A("| --- | --- |")
    A("| ASLI | Dibuat pada ronde ini atau sesudahnya; tidak pernah hilang |")
    A("| BERSUMBER | Sumber kebenaran isi; keutuhan isinya terbukti checksum, meski hash berkasnya bisa berbeda dari sebelum kehilangan karena docstring pemulihan ditambah |")
    A("| PULIH | Hilang lalu dipulihkan, dan pemulihannya teruji memberi hasil identik dengan baseline |")
    A("| REKONSTRUKSI | Hilang lalu dibangun ulang dari bahan di repo. **Bukan** byte-per-byte; cakupan dan batasannya dinyatakan pada berkasnya sendiri |")
    A("")
    A("## Daftar berkas")
    A("")
    A("| Berkas | Baris | Byte | sha256 | Status |")
    A("| --- | ---: | ---: | --- | --- |")
    for b in berkas:
        if b == "MANIFES_ARTEFAK.md":
            # Hash dirinya sendiri tidak mungkin benar: berkas ini ditulis sesudah tabelnya.
            continue
        p = os.path.join(HERE, b)
        data = open(p, "rb").read()
        h = hashlib.sha256(data).hexdigest()
        baris = data.decode("utf-8", "replace").count("\n")
        st = STATUS.get(b, ("?", ""))[0]
        A(f"| `{b}` | {baris} | {len(data)} | `{h}` | {st} |")
    A("")
    A("`MANIFES_ARTEFAK.md` sendiri tidak ikut didaftar, karena hash sebuah berkas tidak dapat")
    A("memuat hash dirinya sendiri: berkas ini ditulis sesudah tabelnya selesai.")
    A("")
    A("## Keterangan tiap berkas")
    A("")
    for b in berkas:
        if b in STATUS:
            st, ket = STATUS[b]
            A(f"### `{b}` - {st}")
            A("")
            A(ket)
            if b in PERINTAH:
                A("")
                A(f"Menjalankan: `{PERINTAH[b]}`")
            A("")
    A("## Yang TIDAK ada di folder ini")
    A("")
    A("1. `calc_b3.json` dan `gabung_13.json`. Tidak dapat dibangun karena baris indeks Buku 03")
    A("   hilang. Lihat `PERMINTAAN_INDEKS_BUKU_03.md`.")
    A("2. `INSTRUKSI_AUDIT_6_LENSA_B03.md`. Hilang dan belum disusun ulang karena isinya sudah")
    A("   berada di tangan Auditor; enam lensanya adalah Lensa 1 kebenaran materi, Lensa 2 Q8")
    A("   a-k, Lensa 3 R1-R4 dan Q12, Lensa 4 angka dan keterlacakan S-3, Lensa 5 keunikan dan")
    A("   anti duplikasi, Lensa 6 kesetiaan indeks dan struktur.")
    A("3. Berkas target. `Calculus.md` berada di `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/`,")
    A("   bukan di folder kerja, dan tidak boleh disunting tangan.")
    A("4. `__pycache__/`. Dikeluarkan oleh `.gitignore` folder ini sesuai Pasal 39 huruf D.3")
    A("   angka 8.")
    A("")
    open(KELUAR, "w", encoding="utf-8").write("\n".join(out))
    print(f"MANIFES_ARTEFAK.md ditulis: {len(out)} baris, {len(berkas)} berkas terdaftar")
    print(f"HEAD: {repo['head'][:12]} | pohon kerja: {repo['bersih']}")


if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
"""periksa_indeks_b03.py - pemeriksa mekanik INDEKS_B03_PENETAPAN_ULANG_2.md.

Dipakai:
    python3 periksa_indeks_b03.py
    python3 periksa_indeks_b03.py --indeks <berkas> --brief <folder> --b1 <calc_b1.json>

Maksud:
    Blok indeks yang diterbitkan Auditor harus lebih dulu lolos ambang yang sama dengan
    penegak mutu Eksekutor, supaya baris indeks tidak menambah daftar temuan ketika
    calc_b3.json dibangun. Skrip ini mengulang ambang itu dari sumbernya, bukan dari
    ingatan: konstanta dan pola regex disalin dari cek_sendiri.py dan validate.py pada
    commit Eksekutor 58e3a8e.

    Skrip TIDAK memeriksa kebenaran materi. Ia memeriksa hal-hal yang dapat diputuskan
    mesin: kelengkapan jumlah butir, panjang baris, larangan bentuk, keunikan lintas
    buku, aturan Kasus batas pada Subbab E, anggaran rujukan maju R1, dan keabsahan
    nomor rujukan lintas buku terhadap penetapan jumlah bab Kluster 1.

Keluaran: laporan per pemeriksaan + kode keluar 0 bila bersih, 1 bila ada kegagalan.
"""
import argparse
import glob
import importlib.util
import json
import os
import re
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_INDEKS = os.path.join(HERE, "INDEKS_B03_PENETAPAN_ULANG_2.md")
DEFAULT_BRIEF = os.path.join(HERE, "..", "WORKSPACE_EXECUTOR")

# Ambang, disalin dari cek_sendiri.py (Eksekutor, commit 58e3a8e).
MIN_CHAR = 60
AMBANG_UNIK = 30
MAKS_RUJUK_MAJU = 3
FRASA_R1 = "didefinisikan pada"
LABELS = ("Tujuan", "Cakupan", "Kedalaman", "Istilah dan definisi", "Notasi",
          "Persamaan atau metode", "Asumsi dan batas", "Contoh penerapan",
          "Kesalahan umum", "Keterkaitan")
LARANGAN = (("LaTeX", re.compile(r"\$|\\frac|\\sqrt|\\theta|\\cdot|\\le\b|\\ge\b|\\neq")),
            ("pranala Markdown", re.compile(r"\[[^\]]*\]\([^)]*\)"),),
            ("elipsis", re.compile(r"\.\.\.|…")))
RUJUK_MAJU = re.compile(r"Bab (\d+) buku ini")
RUJUK_LINTAS = re.compile(r"Buku (\d+) Bab (\d+)")

# Penetapan jumlah bab Kluster 1 (jawaban Q1 Auditor). Dipakai untuk menguji apakah
# rujukan lintas buku menunjuk bab yang benar-benar ada pada buku tujuan.
JUMLAH_BAB = {1: 24, 2: 22, 3: 17, 4: 17, 5: 16, 6: 18, 7: 18, 8: 16, 9: 16, 10: 17,
              11: 18, 12: 17, 13: 18, 14: 17, 15: 18, 16: 17, 17: 16, 18: 18, 19: 17,
              20: 18, 21: 17, 22: 18, 23: 17, 24: 16, 25: 16, 26: 16, 27: 16, 28: 19,
              29: 18, 30: 16, 31: 16, 32: 16, 33: 16, 34: 16, 35: 18, 36: 18}

LABEL_BLOK = {"JUDUL": "title", "FOKUS": "fokus", "CAPAIAN": "capaian", "BATAS": "batas"}
META_URUT = ("Fokus", "Level", "Posisi dalam seri", "Prasyarat", "Jalur inti dan pengayaan",
             "Tujuan buku", "Cakupan", "Batas cakupan", "Hasil belajar", "Pola evaluasi")


def kalimat(v):
    """Pecah nilai menjadi kalimat/klausa, sama seperti cek_sendiri.py."""
    for s in re.split(r"[;.]\s*", v):
        s = s.strip()
        if len(s) > AMBANG_UNIK:
            yield s


def baca_blok(path):
    """Parse blok indeks menjadi (judul_buku, meta, bab)."""
    teks = open(path, encoding="utf-8").read()
    bagian = teks.split("=== MULAI INDEKS ===")[1].split("=== AKHIR INDEKS ===")[0]
    meta, bab, judul_buku = {}, {}, None
    kini = None
    for mentah in bagian.splitlines():
        baris = mentah.strip()
        if not baris:
            continue
        if baris.startswith("JUDUL BUKU:"):
            judul_buku = baris.split(":", 1)[1].strip()
            continue
        m = re.match(r"^META ([^:]+): (.*)$", baris)
        if m:
            meta[m.group(1).strip()] = m.group(2).strip()
            continue
        m = re.match(r"^BAB (\d+)$", baris)
        if m:
            kini = int(m.group(1))
            bab[kini] = {"nomor": kini, "subbab": {}}
            continue
        m = re.match(r"^(JUDUL|FOKUS|CAPAIAN|BATAS): (.*)$", baris)
        if m and kini is not None:
            bab[kini][LABEL_BLOK[m.group(1)]] = m.group(2).strip()
            continue
        m = re.match(r"^SUBBAB ([A-E]): (.*)$", baris)
        if m and kini is not None:
            bab[kini]["subbab"][m.group(1)] = m.group(2).strip()
            continue
        raise SystemExit(f"baris tidak dikenali di blok indeks: {baris[:70]!r}")
    return judul_buku, meta, bab


def muat_field(folder):
    """300 field Bab 1-6 dari b03_brief_*.py Eksekutor, bila tersedia."""
    g = defaultdict(dict)
    ada = False
    for p in sorted(glob.glob(os.path.join(folder, "b03_brief_*.py"))):
        u = importlib.util.spec_from_file_location(os.path.basename(p)[:-3], p)
        mod = importlib.util.module_from_spec(u)
        u.loader.exec_module(mod)
        ada = True
        for nb, sub in mod.BRIEF.items():
            for huruf, field in sub.items():
                g[nb][huruf] = field
    return (g if ada else None)


def kalimat_b1(path):
    out = set()
    if not path or not os.path.exists(path):
        return out
    b = json.load(open(path, encoding="utf-8"))["books"][0]
    for c in b["bab"]:
        for w in ("title", "fokus", "capaian", "batas"):
            out.update(kalimat(c.get(w, "")))
        for s in c["subbab"]:
            out.update(kalimat(s.get("title", "")))
            for v in s["brief"].values():
                out.update(kalimat(v))
    return out


def utama():
    ap = argparse.ArgumentParser()
    ap.add_argument("--indeks", default=DEFAULT_INDEKS)
    ap.add_argument("--brief", default=DEFAULT_BRIEF)
    ap.add_argument("--b1", default=os.path.join(DEFAULT_BRIEF, "calc_b1.json"))
    a = ap.parse_args()

    judul_buku, meta, bab = baca_blok(a.indeks)
    field = muat_field(a.brief)
    salah = []

    def gagal(cek, pesan):
        salah.append(f"[GAGAL] {cek}: {pesan}")

    print("=" * 78)
    print("PEMERIKSAAN MEKANIK BLOK INDEKS BUKU 03")
    print("=" * 78)

    # 1. Kelengkapan butir
    perlu = 17 * 9 + 11
    ada = 11 + sum(1 + 3 + 5 for _ in bab)
    print(f"\n1. jumlah butir      : {ada} baris isi (perlu {perlu}); bab {len(bab)} dari 17")
    if sorted(bab) != list(range(1, 18)):
        gagal("kelengkapan", "nomor bab bukan 1..17")
    for nb, c in bab.items():
        if sorted(c["subbab"]) != list("ABCDE"):
            gagal("kelengkapan", f"Bab {nb} subbabnya {sorted(c['subbab'])}")
        for w in ("title", "fokus", "capaian", "batas"):
            if not c.get(w):
                gagal("kelengkapan", f"Bab {nb} {w} kosong")
    if list(meta) != list(META_URUT):
        gagal("kelengkapan", f"label META tidak sesuai urutan terbukti: {list(meta)}")
    if not judul_buku:
        gagal("kelengkapan", "JUDUL BUKU kosong")

    # 2. Panjang dan bentuk baris indeks
    pendek, panjang_lebih = [], []
    for nb, c in bab.items():
        for w in ("fokus", "capaian", "batas"):
            v = c.get(w, "")
            if len(v) < MIN_CHAR:
                pendek.append(f"B{nb}/{w} ({len(v)})")
            if len(v) > 400:
                panjang_lebih.append(f"B{nb}/{w} ({len(v)})")
    for k, v in meta.items():
        if len(v) > 2400:
            panjang_lebih.append(f"META/{k} ({len(v)})")
    print(f"\n2. panjang baris     : {len(pendek)} di bawah {MIN_CHAR}; "
          f"{len(panjang_lebih)} melewati patokan kenyamanan 400/2400")
    if pendek:
        gagal("panjang", ", ".join(pendek))
    if panjang_lebih:
        gagal("panjang", ", ".join(panjang_lebih))

    # 3. Larangan bentuk (satu baris, elipsis, LaTeX, pranala)
    kena = []
    semua_teks = [(f"META/{k}", v) for k, v in meta.items()]
    semua_teks.append(("JUDUL BUKU", judul_buku or ""))
    for nb, c in bab.items():
        for w in ("title", "fokus", "capaian", "batas"):
            semua_teks.append((f"B{nb}/{w}", c.get(w, "")))
        for h, v in c["subbab"].items():
            semua_teks.append((f"B{nb}{h}/title", v))
    for nama_teks, v in semua_teks:
        if "\n" in v:
            kena.append(f"{nama_teks}: lebih dari satu baris")
        for temuan in LARANGAN:
            nama, pola = temuan[0], temuan[1]
            if pola.search(v):
                kena.append(f"{nama_teks}: {nama}")
    print(f"\n3. larangan bentuk   : {len(kena)} butir")
    for k in kena[:10]:
        print(f"     - {k}")
    if kena:
        gagal("larangan bentuk", "; ".join(kena[:6]))

    # 4. Aturan validate.py: fokus != capaian, batas != keduanya, judul unik
    identik, ganda = [], []
    for nb, c in bab.items():
        if c.get("fokus", "").strip() == c.get("capaian", "").strip():
            identik.append(f"B{nb} fokus=capaian")
        if c.get("batas", "").strip() in (c.get("fokus", "").strip(), c.get("capaian", "").strip()):
            identik.append(f"B{nb} batas identik")
    jt = [c["title"] for c in bab.values()]
    if len(jt) != len(set(jt)):
        ganda.append("judul bab ganda dalam buku")
    for nb, c in bab.items():
        st = list(c["subbab"].values())
        if len(st) != len(set(st)):
            ganda.append(f"B{nb} judul subbab ganda")
    print(f"\n4. uji validate.py   : {len(identik)} identik, {len(ganda)} judul ganda")
    if identik or ganda:
        gagal("validate", "; ".join((identik + ganda)[:4]))

    # 5. Q8 f: Subbab E berawalan 'Kasus batas' dan topiknya unik antarbab
    e_galak, e_unik = [], defaultdict(list)
    for nb, c in bab.items():
        t = c["subbab"].get("E", "")
        if not t.lower().startswith("kasus batas"):
            e_galak.append(f"B{nb}E: {t}")
        e_unik[t.lower().replace("kasus batas:", "").strip()].append(f"B{nb}")
    tabrakan = {k: v for k, v in e_unik.items() if len(v) > 1}
    print(f"\n5. Q8 f subbab E     : {len(e_galak)} tidak berawalan 'Kasus batas', "
          f"{len(tabrakan)} topik tabrakan")
    if e_galak or tabrakan:
        gagal("Q8f", "; ".join((e_galak + [str(v) for v in tabrakan.values()])[:4]))

    # 6. Q8 h: keunikan kalimat > 30 karakter terhadap field Buku 03 dan terhadap Buku 01
    korpus = defaultdict(list)
    for nama_teks, v in semua_teks:
        for s in kalimat(v):
            korpus[s].append(nama_teks)
    sumber_luar = "tidak tersedia"
    if field:
        for nb, sub in field.items():
            for huruf, fl in sub.items():
                for lab, v in fl.items():
                    for s in kalimat(v):
                        korpus[s].append(f"FIELD {nb}{huruf}[{lab}]")
    b1 = kalimat_b1(a.b1)
    if b1:
        sumber_luar = f"{len(b1)} kalimat dari {os.path.basename(a.b1)}"
        for s in b1:
            korpus[s].append("B1")
    dup = {k: v for k, v in korpus.items() if len(set(v)) > 1 and not k.startswith("E::")}
    print(f"\n6. Q8 h keunikan     : {len(dup)} kalimat bertabrakan "
          f"(banding: field Buku 03 {'ada' if field else 'TIDAK ADA'}, korpus pembanding {sumber_luar})")
    for k, v in list(dup.items())[:6]:
        print(f"     - {sorted(set(v))} :: {k[:60]}")
    if dup:
        gagal("Q8h", f"{len(dup)} kalimat tidak unik")

    # 7. R1: rujukan internal maju, indeks + field, maksimal tiga per bab dan wajib berfrasa
    print("\n7. R1 rujukan maju   : kuota per bab (indeks dihitung bersama field, seperti cek_sendiri.py)")
    print("     Bab | indeks | field | total | tersedia untuk field | catatan frasa")
    print("     ----+--------+-------+-------+----------------------+-------------")
    for nb in sorted(bab):
        teks = [bab[nb]["title"], bab[nb]["fokus"], bab[nb]["capaian"], bab[nb]["batas"]]
        teks += list(bab[nb]["subbab"].values())
        n_ind, n_fld, catat = 0, 0, []
        for v in teks:
            for m in RUJUK_MAJU.finditer(v):
                if int(m.group(1)) > nb:
                    n_ind += 1
                    if FRASA_R1 not in v[max(0, m.start() - 70):m.end() + 25]:
                        catat.append(f"indeks B{nb}->{m.group(1)} tanpa frasa")
                    if int(m.group(1)) == nb:
                        catat.append(f"B{nb} swa-rujuk")
        if field and nb in field:
            for huruf, fl in field[nb].items():
                for lab, v in fl.items():
                    for m in RUJUK_MAJU.finditer(v):
                        if int(m.group(1)) > nb:
                            n_fld += 1
                            if FRASA_R1 not in v[max(0, m.start() - 70):m.end() + 25]:
                                catat.append(f"field {huruf}[{lab}]->{m.group(1)} tanpa frasa")
        total = n_ind + n_fld
        sisa = MAKS_RUJUK_MAJU - total
        tanda = "OK" if total <= MAKS_RUJUK_MAJU and sisa >= 0 else "MELEBIHI"
        print(f"     {nb:>3} | {n_ind:>6} | {n_fld:>5} | {total:>5} | {sisa:>20} | {tanda}"
              + ((" ; " + "; ".join(catat)) if catat else ""))
        if total > MAKS_RUJUK_MAJU:
            gagal("R1", f"Bab {nb} total {total} rujukan maju")
        for c in catat:
            gagal("R1 frasa", c)

    # 8. Rujukan lintas buku: nomor buku dan nomor bab dalam rentang
    print("\n8. R3 rujukan lintas :")
    buruk = []
    for nama_teks, v in semua_teks:
        for m in RUJUK_LINTAS.finditer(v):
            bk, bb = int(m.group(1)), int(m.group(2))
            if bk not in JUMLAH_BAB:
                buruk.append(f"{nama_teks}: Buku {bk} di luar 01-36")
            elif bb > JUMLAH_BAB[bk]:
                buruk.append(f"{nama_teks}: Buku {bk:02d} Bab {bb} melewati {JUMLAH_BAB[bk]} bab")
            elif bb < 1:
                buruk.append(f"{nama_teks}: nomor bab {bb}")
    for k in sorted({b for b in buruk}):
        print(f"     - {k}")
    if not buruk:
        print("     seluruh rujukan Buku NN Bab M menunjuk dalam rentang penetapan Kluster 1")
    else:
        gagal("R3", "; ".join(buruk[:5]))

    print("\n" + "=" * 78)
    if salah:
        print(f"HASIL: {len(salah)} KEGAGALAN")
        for s in salah:
            print("  " + s)
        return 1
    print("HASIL: BERSIH - blok indeks lolos seluruh pemeriksaan mekanik di atas")
    return 0


if __name__ == "__main__":
    sys.exit(utama())

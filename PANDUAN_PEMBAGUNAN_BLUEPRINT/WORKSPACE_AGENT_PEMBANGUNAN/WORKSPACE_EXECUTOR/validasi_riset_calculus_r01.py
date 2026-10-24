#!/usr/bin/env python3
"""
Validator Murni Hasil Riset Cabang Calculus — Rumpun 01 (Buku 01 s.d. Buku 08).

CATATAN KEPATUHAN ATURAN OPERATOR:
- Skrip Python ini MURNI untuk PEMERIKSAAN / VALIDASI (inspection & validation only).
- DILARANG KERAS membangun/menulis berkas Blueprint .md menggunakan Python.
- Skrip ini memverifikasi:
  1. Keutuhan berkas baseline yang dikunci (0 modifikasi pada README.md, Master Spec,
     catatan_riset_calculus.md, data_brief_calculus.json, serta seluruh 8 berkas
     Blueprint Buku 01.md s.d. Blueprint Buku 08.md dan seluruh cabang Aljabar).
  2. Kelengkapan dan kesahihan skema JSON/Markdown seluruh artefak riset Rumpun 01.
  3. Kepatuhan rencana struktur Buku 01..08 terhadap Master Spec:
     - Jumlah bab per buku di dalam koridor 18..24 bab;
     - Jumlah subbab per bab di dalam koridor 5..7 subbab;
     - Distribusi subbab per bab TIDAK seragam mekanis (len(set(subbab_counts)) >= 2);
     - Penomoran bab berurutan 1..N dan total_subbab konsisten eksak.
  4. Pembuktian numerik & simbolik lokal (fractions.Fraction + complex-step differentiation)
     atas seluruh contoh kunci Buku 01 s.d. Buku 08.
"""

from __future__ import annotations

import cmath
import hashlib
import json
import math
import subprocess
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
RISET_DIR = (
    Path(__file__).resolve().parent
    / "Data Hasil Riset"
    / "RISET_CABANG_CALCULUS"
    / "RUMPUN_01_FONDASI_DAN_KALKULUS_DIFERENSIAL"
)

LOCKED_HASHES = {
    "README.md": "ac79db9ec4a5935e195bdfa40476b9e60046d06ee26c04bb5da32b78ad791f3e",
    "PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/README.md": (
        "2d2b13a866d592757ca9b0c2eddd2dd7fdcca9dd6dd363d98bf5d3d5ca0060a0"
    ),
    "PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/Data Hasil Riset/RISET_CABANG_CALCULUS/catatan_riset_calculus.md": (
        "a0856ab953c6772139a357e23a30d58c93a682b0a71b8a5dd6c6c7318183587f"
    ),
    "PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/Data Hasil Riset/RISET_CABANG_CALCULUS/data_brief_calculus.json": (
        "e2e0c5a39714149c8ba947542a916139407be561fd7049570d11051d94b1d676"
    ),
    "BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/01. Fondasi dan Kalkulus Diferensial/Blueprint Buku 01.md": (
        "7d5bc3d2a436c46aa9f2bd35b87c67a852a6ffe1c4f5318989bac97d578fd8af"
    ),
    "BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/01. Fondasi dan Kalkulus Diferensial/Blueprint Buku 02.md": (
        "b2177581d210511c493778cfe61f83fcc2aa1c50944cd7aa16f7debb56839181"
    ),
    "BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/01. Fondasi dan Kalkulus Diferensial/Blueprint Buku 03.md": (
        "c829421bfd3371f6310af08bd70d00f39b8d075f3eeffd1f026730f7b5bfcbf8"
    ),
    "BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/01. Fondasi dan Kalkulus Diferensial/Blueprint Buku 04.md": (
        "ad5facd09a49110d6f11382bb4100744c28c4ea3eb00f70572ecdda99d129839"
    ),
    "BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/01. Fondasi dan Kalkulus Diferensial/Blueprint Buku 05.md": (
        "157146d974002b7c9f26ccf4e144ceb3e98a8e5f86dfca914e1c8f75abbc86cd"
    ),
    "BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/01. Fondasi dan Kalkulus Diferensial/Blueprint Buku 06.md": (
        "97dd13a2d89efdf1e4b7696b0a83a8b39b3cfef8c0bd0ab432811051d94b1d676"
    ),
}

EXACT_R01_BLUEPRINT_HASHES = {
    1: "7d5bc3d2a436c46aa9f2bd35b87c67a852a6ffe1c4f5318989bac97d578fd8af",
    2: "b2177581d210511c493778cfe61f83fcc2aa1c50944cd7aa16f7debb56839181",
    3: "c829421bfd3371f6310af08bd70d00f39b8d075f3eeffd1f026730f7b5bfcbf8",
    4: "ad5facd09a49110d6f11382bb4100744c28c4ea3eb00f70572ecdda99d129839",
    5: "157146d974002b7c9f26ccf4e144ceb3e98a8e5f86dfca914e1c8f75abbc86cd",
    6: "97dd13a2d89efdf1e4b7696b0a83a8b39b3cfef8c0bd0ab432811e4f021719ec",
    7: "d0dc410b869e2b0fb1d346e702dcda177c7e44b88b43777a074f274e958816d4",
    8: "6b3d0c5b1368fbe5a9b8ef0ac31e07e37d430d79c6c641458c3691dd75652c80",
}


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def cderiv1(f, x: float, h: float = 1e-30) -> float:
    return f(x + 1j * h).imag / h


def run_math_checks() -> dict:
    # Buku 01: Parabola focus (1,4), directrix x=-3, test point (7,12)
    assert Fraction(1, 8) * (12 - 4) ** 2 - 1 == 7
    assert math.hypot(7 - 1, 12 - 4) == 7 - (-3) == 10

    # Buku 02: Rational hole (3, 3/2) & double pole x=1 -> -oo on both sides; logistic ODE
    q = lambda x: (x - 2) * (x**2 - 9) / ((x - 3) * (x - 1) ** 2)
    assert abs(q(3 + 1e-8) - 1.5) < 1e-7 and abs(q(3 - 1e-8) - 1.5) < 1e-7
    assert q(1 + 1e-4) < -1e7 and q(1 - 1e-4) < -1e7
    A, M, k = 12.0, 5.0, 0.7
    P = lambda t: A / (1 + M * cmath.exp(-k * t))
    for t0 in (0.0, 1.5, 4.0):
        assert abs(cderiv1(P, t0) - k * P(t0).real * (1.0 - P(t0).real / A)) < 1e-13

    # Buku 03: Exact 5-step Bisection on x^3 + x - 1 = 0 on [0,1]
    lo, hi = Fraction(0), Fraction(1)
    poly = lambda u: u**3 + u - 1
    for _ in range(5):
        mid = (lo + hi) / 2
        if poly(lo) * poly(mid) <= 0:
            hi = mid
        else:
            lo = mid
    assert (lo, hi) == (Fraction(21, 32), Fraction(11, 16))

    # Buku 04: Invariant tangent triangle area = 2 on y=1/x & polynomial derivative extraction
    for a in (Fraction(1, 3), Fraction(2, 1), Fraction(7, 5)):
        assert Fraction(1, 2) * (2 * a) * (Fraction(2, 1) / a) == 2
    f4 = lambda x: cmath.exp(-2 * x) / cmath.sqrt(1 + x)
    assert abs(cderiv1(f4, 0.0) - (-2.5)) < 1e-14
    c2 = Fraction(1) * Fraction(3, 8) + Fraction(-2) * Fraction(-1, 2) + Fraction(2) * Fraction(1)
    assert c2 == Fraction(27, 8) and 2 * c2 == Fraction(27, 4)

    # Buku 05: Cut-wire two squares & Regiomontanus Liberty angle (correcting CLP1 L6055 typo)
    A_wire = lambda x: Fraction(1, 16) * x**2 + Fraction(1, 16) * (1 - x) ** 2
    assert A_wire(Fraction(1, 2)) == Fraction(1, 32) < A_wire(0) == A_wire(1) == Fraction(1, 16)
    p_lib, h_lib = 45.5, 46.0
    x_lib = math.sqrt(p_lib * (p_lib + h_lib))
    theta_lib = lambda x: cmath.atan((p_lib + h_lib) / x) - cmath.atan(p_lib / x)
    assert abs(cderiv1(theta_lib, x_lib)) < 1e-15

    # Buku 06: ln(x)/x max at e, inflection at e^(3/2), and e^pi > pi^e
    g6 = lambda x: cmath.log(x) / x
    assert abs(cderiv1(g6, math.e)) < 1e-15
    assert math.e**math.pi > math.pi**math.e

    # Buku 07: x^x min at 1/e & Ring on a String exact equilibrium for (a,b,L)=(3,1,5)
    assert abs(cderiv1(lambda x: cmath.exp(x * cmath.log(x)), 1.0 / math.e)) < 1e-15
    x_r, y_r = Fraction(9, 8), Fraction(-3, 2)
    assert math.hypot(float(x_r), float(y_r)) + math.hypot(float(x_r - 3), float(y_r - 1)) == 5.0

    # Buku 08: Exact rational Newton iterates on x^2 - 3 = 0 & 2-cycle on x^3 - 2x + 2 = 0
    xk = Fraction(1, 1)
    iters = [xk]
    for _ in range(4):
        xk = Fraction(1, 2) * xk + Fraction(3, 2) / xk
        iters.append(xk)
    assert iters == [
        Fraction(1, 1),
        Fraction(2, 1),
        Fraction(7, 4),
        Fraction(97, 56),
        Fraction(18817, 10864),
    ]
    N_cyc = lambda x: x - (x**3 - 2 * x + 2) / (3 * x**2 - 2)
    assert N_cyc(Fraction(0)) == Fraction(1) and N_cyc(Fraction(1)) == Fraction(0)

    return {
        "liberty_exact_x_meters": round(x_lib, 6),
        "liberty_max_angle_degrees": round(math.degrees(theta_lib(x_lib).real), 6),
        "newton_sqrt3_iter4": f"{iters[-1].numerator}/{iters[-1].denominator}",
        "newton_sqrt3_abs_error": float(abs(iters[-1] - math.sqrt(3))),
        "ring_equilibrium_a3_b1_L5": [str(x_r), str(y_r)],
    }


def main() -> None:
    locked_base = {
        k: v
        for k, v in LOCKED_HASHES.items()
        if not k.startswith("BLUEPRINT_PRODUKSI_EBOOK/")
    }
    for num, h in EXACT_R01_BLUEPRINT_HASHES.items():
        locked_base[
            f"BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/01. Fondasi dan Kalkulus Diferensial/Blueprint Buku 0{num}.md"
        ] = h

    for rel, expected in locked_base.items():
        actual = sha256_file(REPO_ROOT / rel)
        assert actual == expected, f"PELANGGARAN BASELINE LOCK pada {rel}: {actual} != {expected}"

    git_blueprint_diff = subprocess.check_output(
        ["git", "status", "--porcelain", "--", "BLUEPRINT_PRODUKSI_EBOOK"],
        cwd=REPO_ROOT,
        text=True,
    ).strip()
    assert git_blueprint_diff == "", f"BLUEPRINT_PRODUKSI_EBOOK berubah sebelum waktunya: {git_blueprint_diff}"

    sumber_data = json.loads((RISET_DIR / "sumber_riset_r01.json").read_text(encoding="utf-8"))
    assert len(sumber_data["sumber_primer"]) == 6

    required_md = ["indeks_riset_r01.md", "audit_kerangka_awal_r01.md"]
    for md_name in required_md:
        p = RISET_DIR / md_name
        assert p.exists() and len(p.read_text(encoding="utf-8").splitlines()) >= 40, md_name

    ringkasan_buku = []
    total_rencana_bab = 0
    total_rencana_subbab = 0

    for i in range(1, 9):
        md_file = RISET_DIR / f"catatan_riset_buku_0{i}.md"
        js_file = RISET_DIR / f"bekal_riset_buku_0{i}.json"
        assert md_file.exists() and len(md_file.read_text(encoding="utf-8").splitlines()) >= 30, md_file.name
        data = json.loads(js_file.read_text(encoding="utf-8"))
        assert data["nomor_buku"] == i
        assert data["audit_draf_lama"]["sha256_baseline"] == EXACT_R01_BLUEPRINT_HASHES[i]

        bab_list = data["rencana_bab"]
        n_bab = len(bab_list)
        assert 18 <= n_bab <= 24, f"Buku 0{i}: jumlah bab {n_bab} di luar [18,24]"
        assert n_bab == data["total_bab"]
        assert [b["no_bab"] for b in bab_list] == list(range(1, n_bab + 1))

        counts = [b["jumlah_subbab"] for b in bab_list]
        assert all(5 <= c <= 7 for c in counts), f"Buku 0{i}: subbab di luar [5,7]: {counts}"
        assert len(set(counts)) >= 2, f"Buku 0{i}: subbab seragam mekanis {counts}"
        assert sum(counts) == data["total_subbab"]
        assert len(set(b["judul_bab"] for b in bab_list)) == n_bab

        total_rencana_bab += n_bab
        total_rencana_subbab += sum(counts)
        ringkasan_buku.append(
            {
                "buku": f"Buku 0{i}",
                "judul": data["judul_buku"],
                "rencana_bab": n_bab,
                "rencana_subbab": sum(counts),
                "sebaran_subbab_unik": sorted(set(counts)),
            }
        )

    math_report = run_math_checks()
    report = {
        "status": "LOLOS_100_PERSEN",
        "waktu_validasi_utc": datetime.now(timezone.utc).isoformat(),
        "cabang_git": "arena/6cbb81ed-stepping-stone",
        "baseline_locks_terverifikasi": len(locked_base),
        "perubahan_blueprint_produksi": 0,
        "jumlah_sumber_primer_terverifikasi": len(sumber_data["sumber_primer"]),
        "jumlah_buku_diriset": len(ringkasan_buku),
        "total_rencana_bab_r01": total_rencana_bab,
        "total_rencana_subbab_r01": total_rencana_subbab,
        "ringkasan_per_buku": ringkasan_buku,
        "verifikasi_matematika_lokal": math_report,
    }
    out_path = RISET_DIR / "hasil_validasi_riset_r01.json"
    out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

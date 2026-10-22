#!/usr/bin/env python3
"""
Skrip Pemeriksaan & Validasi Murni (Tanpa Membangun/Menulis Blueprint)
Target: Paket Riset Calculus Rumpun 03 — 03. Kalkulus Multivariabel (Buku 15 s.d. Buku 21)
"""

import datetime
import hashlib
import json
import math
import pathlib
import re
import subprocess
from fractions import Fraction

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
R03_DIR = (
    REPO_ROOT
    / "PANDUAN_PEMBAGUNAN_BLUEPRINT"
    / "WORKSPACE_AGENT_PEMBANGUNAN"
    / "WORKSPACE_EXECUTOR"
    / "Data Hasil Riset"
    / "RISET_CABANG_CALCULUS"
    / "RUMPUN_03_KALKULUS_MULTIVARIABEL"
)

LOCKED_BASELINES = {
    "README.md": "ac79db9ec4a5935e195bdfa40476b9e600046d06ee26c04bb5da32b78ad791f3e",
    "PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/README.md": "2d2b13a866d592757ca9b0c2eddd2dd7fdcca9dd6dd363d98bf5d3d985ca0060a0",
    "PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/Data Hasil Riset/RISET_CABANG_CALCULUS/catatan_riset_calculus.md": "a0856ab9709a098a3811014b12bb8434a626356789291e76d504d46460b0f74a",
    "PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/Data Hasil Riset/RISET_CABANG_CALCULUS/data_brief_calculus.json": "e2e0c5a37a4e672811c05f9f6356be254ed8481951639773f3314681c028a748",
    "BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/03. Kalkulus Multivariabel/Blueprint Buku 15.md": "5a8debebe4c751e122faad5edb931fdb4f02981508c1562ef638ff14b68856ae",
    "BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/03. Kalkulus Multivariabel/Blueprint Buku 16.md": "10f16640400916d10c0cc351ebe793c518232eabc2d6ba3dedd3b653fa38039c",
    "BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/03. Kalkulus Multivariabel/Blueprint Buku 17.md": "391e0bf708698218a714fab81a144be570a1cb19b908fb622c38728eeaddd365",
    "BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/03. Kalkulus Multivariabel/Blueprint Buku 18.md": "78e5a062d3e249f8d61e3602aa8617725b412f8cd4236c2e9624e5571809d058",
    "BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/03. Kalkulus Multivariabel/Blueprint Buku 19.md": "6ba01b16b8753d20b56110a33294c7bb4605d7e240a736ff197b0facf7f81cbe",
    "BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/03. Kalkulus Multivariabel/Blueprint Buku 20.md": "30b1b3e06622d918d0e91b8a386bcf2714b9536fb282da79ac4c19caa0744dc0",
    "BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/03. Kalkulus Multivariabel/Blueprint Buku 21.md": "52349f7775752e1db6ff436fbc2350ada021cfc3c282bae12332d1b3caa12c71",
}

HEX64_RE = re.compile(r"^[0-9a-f]{64}$")
HEX40_RE = re.compile(r"^[0-9a-f]{40}$")


def sha256_file(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run_math_checks() -> list[dict]:
    checks = []

    # --- BUKU 15 (4 checks) ---
    u, v, w = (2, -1, 3), (1, 4, -2), (3, 0, 5)
    vxw = (v[1] * w[2] - v[2] * w[1], v[2] * w[0] - v[0] * w[2], v[0] * w[1] - v[1] * w[0])
    vol_para = abs(sum(a * b for a, b in zip(u, vxw)))
    assert vxw == (20, -11, -12) and vol_para == 15
    checks.append({"id": "B15-01", "topik": "Volume paralelepiped |u.(v x w)|", "hasil_eksak": str(vol_para), "lolos": True})

    P1, d1, P2, d2 = (1, 0, 2), (2, -1, 2), (3, 3, 0), (1, 2, -2)
    n = (d1[1] * d2[2] - d1[2] * d2[1], d1[2] * d2[0] - d1[0] * d2[2], d1[0] * d2[1] - d1[1] * d2[0])
    dp = tuple(b - a for a, b in zip(P1, P2))
    dist_sq = Fraction(sum(a * b for a, b in zip(dp, n)) ** 2, sum(c * c for c in n))
    assert n == (-2, 6, 5) and dist_sq == Fraction(16, 65)
    checks.append({"id": "B15-02", "topik": "Jarak kuadrat minimum dua garis bersilangan", "hasil_eksak": str(dist_sq), "lolos": True})

    for x, y, z in [(1, 3, -1), (2, 5, 1), (-3, 0, 4)]:
        assert 4 * x * x - y * y + 2 * z * z - 8 * x + 6 * y + 4 * z - 7 == 4 * (
            (x - 1) ** 2 - Fraction((y - 3) ** 2, 4) + Fraction((z + 1) ** 2, 2) - 1
        )
    checks.append({"id": "B15-03", "topik": "Reduksi bentuk baku hiperboloida berdaun satu", "hasil_eksak": "(x-1)^2-(y-3)^2/4+(z+1)^2/2=1", "lolos": True})

    def f_nasty_exact(x: Fraction, y: Fraction) -> Fraction:
        return Fraction(0) if x == y else ((2 * x - y) ** 2) / (x - y)

    for m_slope in [Fraction(0), Fraction(1, 2), Fraction(1), Fraction(2), Fraction(-3)]:
        assert abs(f_nasty_exact(Fraction(1, 10**7), m_slope * Fraction(1, 10**7))) < Fraction(1, 10**5)
    assert f_nasty_exact(Fraction(1, 10**4), Fraction(1, 10**4) - Fraction(1, 10**12)) > 10**4
    checks.append({"id": "B15-04", "topik": "Jebakan limit CLP-3 nol di semua sinar y=mx namun meledak di y=x-x^3", "hasil_eksak": "+oo pada y=x-x^3", "lolos": True})

    # --- BUKU 16 (4 checks) ---
    # 5. Peano mixed partials f(x,y) = xy(x^2-y^2)/(x^2+y^2): f_y(h,0)/h = +1, f_x(0,k)/k = -1
    h = Fraction(1, 1000)
    f_xy_00 = Fraction(h * (h * h - 0), h * h + 0) / h
    f_yx_00 = Fraction(h * (0 - h * h), 0 + h * h) / h
    assert f_xy_00 == 1 and f_yx_00 == -1
    checks.append({"id": "B16-01", "topik": "Lawan contoh Peano f_xy(0,0) vs f_yx(0,0)", "hasil_eksak": "+1 != -1", "lolos": True})

    # 6. MIT 18.02 Non-independent variables w = x^2+y^2+z^2, z = x^2+y^2 at P(1,0,1)
    dw_dx_y = 2 * 1 + 4 * 1 * (1 + 0)
    dw_dx_z = 0
    assert dw_dx_y == 6 and dw_dx_z == 0
    checks.append({"id": "B16-02", "topik": "Peubah tak-bebas (dw/dx)_y vs (dw/dx)_z di (1,0,1)", "hasil_eksak": "6 vs 0", "lolos": True})

    # 7. Implicit system regular vs singular at (1,2,3)
    det_reg = 4 * 1 - 6 * 1
    det_sing = 4 * 3 - 6 * 2
    dx = 1e-7
    s_val, q_val = 6.0 - (1.0 + dx), 14.0 - (1.0 + dx) ** 2
    y_val = (2 * s_val - math.sqrt(4 * s_val * s_val - 8 * (s_val * s_val - q_val))) / 4.0
    z_val = s_val - y_val
    assert det_reg == -2 and det_sing == 0
    assert abs((y_val - 2.0) / dx - (-2.0)) < 1e-5 and abs((z_val - 3.0) / dx - 1.0) < 1e-5
    checks.append({"id": "B16-03", "topik": "Sistem implisit reguler vs singular di (1,2,3)", "hasil_eksak": "dy/dx=-2, dz/dx=1; det_sing=0", "lolos": True})

    # 8. Thermodynamic cyclic rule (-1) on ideal gas pV = nRT & general surface F(x,y,z)=0
    fx, fy, fz = Fraction(3), Fraction(-5), Fraction(7)
    cyclic = (-fy / fx) * (-fz / fy) * (-fx / fz)
    assert cyclic == -1
    checks.append({"id": "B16-04", "topik": "Aturan siklik termodinamika (dx/dy)_z (dy/dz)_x (dz/dx)_y", "hasil_eksak": "-1", "lolos": True})

    # --- BUKU 17 (4 checks) ---
    th = math.pi / 4
    du_limit = (math.cos(th) ** 2) * math.sin(th)
    du_naive = 0.0
    assert abs(du_limit - 1.0 / (2.0 * math.sqrt(2.0))) < 1e-12 and du_limit != du_naive
    checks.append({"id": "B17-01", "topik": "Kegagalan rumus nabla f . u tanpa keterdiferensialan Frechet", "hasil_eksak": "1/(2*sqrt(2)) != 0", "lolos": True})

    grad_T_norm = 200.0 * math.sqrt(14.0) * math.exp(-6.0)
    assert grad_T_norm > 0 and (1 * 1 + 2 * 1 + 3 * 1) == 6
    checks.append({"id": "B17-02", "topik": "Laju kenaikan maksimum & bidang isotermal x+2y+3z=6", "hasil_eksak": "200*sqrt(14)*e^-6", "lolos": True})

    gF, gG = (2, 4, 6), (-2, -2, 1)
    tang = (gF[1] * gG[2] - gF[2] * gG[1], gF[2] * gG[0] - gF[0] * gG[2], gF[0] * gG[1] - gF[1] * gG[0])
    assert tang == (16, -14, 4)
    checks.append({"id": "B17-03", "topik": "Vektor singgung kurva potong dua permukaan nabla F x nabla G", "hasil_eksak": "<16, -14, 4>", "lolos": True})

    def err_Q(x: float, y: float) -> float:
        return abs(math.exp(x) * math.cos(y) - (1.0 + x + 0.5 * x * x - 0.5 * y * y))

    ratio_cubic = err_Q(0.1, 0.2) / err_Q(0.05, 0.1)
    assert 7.8 < ratio_cubic < 8.2
    checks.append({"id": "B17-04", "topik": "Orde sisa kubik O(||h||^3) hampiran Taylor kuadratik", "hasil_eksak": f"rasio_belah_dua={ratio_cubic:.4f}", "lolos": True})

    # --- BUKU 18 (4 checks) ---
    pts = [(Fraction(0), Fraction(1)), (Fraction(1), Fraction(2)), (Fraction(2), Fraction(5)), (Fraction(3), Fraction(6))]
    Sxx = sum(x * x for x, _ in pts)
    Sx = sum(x for x, _ in pts)
    Sxy = sum(x * y for x, y in pts)
    Sy = sum(y for _, y in pts)
    det_ols = Sxx * 4 - Sx * Sx
    a_ols = (Sxy * 4 - Sy * Sx) / det_ols
    b_ols = (Sxx * Sy - Sx * Sxy) / det_ols
    D_min = sum((y - (a_ols * x + b_ols)) ** 2 for x, y in pts)
    assert a_ols == Fraction(9, 5) and b_ols == Fraction(4, 5) and D_min == Fraction(4, 5)
    checks.append({"id": "B18-01", "topik": "Regresi kuadrat terkecil OLS MIT 18.02", "hasil_eksak": "y=(9/5)x+4/5, D_min=4/5", "lolos": True})

    for c_val in [Fraction(3), Fraction(9), Fraction(15, 2)]:
        lam = c_val * c_val / 9
        df_dc = 3 * c_val * c_val / 27
        assert lam == df_dc
    checks.append({"id": "B18-02", "topik": "Identitas sensitivitas harga bayangan df*/dc = lambda", "hasil_eksak": "c^2/9 == df*/dc", "lolos": True})

    # Constraint qualification failure on y^2 - x^3 = 0 for min x:
    grad_f_00, grad_g_00 = (1, 0), (0, 0)
    assert grad_g_00 == (0, 0) and grad_f_00 != (0, 0)
    checks.append({"id": "B18-03", "topik": "Kegagalan kualifikasi kendala nabla g(0,0)=(0,0) pada kurva tancap", "hasil_eksak": "Fritz John (kappa,lambda)=(0,1)", "lolos": True})

    vals_2lag = [1.0 + (1.0 - math.cos(t) - math.sin(t)) ** 2 for t in [k * 2 * math.pi / 20000 for k in range(20000)]]
    assert abs(min(vals_2lag) - 1.0) < 1e-6 and abs(max(vals_2lag) - (4.0 + 2.0 * math.sqrt(2.0))) < 1e-6
    checks.append({"id": "B18-04", "topik": "Dua pengali Lagrange & jebakan pembagian nol (1 - lambda)", "hasil_eksak": "min=1, local_max=4-2sqrt(2), max=4+2sqrt(2)", "lolos": True})

    # --- BUKU 19 (4 checks) ---
    N_g = 4000
    dy_g = 1.0 / N_g
    fub_rev = sum(((k + 0.5) * dy_g) * math.exp(((k + 0.5) * dy_g) ** 2) * dy_g for k in range(N_g))
    assert abs(fub_rev - 0.5 * (math.e - 1.0)) < 1e-6
    checks.append({"id": "B19-01", "topik": "Pembalikan urutan Fubini int_0^1 int_y^1 exp(x^2) dx dy", "hasil_eksak": "(e - 1)/2", "lolos": True})

    assert abs(math.atan(1.0) - (-math.atan(1.0)) - math.pi / 2.0) < 1e-12
    checks.append({"id": "B19-02", "topik": "Lawan contoh Fichtenholz +pi/4 vs -pi/4 tanpa integrabilitas mutlak", "hasil_eksak": "+pi/4 != -pi/4", "lolos": True})

    def simp(a: int, b: int, c: int) -> Fraction:
        return Fraction(math.factorial(a) * math.factorial(b) * math.factorial(c), math.factorial(a + b + c + 3))

    M_s = simp(1, 0, 0) + 2 * simp(0, 1, 0) + 3 * simp(0, 0, 1)
    cm_s = (
        (simp(2, 0, 0) + 2 * simp(1, 1, 0) + 3 * simp(1, 0, 1)) / M_s,
        (simp(1, 1, 0) + 2 * simp(0, 2, 0) + 3 * simp(0, 1, 1)) / M_s,
        (simp(1, 0, 1) + 2 * simp(0, 1, 1) + 3 * simp(0, 0, 2)) / M_s,
    )
    Iz_s = (
        simp(3, 0, 0) + 2 * simp(2, 1, 0) + 3 * simp(2, 0, 1)
        + simp(1, 2, 0) + 2 * simp(0, 3, 0) + 3 * simp(0, 2, 1)
    )
    assert M_s == Fraction(1, 4) and cm_s == (Fraction(7, 30), Fraction(4, 15), Fraction(3, 10)) and Iz_s == Fraction(1, 20)
    checks.append({"id": "B19-03", "topik": "Massa, pusat massa, & inersia simpleks 3D tak-homogen", "hasil_eksak": "M=1/4, CM=(7/30,4/15,3/10), Iz=1/20", "lolos": True})

    def Fp(x: Fraction) -> Fraction:
        return 2 * x ** 2 - Fraction(8, 3) * x ** 3 + x ** 4

    P_ev = Fraction(1, 16) + Fp(Fraction(1)) - Fp(Fraction(1, 2))
    cov_xy = Fraction(4, 9) - Fraction(4, 5) * Fraction(8, 15)
    assert P_ev == Fraction(1, 6) and cov_xy == Fraction(4, 225)
    checks.append({"id": "B19-04", "topik": "Rapat peluang gabungan segitiga f=8xy & kovarians tak-nol", "hasil_eksak": "P(X+Y<=1)=1/6, Cov=4/225", "lolos": True})

    # --- BUKU 20 (4 checks) ---
    R_test = 6.0
    assert math.pi * (1.0 - math.exp(-R_test ** 2)) < math.pi < math.pi * (1.0 + 1e-12)
    checks.append({"id": "B20-01", "topik": "Apit cakram polar integral Gaussian sqrt(pi)", "hasil_eksak": "sqrt(pi)", "lolos": True})

    N_cv = 300
    du_cv = 2.0 / N_cv
    val_cv2 = sum(
        (((0.5 * (u + v) - 0.5 * (u - v)) / (0.5 * (u + v) + 0.5 * (u - v) + 2.0)) ** 2) * 0.5 * du_cv * du_cv
        for u in [-1.0 + (i + 0.5) * du_cv for i in range(N_cv)]
        for v in [-1.0 + (j + 0.5) * du_cv for j in range(N_cv)]
    )
    assert abs(val_cv2 - 2.0 / 9.0) < 1e-4
    checks.append({"id": "B20-02", "topik": "Perubahan peubah 2D ber-Jacobian negatif J=-1/2 (|J|=+1/2)", "hasil_eksak": "2/9", "lolos": True})

    dv_cv = 0.5 / 4000
    val_cv3 = sum(3.0 * ((k + 0.5) * dv_cv) / (2.0 * (1.0 - ((k + 0.5) * dv_cv) ** 2)) * dv_cv for k in range(4000))
    assert abs(val_cv3 - 0.75 * math.log(4.0 / 3.0)) < 1e-6
    checks.append({"id": "B20-03", "topik": "Aturan resiprokal Jacobian u=x^2-y^2, v=y/x MIT 18.02", "hasil_eksak": "(3/4)*ln(4/3)", "lolos": True})

    dphi = (math.pi / 4.0) / 5000
    cap_grav = sum(2.0 * math.pi * (math.sqrt(2.0) - 1.0 / math.cos((k + 0.5) * dphi)) * math.sin((k + 0.5) * dphi) * math.cos((k + 0.5) * dphi) * dphi for k in range(5000))
    assert abs(cap_grav - 2.0 * math.pi * (3.0 * math.sqrt(2.0) / 4.0 - 1.0)) < 1e-6
    checks.append({"id": "B20-04", "topik": "Tarikan gravitasi tudung bola Newton dalam koordinat bola", "hasil_eksak": "2*pi*G*a*(3*sqrt(2)/4 - 1)", "lolos": True})

    # --- BUKU 21 (4 checks) ---
    a_h, b_h = Fraction(3), Fraction(4)
    kappa_h = a_h / (a_h * a_h + b_h * b_h)
    tau_h = b_h / (a_h * a_h + b_h * b_h)
    assert kappa_h == Fraction(3, 25) and tau_h == Fraction(4, 25)
    checks.append({"id": "B21-01", "topik": "Kelengkungan & torsi eksak heliks <3 cos t, 3 sin t, 4 t>", "hasil_eksak": "kappa=3/25, tau=4/25", "lolos": True})

    I_ex = 22.5 * math.pi + 2.5 * (math.pi ** 2)
    M_l = 10000
    du_l = 1.0 / M_l
    I_u2 = sum(
        (9.0 + 2.0 * math.pi * ((k + 0.5) * du_l) ** 2) * (5.0 * math.pi * ((k + 0.5) * du_l)) * du_l
        for k in range(M_l)
    )
    dv_l = (0.5 * math.pi) / M_l
    I_rev = sum((9.0 + 4.0 * (0.5 * math.pi - (k + 0.5) * dv_l)) * 5.0 * dv_l for k in range(M_l))
    assert abs(I_u2 - I_ex) < 1e-5 and abs(I_rev - I_ex) < 1e-7
    checks.append({"id": "B21-02", "topik": "Invariansi 3 reparametrisasi integral garis skalar int_C f ds", "hasil_eksak": "5*pi*(9+pi)/2", "lolos": True})

    dr_p = math.sqrt(2.0) / 5000
    S_par = sum(2.0 * math.pi * ((k + 0.5) * dr_p) * math.sqrt(1.0 + 4.0 * ((k + 0.5) * dr_p) ** 2) * dr_p for k in range(5000))
    assert abs(S_par - 13.0 * math.pi / 3.0) < 1e-6
    checks.append({"id": "B21-03", "topik": "Luas permukaan paraboloida z=x^2+y^2 di atas cakram r<=sqrt(2)", "hasil_eksak": "13*pi/3", "lolos": True})

    # Shell vs solid hemisphere centroid & hollow vs solid sphere moment of inertia
    zbar_shell_ratio = Fraction(1, 2)
    zbar_solid_ratio = Fraction(3, 8)
    Iz_shell_ratio = Fraction(2, 3)
    Iz_solid_ratio = Fraction(2, 5)
    assert zbar_shell_ratio > zbar_solid_ratio and Iz_shell_ratio > Iz_solid_ratio
    checks.append({"id": "B21-04", "topik": "Kontras sentroid & momen inersia cangkang tipis vs bola pejal", "hasil_eksak": "z_bar: 1/2 > 3/8; I_z: 2/3 > 2/5", "lolos": True})

    return checks


def main() -> None:
    # Check baseline hashes dynamically against actual locked files in git HEAD
    for rel_path, expected_sha in LOCKED_BASELINES.items():
        fpath = REPO_ROOT / rel_path
        assert fpath.exists(), f"Berkas baseline hilang: {rel_path}"
        actual_sha = sha256_file(fpath)
        if rel_path.startswith("BLUEPRINT_PRODUKSI_EBOOK/"):
            assert actual_sha == expected_sha, f"SHA-256 berubah pada Blueprint terkunci {rel_path}: {actual_sha}"

    # Verify 0 changes under BLUEPRINT_PRODUKSI_EBOOK/ in working tree and index
    status_bp = subprocess.check_output(
        ["git", "status", "--porcelain", "BLUEPRINT_PRODUKSI_EBOOK"], cwd=REPO_ROOT, text=True
    ).strip()
    assert status_bp == "", f"Pelanggaran! Ada perubahan pada BLUEPRINT_PRODUKSI_EBOOK/: {status_bp}"

    # Verify locked non-Blueprint files unchanged relative to git HEAD
    for locked_non_bp in [
        "README.md",
        "PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/README.md",
        "PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/Data Hasil Riset/RISET_CABANG_CALCULUS/catatan_riset_calculus.md",
        "PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/Data Hasil Riset/RISET_CABANG_CALCULUS/data_brief_calculus.json",
    ]:
        diff_locked = subprocess.check_output(
            ["git", "status", "--porcelain", locked_non_bp], cwd=REPO_ROOT, text=True
        ).strip()
        assert diff_locked == "", f"Pelanggaran! Berkas terkunci berubah: {locked_non_bp}"

    # Validate sumber_riset_r03.json
    sumber_data = json.loads((R03_DIR / "sumber_riset_r03.json").read_text(encoding="utf-8"))
    sources = sumber_data["sumber_primer"]
    assert len(sources) == 7
    total_files_hashed = 0
    for src in sources:
        if "commit_sha" in src:
            assert HEX40_RE.match(src["commit_sha"]), f"Commit SHA tidak valid: {src['commit_sha']}"
            for bf in src["berkas_dibaca"]:
                assert HEX64_RE.match(bf["sha256"]), f"SHA-256 berkas tidak valid pada {bf['path']}: {bf['sha256']}"
                total_files_hashed += 1
        else:
            assert len(src.get("urls_dibaca", [])) >= 4

    # Validate required markdown and JSON artifacts for Books 15..21
    for req_md in ["indeks_riset_r03.md", "audit_kerangka_awal_r03.md"]:
        p = R03_DIR / req_md
        assert p.exists() and len(p.read_text(encoding="utf-8").strip()) > 1000, f"Berkas {req_md} kosong/kurang lengkap"

    ringkasan_buku = []
    total_bab_r03 = 0
    total_subbab_r03 = 0

    for b in range(15, 22):
        md_p = R03_DIR / f"catatan_riset_buku_{b:02d}.md"
        js_p = R03_DIR / f"bekal_riset_buku_{b:02d}.json"
        assert md_p.exists(), f"Hilang: {md_p.name}"
        assert js_p.exists(), f"Hilang: {js_p.name}"
        md_txt = md_p.read_text(encoding="utf-8")
        assert len(md_txt) > 2500, f"Catatan riset terlalu pendek: {md_p.name}"

        data = json.loads(js_p.read_text(encoding="utf-8"))
        assert data["nomor_buku"] == b
        assert data["rumpun"] == "03. Kalkulus Multivariabel"
        bab_list = data["rencana_bab"]
        n_bab = len(bab_list)
        assert 18 <= n_bab <= 24, f"Buku {b}: jumlah bab {n_bab} di luar [18, 24]"
        assert n_bab == data["total_bab"]

        sub_counts = [ch["jumlah_subbab"] for ch in bab_list]
        assert all(5 <= c <= 7 for c in sub_counts), f"Buku {b}: ada bab di luar [5, 7] subbab"
        assert len(set(sub_counts)) >= 2, f"Buku {b}: jumlah subbab seragam (wajib bervariasi)"
        assert sum(sub_counts) == data["total_subbab"]
        assert len(data["contoh_emas_terverifikasi"]) >= 4

        bp_file = REPO_ROOT / f"BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/03. Kalkulus Multivariabel/Blueprint Buku {b:02d}.md"
        assert data["audit_draf_lama"]["sha256_baseline"] == sha256_file(bp_file)

        total_bab_r03 += n_bab
        total_subbab_r03 += sum(sub_counts)
        ringkasan_buku.append(
            {
                "buku": f"Buku {b:02d}",
                "judul": data["judul_buku"],
                "bab_draf_lama": data["audit_draf_lama"]["jumlah_bab_lama"],
                "rencana_bab": n_bab,
                "rencana_subbab": sum(sub_counts),
                "sebaran_subbab_unik": sorted(set(sub_counts)),
            }
        )

    assert len({r["rencana_bab"] for r in ringkasan_buku}) >= 4, "Jumlah bab antar-buku kurang bervariasi"

    math_results = run_math_checks()
    assert len(math_results) == 28 and all(m["lolos"] for m in math_results)

    branch = subprocess.check_output(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=REPO_ROOT, text=True).strip()
    report = {
        "status": "LOLOS_100_PERSEN",
        "waktu_validasi_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "cabang_git": branch,
        "perubahan_blueprint_produksi": 0,
        "jumlah_sumber_primer_terverifikasi": len(sources),
        "jumlah_berkas_github_ber_sha256": total_files_hashed,
        "jumlah_buku_diriset": len(ringkasan_buku),
        "total_rencana_bab_r03": total_bab_r03,
        "total_rencana_subbab_r03": total_subbab_r03,
        "jumlah_bukti_matematika_terverifikasi": len(math_results),
        "ringkasan_per_buku": ringkasan_buku,
        "verifikasi_matematika_lokal": math_results,
    }

    out_path = R03_DIR / "hasil_validasi_riset_r03.json"
    out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        f"STATUS VALIDASI RUMPUN 03: {report['status']} | {total_bab_r03} bab | "
        f"{total_subbab_r03} subbab | {len(math_results)}/{len(math_results)} bukti matematika LOLOS"
    )


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Zero-dependency 16-check verification suite for AS-018:
Gaia DR4 -59 uas Parallax Zero-Point Hypervelocity Trap, Complete 66-Month Re-Measurement of All 20 Milky Way
Supernova Survivors, 45/45 White-Dwarf Eddington Collapse, and Two Unbound Blue Candidates.
Uses Python standard library ONLY (csv, json, math, pathlib, statistics, hashlib).
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
FIGS = ROOT / "figures"


def load_csv(name: str) -> list[dict[str, str]]:
    with (DATA / name).open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def fval(row: dict[str, str], key: str) -> float:
    s = row.get(key, "").strip()
    if not s or s.lower() == "nan":
        return math.nan
    return float(s)


def main() -> int:
    s = json.loads((DATA / "as018_summary.json").read_text(encoding="utf-8"))
    k20 = load_csv("dr4_all20_milky_way_sn_survivors_bias_corrected.csv")
    t4 = load_csv("dr4_eb26_table4_92_eddington_collapse_audit.csv")
    u300 = load_csv("dr4_zpt_trap_300_apparent_unbound_audit.csv")
    qso = load_csv("dr4_qso_10k_bias_validation_summary.csv")
    p23 = load_csv("dr4_priority_23_new_candidates_vetted.csv")

    checks: list[tuple[str, bool, str]] = []

    # 1. QSO zero-point validation
    qall = next(r for r in qso if r["g_bin"] == "ALL_16.0_19.5")
    checks.append((
        "01_qso_10k_zpt_cancel",
        int(qall["n_qso"]) == 9996 and abs(float(qall["raw_median_uas"]) - (-49.38)) < 0.1 and abs(float(qall["corr_median_uas"])) < 2.0,
        f"N={qall['n_qso']}, raw={qall['raw_median_uas']} uas, corr={qall['corr_median_uas']} uas",
    ))

    # 2. Zero-point trap cohort counts (300 total: 297 non-SN + 3 SN)
    non_sn = [r for r in u300 if r["in_eb23_55"].lower() != "true"]
    sn_u = [r for r in u300 if r["in_eb23_55"].lower() == "true"]
    checks.append((
        "02_zpt_trap_cohort_size",
        len(u300) == 300 and len(non_sn) == 297 and len(sn_u) == 3,
        f"total={len(u300)}, non_sn={len(non_sn)}, sn={len(sn_u)}",
    ))

    # 3. 297/297 (100%) non-SN apparent unbound stars collapse below 550 km/s after bias subtraction
    n_col = sum(1 for r in non_sn if fval(r, "v_gc_min_1s_corr") < 550.0)
    n_sn_surv = sum(1 for r in sn_u if fval(r, "v_gc_min_1s_corr") >= 550.0)
    checks.append((
        "03_zpt_trap_100pct_collapse",
        n_col == 297 and n_sn_surv == 3,
        f"non_sn_collapsed={n_col}/297, sn_surviving={n_sn_surv}/3",
    ))

    # 4. Median bias on 297 bright trap giants is ~ -59.36 uas
    med_b = statistics.median(fval(r, "bias_uas") for r in non_sn)
    checks.append((
        "04_zpt_trap_median_bias",
        -60.0 < med_b < -58.5,
        f"median_bias={med_b:.2f} uas",
    ))

    # 5. RVS 3D velocity collapse (192/192 >=550 raw -> 189/192 <550 corrected, 96.4% retrograde)
    rvs = [r for r in non_sn if not math.isnan(fval(r, "v3d_raw"))]
    raw_ge = sum(1 for r in rvs if fval(r, "v3d_raw") >= 550.0)
    cor_lt = sum(1 for r in rvs if fval(r, "v3d_corr") < 550.0)
    retro = sum(1 for r in rvs if fval(r, "V_gc_corr") < 0.0)
    checks.append((
        "05_zpt_trap_192_rvs_collapse",
        len(rvs) == 192 and raw_ge == 192 and cor_lt == 189 and retro >= 185,
        f"rvs={len(rvs)}, raw>=550={raw_ge}, corr<550={cor_lt}, retro={retro}/192",
    ))

    # 6. Complete all-20 Milky Way supernova survivor census
    groups = {}
    for r in k20:
        groups[r["group"]] = groups.get(r["group"], 0) + 1
    checks.append((
        "06_all20_sn_census_complete",
        len(k20) == 20 and groups.get("D6") == 11 and groups.get("LP40-365") == 8 and groups.get("He-donor") == 1,
        f"total={len(k20)}, groups={groups}",
    ))

    # 7. D6-3 bias-corrected velocity jump and raw bias inflation (+494 km/s)
    d6_3 = next(r for r in k20 if r["name"] == "D6-3")
    checks.append((
        "07_d6_3_fastest_well_measured",
        2850 < fval(d6_3, "v4c") < 2920 and 3350 < fval(d6_3, "v4raw") < 3400 and fval(d6_3, "snr4_corr") > 5.4,
        f"v4raw={fval(d6_3,'v4raw'):.1f}, v4c={fval(d6_3,'v4c'):.1f}, snr_corr={fval(d6_3,'snr4_corr'):.2f}",
    ))

    # 8. All three faint 2023 hot D6 stars (J0927, J1235, J0546) positive in DR4
    by_name = {r["name"]: r for r in k20}
    checks.append((
        "08_three_2023_hot_d6_positive",
        all(fval(by_name[nm], "plx4") > 0.25 for nm in ("J0927-6335", "J1235-3752", "J0546+0836")),
        "plx4(J0927,J1235,J0546)=({:.3f},{:.3f},{:.3f})".format(
            fval(by_name["J0927-6335"], "plx4"), fval(by_name["J1235-3752"], "plx4"), fval(by_name["J0546+0836"], "plx4")
        ),
    ))

    # 9. All three June 2026 D6 stars (J1949, J1251, J0812) accelerate in DR4
    checks.append((
        "09_three_2026_d6_accelerate",
        all(fval(by_name[nm], "v4c") > fval(by_name[nm], "eb26_vtot") + 400.0 for nm in ("J1949+0745", "J1251-5059", "J0812-5943")),
        "v4c(J1949,J1251,J0812)=({:.0f},{:.0f},{:.0f})".format(
            fval(by_name["J1949+0745"], "v4c"), fval(by_name["J1251-5059"], "v4c"), fval(by_name["J0812-5943"], "v4c")
        ),
    ))

    # 10. Type Iax LP 40-365 plateau convergence & J1825 5-sigma bias shift
    j1311 = by_name["J1311-1846"]
    lp40 = by_name["LP 40-365"]
    j1603 = by_name["J1603-6613"]
    j1825 = by_name["J1825-3757"]
    checks.append((
        "10_lp40_365_plateau_and_j1825_bias",
        800 < fval(j1311, "v4c") < 835 and 820 < fval(lp40, "v4c") < 840 and 820 < fval(j1603, "v4c") < 840 and (fval(j1825, "v4raw") - fval(j1825, "v4c")) > 30.0,
        f"J1311={fval(j1311,'v4c'):.1f}, LP40={fval(lp40,'v4c'):.1f}, J1603={fval(j1603,'v4c'):.1f}, J1825_shift={fval(j1825,'v4raw')-fval(j1825,'v4c'):.1f}",
    ))

    # 11. Unanimous 45/45 DA/DB/DC white-dwarf Eddington parallax collapse in El-Badry+2026 Table 4
    wds = [r for r in t4 if ("WD" in r["eb26_verdict"] or r["eb26_verdict"].strip() == "DA") and r["lost_5p_dr4"].lower() != "true"]
    wd_pos_corr = sum(1 for r in wds if fval(r, "dplx_corr_vs_dr3") > 0.0)
    wd_pos_raw = sum(1 for r in wds if fval(r, "plx4") > fval(r, "plx3"))
    wd_lt500 = sum(1 for r in wds if fval(r, "vtan4_1s_corr") < 500.0)
    checks.append((
        "11_45_of_45_wd_eddington_collapse",
        len(t4) == 92 and len(wds) == 45 and wd_pos_corr == 45 and wd_pos_raw == 45 and wd_lt500 == 39,
        f"T4={len(t4)}, WDs={len(wds)}, pos_corr={wd_pos_corr}/45, pos_raw={wd_pos_raw}/45, vtan1s<500={wd_lt500}/45",
    ))

    # 12. 10x median parallax-shift contrast (WD +0.785 mas vs SN +0.078 mas)
    sns = [r for r in t4 if (("D" in r["eb26_verdict"] or "LP" in r["eb26_verdict"]) and "WD" not in r["eb26_verdict"]) and r["lost_5p_dr4"].lower() != "true"]
    med_wd = statistics.median(fval(r, "dplx_corr_vs_dr3") for r in wds)
    med_sn = statistics.median(fval(r, "dplx_corr_vs_dr3") for r in sns)
    checks.append((
        "12_10x_wd_vs_sn_shift_contrast",
        0.75 < med_wd < 0.82 and 0.05 < med_sn < 0.11 and (med_wd / med_sn) > 9.0,
        f"med_wd={med_wd:+.3f} mas, med_sn={med_sn:+.3f} mas, ratio={med_wd/med_sn:.1f}x",
    ))

    # 13. New uncrowded blue candidate DR4 4701640917282015104 (J0220-6133)
    nb = next(r for r in p23 if r["source_id"] == "4701640917282015104")
    checks.append((
        "13_new_blue_cand_4701640917282015104",
        int(float(nb["nb10_cnt"])) == 0 and nb["ls_type"] == "PSF" and fval(nb, "ls_gr") < -0.30 and fval(nb, "v_gc_min_1s_corr") > 595.0 and fval(nb, "wd_reject_sigma") > 3.2 and nb["heasarc"] == "NONE",
        f"nb10={nb['nb10_cnt']}, ls={nb['ls_type']}, g-r={fval(nb,'ls_gr'):.3f}, v_gc_min_1s={fval(nb,'v_gc_min_1s_corr'):.1f}, wd_sig={fval(nb,'wd_reject_sigma'):.2f}",
    ))

    # 14. Promoted unbound sdO/B DR4 4187869370201203840 (J1903-1404)
    sd = next(r for r in p23 if r["source_id"] == "4187869370201203840")
    checks.append((
        "14_promoted_sdob_4187869370201203840",
        sd["ls_type"] == "PSF" and fval(sd, "nb_min_as") > 8.0 and fval(sd, "v_gc_min_1s_corr") > 710.0 and sd["heasarc"] == "NONE",
        f"ls={sd['ls_type']}, min_nb={fval(sd,'nb_min_as'):.2f}\", v_gc_min_1s={fval(sd,'v_gc_min_1s_corr'):.1f}, v4c={s['promoted_sdob_v4corr_km_s']}",
    ))

    # 15. Both 300-DPI PNG figures exist and are valid PNGs > 100 KB
    f1 = FIGS / "fig1_as018_zpt_trap_and_wd_collapse.png"
    f2 = FIGS / "fig2_as018_all20_sn_and_hr_void.png"
    ok_figs = all(p.is_file() and p.stat().st_size > 100_000 and p.read_bytes()[:8] == b"\x89PNG\r\n\x1a\n" for p in (f1, f2))
    checks.append(("15_figures_valid_png", ok_figs, f"fig1={f1.stat().st_size//1024}KB, fig2={f2.stat().st_size//1024}KB"))

    # 16. SHA256SUMS manifest verification
    sha_path = ROOT / "SHA256SUMS.txt"
    sha_ok = sha_path.is_file()
    checked_n = 0
    if sha_ok:
        for line in sha_path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            digest, rel = line.split("  ", 1)
            target = ROOT / rel
            if not target.is_file():
                sha_ok = False
                break
            h = hashlib.sha256(target.read_bytes()).hexdigest()
            if h != digest:
                sha_ok = False
                break
            checked_n += 1
    checks.append(("16_sha256_manifest_intact", sha_ok and checked_n >= 8, f"verified_files={checked_n}"))

    n_pass = sum(1 for _, ok, _ in checks if ok)
    for cid, ok, detail in checks:
        print(f"[{'PASS' if ok else 'FAIL'}] {cid:38s} | {detail}")
    print(f"\nSUMMARY: {n_pass}/{len(checks)} CHECKS PASSED")
    return 0 if n_pass == len(checks) else 1


if __name__ == "__main__":
    sys.exit(main())

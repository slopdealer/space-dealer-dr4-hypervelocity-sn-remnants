# The Gaia DR4 parallax zero point and high-velocity stars: re-measured supernova survivors, faint white-dwarf parallax shifts, and two unconfirmed blue candidates (AS-018)

> **Wording revised 9 December 2026.** The title and summary now state what was measured and credit earlier work. Earlier archived versions keep the title they were published under.

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)
**Paper:** [https://slopdealer.com/research/papers/as-018/](https://slopdealer.com/research/papers/as-018/)
**Date:** December 2026

> **Literature update (9 December 2026).** Prior designations are credited for 3 catalogued objects. See the [notice at the end of this file](#literature-update-9-december-2026) and `data/prior_identifications_20261209.csv`. The text, tables and figures of this release are otherwise unchanged, and the archived Zenodo record predates this notice.

> **Note (9 December 2026).** Some objects in this study have existing catalogue entries that the text does not mention. See [Further catalogue entries](#further-catalogue-entries-9-december-2026) below.

## Key Findings

1. **Direct QSO Validation and Exposure of the Gaia DR4 `-59.4 uas` Parallax Zero-Point Hypervelocity Trap:** Across `9,996` clean high-purity Gaia DR4 quasars (`G = 16.0` to `19.5`), raw median parallax is `-49.38 uas`, canceling to `+1.74 uas` upon subtracting ESA's per-source `tentative_parallax_bias` (median `-50.11 uas`, Lindegren et al. 2026). On bright distant giants (`G = 12` to `16`), `tentative_parallax_bias` reaches a median of `-59.36 uas`. Omitting it produces `297` clean (`RUWE < 1.35`, `plx/err >= 4`, up to `44.9 sigma`) apparent unbound stars (`v_gc,min,1s >= 550 km/s`), of which **`297/297` (`100.0%`)** collapse below `550 km/s` once `tentative_parallax_bias` is subtracted (while `3/3` known supernova survivors in the same sample survive). Among `192` stars with Gaia DR4 RVS radial velocities, `192/192` exceed `550 km/s` raw (median `686.2 km/s`), whereas `189/192` (`98.4%`) collapse below `550 km/s` after bias correction (median `424.2 km/s`, `96.4%` retrograde halo giants).
2. **Complete Bias-Corrected 66-Month Re-Measurement of All 20 Known Milky Way Supernova Survivors:** Covering all `11` `D6` stars (including the June 2026 discoveries `J1251-5059`, `J0812-5943`, and `J1949+0745` of El-Badry et al. 2026), all `8` `LP 40-365` Type Iax remnants (including `J1022-4550`), and `US 708`, DR4 shrinks parallax errors by `1.34x` to `2.32x` (median `1.50x`). `D6-3` tightens to `5.53 sigma` (`plx_corr = 0.3688 +/- 0.0667 mas`), accelerating to **`v_tot = 2,880 (+663 / -468) km/s`** (whereas raw DR4 overstates it by `+494 km/s` to `3,374 km/s`), overtaking `J1235-3752` (`2,628 km/s`) and `J0927-6335` (`2,625 km/s`) in the central value, though its 1-sigma lower bound (2,412 km/s) overlaps both, so it is among the fastest known stars rather than a record. All three June 2026 `D6` stars (`J1949+0745`, `J1251-5059`, `J0812-5943`) have DR4 parallaxes consistent with zero, so DR4 gives them no new distance, all three faint 2023 hot `D6` stars (`J0927-6335`, `J1235-3752`, `J0546+0836`) gain positive parallaxes, and `J1311-1846` (`6.46 sigma`) converges to `812 (+121 / -88) km/s`, locking onto the `812` to `830 km/s` Type Iax plateau alongside `LP 40-365` (`830.2 +/- 4.7 km/s`) and `J1603-6613` (`827.9 km/s`).
3. **Unanimous `45/45` (`100.0%`) White-Dwarf Eddington Parallax Collapse:** Across all `92` Gaia DR3 hypervelocity candidates audited by El-Badry et al. (2026, Table 4), **`45/45` (`100.0%`, two-sided binomial `p = 5.68e-14`)** of the normal `DA/DB/DC` white dwarfs shift closer in DR4 (median `+0.785 mas` bias-corrected, `+0.749 mas` raw), `10x` larger than the `+0.078 mas` median shift of the `14` confirmed supernova survivors (Mann-Whitney `p = 8.98e-7`), collapsing `39/45` (`86.7%`) below `v_tan,1s = 500 km/s`.
4. **Zero-Truncation All-Sky Gaia DR4 Census and Two Clean Unbound Blue Candidates:** A zero-truncation all-sky `pm >= 50 mas/yr` DR4 search (`10,811` raw rows; `100%` blind recall of all `9` known `pm >= 50` `D6`/`LP 40-365` survivors above `550 km/s`) isolates one uncrowded (`0` Gaia neighbors in `10"`), DECam Legacy Survey DR10 `PSF`, high-latitude (`b = -52.5 deg`), extremely blue (`BP-RP = -0.038`, `g - r = -0.353`) candidate absent from both El-Badry et al. (2023) and El-Badry et al. (2026): **`Gaia DR4 4701640917282015104` (`J0220-6133`, `v_gc,min,1s = 599.2 km/s`, `3.23 sigma` above the normal DA WD cooling track)**. In the `pm < 50 mas/yr` hot-subdwarf regime, DR4 promotes the spectroscopically confirmed `sdO/B` star **`Gaia DR4 4187869370201203840` (`J1903-1404`, `G = 16.59`, `RV = -246 +/- 10 km/s`, `3.25 sigma` bias-corrected parallax, `PSF`, `0` neighbors inside `8.4"`)** to **`v_tot = 898 (+294 / -209) km/s` (`v_gc,min,1s = 712.2 km/s`)**, rivaling `US 708` (`897 km/s`) at `2.33 mag` brighter.

## Zero-Dependency Verification

```bash
python code/verify_dr4_hypervelocity_sn_remnants_bundle.py
```

Expected output: `SUMMARY: 16/16 CHECKS PASSED`.

## Literature update (9 December 2026)

An error was found in the automated SIMBAD lookup used across this programme: it could miss existing identifications. Every catalogue object from this study has now been re-checked against SIMBAD within 3 arcseconds. Of the 3 objects with a specific SIMBAD type or at least five references: **3** are catalogued objects for which this study reports a property not listed in SIMBAD; their status is unchanged and the prior designation is credited below. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `data/prior_identifications_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | SIMBAD identifier | SIMBAD type | References | Status and note |
| --- | --- | --- | --- | --- | --- |
| `4187869370201203840` | HVS-sdOB DR4 203840 | DENIS J192847.4-112620 | hot subdwarf candidate | 2 | Status unchanged. |
| `2745639242188524416` | Runaway-WD DR4 524416 | GALEX J000532.0+065524 | white dwarf candidate | 2 | Status unchanged. |
| `4701640917282015104` | HVS-Blue DR4 015104 | Gaia DR3 4701640917282015104 | white dwarf candidate | 1 | Status unchanged. |

## Further catalogue entries (9 December 2026)

The SIMBAD re-check recorded elsewhere in this file searched within 3 arcseconds of the Gaia 2016 position. That radius misses stars with large proper motions, and that re-check did not include the variable-star catalogues. A further check run on the same day found the additional entries below. The check searched SIMBAD at the year-2000 position of each star and matched positions against AAVSO VSX, the ASAS-SN variable star catalogue, the ZTF catalogue of periodic variables (Chen et al. 2020) and the Multiple Star Catalog (Tokovinin 2018).

Where the text above describes one of these objects as uncatalogued, new, absent from VSX or unclassified, this table supersedes that description. The measurements reported in this study are not changed by this section.

| Gaia DR4 source ID | Name used in this study | Existing entry | Catalogue | Listed type | Separation (arcsec) |
|---|---|---|---|---|---|
| `5808675437975384320` | Runaway-WD DR4 384320 | Gaia DR3 5808675437975384320 | SIMBAD | white dwarf candidate; 3 references | 0.01 |

## Acknowledgements

This work uses public data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC); the Zwicky Transient Facility; the SIMBAD database and the VizieR catalogue service, operated at CDS, Strasbourg; the AAVSO International Variable Star Index (VSX); the DESI Legacy Imaging Surveys; the GALEX mission; the All-Sky Automated Survey for Supernovae; the Multiple Star Catalog (Tokovinin). Earlier designations and papers for individual objects are credited in the tables and notes above.

# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)

"""Tests for spooky symmetry (v0.28.0, claims
(cvii)-(cix)): the spooky correlation under the
V4-full orbit average, and the fresh-seed
correction to the v0.27.0 rescue story.

All three claims PASS as measured. (cvii): max
|dU| 0.002274 at sigma <= 0.05 (bar 0.003) and
0.009930 at sigma <= 0.1 (bar 0.01 — thin by
construction, margin 0.00007, disclosed), and the
break at sigma = 0.5 (0.183794 > 0.01); the worst
case is always seed 7 perpendicular. (cviii): the
CORRECTION — V4-full stored Pearson <= -0.90 on
exactly 3/5 fresh seeds [2, 99, 777], plain n=20
on exactly 4/5 [2, 99, 777, 2024]; V4 BREAKS seed
2024 (-0.9527 -> -0.8830); seed 5 fails under
every method (-0.6814 / -0.8338 / -0.8749). Claim
(c) stands as measured on the file seeds. (cix):
V4-full perpendicular D range < 0.25 on every
fresh seed (max 0.1767), Pearson positive on 6/9
seeds plain and 5/9 under V4-full. See
docs/preregistration-v0.28.0.md.

Claim (cx) (v0.29.0, blind): plain n=20 passes
>= as many of the 5 frozen fresh seeds
{2718, 31415, 40961, 51977, 65521} as V4-full on
stored Pearson <= -0.90. Measured: a TIE, 3/5
vs 3/5 — V4-full [2718, 31415, 51977], plain
n=20 [2718, 31415, 40961]. No worsened seed.
See docs/preregistration-v0.29.0.md.

Claims (cxi)-(cxii) (v0.30.0, Faggin P2/P3, same
frozen seeds): (cxi) plain n=200 passes 5/5 vs
V4-full 3/5 — the copy-count reading confirmed,
the (xxxii) miss was finite-sample noise. (cxii)
FAILS honestly: the plateau level is reached by
sigma = 3.0 on all 5 seeds, but mean D is not
flat from sigma = 1.0 to 3.0 (0.054-0.069 > the
0.05 bar) — the D curve is still descending at
sigma = 1.0, while C is flat. See
docs/preregistration-v0.30.0.md.
"""

import math

import numpy as np
import pytest

import spooky_symmetry as sp


@pytest.fixture(scope="module")
def verdicts():
    return sp.spooky_symmetry_claims()


# ---------------------------------------------------------------------------
# Frozen thresholds
# ---------------------------------------------------------------------------

def test_thresholds_are_frozen():
    t = sp._thresholds()
    assert t["exact_tol"] == 1e-9
    assert t["du_max_low_sigma"] == 0.003
    assert t["du_max_mid_sigma"] == 0.01
    assert t["pearson_d_c_max"] == -0.90


# ---------------------------------------------------------------------------
# The orbit construction
# ---------------------------------------------------------------------------

def test_du_zero_at_sigma_zero():
    for seed in sp.ALL_SEEDS:
        for theta in sp.ALL_NOISY_DIRECTIONS:
            table = sp.spooky_orbit_table(seed, theta)
            assert table["rows"][0]["sigma"] == 0.0
            assert table["rows"][0]["du"] == 0.0


def test_orbit_copies_are_twenty_normalized():
    copies = sp.orbit_copies(42, 0.0, 0.25)
    assert len(copies) == 20
    for v in copies:
        assert abs(np.linalg.norm(v) - 1.0) <= 1e-12


def test_du_worst_case_is_seed7_perpendicular():
    by_sigma = sp.max_du_by_sigma()
    assert by_sigma[0.05]["max_abs_du"] == pytest.approx(
        0.002274, abs=1e-6)
    assert by_sigma[0.05]["worst_at"] == (7, math.pi / 4)
    assert by_sigma[0.1]["max_abs_du"] == pytest.approx(
        0.009930, abs=1e-6)
    assert by_sigma[0.1]["worst_at"] == (7, math.pi / 4)
    assert by_sigma[0.5]["max_abs_du"] == pytest.approx(
        0.183794, abs=1e-6)


# ---------------------------------------------------------------------------
# Claim verdicts
# ---------------------------------------------------------------------------

def test_claim_cvii_passes_and_sigma_01_leg_is_thin(
        verdicts):
    cvii = verdicts["claim_cvii_spooky_preserved"]
    assert cvii["passed"] is True
    assert cvii["checks"]["preserved_at_sigma_le_0.05"] \
        is True
    assert cvii["checks"]["preserved_at_sigma_le_0.1"] \
        is True
    assert cvii["checks"]["breaks_at_sigma_0.5"] is True
    assert cvii["worst_low_sigma"] <= 0.003
    # Thin by construction: the sigma = 0.1 maximum
    # sits 0.00007 below the 0.01 bar. Disclosed,
    # not widened.
    assert 0.009 <= cvii["worst_mid_sigma"] <= 0.01
    assert cvii["break_at_sigma_0.5"] > 0.01


def test_claim_cviii_passes(verdicts):
    cviii = verdicts["claim_cviii_rescue_fragility"]
    assert cviii["passed"] is True
    assert cviii["checks"]["v4_passes_3_of_5"] is True
    assert cviii["checks"]["n20_passes_4_of_5"] is True
    assert cviii["checks"]["v4_breaks_2024"] is True
    assert cviii["checks"]["seed_5_fails_every_method"] \
        is True
    assert cviii["v4_passing_seeds"] == [2, 99, 777]
    assert cviii["n20_passing_seeds"] == [2, 99, 777, 2024]
    # The full 8-bar check agrees with the Pearson
    # counts: V4+cal 3/5, n=20 4/5.
    assert sum(1 for r in cviii["per_seed"]
               if r["v4_8bar_passes"]) == 3
    assert sum(1 for r in cviii["per_seed"]
               if r["n20_8bar_passes"]) == 4
    seed_2024 = [r for r in cviii["per_seed"]
                 if r["seed"] == 2024][0]
    assert seed_2024["plain_pearson"] == pytest.approx(
        -0.9527, abs=1e-4)
    assert seed_2024["v4_pearson"] == pytest.approx(
        -0.8830, abs=1e-4)
    seed_5 = [r for r in cviii["per_seed"]
              if r["seed"] == 5][0]
    assert seed_5["plain_pearson"] == pytest.approx(
        -0.6814, abs=1e-4)
    assert seed_5["v4_pearson"] == pytest.approx(
        -0.8338, abs=1e-4)
    assert seed_5["n20_pearson"] == pytest.approx(
        -0.8749, abs=1e-4)


def test_claim_cix_passes(verdicts):
    cix = verdicts["claim_cix_perpendicular_fresh"]
    assert cix["passed"] is True
    assert cix["checks"][
        "d_range_below_min_on_every_fresh_seed"] is True
    assert cix["checks"]["plain_positive_on_6_of_9"] is True
    assert cix["checks"]["v4_positive_on_5_of_9"] is True
    assert cix["plain_positive_seeds"] == [
        5, 7, 99, 1234, 2024, 2026]
    assert cix["v4_positive_seeds"] == [5, 7, 1234, 2024,
                                        2026]
    assert cix["max_v4_d_range_fresh"] <= 0.18
    assert verdicts["n_passed"] == 3
    assert verdicts["all_pass"] is True


def test_file_seed_rescue_stands():
    # Claim (c) stands as measured on the file
    # seeds: V4-full stored Pearson <= -0.90 on all
    # four, and n=20 too. (cviii) corrects the
    # generalization, it does not retract (c).
    import symmetry_sweep as ss
    for seed in sp.ALL_SEEDS:
        v4 = ss.v4_full_sweep(seed, 0.0)
        n20 = ss.plain_n_copies_sweep(seed, 0.0, 20)
        assert v4["pearson_d_c"] <= -0.90
        assert n20["pearson_d_c"] <= -0.90


# ---------------------------------------------------------------------------
# Claim (cx): blind fresh-seed head-to-head (v0.29.0)
# ---------------------------------------------------------------------------

FROZEN_CX_SEEDS = (2718, 31415, 40961, 51977, 65521)


@pytest.fixture(scope="module")
def cx_rows():
    return sp.fresh_rescue_table(seeds=FROZEN_CX_SEEDS)


def test_claim_cx_passes(cx_rows):
    # (cx), preregistered in
    # docs/preregistration-v0.29.0.md: PASS iff plain
    # n=20 passes >= as many of the 5 frozen seeds
    # as V4-full on stored Pearson <= -0.90. Blind:
    # the frozen seeds were never measured before
    # this run. Measured: a TIE, 3/5 vs 3/5 — V4-full
    # [2718, 31415, 51977], plain n=20 [2718, 31415,
    # 40961]. The (cviii) correction is confirmed
    # blind: n=20 does not lose to V4-full. No
    # worsened seed (the 2024-type break, delta >
    # 0.05): V4 crosses the bar the wrong way on
    # 40961 (-0.9304 -> -0.8922) but by only 0.0382,
    # below the 0.05 worsened bar. Seed 65521 fails
    # under every method; seed 51977 is a V4 rescue
    # (-0.7677 -> -0.9213) that n=20 misses
    # (-0.8697). 8-bar alongside, not gated: V4+cal
    # 2/5, n=20 3/5.
    v4_passing = sorted(r["seed"] for r in cx_rows
                        if r["v4_passes"])
    n20_passing = sorted(r["seed"] for r in cx_rows
                         if r["n20_passes"])
    assert v4_passing == [2718, 31415, 51977]
    assert n20_passing == [2718, 31415, 40961]
    assert len(v4_passing) == 3
    assert len(n20_passing) == 3
    # The preregistered bar: n=20 passes >= as many
    # as V4-full.
    assert len(n20_passing) >= len(v4_passing)
    # Worsened count, reported alongside, not gated:
    # 0.
    worsened = [r for r in cx_rows
                if r["plain_pearson"] <= -0.90
                and r["v4_pearson"] > -0.90
                and (r["v4_pearson"] - r["plain_pearson"])
                > 0.05]
    assert worsened == []
    # The full 8-bar check: V4+cal 2/5, n=20 3/5.
    assert sum(1 for r in cx_rows
               if r["v4_8bar_passes"]) == 2
    assert sum(1 for r in cx_rows
               if r["n20_8bar_passes"]) == 3
    # Per-seed stored Pearson, reproducibility to 1e-4.
    expected = {
        2718: (-0.8991, -0.9240, -0.9405),
        31415: (-0.9057, -0.9095, -0.9005),
        40961: (-0.9304, -0.8922, -0.9370),
        51977: (-0.7677, -0.9213, -0.8697),
        65521: (-0.8661, -0.8398, -0.8970),
    }
    for r in cx_rows:
        plain, v4, n20 = expected[r["seed"]]
        assert r["plain_pearson"] == pytest.approx(
            plain, abs=1e-4)
        assert r["v4_pearson"] == pytest.approx(
            v4, abs=1e-4)
        assert r["n20_pearson"] == pytest.approx(
            n20, abs=1e-4)


# ---------------------------------------------------------------------------
# Claims (cxi)-(cxii): Faggin P2/P3 (v0.30.0)
# ---------------------------------------------------------------------------

FROZEN_P2_P3_SEEDS = (2718, 31415, 40961, 51977, 65521)


@pytest.fixture(scope="module")
def n200_rows():
    return sp.fresh_n200_table(seeds=FROZEN_P2_P3_SEEDS)


@pytest.fixture(scope="module")
def plateau_rows():
    return sp.plateau_table(seeds=FROZEN_P2_P3_SEEDS)


def test_claim_cxi_n200_passes(n200_rows):
    # (cxi) P2, preregistered in
    # docs/preregistration-v0.30.0.md: PASS iff plain
    # n=200 passes >= as many of the 5 frozen seeds
    # as V4-full on stored Pearson <= -0.90.
    # Measured: n=200 passes 5/5 — every seed — vs
    # V4-full 3/5. The copy-count reading is
    # confirmed: with 200 copies the (xxxii) miss
    # disappears entirely, so the miss was
    # finite-sample noise, not saturation, and the
    # V4-full rescue was (at least in part) a
    # copy-count effect. 8-bar alongside, not gated:
    # V4+cal 2/5, n=200 5/5.
    v4_passing = sorted(r["seed"] for r in n200_rows
                        if r["v4_passes"])
    n200_passing = sorted(r["seed"] for r in n200_rows
                          if r["n200_passes"])
    n20_passing = sorted(r["seed"] for r in n200_rows
                         if r["n20_passes"])
    # The V4-full reference reproduces (cx).
    assert v4_passing == [2718, 31415, 51977]
    assert n20_passing == [2718, 31415, 40961]
    assert len(v4_passing) == 3
    assert len(n20_passing) == 3
    # The preregistered bar: n=200 passes >= as many
    # as V4-full.
    assert n200_passing == [2718, 31415, 40961, 51977, 65521]
    assert len(n200_passing) == 5
    assert len(n200_passing) >= len(v4_passing)
    # The full 8-bar check: V4+cal 2/5, n=200 5/5.
    assert sum(1 for r in n200_rows
               if r["v4_8bar_passes"]) == 2
    assert sum(1 for r in n200_rows
               if r["n200_8bar_passes"]) == 5
    # Per-seed stored Pearson, reproducibility to 1e-4.
    expected = {
        2718: (-0.8991, -0.9240, -0.9405, -0.9172),
        31415: (-0.9057, -0.9095, -0.9005, -0.9178),
        40961: (-0.9304, -0.8922, -0.9370, -0.9284),
        51977: (-0.7677, -0.9213, -0.8697, -0.9330),
        65521: (-0.8661, -0.8398, -0.8970, -0.9334),
    }
    for r in n200_rows:
        plain, v4, n20, n200 = expected[r["seed"]]
        assert r["plain_pearson"] == pytest.approx(
            plain, abs=1e-4)
        assert r["v4_pearson"] == pytest.approx(
            v4, abs=1e-4)
        assert r["n20_pearson"] == pytest.approx(
            n20, abs=1e-4)
        assert r["n200_pearson"] == pytest.approx(
            n200, abs=1e-4)


def test_claim_cxii_plateau_fails_honestly(plateau_rows):
    # (cxii) P3, preregistered in
    # docs/preregistration-v0.30.0.md: FAILS honestly.
    # The level leg passes on all 5 seeds (by sigma =
    # 3.0 both D and C sit at the random-state level,
    # within 0.05 of 0.5), but the flatness leg fails
    # on all 5: mean D is still 0.55-0.59 at sigma =
    # 1.0 and drifts down 0.054-0.069 by sigma = 3.0,
    # above the 0.05 bar. The D curve is NOT flat by
    # sigma = 1.0; the C curve is (flat 0.002-0.038).
    # The decomposition is the finding: the plateau
    # level is reached by sigma = 3.0, but D is
    # still descending at sigma = 1.0. The bar was
    # not moved — the D flatness misses it by
    # 0.004-0.019, a thin but real miss (5-7x the
    # ~0.01 standard error of the 200-copy mean).
    assert all(r["level_passes"] for r in plateau_rows)
    assert not any(r["flatness_passes"] for r in plateau_rows)
    # Per-seed values, reproducibility to 1e-4.
    expected = {
        2718: (0.5663, 0.4891, 0.5058, 0.4721),
        31415: (0.5518, 0.5139, 0.4910, 0.5117),
        40961: (0.5766, 0.4946, 0.5224, 0.4786),
        51977: (0.5948, 0.4678, 0.5263, 0.5060),
        65521: (0.5805, 0.4740, 0.5264, 0.5018),
    }
    for r in plateau_rows:
        d1, c1, d3, c3 = expected[r["seed"]]
        assert r["mean_D_sigma_1"] == pytest.approx(
            d1, abs=1e-4)
        assert r["mean_C_sigma_1"] == pytest.approx(
            c1, abs=1e-4)
        assert r["mean_D_sigma_3"] == pytest.approx(
            d3, abs=1e-4)
        assert r["mean_C_sigma_3"] == pytest.approx(
            c3, abs=1e-4)
        # Flatness: D fails the 0.05 bar on every seed,
        # C passes it on every seed.
        assert r["flat_D"] > 0.05
        assert r["flat_C"] <= 0.05
        # Level: both within 0.05 of 0.5 on every seed.
        assert r["level_D"] <= 0.05
        assert r["level_C"] <= 0.05

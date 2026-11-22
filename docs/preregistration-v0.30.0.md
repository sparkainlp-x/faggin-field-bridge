# Pre-registration — v0.30.0: Faggin P2 + P3 + the (xcviii) durable fix. Claims (cxi), (cxii)

Written 2026-11-22, BEFORE the evaluation run of
the new claims. The (xcviii) fix is a test-band
change only (see below); the P2/P3 bars are frozen
here before any P2/P3 measurement. No threshold in
this file may be moved after the evaluation run,
and no claim may be redefined after the fact. The
old verdicts stay on the record: (xxxii) FAILS as
originally stated (held-out seed 2026 Pearson
−0.8828), (xci) FAILS as originally stated (seed
2026 stored Pearson −0.8828 and opposite D range
0.2490), (xcii) FAILS as originally stated
(held-out Pearson +0.5109 / +0.8297), (xcviii)
FAILS as originally stated (its 1e-12 bar vs the
~1e-8 concurrence floor — the bar is NOT moved
by this build), (cviii) STANDS as stated (V4-full
3/5, plain n=20 4/5 on the old fresh seeds {5,
99, 2, 777, 2024}, V4 breaking 2024, seed 5
failing under every method), and (cx) STANDS as
stated (blind tie 3/5 vs 3/5 on the frozen seeds
below, worsened count 0). This build tests the
two claims reserved in the v0.29.0
preregistration (P2/P3 on the same frozen seeds)
and makes the (xcviii) test robust to the
NumPy/LAPACK build. It does not rewrite any
verdict.

## The (xcviii) durable fix — test band only, bar and verdict unchanged

Claim (xcviii) (orbit estimator exactness) is an
honest FAIL: its bar is 1e-12 (ORBIT_TOL, frozen
since v0.27.0) and the numerical floor sits at
~1e-8 — the concurrence function's own
eigendecomposition floor at the degenerate equal
superposition (theta = pi/4), in
`thought_entanglement.concurrence(density_matrix)`,
not in the orbit code. The D leg is exact and the
relabelling leg passes; only the C leg fails.

The problem this build fixes: the floor VALUE is
not stable across NumPy/LAPACK builds. The test
pinned it with a 5% relative band —
`worst_sigma0_error == 6.57e-09 (rel=0.05)`,
`worst_pair_difference == 8.44e-09 (rel=0.05)`,
`concurrence(density_matrix(psi)) - 0.5 ==
6.54e-09 (rel=0.05)` — and the floor moved 3.5x
between builds, turning the CI red in v0.29.0
(the pinned value was measured under NumPy
2.4.6; the CI build measured a different floor).
Measured again on this build's two local
environments BEFORE the fix: 6.57e-09 under
Python 3.11 / NumPy 2.4.6 (the pinned value,
test passes) and 9.19e-09 under Python 3.12 /
NumPy 1.26.4 (a 1.4x move, test already fails
there). Both are order 1e-8; the floor is a
magnitude, not a constant.

The fix, frozen here before it is applied: the
three pins are widened to an order-of-magnitude
band, [1e-9, 1e-7], i.e. the floor must be order
1e-8 — within a factor of 10 either side of
1e-8. The band spans two decades, so it
accommodates the observed 3.5x build move with
room on both sides (6.57e-09 x 3.5 = 2.3e-08,
still inside; 6.57e-09 / 3.5 = 1.9e-09, still
inside). The band is NOT fitted to any build: it
is the order-of-magnitude statement of what the
floor is. The claim's 1e-12 bar (ORBIT_TOL) is
NOT moved and the verdict is NOT changed —
(xcviii) stays FAIL, because the floor (~1e-8)
remains above the bar (1e-12) on every build.
The test still asserts the claim FAILS, the
relabel leg passes, the sigma0 and pair legs
fail, the D leg is exact, and the floor is in
the density-matrix concurrence only. As
secondary hardening, the CI workflow pins NumPy
to 2.4.6 (the version the v0.29.0 suite was
measured under); the band, not the pin, is the
durable fix — the test must pass on any build
whose floor is order 1e-8.

Expected outcome, frozen here: the test passes
on both local environments (NumPy 2.4.6 and
1.26.4) with the floor values unchanged
(6.57e-09 and 9.19e-09 respectively, both
inside [1e-9, 1e-7]), and the claim stays FAIL.

## Blinding note — read first

P2 and P3 are evaluated on the SAME frozen seeds
as (cx), {2718, 31415, 40961, 51977, 65521},
reserved for them in the v0.29.0
preregistration before any of them was measured.
What is new and what is already known on these
seeds, disclosed honestly:

- The (cx) evaluation (v0.29.0) measured stored
  Pearson plain / V4-full / n=20 on these seeds.
  Those values are on the record: V4-full passes
  [2718, 31415, 51977] (3/5), plain n=20 passes
  [2718, 31415, 40961] (3/5), worsened count 0.
  The V4-full count (3/5) is therefore the FROZEN
  REFERENCE for P2, taken from (cx) — it is not
  re-fitted, and it is not a new measurement.
- The P2 quantity — plain n=200 stored Pearson
  on these seeds — has NEVER been measured. The
  n=200 sweep extends the same RNG stream (the
  first 20 draws are the n=20 draws), but the
  200-copy Pearson is a new quantity.
- The P3 quantities — mean D and mean C at
  sigma = 1.5, 2.0, 3.0 on these seeds — have
  NEVER been measured. The sigma grid in every
  prior sweep stops at 1.0. The sigma = 1.0
  point on these seeds was measured by (cx)'s
  sweeps (as part of the Pearson), but the
  plateau quantities beyond 1.0 are new.
- The P2 and P3 bars below are frozen here from
  the (cx) pattern and the published file-seed
  plateau record — NOT from any measurement on
  these seeds. No bar was fitted to any seed in
  this build.
- The seed-freeze scope caveat from v0.29.0
  stands: the freeze is "never used as a base
  seed anywhere in this tree" as audited in
  v0.29.0, not Git history or other repos. The
  five seeds now appear in the tree only in the
  v0.29.0 evaluation's own references (the (cx)
  fixture, the v0.29.0 preregistration, CHANGELOG,
  README, REPORT) and in /tmp they return 0
  hits. No P2/P3 pilot on them may be run before
  evaluation: the evaluation run re-measures them
  through the production functions after this
  file exists.

## The specs being tested

Jean's directive, refined 2026-11-17: "Do all
logic by value." The highest-value next build
from the v0.29.0 launch is Faggin P2 + P3: the
two claims reserved on the frozen seeds, plus
the (xcviii) durable fix. Two questions, two
claims.

### (cxi) P2 — n=200 counts claim (the copy-count question)

The (cviii)/(cx) story is that the V4-full
"rescue" is variance reduction: V4-full
orbit-averages 5 draws into 20 effective copies
per sigma, and plain n=20 (20 independent
copies) ties it blind, 3/5 vs 3/5. The open
question is whether the rescue is really about
COPY COUNT rather than orbit structure. Plain
n=200 has 10x the copies of either. If the
(xxxii) miss is finite-sample noise, n=200
should pass more seeds than V4-full; if it is
saturation (the plateau), n=200 will not help
and the count will tie or fall short.

Function: spooky_symmetry.fresh_n200_table(
seeds={2718, 31415, 40961, 51977, 65521}), which
measures stored Pearson plain / V4-full / n=200
per seed, plus the full 8-bar checks (V4-full +
frozen calibrator, and plain n=200) reported
alongside, not gated — the same pattern as
(cx). The n=200 sweep is
symmetry_sweep.plain_n_copies_sweep(seed, 0.0,
200): fresh draws extend the same RNG stream,
so the first 20 draws are the n=20 draws.

Directional bar (frozen here, from (cx)): plain
n=200 passes >= as many of the 5 frozen seeds
as V4-full on stored Pearson <= -0.90 (the
(xxxii) bar, frozen since v0.12.0, unchanged).
The V4-full reference count is 3/5 ([2718,
31415, 51977], from (cx)).

PASS iff n200_pass_count >= v4_pass_count on
the 5 frozen seeds. State explicitly: if V4
wins the count, (cxi) FAILS honestly and the
copy-count reading is corrected (orbit structure
does something beyond copy count); if n=200
wins or ties, (cxi) PASSES and the rescue is
shown to be, at least in part, a copy-count
effect. Either way (cx) stays on the record as
stated. The n=20 count (3/5, from (cx)) and the
8-bar counts are reported alongside, not gated.

### (cxii) P3 — plateau decomposition to sigma = 3.0

Every prior sweep stops at sigma = 1.0, where
the curve already sits on the saturation
plateau (mean D -> 0.5, mean C -> ~0.51, the
random-state values, on the file seeds). The
plateau has never been decomposed: is the curve
already flat by sigma = 1.0, and is the level
it flattens at the random-state level? This
claim extends the plain stored sweep to
sigma = 3.0 and decomposes the plateau into its
two separately testable components — flatness
(the curve stops moving) and level (where it
stops).

Function: spooky_symmetry.plateau_table(
seeds={2718, 31415, 40961, 51977, 65521}), which
measures the plain stored sweep with n=200
copies (the same estimator P2 uses — the 5-copy
mean is too noisy for a 0.05 plateau band; with
n=200 the standard error is ~0.01) over the
extended sigma grid [0.0, 0.01, 0.05, 0.1,
0.25, 0.5, 1.0, 1.5, 2.0, 3.0], and records
per seed the mean D and mean C at sigma = 1.0
and sigma = 3.0. The sweep is
wave_direction.noisy_direction_sweep(seed, 0.0,
sigmas=EXTENDED_SIGMA_GRID, n_copies=200).

Frozen bars (from the published file-seed
plateau record — mean D -> 0.5, mean C ->
~0.51 — NOT from any measurement on the frozen
seeds; the 0.05 band covers the ~0.51 C level
and is wide against the ~0.01 standard error of
the 200-copy mean):
(a) flatness: |mean D(sigma=3.0) - mean
D(sigma=1.0)| <= 0.05 AND |mean C(sigma=3.0) -
mean C(sigma=1.0)| <= 0.05 on every frozen
seed — the curve has stopped moving by
sigma = 1.0.
(b) level: |mean D(sigma=3.0) - 0.5| <= 0.05
AND |mean C(sigma=3.0) - 0.5| <= 0.05 on every
frozen seed — the plateau is the random-state
level.

PASS iff (a) AND (b) hold on all five frozen
seeds. State explicitly: if either leg fails on
any seed, (cxii) FAILS honestly and the plateau
is not what the file-seed record says it is at
that leg; the failing leg is reported, not
hidden. Either way the (xxxii) verdict stays
FAIL as originally stated — this claim measures
the plateau, it does not rescue the Pearson.

## Seeds

- Calibration: 42, 7 (the frozen expectations
  and the calibrator rule come from these only).
- File seeds (reference only): 42, 7, 1234,
  2026.
- Evaluation: the frozen seeds {2718, 31415,
  40961, 51977, 65521} — reserved in v0.29.0,
  measured by (cx) for plain/V4/n=20 Pearson,
  never measured for n=200 Pearson or for
  sigma > 1.0. The evaluation re-measures them
  through the production functions after this
  file exists.

## What would falsify

- (cxi): V4-full passing MORE of the 5 frozen
  seeds than plain n=200 on stored Pearson <=
  -0.90 — i.e. n200_pass_count <
  v4_pass_count. That is an honest FAIL of
  (cxi) and a correction of the copy-count
  reading, not a bar move.
- (cxii): any frozen seed where the flatness
  leg (a) or the level leg (b) fails — i.e.
  |D(3.0) - D(1.0)| > 0.05, |C(3.0) -
  C(1.0)| > 0.05, |D(3.0) - 0.5| > 0.05, or
  |C(3.0) - 0.5| > 0.05. That is an honest
  FAIL of (cxii) at the failing leg, not a bar
  move.
- (xcviii) fix: the floor values falling
  OUTSIDE [1e-9, 1e-7] on either local
  environment would falsify the band (the floor
  would not be order 1e-8 after all), and the
  band would be re-examined, not widened
  silently. The claim's 1e-12 bar and FAIL
  verdict are not falsifiable by this build —
  they are frozen.

## Honesty

Synthetic, classical emulation throughout.
Faggin's metaphysics stays interpretive and
untested. No scalar Phi is computed anywhere.
E = hν is not used. No new physics is imported.
The (xcviii) fix changes a test band, not a
claim bar; the claim stays FAIL. P2 and P3 are
measured on seeds whose (cx) Pearson values
are already on the record — that is disclosed
above, and the P2/P3 quantities themselves
(n=200 Pearson, sigma > 1.0 plateau values)
have never been measured on these seeds.

# Resolution verdict: rules and held-out test (written 30 Nov 2026, before the test was run)

Written by the AI assistant at Django's request ("pivot our audit tool into something easier").
Not a student-written pre-registration. Hashed in HASHES_BEFORE_RUN.txt before validate.py runs.

## The tool (resolution_verdict.py)
Input: a segmented two-phase image. For a growth fit, give it the EARLIEST (smallest-domain)
image of the series; the series verdict is the worst image verdict.
Two numbers:
- px = pixels per domain: half-height of the two-point correlation, mean of both axes,
  edges not wrapped (same estimator as pixel_check v3; the brief's unit, no sqrt 2).
- change = |L(2x) / L(1x) - 1|, where 2x = 2x2 block mean then foreground if > 0.5
  (the same 2x step as the mask audit retest, where the cut-offs below were chosen).
Verdict:
- RISKY if px is not measurable, px < 2, or change >= 10%.
- SAFE if px >= 3 and change < 3% and blur < 0.5 px. With blur 0.5-1 px SAFE needs px >= 4.
  Blur above 1 px is never SAFE.
- BORDERLINE otherwise.
Cut-off origin: px bands from the brief (simulations incl. the L=256 extension, Al-Ge, Al-Cu);
3% and 10% from the 30 Nov Al-Cu retest. Nothing below was used to choose them.

## Held-out test (validate.py)
Case = one image series with a known answer. Error = fitted exponent of the coarsened
series minus the fitted exponent of the native series (OLS of ln L on ln t, same images).
User coarsening = k x k block mean then fraction matching (tie seed 110), as in the blind test.
- A. Simulations: the 16 L=256, 50:50 extension runs (1.5M-6M sweeps, 24 checkpoints).
  k = 2, 4, 8, 16. Windows: all 24 checkpoints, first 12, last 12. Tool input = first image
  of the window at that k. 16 x 4 x 3 = 192 cases. (These runs informed the brief's
  two-pixel band, but not the 3%/10% cut-offs or the px >= 3 SAFE line.)
- B. Al-Cu, other slice orientation (axis_check planes; the cut-offs came from the main
  orientation). Each of 9 planes followed over the 6 scans. k = 2, 4, 8, 16. Tool input = that
  plane at scan 0005. 36 cases. Same material, so only partly independent.
- The 16 L=128 runs (growth_reliability_holdout_v1) are NOT used: their native images are only
  1.3-3.3 px per domain, so there is no finer reference to score against.

## Scoring (per dataset and pooled)
good = |error| <= 0.01; bad = |error| > 0.02.
- S1: at least 90% of SAFE cases are good.
- S2: at most 5% of bad cases are called SAFE.
- S3: at least 70% of bad cases are called RISKY.
- S4 (usefulness): at least 30% of good cases are called SAFE.
A test with fewer than 10 cases in its denominator is "not testable".
Overall: "works on held-out data" if S1-S4 all pass pooled; "partly" if S1 and S2 pass;
"does not work" if S1 or S2 fails. Cases are not independent (windows overlap, same runs).
